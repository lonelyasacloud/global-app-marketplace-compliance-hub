---
id: operations.automation.pipeline
platform: operations
language: zh-CN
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

# 自动化巡检、双周简报 PR 与群推送闭环

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](automation-and-webhooks.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-07` · **下次复核：** `2027-03-07` · **官方入口：** [主来源](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

本页说明知识库的三层日常运维闭环：云端上游政策雷达负责发现变化，双周简报工作流负责产出可审阅的 Pull Request，本地门控脚本只在确有告警时唤起 Coding Agent。没有变化时，云端只完成确定性检查，本地脚本直接退出，不消耗模型 Token。

## 1. 三层闭环

| 层级 | 入口 | 触发与产出 | 无变化时的行为 |
| --- | --- | --- | --- |
| 云端政策雷达 | `.github/workflows/source-health.yml` | 每周一、周四北京时间 10:17 检查官方源、复核队列，并创建或更新带 `compliance-watch` 标签的 `[Policy Radar]` Issue | 不创建 Issue，不发送群消息 |
| 云端双周简报 | `.github/workflows/biweekly-digest.yml` | 每月 1 日与 15 日北京时间 10:30 生成中英简报、更新目录并打开 `chore/biweekly-digest-YYYY-MM-DD` PR | `--skip-if-empty` 使空窗口不产生文件或 PR |
| 本地 Agent 门控 | `scripts/local_radar_agent_sync.py` | 检查开放告警，生成固定结构任务提示词，再按本地配置调用 Codex、Claude Code、Gemini CLI 或其他命令 | 没有开放告警时打印 0 Token 退出信息并立即结束 |

云端工作流只修改分支和 PR，不直接把自动生成的正文推到 `main`。维护者在 PR 中检查来源、双语配对、脱敏边界和门禁结果后再合并。

## 2. 配置群推送 Webhook

在 GitHub 仓库的 **Settings → Secrets and variables → Actions → New repository secret** 中创建 `COMPLIANCE_WEBHOOK_URL`。只保存完整的 HTTPS 地址，不要把地址写进仓库文件、Issue 正文或日志。

| 平台 | 地址示例（合成占位符） | 发送格式 | 识别方式 |
| --- | --- | --- | --- |
| 飞书 / Lark | `https://open.feishu.cn/open-apis/bot/v2/hook/demo-token` | 文本消息 | 主机包含 `open.feishu.cn` 或 `open.larksuite.com` |
| 企业微信 | `https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=demo-token` | Markdown，最多 3,800 字符 | 主机包含 `qyapi.weixin.qq.com` |
| 钉钉 | `https://oapi.dingtalk.com/robot/send?access_token=demo-token` | Markdown | 主机包含 `oapi.dingtalk.com` |
| Slack | `https://hooks.slack.com/services/T000/B000/demo-token` | JSON 文本 | 主机包含 `hooks.slack.com` |
| Discord | `https://discord.com/api/webhooks/000/demo-token` | 内容文本，最多 1,950 字符 | `/api/webhooks` 路径 |
| 通用 HTTPS | `https://hooks.example.invalid/compliance` | `title`、`text`、`url` JSON | 其他 HTTPS 主机 |

通知脚本位于 [`scripts/notify_webhook.py`](../../../scripts/notify_webhook.py)。它会自动识别平台；未设置 Secret 时静默退出 0，Webhook 服务暂时失败时通过 `--non-blocking` 保证 GitHub Actions 不因群聊故障失败。`http://`、`file://` 等非 HTTPS 地址会被拒绝，日志只显示脱敏主机。

本地 dry-run 可以在不发网络请求的情况下检查平台和 payload 结构：

```bash
python3 scripts/notify_webhook.py \
  --dry-run \
  --webhook-url "https://open.feishu.cn/open-apis/bot/v2/hook/demo-token" \
  --title "Test" \
  --body "Hello"
```

## 3. 云端双周简报 PR

`biweekly-digest.yml` 使用 GitHub Actions 的定时事件（[官方说明](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)）和手动触发入口：

1. 默认以最近一期早于当天的简报日期作为 `--auto-since` 起点；也可以在手动触发时传入 `since`。
2. `build_digest_draft.py --write-docs` 写入成对的中英页面、更新 `digests/README`，并把可转发的中英纯文本写入 `build/digest/broadcast.txt`。
3. 工作流执行 UX 标准化、目录同步、知识库校验和本地链接检查。没有命中专题时，`--skip-if-empty` 保持工作树不变。
4. 有文档变化时，工作流以 `github-actions[bot]` 创建或更新当天的 Digest PR，并把广播卡与 PR 地址发送到 `COMPLIANCE_WEBHOOK_URL`。
5. `workflow_dispatch` 的 `dry_run` 只生成并校验结果，不创建分支、PR 或群通知。

手动运行前可以先在本地预览：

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

## 4. 本地零空跑 Token 门控

### 4.1 直接检查 GitHub 告警

没有 `--watch-report` 时，脚本调用 `gh issue list` 查询开放的 `compliance-watch`、`[Policy Radar]` Issue：

```bash
python3 scripts/local_radar_agent_sync.py \
  --repo-root /absolute/path/to/global-app-marketplace-compliance-hub
```

如果只想使用一次本地报告，可显式传入：

```bash
python3 scripts/local_radar_agent_sync.py \
  --watch-report build/policy-watch/watch-report.json \
  --dry-run
```

没有告警时不会创建 `build/radar-sync/`。有告警时才会生成 `build/radar-sync/agent-task-prompt.md`，其中包含 Issue 编号、完整告警正文、`fix/radar-sync-YYYY-MM-DD` 分支名、`SECURITY.md` 脱敏约束、双语成对规则、`watch_upstream.py --update-baseline` 以及六项验证门禁。

### 4.2 macOS launchd

生成每周一、周四 10:45 执行的 LaunchAgent XML，并检查语法：

```bash
python3 scripts/local_radar_agent_sync.py --print-launchd \
  > ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
plutil -lint ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
launchctl bootstrap gui/$(id -u) \
  ~/Library/LaunchAgents/com.lonelycloud.compliance-radar-sync.plist
```

该时间点位于云端政策雷达之后，便于先消费已落地的 Issue。卸载时使用：

```bash
launchctl bootout gui/$(id -u)/com.lonelycloud.compliance-radar-sync
```

### 4.3 cron 与本地 Agent CLI

没有 launchd 的环境可以使用 cron：

```cron
45 10 * * 1,4 /usr/bin/python3 /absolute/path/to/global-app-marketplace-compliance-hub/scripts/local_radar_agent_sync.py --repo-root /absolute/path/to/global-app-marketplace-compliance-hub >> /tmp/compliance-radar-sync.log 2>&1
```

有告警时，设置可信的本地命令模板即可执行生成的任务提示词。`{prompt_file}` 与 `{repo_root}` 会由脚本替换为安全转义后的绝对路径：

```bash
export COMPLIANCE_AGENT_CMD='codex exec - < {prompt_file}'
# 或：export COMPLIANCE_AGENT_CMD='claude -p "$(cat {prompt_file})"'
# 或：export COMPLIANCE_AGENT_CMD='gemini -p "$(cat {prompt_file})"'
python3 scripts/local_radar_agent_sync.py --repo-root /absolute/path/to/repo
```

命令模板只应来自本机操作者自己的环境变量；不要把访问令牌、真实用户资料或私密工单内容写入提示词。Agent 必须创建分支并开 PR，不能绕过人工审阅直接改写 `main`。

## 5. 日常排障清单

- 群里没有消息：先在 Actions 日志确认 `COMPLIANCE_WEBHOOK_URL` 是否存在，再用 `--dry-run` 检查平台识别；Secret 未配置时的 0 退出是预期行为。
- 有 Issue 但本地没有 prompt：确认标签为 `compliance-watch` 且标题以 `[Policy Radar]` 开头；本地报告必须包含 `action_required: true`。
- 简报 PR 为空：确认专题的 `kb_checked_at` 在窗口内，或 `status: future-dated` 且 `effective_date` 不早于当天。
- 页面校验失败：先运行四条本地门禁，再检查是否误用了跨语言相对链接或把真实凭据写进正文。安全边界见 [`SECURITY.md`](../../../SECURITY.md)。

相关入口：[`双周动态简报中心`](../digests/README.zh-CN.md) · [`代码仓提审预检 Skill`](../preflight-skill/preflight-skill.zh-CN.md) · [`GitHub Actions workflow`](../../../.github/workflows/biweekly-digest.yml)
