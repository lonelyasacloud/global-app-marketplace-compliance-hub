#!/usr/bin/env python3
"""Gate local coding-agent execution on actionable policy-radar alerts."""

from __future__ import annotations

import argparse
from datetime import date
import json
import os
from pathlib import Path
import plistlib
import shlex
import subprocess
import sys
from typing import Any, Optional


ROOT = Path(__file__).resolve().parents[1]
READER_GATE_COMMAND = """python3 -c '
from pathlib import Path
import re, sys
bad = []
for p in sorted(list(Path("docs").rglob("*.md")) + list(Path(".").glob("README*.md"))):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"交接单|handoff plan|handoff spec", line, re.I):
            bad.append(f"{p}:{i}: {line}")
for p in sorted(Path("docs").rglob("README*.md")):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if "（" in line and "）" not in line and "|" in line:
            bad.append(f"Truncated title {p}:{i}: {line}")
if bad:
    print("\\n".join(bad))
    sys.exit(1)
print("All prose and table checks passed.")
'"""
GATE_COMMANDS = [
    "python3 scripts/normalize_github_ux.py && python3 scripts/sync_indexes.py",
    "python3 -m unittest discover -s tests -v",
    "python3 scripts/validate_kb.py",
    "python3 scripts/check_links.py --root .",
    READER_GATE_COMMAND,
    "python3 scripts/notify_webhook.py --dry-run --webhook-url https://example.invalid/hook --title Test --body Hello && python3 scripts/local_radar_agent_sync.py --print-launchd",
]


def _issue_is_policy_radar(issue: dict[str, Any]) -> bool:
    title = str(issue.get("title", ""))
    return title.startswith("[Policy Radar]")


def _normalise_issue(issue: dict[str, Any]) -> dict[str, Any]:
    return {
        "number": issue.get("number", issue.get("issue_number", "local-watch-report")),
        "title": str(issue.get("title", "[Policy Radar] Local watch report")),
        "body": str(issue.get("body", "")),
        "url": str(issue.get("url", "")),
    }


def _alerts_from_watch_report(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return [_normalise_issue(item) for item in data if isinstance(item, dict)]
    if not isinstance(data, dict) or data.get("action_required") is False:
        return []

    candidates = data.get("issues") or data.get("alerts") or data.get("open_issues")
    if isinstance(candidates, dict):
        candidates = [candidates]
    if isinstance(candidates, list):
        return [
            _normalise_issue(item)
            for item in candidates
            if isinstance(item, dict) and _issue_is_policy_radar(item)
        ]
    if data.get("action_required"):
        return [
            _normalise_issue(
                {
                    "number": data.get("issue_number", "local-watch-report"),
                    "title": "[Policy Radar] Local watch report",
                    "body": json.dumps(data, ensure_ascii=False, indent=2),
                    "url": data.get("url", ""),
                }
            )
        ]
    return []


def _alerts_from_github(repo_root: Path) -> list[dict[str, Any]]:
    result = subprocess.run(
        [
            "gh",
            "issue",
            "list",
            "--label",
            "compliance-watch",
            "--state",
            "open",
            "--json",
            "number,title,body,url",
            "--limit",
            "100",
        ],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=True,
    )
    issues = json.loads(result.stdout or "[]")
    return [
        _normalise_issue(issue)
        for issue in issues
        if isinstance(issue, dict) and _issue_is_policy_radar(issue)
    ]


def build_agent_prompt(issue: dict[str, Any], repo_root: Path, today: Optional[date] = None) -> str:
    today = today or date.today()
    issue_number = str(issue.get("number", "local-watch-report"))
    issue_ref = f"#{issue_number}" if issue_number.isdigit() else issue_number
    branch = f"fix/radar-sync-{today.isoformat()}"
    issue_url = str(issue.get("url", ""))
    issue_body = str(issue.get("body", "")).strip() or "(The alert did not include a body.)"
    gates = "\n".join(
        f"{index}. ```bash\n{command}\n```"
        if "\n" in command
        else f"{index}. `{command}`"
        for index, command in enumerate(GATE_COMMANDS, 1)
    )
    return f"""# Local Policy Radar Synchronization Task

You are updating the repository at `{repo_root}` from an actionable upstream policy alert.

## Alert

- Issue: `{issue_ref}`
- Title: {issue.get("title", "[Policy Radar] Alert")}
- URL: {issue_url or "(local watch report)"}

### Full alert body

{issue_body}

## Mandatory delivery contract

1. Create and work on branch `{branch}`; never push unreviewed AI prose directly to `main`.
2. Read `scripts/kb_core.py` and use its controlled vocabularies and front-matter formatting.
3. Preserve one-to-one `.zh-CN.md` / `.en-US.md` topic pairs and same-locale relative links.
4. Follow `SECURITY.md`: use synthetic placeholders only; never add real package names, ticket IDs, credentials, or private correspondence.
5. Update the affected evidence-backed pages and run `python3 scripts/watch_upstream.py --update-baseline` only after reviewing the upstream signal.
6. Commit the changes, push `{branch}`, and open a pull request against `main` with `Closes {issue_ref}` in the body. Do not merge or push to `main`.

## Required verification gates

Run all six gates and fix every failure:

{gates}

## Pull request handoff

Summarize the changed source-backed pages, include the alert scope, and create the PR with:

```bash
gh pr create --base main --head {branch} --title "fix: sync policy radar alert {issue_ref}" --body "Closes {issue_ref}"
```
"""


def launchd_plist(repo_root: Path) -> bytes:
    script_path = Path(__file__).resolve()
    path_entries = []
    for entry in (
        os.environ.get("PATH", ""),
        "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin",
    ):
        path_entries.extend(part for part in entry.split(":") if part)
    launchd_path = ":".join(dict.fromkeys(path_entries))
    plist = {
        "Label": "com.lonelycloud.compliance-radar-sync",
        "ProgramArguments": [
            sys.executable,
            str(script_path),
            "--repo-root",
            str(repo_root.resolve()),
        ],
        "WorkingDirectory": str(repo_root.resolve()),
        "RunAtLoad": False,
        "EnvironmentVariables": {
            "PATH": launchd_path,
            "COMPLIANCE_AGENT_CMD": os.environ.get("COMPLIANCE_AGENT_CMD", ""),
        },
        "StartCalendarInterval": [
            {"Weekday": 1, "Hour": 10, "Minute": 45},
            {"Weekday": 4, "Hour": 10, "Minute": 45},
        ],
        "StandardOutPath": "/tmp/com.lonelycloud.compliance-radar-sync.out.log",
        "StandardErrorPath": "/tmp/com.lonelycloud.compliance-radar-sync.err.log",
    }
    return plistlib.dumps(plist, fmt=plistlib.FMT_XML, sort_keys=False)


def _run_agent(command_template: str, prompt_file: Path, repo_root: Path, timeout: int) -> int:
    command = command_template.replace("{prompt_file}", shlex.quote(str(prompt_file)))
    command = command.replace("{repo_root}", shlex.quote(str(repo_root.resolve())))
    print("Invoking configured local Agent CLI.")
    try:
        result = subprocess.run(command, cwd=str(repo_root), shell=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        print(f"Agent command timed out after {timeout} seconds.", file=sys.stderr)
        return 124
    return result.returncode


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--watch-report", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--agent-cmd", default=os.environ.get("COMPLIANCE_AGENT_CMD", ""))
    parser.add_argument("--timeout", type=int, default=int(os.environ.get("COMPLIANCE_AGENT_TIMEOUT", "1800")))
    parser.add_argument("--pull", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--print-launchd", action="store_true")
    args = parser.parse_args(argv)

    repo_root = args.repo_root.resolve()
    if args.print_launchd:
        sys.stdout.write(launchd_plist(repo_root).decode("utf-8"))
        return 0

    if args.pull:
        subprocess.run(["git", "fetch", "origin", "main"], cwd=str(repo_root), check=True)

    try:
        if args.watch_report:
            report_path = args.watch_report
            if not report_path.is_absolute():
                report_path = repo_root / report_path
            alerts = _alerts_from_watch_report(report_path)
        else:
            alerts = _alerts_from_github(repo_root)
    except (OSError, ValueError, subprocess.CalledProcessError, json.JSONDecodeError) as error:
        print(f"Unable to read policy radar alerts: {type(error).__name__}: {error}", file=sys.stderr)
        return 1

    if not alerts:
        print("No actionable [Policy Radar] alerts found; 0 tokens consumed.")
        return 0

    output_dir = args.output_dir or (repo_root / "build" / "radar-sync")
    if not output_dir.is_absolute():
        output_dir = repo_root / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    prompt_file = output_dir / "agent-task-prompt.md"
    prompt_file.write_text(build_agent_prompt(alerts[0], repo_root), encoding="utf-8")
    print(f"Generated local Agent task prompt: {prompt_file}")

    if args.dry_run or not args.agent_cmd.strip():
        if not args.agent_cmd.strip():
            print("COMPLIANCE_AGENT_CMD not configured; prompt is ready for manual execution.")
        return 0
    return _run_agent(args.agent_cmd, prompt_file, repo_root, args.timeout)


if __name__ == "__main__":
    raise SystemExit(main())
