---
id: governance.quality-gates-automation
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-07
review_due: 2027-03-07
regions: [global]
topics: [quality-gates, ci, source-health, coverage, automation]
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# 质量门禁与政策监控自动化

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](quality-gates-and-automation.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

本页定义仓库的离线确定性 PR 门禁与上游政策持续监控闭环。核心原则：**自动化严格守护结构一致性、链接完整性与上游变更发现；人工评审最终决定政策解读、适用边界与法律口径。**

## 1. 离线确定性 PR 门禁（无外网依赖）

每次 Push 与 Pull Request 在 `.github/workflows/validate-docs.yml`（Python 3.12）中执行：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

- **`validate_kb.py`**：校验双语 `.zh-CN.md` / `.en-US.md` 成对存在、全局稳定 `id` 唯一性、受控词表（`authority` / `status` / `risk` / `coverage_status` / `owner`）、双语元数据一致性、ISO 日期语义、页内语言切换链接以及**零孤儿专题页面**。
- **`check_links.py --root .`**：覆盖仓库根目录与 `docs/` 全量 Markdown 相对路径、GFM 标题 `#anchor` 锚点及同语言互链一致性检查。
- **`build_coverage_report.py`**：生成平台分布、风险分布、状态统计与 30 天待复核队列，并直接写入 GitHub Actions `$GITHUB_STEP_SUMMARY` 可视化面板。

## 2. 上游政策增量监控雷达（Policy Watch Pipeline）

`.github/workflows/source-health.yml` 按计划任务与手动触发运行 `scripts/watch_upstream.py`：

1. **上游总阀门与规范指纹监控**：对照 `data/watch/sources.json` 与 `data/watch/baseline.json`，检查 Apple Developer News RSS、Apple《App Review Guidelines》更新日期与章节正文指纹、Google Play 政策公告栏、截止日期表及合并版政策核心章节指纹。
2. **五类信号分级**：严格区分 `CONTENT_CHANGED`（正文或更新日期变化）、`NEW_ANNOUNCEMENT`（新公告条目）、`NEW_LINK_DISCOVERED`（目录发现的新官方链接）、`REVIEW_DUE`（本地专题复核到期）与 `ACCESS_ISSUE`（429/超时/网络波动，绝不误判为政策变更）。当前雷达配置覆盖 38 个官方监控源。
3. **GitHub Issue 自动派单**：发现需人工复核的变更、目录新链接或到期专题时，自动输出 Job Summary 并创建/更新去重的维护 Issue（附带受影响的本地 `blob/main/...` 文件链接），由维护者核对官方原文后提交双语更新 PR。

## 3. 日常运维自动化闭环

- **双周简报 PR**：`.github/workflows/biweekly-digest.yml` 定期生成双语简报、更新目录并自动创建或更新 PR。
- **在线交互式商店合规月历**：[打开 GitHub Pages 月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)；`.github/workflows/deploy-calendar-pages.yml` 只校验并部署 `calendar/index.html` 与 `data/calendar/events.json`。
- **多平台通知**：`scripts/notify_webhook.py` 自适应飞书、企业微信、钉钉、Slack、Discord 与通用 HTTPS Webhook；未配置密钥时静默退出。
- **本地零空跑门控**：`scripts/local_radar_agent_sync.py` 无告警时不生成提示词、不调用 Agent；有 `[Policy Radar]` 告警时才生成受控任务提示词并可调用本地 Agent CLI。
- **可复用预检 Action**：`.github/actions/compliance-preflight` 可在其他仓库复用同一套代码仓合规预检规则。
