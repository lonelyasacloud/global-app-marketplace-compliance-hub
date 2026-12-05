---
id: shared.account.deletion-matrix
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [account-deletion, privacy, sign-in-with-apple, user-data]
source_url: https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/
source_url_google: https://support.google.com/googleplay/android-developer/answer/13327111?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# 双端账号与关联数据删除对照矩阵（Apple 5.1.1(v) ↔ Google Play）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](account-deletion-matrix.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-05` · **下次复核：** `2027-03-05` · **官方入口：** [主来源](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

账号删除是双端审核的高频红线之一。如果只按单一平台思路实现（例如只做了 App 内入口却漏了网页端删除链接，或只做了“冻结停用”代替真实注销），极易在另一平台遭拒审或合规下架。

## 1. 双端核心要求逐项对比

| 合规维度 | Apple App Store（Guideline 5.1.1(v)） | Google Play（Account Deletion 要求） | 双端统一最佳实现标准 |
| --- | --- | --- | --- |
| **触发前提** | App 内支持创建账号（含第三方社交登录自动建号）。 | App 允许用户从应用内创建账号（或管理在应用内创建的账号）。 | 只要客户端存在注册/一键建号能力，双端同步上线完整删除链路。 |
| **App 内删除入口** | **强制要求**：必须在 App 内易于找到（通常在账号设置页），且能在 App 内直接发起并完成删除请求。 | **强制要求**：必须在 App 内提供易于发现的删除路径。 | 在「设置 → 账号与安全 → 删除账号」提供不超过 3 次点击即可到达的入口。 |
| **App 外网页删除入口（Web URL）** | 无统一控制台必填字段（允许同时提供网页支持，但**不能只跳网页或只让用户发邮件/打电话**来代替 App 内流程，高度受监管行业除外）。 | **强制要求**：必须提供无需重新安装 App 即可发起账号与数据删除的**公开网页资源 URL**，并填入 Play Console 指定字段！ | 研发一套统一的 Web 自助注销页（支持手机号/邮箱/OAuth 验证身份后提交注销），供 Play Console 填报并与 App 内共用同一后端注销任务。 |
| **删除范围（账号 vs 数据）** | 必须删除账号记录及与该用户关联的个人数据，而不仅是退出登录或临时停用。 | 必须删除账号及关联用户数据；**临时冻结、停用或休眠账号不等同于删除**；也允许额外提供“不删账号、仅删部分业务数据”的精细选项。 | 后端实现真实的异步清理/匿名化流水线，明确区分“停用”与“永久注销”。 |
| **第三方登录令牌吊销** | **Apple 专项硬红线**：若接入了 **Sign in with Apple**，删除账号时必须调用 Apple REST API **吊销用户令牌（Revoke tokens）**，否则直接拒审！ | 若使用 Google 登录或其他 OAuth，应解除绑定并清理关联会话与授权凭证。 | 在后端注销状态机中内置 Sign in with Apple Token Revocation 步骤并保留调用成功日志。 |
| **未到期自动续期订阅处理** | 若用户仍有通过 Apple IAP 生效的自动续期订阅，流程中须清晰提示计费仍由系统管理，并引导用户前往系统订阅管理取消续费。 | 涉及有效订阅或待结算账单时，清晰告知删除账号对订阅权益及退款规则的影响。 | 注销确认页自动检测活跃订阅状态，弹出平台专属的取消订阅指引与风险确认。 |
| **身份核验摩擦限制** | 可做合理防误触身份验证（如密码/短信验证码），但**严禁设置人为障碍**（如强制要求拨打人工客服电话、手写申请书或无故漫长人工审批）。 | 验证步骤必须合理，不得利用繁琐流程阻挠用户行使删除权。 | 使用与登录同等级别的自动化二次验证（OTP / OAuth 重认证）。 |
| **法定留存例外披露** | 若因金融监管、税务、反欺诈或法定义务必须保留特定流水，须在流程与隐私政策中如实披露保留范围与期限。 | 明确要求向用户披露因安全、防欺诈或法规合规而保留的数据类别与保留期限。 | 在注销前确认页和隐私政策中一致列明留存例外清单与到期自动销毁机制。 |

## 2. 提审前双端联调自检清单

- [ ] 使用测试账号走通 iOS 与 Android App 内完整注销流程（审核员常在审核环境实测点击注销，请确保不要误把唯一审核演示账号删死，或为审核准备独立测试路径说明）。
- [ ] 在无登录态浏览器打开提交给 Play Console 的外部网页删除链接，确认公开可达且能完成请求。
- [ ] 若集成 Sign in with Apple，抓包/查日志确认后端真实调用了 `https://appleid.apple.com/auth/revoke`。
- [ ] 核对 App Store Connect 隐私详情与 Google Play Data Safety 中“数据删除”勾选项与实际产品能力完全一致。

## 3. 关联专题与官方来源

- **单平台深度专题：** [Apple 账户删除](../../apple-app-store/privacy/account-deletion.zh-CN.md) · [Google Play 应用账号与关联数据删除](../../google-play/account-deletion/account-deletion.zh-CN.md)
- **官方原文：** [Apple Guideline 5.1.1(v) Reference](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion/) · [Google Play Account Deletion Requirements](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en)
