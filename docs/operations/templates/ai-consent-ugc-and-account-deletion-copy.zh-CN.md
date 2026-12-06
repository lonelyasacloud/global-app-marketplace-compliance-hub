---
id: operations.templates.ai-consent-ugc-and-deletion
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, ai-consent, guideline-5-1-2, ugc, account-deletion, modals]
source_url: https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage
coverage_status: detailed-summary
risk: high
owner: privacy
---

# AI 数据共享同意、UGC 与账号删除文案模板

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](ai-consent-ugc-and-account-deletion-copy.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 产品状态机与触发门禁

```text
AI_FEATURE_REQUESTED
  -> PROVIDER_CONSENT_REQUIRED
  -> [Cancel] -> AI_REQUEST_BLOCKED
  -> [Agree & Continue] -> PROVIDER_CONSENT_RECORDED -> FIRST_API_REQUEST

Switching or adding <Named AI Provider> returns to PROVIDER_CONSENT_REQUIRED.
No prompt, image, context, or metadata may reach a third-party provider before consent.
```

## 模板 1：Guideline 5.1.2(i) 第三方 AI 数据共享同意弹窗

```text
标题：允许 <Named AI Provider, e.g., OpenAI API> 处理你的内容？

当你使用 <AI 功能名称> 时，<App Name> 会把以下数据发送给 <Named AI Provider, e.g., OpenAI API>：
- <user prompts>
- <uploaded images>
- <conversation context>

用途：这些数据仅用于 <具体功能目的>。供应商会按 <Provider Privacy Terms URL> 处理数据；保存期限为 <RETENTION_DAYS> 天，且 <明确是否用于训练以及如何禁用训练>。

你可以稍后在 <Settings > Privacy > AI Data Sharing> 中关闭该功能。关闭后，<AI 功能名称> 将不可用，但其他核心功能不受影响。

按钮：取消 / 同意并继续
```

```text
English UI copy

Allow <Named AI Provider, e.g., OpenAI API> to process your content?

When you use <AI Feature Name>, <App Name> sends these data fields to <Named AI Provider, e.g., OpenAI API>:
- <user prompts>
- <uploaded images>
- <conversation context>

Purpose: The provider uses this data only for <specific feature purpose>. See <PROVIDER_PRIVACY_TERMS_URL>. Data is retained for <RETENTION_DAYS> days, and <state exactly whether it is used for training and how training is disabled>.

You can turn this off later at <Settings > Privacy > AI Data Sharing>. If disabled, <AI Feature Name> will be unavailable while other core features remain available.

Buttons: Cancel / Agree & Continue
```

只有在用户点击“同意并继续”后才记录 consent 并发出第一条 API 请求；更换供应商或新增数据类型时重新展示。

## 模板 2：UGC / AIGC 首次使用与逐条举报

```text
社区与 AI 安全须知

你可以发布内容，也可以使用 AI 生成 <内容类型>。请勿发布色情/露骨、仇恨/骚扰、自残、暴力/违法、冒充或垃圾信息。AI 输出可能不准确，请在采取重要行动前独立核实。

发布即表示你同意 <Community Terms URL>，并理解内容可能被 <moderation team or provider> 审核。收到举报后，我们的目标是在 24 小时内完成首次安全处置；复杂案件可能需要更久。

按钮：阅读社区规则 / 同意并继续 / 暂不使用社区功能
```

```text
举报理由

请选择一项：
- Sexual/Explicit — 色情或露骨内容
- Hate/Harassment — 仇恨或骚扰
- Self-Harm — 自残或自杀风险
- Violence/Illegal — 暴力或违法内容
- Harmful/Inaccurate AI Output — 有害或不准确的 AI 输出
- Spam/Impersonation — 垃圾信息或冒充

处理选项：举报 / 屏蔽用户 / 隐藏内容 / 取消
确认提示：已隐藏此内容；你将不再看到来自 <User or Content Identifier> 的内容。我们会在目标 24 小时内完成首次安全处置。
```

举报提交后立即显示 `Block User / Hide Content` 结果，不要只收集举报而没有阻断、隐藏或后续状态。

## 模板 3：双端账号删除确认

```text
永久删除 <App Name> 账号？

确认后将永久删除：<profile, user-generated content, saved settings, and account identifiers>。
依法或业务必须保留：<tax invoices, transaction records, fraud-prevention logs>，保留 <RETENTION_DAYS> 天后删除或匿名化；这些数据不会继续用于产品功能。

冷静期：你有 <0 / 7 / 30> 天可以取消删除。冷静期结束后删除不可撤销。

重要订阅提示：删除 App 账号不会自动取消 Apple App Store 或 Google Play 的自动续费订阅。请先点击“管理订阅”，在对应商店取消订阅；删除流程不会替你停止扣款。

如果你使用 Sign in with Apple，提交删除后我们会通过 Apple REST API 撤销相关令牌。删除进度和外部商店订阅状态会分别显示。

按钮：管理订阅 / 继续删除 / 取消
```

```text
Active subscription warning

Deleting your <App Name> account does not cancel an auto-renewing Apple App Store or Google Play subscription. Tap Manage Subscriptions and cancel it in the relevant store before continuing. Account deletion cannot stop future store billing.

Deletion result: <account data deleted now or scheduled for <RETENTION_DAYS> days>; legally retained records: <retained data and reason>. Sign in with Apple tokens will be revoked through Apple's REST API after deletion is submitted.

Buttons: Manage Subscriptions / Continue Deletion / Cancel
```

## 模板 4：Google Play 外部账号与部分数据删除页

页面应公开可访问，不要求先安装应用；显示应用名、开发者名、身份验证方式、完整删除和部分删除选项，以及删除/保留期限。

```markdown
# <App Name> — Account and Data Deletion

Developer: <Developer or Organization Name>
App package: <com.example.app>
Last updated: <YYYY-MM-DD>

## Verify your request

Enter the email address associated with your account and the one-time code sent to that address. We do not ask for your store password. Verification endpoint: <VERIFICATION_METHOD_DESCRIPTION>.

## Choose a deletion option

### Delete the account and associated data
We will delete <profile, user content, saved settings, and account identifiers> within <DELETION_SLA_DAYS> days. Active store subscriptions must be cancelled in Apple App Store or Google Play separately.

### Delete selected data and keep the account
Choose <data categories>. The account remains active, and we will delete the selected categories within <PARTIAL_DELETION_SLA_DAYS> days.

## Data handling after a request

| Data category | Action | Retention and reason |
| --- | --- | --- |
| <Profile and account identifiers> | Deleted | Within <DELETION_SLA_DAYS> days |
| <User-generated content> | Deleted or detached | Within <CONTENT_DELETION_DAYS> days |
| <Tax or transaction invoices> | Retained | <RETENTION_DAYS> days for legal accounting |
| <Fraud-prevention records> | Restricted and retained | <RETENTION_DAYS> days for security |

Submit request: <PUBLIC_DELETION_REQUEST_URL>
Support: <PUBLIC_SUPPORT_EMAIL>
```

## ❌ 高频踩坑反例（切勿照抄）

```text
WRONG: "We may share your data with AI partners" in a Privacy Policy, with no provider, fields, purpose, or consent button.
WRONG: Sending the first prompt or image before the user taps Agree & Continue.
WRONG: A report menu with no Sexual/Explicit, Hate/Harassment, Self-Harm, Violence/Illegal, harmful AI, or spam categories.
WRONG: "Delete account" without saying that Apple or Google subscriptions continue billing.
WRONG: An external deletion page that requires an app install or hides retained tax records.

REPLACE WITH: Named providers, exact fields, a pre-request consent gate, actionable moderation controls, and separate subscription/deletion states.
```
