---
id: navigation.operations-deadlines
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [deadlines, effective-date, release, maintenance]
source_url: https://support.google.com/googleplay/android-developer/table/12921780?hl=en
coverage_status: editorial-index
risk: high
owner: release
---

# 政策截止日期与预告管理

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-05` · **下次复核：** `2027-01-05` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

每条合规时间点都必须严格区分 **法规/政策生效日（`effective_date`）**、**强制整改截止日**、**个案申诉响应期限**、**控制台迁移窗口**、**团队内部封板日** 与 **知识库下次复核日（`review_due`）**。

## 核心平台时间线入口

- **Google Play 官方截止日期与预告：** [Google Play 政策执行控制总表](../../google-play/google-play-policy-operations/google-play-policy-operations.zh-CN.md) · [官方 Deadlines 表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en)
- **Google Play 2027-01-27 重点预告专题：** [联系人与前台位置权限](../../google-play/contacts-location-permissions/contacts-location-permissions.zh-CN.md) · [前台服务与地理围栏](../../google-play/foreground-services-and-geofencing/foreground-services-and-geofencing.zh-CN.md) · [SMS 与通话记录](../../google-play/sms-call-log/sms-call-log.zh-CN.md)
- **Apple 官方动态与提审节奏：** [Apple Developer News 索引](../../apple-app-store/news/news-rss-index.zh-CN.md) · [审核材料与时间](../../apple-app-store/review-workflow/review-workflow.zh-CN.md) · [地区条款与店面](../../apple-app-store/regional/terms-and-storefronts.zh-CN.md) · [Apple 官方 News](https://developer.apple.com/news/)

## 日期治理红线

- **严禁混写当前义务与未来预告**：未来生效的变更必须标注 `future-dated` 或明确写出未来生效日期。
- **保留冲突记录**：若不同官方帮助页显示的日期不一致，必须同时保留并注明各自来源，不得静默删改。
- **时区与账号级宽限期**：涉及账号专属宽限期（如 Target API 延期或 Play Console 整改通知）时，须记录精确时区与负责人。
- **自动化巡检配合**：`scripts/build_coverage_report.py` 与 `scripts/watch_upstream.py` 会自动追踪即将到期的 `review_due` 队列及上游截止日期表更新。
