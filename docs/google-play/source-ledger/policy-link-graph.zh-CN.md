---
id: google-play.governance.policy-link-graph
platform: google-play
language: zh-CN
authority: operational
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [links, graph, audit, coverage]
source_url: https://support.google.com/googleplay/android-developer/
source_url_en: https://support.google.com/googleplay/android-developer/
source_ids: [google-play.link-graph]
coverage_status: partial-summary
risk: medium
owner: docs-ops
---

# Google Play 政策链接图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](policy-link-graph.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `partial` · **核查日：** `2026-12-05` · **下次复核：** `2027-01-05` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 目的

参考目录包含递归链接图和 URL 审计产物。本仓库保留决策边界和确定性的本地链接检查；每周来源健康任务检查公开外部 URL。生成的图文件不会复制进人工维护内容。

## 链接图边界

- **节点：** 双语专题页、来源台账、官方政策/帮助页和明确的证据链接。
- **边：** Markdown 链接和 front matter 来源 URL。
- **排除：** 图片/CDN 资源、同页锚点、私有 Console 状态、生成的 HTML/CSV，以及未实际打开的后代链接。
- **解释：** 有链接只说明存在证据指针，不说明目标当前有效、适用或已完整阅读。

## 检查

- `python3 scripts/check_links.py --root docs` 在无网络时检查仓库本地链接。
- `python3 scripts/check_source_health.py --docs docs --registry data/sources/source-registry.md` 检查公开目标并记录重定向、失败和哈希。
- 覆盖率报告暴露缺少来源元数据的页面和复核队列。

## 下一步升级

如果链接图要成为产品输入，应保存带版本的 JSON 边列表，并包含来源 ID、语言、访问分类、核查日期和目标类型。它必须与人工 Markdown 分离，不能依据图的拓扑推断法律适用性。
