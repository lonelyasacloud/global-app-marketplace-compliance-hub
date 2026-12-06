---
id: navigation.operations-rejection-appeals
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [review, rejection, appeals, evidence]
source_url: https://developer.apple.com/app-store/review/
coverage_status: editorial-index
risk: high
owner: release
---

# 双端拒审、执行处置与申诉路由

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](README.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> 📋 **可复制模板：** [拒审回复与申诉模板](../templates/rejection-reply-and-appeal-templates.zh-CN.md) · [提审备注与演示包](../templates/review-notes-and-demo-pack.zh-CN.md)

## 使用顺序

1. 保留通知的时间、平台、应用/构建版本、店面、轨道和上下文，但把公共记录中的姓名、包名、工单号、账号和凭据脱敏。
2. 先在官方控制台或 Resolution Center 手动核对通知是否真实。
3. 复现事实，再根据下表选择专题；不要依据单个错误码猜测根因。
4. 选择回复、修复元数据、上传新 binary、申诉或账号处置流程，并记录下一次复核日。

## 表 1：Apple App Review 拒审代码路由

| 症状/代码 | 第一判断 | 直接专题 |
| --- | --- | --- |
| `2.1` 启动崩溃、空白页、审核账号进不去 | 先做干净安装、Release、非中国 IP 和 IPv6-only 复现 | [2.1/2.5.19 完整性](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.zh-CN.md) |
| `2.5.19`、硬件/IoT 无法演示 | 提供真实视频、设备步骤和无硬件替代路径 | [2.1/2.5.19 完整性](../../apple-app-store/rejections/guideline-2-1-and-2-5-19-completeness.zh-CN.md) |
| `3.1.1` 购买、订阅或支付路径 | 确认 IAP 商品、Sandbox、恢复购买与提交对象 | [应用内购买](../../apple-app-store/payments/in-app-purchase.zh-CN.md) · [3.1.x 商业化拒审](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md) |
| `3.1.2` 自动续期订阅付费墙、试用或金额不显著 | 检查实际扣款金额、周期、试用转付费、EULA、隐私政策与恢复购买 | [3.1.x 商业化拒审](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md) · [自动续期订阅](../../apple-app-store/payments/subscriptions.zh-CN.md) |
| `3.1.3` Reader、跨平台、企业、实时一对一或实体服务资格 | 判断购买者、实时性、交付地点、店面 entitlement 和外部支付边界 | [3.1.x 商业化拒审](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md) · [双端支付与外链矩阵](../../shared/payments-and-links/billing-and-external-links-matrix.zh-CN.md) |
| `4.2` WebView 套壳、营销页或登录墙 | 证明真实原生用户价值与可预览的核心效用 | [4.2/4.3 功能与设计垃圾](../../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.zh-CN.md) |
| `4.3(a)/(b)` 白标、多城市克隆、重复模板 | 评估合并公共 App 或 Custom Apps | [4.2/4.3 功能与设计垃圾](../../apple-app-store/rejections/guideline-4-2-and-4-3-functionality-spam.zh-CN.md) |
| `4.8` Google、Facebook、微信、Line、X 等第三方登录 | 检查主账号认证、五类豁免、按钮层级和 HIG | [4.8 Sign in with Apple](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.zh-CN.md) |
| `5.1.1(v)` 账号删除、Relay 邮箱或登录后强收真实联系方式 | 检查应用内删除和 Apple token 撤销 | [4.8 Sign in with Apple](../../apple-app-store/rejections/guideline-4-8-sign-in-with-apple.zh-CN.md) |
| `5.1.2(i)` 向第三方 AI 发送个人数据 | 检查供应商、字段、用途和发送前明确同意 | [1.2/5.1.2 AI 与 UGC](../../apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.zh-CN.md) |
| `1.2` UGC/AIGC 没有过滤、举报、屏蔽或删除 | 按四件套检查每条内容/输出的控制 | [1.2/5.1.2 AI 与 UGC](../../apple-app-store/rejections/guideline-1-2-and-5-1-2-ai-ugc.zh-CN.md) |
| 中国 ICP 或地区资质问题 | 把地区要求与产品功能、主体和分发店面分开核对 | [地区与店面](../../apple-app-store/regional/terms-and-storefronts.zh-CN.md) |

## 表 2：Google Play `Action Required` 与执行处置路由

Google 的通用邮件标题只是**运营分流信号，非官方合同条文**。必须手动进入 Play Console，核对铃铛、`Policy status`、`App content`、`Account details` 或 Payments Center。

| 邮件标题/Console 症状 | 第一判断 | 直接专题 |
| --- | --- | --- |
| `Your app ... is not compliant`、`Issue found`、账户删除政策 | 应用政策、声明或元数据处置 | [Action Required 邮件分流](../../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md)；[执行与申诉](../../google-play/enforcement-and-appeals/enforcement-and-appeals.zh-CN.md) |
| `Update your SDK dependencies`、`Vulnerable SDK`、目标 API 期限 | SDK Index、目标 API 和所有轨道版本 | [Action Required 邮件分流](../../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md)；[SDK 要求](../../google-play/sdk-requirements/sdk-requirements.zh-CN.md) |
| 生产已修但测试轨道仍拒审 | 检查 Open、Closed、Internal 和草稿 AAB 残留 | [常见拒审剧本](../../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) |
| 审核员无法登录、OTP、地区锁、空 feed | 重建静态 App access 账号和样例数据 | [常见拒审剧本](../../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) |
| 敏感权限、Prominent Disclosure 或声明视频 | 检查合并 Manifest、权限必要性和用户同意顺序 | [常见拒审剧本](../../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) |
| Data Safety、隐私政策或账户删除链接不一致 | 对照实际网络流量和可访问 URL | [常见拒审剧本](../../google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) |
| `Verify your ... account`、Trader、休眠倒计时 | 账号层面身份和不活跃任务 | [Action Required 邮件分流](../../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md)；[执行与申诉](../../google-play/enforcement-and-appeals/enforcement-and-appeals.zh-CN.md) |
| Payment profile、税务或 payout hold | 手动打开 Payments Center | [Action Required 邮件分流](../../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md)；[付款与订阅](../../google-play/payments/payments-and-subscriptions.zh-CN.md) |
| 终止恐吓、外部登录、索要 2FA/截图/Console 权限 | 按钓鱼事件处理，确认 Console 无对应记录 | [Action Required 邮件分流](../../google-play/action-required-email-triage/action-required-email-triage.zh-CN.md) |

## 回复、修包与申诉选择

| 事实 | Apple | Google Play |
| --- | --- | --- |
| 能稳定复现运行错误 | 上传修复后的 New Binary | 上传合规 AAB 并检查所有轨道 |
| 只是账号、入口或测试说明缺失 | Resolution Center 回复 | 更新 App access / App content 后重新提交 |
| 申报与实际数据不一致 | 修正隐私、IAP、年龄或商店资料 | 修正 Data Safety、权限、账户删除或元数据 |
| 平台处置或账号层问题 | 先补证据，必要时走 Appeal | 先检查 Policy status、关联应用和账号，再走申诉 |
| 收到可疑邮件但 Console 无记录 | 不与邮件互动 | 不与邮件互动，使用官方举报入口 |

## 统一事件证据包

- [ ] 平台、店面、时间、时区、应用/包名（公共副本已脱敏）。
- [ ] 提交构建、commit、版本号、轨道或 App Store submission 对象。
- [ ] 审核通知、错误码、邮件主题和官方来源 URL；邮件正文只保存在受控系统。
- [ ] 干净安装、Release、设备、OS、语言、地区、网络和后端状态。
- [ ] 演示账号路径、角色、样例数据、OTP/地区限制测试结果。
- [ ] 合并 Manifest、权限、SDK 锁文件、Privacy Manifest、Data Safety 和网络数据流摘要。
- [ ] 修复前后差异、回归结果、提交动作、负责人和下一次复核日。

## `SECURITY.md` 脱敏规则

不要在知识库、Issue、日志或示例中提交真实开发者姓名、私人 Bundle ID/applicationId、工单号、客户数据、邮箱、手机号、密码、2FA、付款资料、私有支持信原文或截图。

使用 `<App Name>`、`<com.example.app>`、`<case-id>`、`<review-account>` 等占位符。截图要先裁剪并清除账号、通知、URL 参数和个人数据。

如果需要保留邮件头或审计日志，只在受控系统保存，并在公共文档记录事件类别、时间范围和官方核验路径。

## 一页式决策树

```text
收到通知
  ├─ Console/Resolution Center 有对应记录？
  │    ├─ 否 → 疑似钓鱼：不点链接，保留安全元数据并举报
  │    └─ 是 → 复现并区分元数据、代码、账号、付款或审核访问
  ├─ 能稳定复现？
  │    ├─ 是 → 修复并用最小证据包提交
  │    └─ 否 → 回复补充路径/材料，不要猜测性重复提包
  └─ In review/Waiting for Review？
       └─ 监控队列，不用重复上传清除横幅
```

官方入口：[Apple App Review](https://developer.apple.com/app-store/review/)、[Google Play Policy status](https://support.google.com/googleplay/android-developer/answer/9842754?hl=en)、[SECURITY.md](../../../SECURITY.md)。
