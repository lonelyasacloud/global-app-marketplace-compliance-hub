---
id: navigation.operations-templates
platform: operations
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [operations, templates, review-notes, appeals, prominent-disclosure, ai-consent, account-deletion]
coverage_status: editorial-index
risk: high
owner: release
---

# 提审备注、申诉信与合规弹窗可复制模板库

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

> [!IMPORTANT]
> 下方所有可复制模板都放在 fenced code block 中，GitHub 页面会提供一键 **Copy**。提交前必须将每个 `<...>` 槽位替换为来自当前构建、可复核且真实的应用事实。伪造账号、权限、数据流或合规声明会违反开发者协议，并可能引发新的处置。

## 按场景快速选择模板包

| 你的场景 | 中文模板包 | English |
| --- | --- | --- |
| 提审备注、账号访问、硬件演示视频与 IAP 导航 | [提审备注与演示包](review-notes-and-demo-pack.zh-CN.md) | [English](review-notes-and-demo-pack.en-US.md) |
| Resolution Center 回复、Play 重提与正式申诉 | [拒审回复与申诉模板](rejection-reply-and-appeal-templates.zh-CN.md) | [English](rejection-reply-and-appeal-templates.en-US.md) |
| Google Play Prominent Disclosure 与 iOS 权限文案 | [醒目披露与权限弹窗模板](prominent-disclosure-and-permission-modals.zh-CN.md) | [English](prominent-disclosure-and-permission-modals.en-US.md) |
| AI 数据共享同意、UGC、账号删除与外部删除页 | [AI 同意、UGC 与账号删除文案](ai-consent-ugc-and-account-deletion-copy.zh-CN.md) | [English](ai-consent-ugc-and-account-deletion-copy.en-US.md) |

## 占位符与脱敏检查清单

- [ ] 将 `<App Name>`、`<com.example.app>`、`<Demo Username>` 等槽位替换为真实且可复核的应用事实。
- [ ] 使用 `reviewer-demo@example.invalid`、`<STATIC_DEMO_PASSWORD_NO_OTP>` 等合成示例，不要把真实账号、密码、工单号、私密链接或内部通信复制到公共仓库。
- [ ] 只保留当前版本实际存在的入口、权限、第三方供应商、数据字段和保留期限；不适用项应删除，而不是保留占位句。
- [ ] 按 [SECURITY.md](../../../SECURITY.md) 的脱敏要求复核提交备注、截图、视频链接和 UI 文案。
- [ ] 提交前确认英文 reviewer text 与实际产品行为一致，并在需要时补充本地化说明。

## 使用顺序

1. 先从对应模板包复制结构，再填写事实和证据。
2. 将所有 `<...>` 槽位替换完毕，并逐项对照当前构建、Console 表单和真机行为。
3. 删除与本应用无关的示例、豁免条件和平台说明。
4. 在提交前重新打开每个官方来源，确认当前政策、截止日期和表单名称没有变化。
