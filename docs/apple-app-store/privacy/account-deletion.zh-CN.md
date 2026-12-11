---
id: apple.privacy.account-deletion
platform: apple
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-05
snapshot_checked_at: 2026-11-10
review_due: 2027-03-05
regions: [global]
topics: [privacy, account, deletion, subscriptions]
source_url: https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/
source_url_zh: https://developer.apple.com/cn/help/app-review/guideline-reference/5-1-1-account-deletion/
source_ids: [apple.account-deletion]
coverage_status: detailed-summary
risk: high
owner: privacy
---

# 账户删除

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](account-deletion.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **仓库更新 / Hub updated：** `2026-12-05` · **快照核对 / Snapshot checked：** `2026-11-10` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) · [中文官方页](https://developer.apple.com/cn/help/app-review/guideline-reference/5-1-1-account-deletion/)
> 本页基于历史快照导入；**仓库更新 / Hub updated** 不等于整页实时官方页面重核。 发布决策前请重新核对实时官方原文。
<!-- kb-alert-end -->

## 核心要求

支持创建账户的 App 必须允许用户在 App 内发起账户删除。入口应易于找到，并删除账户记录以及开发者没有法律义务保留的关联数据；不能只提供退出登录、停用或隐藏账户。

Apple 指南参考页于 2026-12-05 核查。实际删除设计还要同时满足适用的法定保留、反欺诈、金融、安全和记录保存要求。

## 实现清单

- 在账户设置或同等清晰的位置提供容易发现的删除入口。
- 如果需要网页完成删除，直接链接到删除页面，不能只跳到通用客服首页。
- 说明确认、处理时间、保留数据，以及对购买或有效订阅的影响。
- 按要求删除用户生成内容和账户关联数据；如依法保留，应解释例外。
- 使用 Sign in with Apple 时撤销关联 token，并处理服务端账户变化。
- 测试自动/游客账户、删除失败、重新认证、重试、备份、缓存、日志和删除后的访问。

## 订阅边界

删除 App 账户不会自动取消 Apple 计费。如果存在有效自动续期订阅，应说明取消方式，并提供系统订阅管理入口。只有在同时提供立即删除选项、且符合当前指南的情况下，才可以提供与订阅到期对齐的延迟删除。

## 证据

保留 UI 路径、API 请求/响应、删除任务状态、数据清单、保留决定、订阅状态、用户通知和完整测试记录。不要把用户私密通知原文存入公开知识库。

## 官方来源

- [在 App 内提供账户删除](https://developer.apple.com/cn/help/app-review/guideline-reference/5-1-1-account-deletion/)
- [人机界面指南：管理账户](https://developer.apple.com/cn/design/human-interface-guidelines/managing-accounts)
- [共享隐私基线](../../shared/privacy-data-protection/privacy-baseline.zh-CN.md)

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `snapshot_package`: 2026-11-10

> **日期轨道说明。** `snapshot_checked_at` 为导入快照核对日 `2026-11-10`；`kb_checked_at` 为仓库更新 / Hub updated 日期，不表示本次完成整页线上重核；本页未记录 `live_checked_at`，因为本次导入没有重新打开线上官方页面。

</details>
<!-- kb-audit-end -->
