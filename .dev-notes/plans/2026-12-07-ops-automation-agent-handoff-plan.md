# Operations Automation Implementation Handoff Plan (For Delegated Coding Agent)

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **Instructions for the Executing Agent:**
> Read [`.dev-notes/specs/2026-12-07-ops-automation-digest-webhook-and-local-agent-design.md`](../specs/2026-12-07-ops-automation-digest-webhook-and-local-agent-design.md) first. Execute Tasks 1 through 6 in order. Keep all scripts compatible with Python 3.9+ stdlib only (`from __future__ import annotations`, zero third-party packages, no backslashes inside `{...}` f-strings). Run all verification gates in Task 6 before committing and pushing to `main`. **（历史归档批注：该直推指令仅为当时一次性记录，后续必须改为开分支提 PR 并等待人工批准。）**

---

## Global Invariants

1. **Backward Compatibility:** Do NOT break existing CLI invocations or unit tests for `scripts/build_digest_draft.py` (`--docs`, `--since`, `--today`, `--output`).
2. **Controlled Vocabulary & Pairing (`scripts/kb_core.py`):** Any new doc under `docs/` MUST have `.zh-CN.md` and `.en-US.md` pairs, valid `kb_core.py` enums, external `source_url` (when `authority != editorial`), and same-locale relative links.
3. **Zero Internal Jargon in Reader Docs:** Never write `"交接单"`, `"handoff plan"`, `"handoff spec"`, or `"wave"` in `docs/` or `README*`.
4. **Secret & Webhook Safety:** Never log full webhook URLs/tokens; reject non-`https://` webhook URLs; exit `0` gracefully when `COMPLIANCE_WEBHOOK_URL` is unset or when `--non-blocking` encounters transient HTTP errors.

---

## Task 1: Build Adaptive IM Webhook Notifier (`scripts/notify_webhook.py` + `tests/test_notify_webhook.py`)

Create `scripts/notify_webhook.py`:
- CLI flags:
  - `--webhook-url` (defaults to `os.environ.get("COMPLIANCE_WEBHOOK_URL", "")`)
  - `--title` (required string)
  - `--body` (optional string) / `--body-file` (optional `Path`)
  - `--url` (optional link URL appended to message)
  - `--non-blocking` (action `store_true`: catches `URLError`/`HTTPError`/`TimeoutError`, prints warning to stderr without exposing webhook token, returns `0`)
  - `--dry-run` (action `store_true`: prints detected provider name and JSON payload structure without sending network request)
- Expose pure helper functions for unit testing:
  - `detect_provider(webhook_url: str) -> str` returning `"feishu" | "wecom" | "dingtalk" | "slack" | "discord" | "generic"` (and raising `ValueError` if scheme is not `https`).
  - `build_webhook_payload(webhook_url: str, title: str, body: str, link_url: str = "") -> dict[str, Any]` matching exact Feishu, WeCom (`<= 3800` chars), DingTalk, Slack, Discord (`<= 1950` chars), and generic JSON schemas from the Design Spec.
- Create `tests/test_notify_webhook.py` testing:
  1. Empty `COMPLIANCE_WEBHOOK_URL` exits `0` cleanly without network calls;
  2. Rejects `http://` or `file://` URLs with `ValueError`;
  3. Formats exact JSON schemas for Feishu, WeCom (including truncation), DingTalk, Slack, Discord, and generic HTTPS endpoints;
  4. `--non-blocking` returns `0` when mocked opener raises `URLError`.

---

## Task 2: Upgrade `scripts/build_digest_draft.py` (+ `tests/test_build_digest_draft.py`)

Extend `scripts/build_digest_draft.py`:
1. Add CLI flags while preserving existing `--since` behavior (make `--since` optional ONLY when `--auto-since` is passed; error cleanly if neither `--since` nor `--auto-since` is given):
   - `--auto-since`: Scans `docs/operations/digests/*-biweekly-digest.zh-CN.md` for `YYYY-MM-DD` dates strictly `< args.today`; uses the latest date found, or `args.today - timedelta(days=14)` if none found.
   - `--include-upcoming` (default `True` when `--write-docs` is used): Also includes non-editorial topics with `status == "future-dated"` (so upcoming platform deadlines appear in the digest).
   - `--write-docs`: Writes paired KB pages:
     - `docs/operations/digests/<YYYY-MM-DD>-biweekly-digest.zh-CN.md`
     - `docs/operations/digests/<YYYY-MM-DD>-biweekly-digest.en-US.md`
     using valid YAML front matter (`id: operations.digests.<YYYY-MM-DD>`, `platform: operations`, `authority: operational`, `status: current`, `kb_checked_at: <YYYY-MM-DD>`, `review_due: <YYYY-MM-DD + 45d>`, `regions: [global]`, `topics: [digests, changelog, release, operations]`, `source_url: https://developer.apple.com/news/`, `source_url_google: https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en`, `coverage_status: detailed-summary`, `risk: high`, `owner: operations`), relative same-locale links (`../../...`) in the Markdown table, full `https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/...` links inside the fenced copy-paste broadcast block, and updates `docs/operations/digests/README.{zh-CN,en-US}.md` idempotently (inserting or updating row `**<YYYY-MM-DD>**` without clobbering older curated rows when `today` is a new date). Apply `normalize_github_ux.normalize_page_text` so nav & alert blocks are present!
   - `--skip-if-empty`: When `--write-docs` finds `0` entries, skip writing files and exit `0`.
   - `--broadcast-out <Path>`: Writes the plain-text broadcast snippet (`zh-CN` + `en-US`) to `<Path>` for webhook delivery.
2. Expand `tests/test_build_digest_draft.py` to test `--auto-since`, `--write-docs` paired file generation, idempotent `README.{zh-CN,en-US}.md` row update, `validate_kb.py` + `check_links.py` compatibility on generated digest pairs, and `--skip-if-empty`.

---

## Task 3: Add GitHub Actions Workflows (`biweekly-digest.yml` & Webhook Hook in `source-health.yml`)

1. **Create `.github/workflows/biweekly-digest.yml`:**
   - Triggers:
     - `schedule: - cron: "30 2 1,15 * *"`
     - `workflow_dispatch:` with optional `since` (`string`) and `dry_run` (`boolean`, default `false`).
   - `permissions: contents: write`, `pull-requests: write`.
   - Steps:
     - Checkout (`actions/checkout@v4`) + Setup Python 3.12 (`actions/setup-python@v5`).
     - Run `scripts/build_digest_draft.py` (`--auto-since` or `--since "$INPUT_SINCE"`, `--write-docs`, `--skip-if-empty`, `--broadcast-out build/digest/broadcast.txt`).
     - Run `python scripts/normalize_github_ux.py && python scripts/sync_indexes.py && python scripts/validate_kb.py && python scripts/check_links.py --root .`.
     - Append `build/digest/broadcast.txt` (if generated) to `$GITHUB_STEP_SUMMARY`.
     - When `inputs.dry_run != true` and `git status --porcelain docs/` is non-empty:
       - Create/reset branch `chore/biweekly-digest-$(date -u +%F)`, commit, push to origin, create or update PR via `gh pr list` / `gh pr create` / `gh pr edit` (`GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}`), and invoke `python scripts/notify_webhook.py --non-blocking --title "[Compliance Hub] Bi-Weekly Digest PR Ready" --body-file build/digest/broadcast.txt --url "$PR_URL"` with `COMPLIANCE_WEBHOOK_URL: ${{ secrets.COMPLIANCE_WEBHOOK_URL }}`.
2. **Update `.github/workflows/source-health.yml`:**
   - Add a final step right after `"Open or update deduplicated GitHub Issue on actionable policy alerts"` (with identical `if: always() && hashFiles('build/policy-watch/issue-body.md') != ''`) that resolves the open `[Policy Radar]` issue URL and calls:
     ```bash
     python scripts/notify_webhook.py \
       --non-blocking \
       --title "[Policy Radar] Actionable Apple/Google Policy Change Detected" \
       --body-file build/policy-watch/issue-body.md \
       --url "$ISSUE_URL"
     ```
     passing `COMPLIANCE_WEBHOOK_URL: ${{ secrets.COMPLIANCE_WEBHOOK_URL }}`.

---

## Task 4: Create Local Zero-Idle-Token Agent Runner (`scripts/local_radar_agent_sync.py` + Unit Tests)

Create `scripts/local_radar_agent_sync.py` (+ `tests/test_local_radar_agent_sync.py`):
- CLI flags:
  - `--repo-root` (default repo root)
  - `--watch-report` (optional `Path` to a local `watch-report.json`; when omitted, queries `gh issue list --label compliance-watch --state open --json number,title,body,url`)
  - `--output-dir` (default `build/radar-sync`)
  - `--agent-cmd` (defaults to `os.environ.get("COMPLIANCE_AGENT_CMD", "")`, supporting `{prompt_file}` and `{repo_root}` placeholders—note: pass arguments safely or document exact shell template usage clearly)
  - `--dry-run` (writes prompt file if alert exists, never invokes agent command)
  - `--print-launchd` (prints a ready-to-save macOS `LaunchAgent` plist XML running every Monday & Thursday at `10:45` local time using `StartCalendarInterval`, and exits `0`).
- Behavior:
  - **Zero-Token Fast Exit:** If zero open `compliance-watch` issues exist (or `watch-report.json` has `action_required == false`), prints `"No actionable [Policy Radar] alerts found; 0 tokens consumed."` and returns `0` without writing a prompt or invoking any agent!
  - **Prompt Generation:** When an alert exists, writes `build/radar-sync/agent-task-prompt.md` embedding the issue details, branch naming (`fix/radar-sync-<YYYY-MM-DD>`), mandatory `kb_core.py` / `SECURITY.md` / `watch_upstream.py --update-baseline` rules, all 6 verification commands, and `gh pr create` instructions (`Closes #<number>`).
- Unit tests in `tests/test_local_radar_agent_sync.py`:
  1. Zero open issues → returns `0`, does NOT invoke agent command;
  2. Mocked open `[Policy Radar]` issue → generates `agent-task-prompt.md` containing issue number, branch name, and gate commands;
  3. `--print-launchd` outputs valid XML plist (`plistlib.loads` parses cleanly!).

---

## Task 5: Author Paired Automation & Webhook Guide + Wire Navigation (`1` Pair = `2` Files)

1. Create `docs/operations/automation/automation-and-webhooks.{zh-CN,en-US}.md`:
   ```yaml
   ---
   id: operations.automation.pipeline
   platform: operations
   language: zh-CN # (en-US in English file)
   authority: operational
   status: current
   kb_checked_at: 2026-12-07
   review_due: 2027-03-07
   regions: [global]
   topics: [operations, automation, github-actions, webhooks, digests, policy-radar, launchd]
   source_url: https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule
   coverage_status: detailed-summary
   risk: medium
   owner: docs-ops
   ---
   ```
   - Cover the 3-layer closed-loop architecture, configuring `COMPLIANCE_WEBHOOK_URL` in GitHub Secrets (Feishu / WeCom / DingTalk / Slack / Discord table), how `biweekly-digest.yml` auto-opens PRs, and how to install the local zero-idle-token `launchd` / cron runner (`local_radar_agent_sync.py --print-launchd`) with Codex / Claude Code / Gemini CLI.
2. Wire into navigation:
   - Update `scripts/sync_indexes.py` (`_sync_root_navigation`) so `[自动化巡检与群推送](../operations/automation/automation-and-webhooks.{lang}.md)` / `[Automated Radar, Digest PRs & Webhooks](../operations/automation/automation-and-webhooks.{lang}.md)` is linked in `knowledge-base-map.{zh-CN,en-US}.md` and `docs/README.{zh-CN,en-US}.md` (`6 组 / 6 sets` → `7 组 / 7 sets`).
   - Update `docs/operations/digests/README.{zh-CN,en-US}.md`, `scripts/README.md`, and root `README.{md,zh-CN.md,en-US.md}` (`🛡️ 本地验证与持续监控` section) to document the new automated Digest PR workflow, `COMPLIANCE_WEBHOOK_URL` secret, and `local_radar_agent_sync.py`.

---

## Task 6: Mandatory Verification Gates & Clean Commit

Run all 6 gates and verify **zero errors**:

```bash
# 1. Normalize UX headers & sync all maps + directory READMEs
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py

# 2. Run full unit test suite (including notify_webhook, build_digest_draft & local_radar_agent_sync tests)
python3 -m unittest discover -s tests -v

# 3. Validate KB (expect 161 English pages, 161 Chinese pages, 161 pairs, 0 issues)
python3 scripts/validate_kb.py

# 4. Validate all local Markdown links, anchors & same-locale consistency
python3 scripts/check_links.py --root .

# 5. Verify zero internal engineering words & zero truncated parentheses in README tables
python3 -c '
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
    print("\n".join(bad))
    sys.exit(1)
print("All prose and table checks passed.")
'

# 6. Smoke-test new CLI scripts in dry-run mode
python3 scripts/notify_webhook.py --dry-run --webhook-url "https://open.feishu.cn/open-apis/bot/v2/hook/demo" --title "Test" --body "Hello"
python3 scripts/local_radar_agent_sync.py --print-launchd > /dev/null
```

Stage and commit **all** modified/created files including `.github/workflows/`, `scripts/`, `docs/`, `tests/`, `README*`, and `.dev-notes/`, push to `origin/main`, and verify `git status -s` is completely empty! **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
