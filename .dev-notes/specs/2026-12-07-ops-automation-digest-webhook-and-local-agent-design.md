# Operations Automation Architecture Design: Cloud Bi-Weekly Digest PRs, Adaptive IM Webhooks, and Local Zero-Idle-Token Agent Runner

- **Date:** `2026-12-07`
- **Baseline Commit:** `a0578c8` (`main`, 160 bilingual pairs, 53 unit tests passing, 35 live watch sources)
- **Role Split:** Architect Design (Current Session) → Implementation & Gate Execution (Delegated Coding Agent)
- **Target Post-Release Scale:** **161 paired bilingual topics** (`160` baseline + `1` Operations Automation Guide pair `docs/operations/automation/automation-and-webhooks.{zh-CN,en-US}.md`).

---

## 1. End-to-End Closed-Loop Operations Architecture

To make ongoing maintenance nearly hands-off while preserving **zero AI hallucination on `main`** and **zero wasted model quota when upstream pages haven't changed**, the automation pipeline is split into three cooperating layers:

```text
[GitHub Actions: Mon & Thu 10:17 CST — source-health.yml (0 LLM tokens)]
   │  Probes 35 official Apple/Google sources + checks review_due queue
   ├──► No change: exits cleanly (0 noise)
   └──► Actionable change:
         1. Opens/updates deduplicated GitHub Issue (`compliance-watch`)
         2. Calls `scripts/notify_webhook.py` ──► Pushes alert card to Feishu / WeCom / DingTalk / Slack (if secret set)

[Local Scheduled Gate: macOS launchd / cron — scripts/local_radar_agent_sync.py]
   │  Polls open `compliance-watch` GitHub Issue (or runs local `watch_upstream.py`) in Python
   ├──► No open alert: exits in <1s (**0 LLM tokens burned!**)
   └──► Alert found:
         Generates schema-locked task prompt `build/radar-sync/agent-prompt.md`
         Invokes configured local Coding Agent CLI (`codex` / `claude` / `gemini` / custom cmd)
         Agent updates impacted `.zh-CN.md` + `.en-US.md` + `baseline.json`, passes 6 gates & opens PR!

[GitHub Actions: 1st & 15th of Month 10:30 CST — biweekly-digest.yml (0 LLM tokens)]
   │  Runs upgraded `scripts/build_digest_draft.py --write-docs`
   ├──► Generates paired `docs/operations/digests/YYYY-MM-DD-biweekly-digest.{zh-CN,en-US}.md`
   ├──► Updates `docs/operations/digests/README.{zh-CN,en-US}.md` + normalizes UX + passes all KB/link gates
   ├──► Opens/updates automated Pull Request (`chore/biweekly-digest-YYYY-MM-DD`) via `gh pr create`
   └──► Calls `scripts/notify_webhook.py` ──► Pushes ready-to-forward broadcast card + PR link to IM group!
```

---

## 2. Detailed Component Specifications

### 2.1 Upgrade 1 — Paired Bi-Weekly Digest Publisher (`scripts/build_digest_draft.py` + `.github/workflows/biweekly-digest.yml`)

Currently, `scripts/build_digest_draft.py` only prints a single combined draft to stdout/file. Upgrade it while keeping **100% backward compatibility** with existing CLI flags (`--docs`, `--since`, `--today`, `--output`) and existing unit tests:

1. **New CLI Mode (`--write-docs` + optional `--auto-since`):**
   - `--auto-since`: Automatically detects the most recent `YYYY-MM-DD-biweekly-digest.zh-CN.md` date in `docs/operations/digests/` (excluding `--today` so reruns on the same day are idempotent!), falling back to `today - 14 days` if none exists.
   - `--write-docs`:
     - Collects all non-editorial KB pairs with `kb_checked_at >= since` PLUS any `status: future-dated` topics whose `effective_date >= today` (so upcoming deadlines stay visible even in quiet two-week windows!).
     - If `0` topics matched and `--skip-if-empty` is passed, writes nothing and exits `0` cleanly.
     - Otherwise writes valid, schema-compliant paired files:
       - `docs/operations/digests/<YYYY-MM-DD>-biweekly-digest.zh-CN.md`
       - `docs/operations/digests/<YYYY-MM-DD>-biweekly-digest.en-US.md`
       with `id: operations.digests.<YYYY-MM-DD>`, `platform: operations`, `authority: operational`, `status: current`, `kb_checked_at: <YYYY-MM-DD>`, `review_due: <YYYY-MM-DD + 45 days>`, `regions: [global]`, `topics: [digests, changelog, release, operations]`, `source_url: https://developer.apple.com/news/`, `source_url_google: https://support.google.com/googleplay/android-developer/announcements/13412212?hl=en`, `coverage_status: detailed-summary`, `risk: high`, `owner: operations`.
     - Note on internal links inside `docs/operations/digests/<YYYY-MM-DD>-biweekly-digest.{zh-CN,en-US}.md`:
       - Table links inside the KB doc MUST use relative same-locale paths (`../../<rel_from_docs>.zh-CN.md` in `.zh-CN.md`, `../../<rel_from_docs>.en-US.md` in `.en-US.md`) so `check_links.py` validates them offline, while the fenced **IM Broadcast Snippet** (` ```text `) keeps full `https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/...` URLs so colleagues in Feishu/WeCom/Slack can click directly!
     - Idempotently inserts or updates the row for `**<YYYY-MM-DD>**` at the top of the archive table in `docs/operations/digests/README.zh-CN.md` and `docs/operations/digests/README.en-US.md` (preserving existing curated rows like `2026-12-06` when `today != 2026-12-06`!), and runs `normalize_github_ux.normalize_page_text` on the touched files.
   - `--broadcast-out <path>`: Writes the plain-text bilingual IM broadcast message to `<path>` (e.g., `build/digest/broadcast.txt`) for `notify_webhook.py`.

2. **New Workflow `.github/workflows/biweekly-digest.yml`:**
   - Schedule: `cron: "30 2 1,15 * *"` (1st & 15th of every month at 10:30 Beijing Time) + `workflow_dispatch` (with optional `since` input and `force` boolean).
   - Permissions: `contents: write`, `pull-requests: write`.
   - Steps:
     1. Checkout repo + Python 3.12 setup.
     2. Run `python scripts/build_digest_draft.py --auto-since --write-docs --skip-if-empty --broadcast-out build/digest/broadcast.txt` (or `--since ${{ inputs.since }}` if provided).
     3. Run `python scripts/normalize_github_ux.py && python scripts/sync_indexes.py && python scripts/validate_kb.py && python scripts/check_links.py --root .`.
     4. Check `git status --porcelain docs/operations/digests docs/`. If changes exist:
        - Configure `github-actions[bot]` git user, push branch `chore/biweekly-digest-<YYYY-MM-DD>` (`--force-with-lease`), and create or update PR via `gh pr create` / `gh pr edit` (`GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}`).
        - Append digest preview to `$GITHUB_STEP_SUMMARY`.
        - Run `python scripts/notify_webhook.py --title "[Compliance Hub] Bi-Weekly Digest Ready" --body-file build/digest/broadcast.txt --url "$PR_URL"` with `COMPLIANCE_WEBHOOK_URL: ${{ secrets.COMPLIANCE_WEBHOOK_URL }}`.

---

### 2.2 Upgrade 2 — Zero-Dependency Adaptive IM Webhook Notifier (`scripts/notify_webhook.py`)

Create `scripts/notify_webhook.py` using Python 3.9+ stdlib (`urllib.request`, `json`, `os`) ONLY:
- Reads webhook URL from `--webhook-url` or env `COMPLIANCE_WEBHOOK_URL`.
- **Graceful No-Op:** When URL is unset or empty, prints `"COMPLIANCE_WEBHOOK_URL not configured; skipping webhook notification."` and returns exit code `0`!
- **Provider Auto-Detection (`build_webhook_payload(webhook_url, title, body, link_url)`):**
  1. **Feishu / Lark** (`open.feishu.cn` or `open.larksuite.com` in host):
     `{"msg_type": "text", "content": {"text": formatted_text}}`
  2. **WeCom / 企业微信** (`qyapi.weixin.qq.com` in host):
     `{"msgtype": "markdown", "markdown": {"content": formatted_text[:3800]}}`
  3. **DingTalk / 钉钉** (`oapi.dingtalk.com` in host):
     `{"msgtype": "markdown", "markdown": {"title": title, "text": formatted_text}}`
  4. **Slack** (`hooks.slack.com` in host):
     `{"text": formatted_text}`
  5. **Discord** (`discord.com/api/webhooks` or `discordapp.com/api/webhooks`):
     `{"content": formatted_text[:1950]}`
  6. **Generic JSON Webhook** (any other HTTPS endpoint):
     `{"title": title, "text": formatted_text, "url": link_url or ""}`
- **Security Guardrail:** Only allow `https://` webhook URLs (reject `http://` or `file://` to prevent SSRF/credential leakage), mask the webhook URL in logs, and support `--non-blocking` (log warning & exit `0` on transient webhook HTTP errors so IM hiccups never fail a GitHub Action run!).
- Wire `notify_webhook.py --non-blocking` into **both** `.github/workflows/source-health.yml` (after opening/updating the `[Policy Radar]` issue) and `.github/workflows/biweekly-digest.yml`!

---

### 2.3 Upgrade 3B — Local Zero-Idle-Token Scheduled Agent Runner (`scripts/local_radar_agent_sync.py` + Paired Docs)

To avoid burning LLM tokens when nothing has changed upstream, design a **two-stage local gate script** `scripts/local_radar_agent_sync.py`:

1. **Stage 1 — Free Python Pre-Check (0 LLM Tokens):**
   - Pulls latest `origin/main` (`git fetch origin main` when `--pull` is set) and checks open `[Policy Radar]` issues via `gh issue list --label compliance-watch --state open --json number,title,body,url` (or falls back to reading a local `watch-report.json` via `--watch-report`).
   - **If zero open `compliance-watch` issues exist:** Logs `"No open [Policy Radar] alerts. Exiting with 0 LLM tokens used."` and exits `0` immediately!
2. **Stage 2 — Schema-Locked Prompt Generation & Pluggable Agent Execution:**
   - Writes a self-contained, schema-locked prompt to `build/radar-sync/agent-task-prompt.md` containing:
     - The exact open `[Policy Radar]` Issue `#number` and full alert body;
     - Mandatory repository rules (`kb_core.py` controlled vocabularies, 1:1 `.zh-CN.md`/`.en-US.md` pairing, `SECURITY.md` sanitization, `watch_upstream.py --update-baseline`, and all verification gates);
     - Instructions to create branch `fix/radar-sync-<YYYY-MM-DD>`, commit & push changes, open a Pull Request referencing `Closes #<issue_number>`, and never push unreviewed AI prose directly to `main`.
   - If `COMPLIANCE_AGENT_CMD` (or `--agent-cmd`) is configured (e.g., `codex exec - < {prompt_file}`, `claude -p "$(cat {prompt_file})"`, `gemini -p "$(cat {prompt_file})"`), executes it in the repo working directory with a configurable timeout; if `--dry-run` or no command is set, prints the generated prompt path ready for manual/scheduled execution.
   - Includes `--print-launchd` flag that outputs a ready-to-load macOS `~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist` XML schedule (default: Mondays & Thursdays at `10:45` local time—28 minutes after GitHub Actions `source-health.yml` finishes!) with absolute workspace & Python paths.

3. **Paired Documentation `docs/operations/automation/automation-and-webhooks.{zh-CN,en-US}.md`:**
   - `id: operations.automation.pipeline`, `platform: operations`, `authority: operational`, `coverage_status: detailed-summary`, `risk: medium`, `owner: docs-ops`.
   - Step-by-step setup guide for:
     1. Configuring `COMPLIANCE_WEBHOOK_URL` in GitHub Repository Secrets (Feishu / WeCom / DingTalk / Slack examples);
     2. How `source-health.yml` and `biweekly-digest.yml` run automatically in GitHub Cloud and open PRs;
     3. Setting up the local Zero-Idle-Token macOS `launchd` / cron runner (`local_radar_agent_sync.py --print-launchd`) with Codex / Claude Code / Gemini CLI.
