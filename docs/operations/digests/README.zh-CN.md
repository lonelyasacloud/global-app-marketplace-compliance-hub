---
id: operations.digests.index
platform: operations
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [digests, changelog, announcements, release, operations]
coverage_status: editorial-index
risk: medium
owner: operations
---

# 双周合规动态简报与产研通知中心

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

本目录按双周或重大政策窗口归档 **Apple App Store 与 Google Play 最新合规动态简报**，每期同时提供**结构化影响矩阵**与**一键复制发群通知卡**（可直接点击代码块右上角复制按钮粘贴至飞书、企业微信、钉钉或邮件群）。

自动化闭环见[自动化巡检与群推送](../automation/automation-and-webhooks.zh-CN.md)：云端工作流会将新简报放入 Pull Request，`COMPLIANCE_WEBHOOK_URL` 可选地把 PR 与广播卡推送到团队群；本地 [`local_radar_agent_sync.py`](../../../scripts/local_radar_agent_sync.py) 只在存在 `[Policy Radar]` 告警时唤起 Agent。

## 已发布简报归档

| 期次日期 | 覆盖窗口与核心事项 | 中文简报 | English Digest |
| --- | --- | --- | --- |
| **2026-12-15** | 2026-12-06 ～ 2026-12-15：自动汇总 129 个近期核验与未来节点 | [阅读与复制群通知](2026-12-15-biweekly-digest.zh-CN.md) | [English](2026-12-15-biweekly-digest.en-US.md) |
| **2026-12-06** | 2026-11-17 ～ 2026-12-06：Apple 27 SDK + iOS 15 新门槛、Apple 税务/SaaS 属性与价格更新、Google Play Trader 身份声明（2027-02-01 截止 / 03-01 全球公开联系方式）、Google 游戏折叠屏截图与 Tier 3 预告 | [阅读与复制群通知](2026-12-06-biweekly-digest.zh-CN.md) | [English](2026-12-06-biweekly-digest.en-US.md) |

## 自动生成下期简报草稿

每次在知识库合入新专题或刷新政策后，可运行以下脚本一键导出草稿与群通知模板：

```bash
python3 scripts/build_digest_draft.py --auto-since --write-docs --skip-if-empty --broadcast-out build/digest/broadcast.txt
```

关联页面：[政策截止日期与近期里程碑总表](../deadlines/README.zh-CN.md) · [提交前快速检查](../pre-submission/quick-check.zh-CN.md)
