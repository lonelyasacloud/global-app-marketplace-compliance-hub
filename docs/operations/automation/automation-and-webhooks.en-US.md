---
id: operations.automation.pipeline
platform: operations
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-10
review_due: 2027-03-10
regions: [global]
topics: [operations, automation, github-actions, webhooks, digests, policy-radar, launchd]
source_url: https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule
coverage_status: detailed-summary
risk: medium
owner: docs-ops
---

# Automated Radar, Digest PRs & Webhooks

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](automation-and-webhooks.zh-CN.md) · 📍 **Navigate:** [Docs Index](../../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-10` · **Review due:** `2027-03-10` · **Official source:** [Primary Source](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

This page describes the three-layer operations loop: the cloud policy radar detects upstream changes, the bi-weekly digest workflow publishes reviewable pull requests, and a local gate invokes a Coding Agent only when an actionable alert exists. Quiet runs stay deterministic and do not spend model tokens.

## 1. Three-layer loop

| Layer | Entry point | Trigger and output | Quiet-run behavior |
| --- | --- | --- | --- |
| Cloud policy radar | `.github/workflows/source-health.yml` | Tuesday through Saturday at 11:37 Beijing time; probes official sources and the review queue, then opens or updates a `[Policy Radar]` Issue with the `compliance-watch` label (03:37 UTC) | No Issue and no team notification |
| Cloud bi-weekly digest | `.github/workflows/biweekly-digest.yml` | 1st and 15th of each month at 10:30 Beijing time; writes paired digests, updates indexes, and opens `chore/biweekly-digest-YYYY-MM-DD` | `--skip-if-empty` leaves the tree and PR queue unchanged |
| Local Agent gate | `scripts/local_radar_agent_sync.py` | Checks open alerts, writes a schema-locked task prompt, and optionally invokes Codex, Claude Code, Gemini CLI, or another local command | Prints the zero-token exit message and stops immediately when no alert exists |

Cloud workflows modify a branch and pull request rather than pushing generated prose directly to `main`. A maintainer reviews sources, bilingual pairing, sanitization boundaries, and gate output before merging.

## 2. Configure the team webhook

Create `COMPLIANCE_WEBHOOK_URL` under **Settings → Secrets and variables → Actions → New repository secret**. Store only the complete HTTPS address; never write it to repository files, Issues, or logs.

| Platform | Example address (synthetic placeholder) | Payload | Detection |
| --- | --- | --- | --- |
| Feishu / Lark | `https://open.feishu.cn/open-apis/bot/v2/hook/demo-token` | Text message | Host contains `open.feishu.cn` or `open.larksuite.com` |
| WeCom | `https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=demo-token` | Markdown, up to 3,800 characters | Host contains `qyapi.weixin.qq.com` |
| DingTalk | `https://oapi.dingtalk.com/robot/send?access_token=demo-token` | Markdown | Host contains `oapi.dingtalk.com` |
| Slack | `https://hooks.slack.com/services/T000/B000/demo-token` | JSON text | Host contains `hooks.slack.com` |
| Discord | `https://discord.com/api/webhooks/000/demo-token` | Content text, up to 1,950 characters | `/api/webhooks` path |
| Generic HTTPS | `https://hooks.example.invalid/compliance` | `title`, `text`, and `url` JSON | Any other HTTPS host |

The notifier is [`scripts/notify_webhook.py`](../../../scripts/notify_webhook.py). It detects the provider automatically; an unset Secret exits 0 without network activity, and `--non-blocking` prevents a transient IM outage from failing GitHub Actions. Non-HTTPS addresses such as `http://` and `file://` are rejected, and logs show only a masked host.

Use dry-run to inspect the provider and payload structure without sending a request:

```bash
python3 scripts/notify_webhook.py \
  --dry-run \
  --webhook-url "https://open.feishu.cn/open-apis/bot/v2/hook/demo-token" \
  --title "Test" \
  --body "Hello"
```

## 3. Cloud bi-weekly digest PRs

`biweekly-digest.yml` uses GitHub Actions schedule events ([official documentation](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)) and a manual dispatch entry:

1. By default, `--auto-since` starts after the latest digest dated before today; a manual run may provide `since` explicitly.
2. `build_digest_draft.py --write-docs` writes paired English and Chinese pages, updates the digest indexes, and saves a plain-text bilingual broadcast to `build/digest/broadcast.txt`.
3. The workflow normalizes GitHub UX, synchronizes indexes, validates the knowledge base, and checks local links. When no topic matches, `--skip-if-empty` leaves the tree unchanged.
4. When documentation changes exist, the workflow creates or updates the day’s Digest PR as `github-actions[bot]` and sends the broadcast card plus PR URL to `COMPLIANCE_WEBHOOK_URL`.
5. `workflow_dispatch` with `dry_run` only generates and validates output; it does not create a branch, PR, or notification.

Preview the same sequence locally:

```bash
python3 scripts/build_digest_draft.py \
  --auto-since \
  --write-docs \
  --skip-if-empty \
  --broadcast-out build/digest/broadcast.txt
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
```

## 4. Local zero-idle-token gate

### 4.1 Check GitHub alerts directly

Without `--watch-report`, the script calls `gh issue list` for open `compliance-watch` Issues whose title starts with `[Policy Radar]`:

```bash
python3 scripts/local_radar_agent_sync.py \
  --repo-root .
```

For a one-off local report, pass it explicitly:

```bash
python3 scripts/local_radar_agent_sync.py \
  --watch-report build/policy-watch/watch-report.json \
  --dry-run
```

With no alert, the script does not create `build/radar-sync/`. With an alert, it writes `build/radar-sync/agent-task-prompt.md` containing the Issue number, complete alert body, `fix/radar-sync-YYYY-MM-DD` branch name, `SECURITY.md` sanitization rules, bilingual pairing rules, `watch_upstream.py --update-baseline`, and all six verification gates.

### 4.2 macOS launchd

Generate and validate a LaunchAgent XML scheduled for Tuesday through Saturday at 12:05:

```bash
python3 scripts/local_radar_agent_sync.py --print-launchd \
  > ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
plutil -lint ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
launchctl bootstrap gui/$(id -u) \
  ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
```

That time follows the cloud policy radar, so the local gate consumes an already-published Issue. Unload it with:

```bash
launchctl bootout gui/$(id -u)/com.lonelycloud.compliance-radar-sync
```

### 4.3 cron and local Agent CLIs

On systems without launchd, use cron:

```cron
5 12 * * 2-6 cd "${COMPLIANCE_REPO_ROOT:?set the repository root in the cron environment}" && python3 scripts/local_radar_agent_sync.py --repo-root . >> /tmp/compliance-radar-sync.log 2>&1
```

Configure `COMPLIANCE_REPO_ROOT` in the local cron/LaunchAgent environment to the repository root; do not commit a machine-specific path.

When an alert exists, configure a trusted local command template. `{prompt_file}` and `{repo_root}` are replaced with safely quoted absolute paths:

```bash
export COMPLIANCE_AGENT_CMD='codex exec - < {prompt_file}'
# Or: export COMPLIANCE_AGENT_CMD='claude -p "$(cat {prompt_file})"'
# Or: export COMPLIANCE_AGENT_CMD='gemini -p "$(cat {prompt_file})"'
python3 scripts/local_radar_agent_sync.py --repo-root .
```

The command template must come from the local operator’s own environment; do not put access tokens, real user data, or private ticket content in the prompt. The Agent must create a branch and pull request instead of bypassing review and modifying `main` directly.

## 5. Daily troubleshooting

- No team message: confirm that `COMPLIANCE_WEBHOOK_URL` exists in Actions logs, then use `--dry-run` to check provider detection. A missing Secret and exit 0 are expected.
- An Issue exists but no local prompt: confirm the `compliance-watch` label and the `[Policy Radar]` title prefix; a local report must contain `action_required: true`.
- An empty digest PR: confirm topics have `kb_checked_at` inside the window, or are `future-dated` with an `effective_date` on or after today.
- A page gate fails: run the four local commands first, then check for cross-locale relative links or real credentials in prose. See [`SECURITY.md`](../../../SECURITY.md) for the sanitization boundary.

Related entries: [`Bi-Weekly Digest Hub`](../digests/README.en-US.md) · [`Repo Compliance Preflight Skill`](../preflight-skill/preflight-skill.en-US.md) · [`GitHub Actions workflow`](../../../.github/workflows/biweekly-digest.yml)
