---
id: apple.rejections.sign-in-with-apple
platform: apple
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-4-8, sign-in-with-apple, authentication, account-deletion]
source_url: https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 4.8：第三方登录、Sign in with Apple 与账号删除

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](guideline-4-8-sign-in-with-apple.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> 只要应用提供第三方或社交登录来创建或认证用户的主要账号，就先按 4.8 触发器评估；“登录按钮藏在二级菜单”不是可靠豁免。

## 触发器：你提供了什么登录方式

Google、Facebook、微信、Line、X 等第三方登录，只要用于设置或认证用户的主要账号，就可能触发 Guideline 4.8。

审计范围包括首次注册、登录、绑定已有账号、恢复账号、支付前认证和 Web/原生混合登录。不要只检查首页按钮。

| 入口 | 需要回答的问题 | 证据 |
| --- | --- | --- |
| 首次注册 | 用户是否可以用第三方身份直接建立主账号 | 首次启动录屏和账号模型 |
| 已有账号登录 | Google/微信等是否是主账号的认证凭据 | 登录 API、服务端 subject 映射 |
| 账号绑定 | 绑定后是否能绕过 Apple 登录要求 | 解绑、换设备和恢复测试 |
| 企业/教育入口 | 是否属于官方豁免，而不是普通消费者账号 | 合同、受众和访问控制 |

## 五类官方豁免方向

Apple 的豁免是事实条件，不是“我们已经有邮箱登录”的通用理由。逐项证明应用是否完全落在以下范围：

1. 只使用开发者自有公司或自有系统的第一方凭据。
2. 教育、企业或商业账号，且登录是该组织服务的必要条件。
3. 政府或行业支持的公民身份系统。
4. 仅作为某个具体第三方服务的客户端，而不是创建一个新的主账号。
5. 不创建账号、没有账号体系的应用。

如果同时提供面向公众的 Google/微信登录和邮箱注册，不要用“企业客户也在使用”扩大豁免范围。

## UI 与 HIG 检查

Sign in with Apple 应在同一层级、同等显著性和清晰品牌下出现；不要把它藏在“更多登录方式”、设置页或滚动区域底部。

按钮文字、颜色、形状、间距和状态遵循 [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)。不要用自绘图标让用户误以为是普通 Apple ID 设置。

在 Private Email Relay 返回中继邮箱后，不得强迫用户提供真实邮箱或手机号才能继续，除非有清晰、必要、可解释的产品原因并符合隐私要求。

## 4.8 与 5.1.1 的账号生命周期耦合

用户在应用内删除账号时，必须把服务端账号、会话、数据和 Sign in with Apple 授权状态一起处理。

服务端应调用 Apple Sign in with Apple REST API 的 token revocation endpoint 撤销相关 token；不能只删除本地记录，也不能把删除按钮换成“发邮件申请”。

实现细节、撤销时机、失败重试和审计字段参见[账号删除矩阵](../../shared/account-lifecycle/account-deletion-matrix.zh-CN.md)。

### 删除流程测试

- [ ] 新注册的 Apple Relay 账号可以在应用内完成删除。
- [ ] 已绑定第三方登录的账号仍显示清晰的删除入口。
- [ ] 删除后 access token、refresh token 和服务端 session 失效。
- [ ] Apple token 撤销失败时，用户看到可理解的结果，后台有重试和告警。
- [ ] 数据删除、保留例外和第三方供应商删除责任有记录。
- [ ] 重装、换设备、重新登录不会悄悄恢复已删除账号。

## 审核员可见的最短路径

Review Notes 应列出：

1. Sign in with Apple 的入口和测试账号获取方式。
2. 其他登录方式与其适用受众。
3. Private Email Relay 下的预期行为。
4. 账号删除入口、确认步骤和删除后验证。
5. 若主账号是企业/教育账号，为什么事实满足豁免。

不要要求审核员从邮件、外部网页或客服处获取一次性授权。

## 常见误判

| 误判 | 实际风险 | 修正 |
| --- | --- | --- |
| 只有 Google 登录才触发 | 任何第三方社交登录都应评估 | 建立 SDK、按钮和服务端认证清单 |
| Apple 登录在二级页即可 | 入口不对等会被认为规避 | 在主登录层展示并遵循 HIG |
| 收集真实邮箱方便客服 | 与 Private Relay 设计冲突 | 使用中继邮箱并说明必要的最小字段 |
| 删除本地账号就算完成 | 5.1.1(v) 还涉及 token 和第三方数据 | 调用撤销 API 并验证数据生命周期 |

## 交付门禁

- [ ] 代码、锁文件和服务端都可识别所有第三方登录。
- [ ] 适用时有一等公民的 Sign in with Apple 入口。
- [ ] 豁免条件有事实证据，不靠产品宣传语。
- [ ] Private Email Relay 不被强制替换为真实联系方式。
- [ ] 删除链路包含 Apple token 撤销和第三方数据责任。
- [ ] Review Notes 与实际二进制入口一致。

官方来源：[Guideline 4.8](https://developer.apple.com/app-store/review/guidelines/#sign-in-with-apple)、[Sign in with Apple](https://developer.apple.com/sign-in-with-apple/)、[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)。
