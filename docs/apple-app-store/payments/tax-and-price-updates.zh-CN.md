---
id: apple.payments.tax-and-price-updates
platform: apple
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-01-15
effective_date: 2027-01-01
regions: [global, US, BW, CM, CI, RW, CO, EG, TR]
topics: [payments, tax, pricing, saas, california, paid-apps-agreement]
source_url: https://developer.apple.com/news/?id=4o5ie73a
source_url_zh: https://developer.apple.com/cn/news/?id=4o5ie73a
coverage_status: detailed-summary
risk: high
owner: payments
---

# App Store 税务、SaaS 属性与店面价格更新（2026-11 公告与 2027-01 加州税改）

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](tax-and-price-updates.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-01-15` · **生效日：** `2027-01-01` · **官方入口：** [主来源](https://developer.apple.com/news/?id=4o5ie73a) · [中文官方页](https://developer.apple.com/cn/news/?id=4o5ie73a)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

本页整理 Apple 于 **2026-11-17** 发布的[税务与价格更新公告（`4o5ie73a`）](https://developer.apple.com/news/?id=4o5ie73a)及 **2026-11-18** 同步更新的英文《付费应用程序协议》[附录（Exhibits to Schedule 2 and 3）](https://developer.apple.com/support/downloads/terms/exhibits/Exhibits-to-Schedule-2-and-3-English.pdf)。[简体中文新闻页](https://developer.apple.com/cn/news/?id=4o5ie73a)仅作便利阅读，条款与地区判定以英文原文为准。

## 1. 三类变更时间线与当前状态（截至 2026-12-06）

| 变更事项 | 生效/执行节点 | 截至 2026-12-06 状态 | 核心影响与规则细节 |
| --- | --- | --- | --- |
| **四国税率调整与附录 B 更新** | 2026-11-17 公告 / 2026-11-18 附录更新 | **已生效** | 符合条件的 App 与 IAP 收益已按新税率调整：**博茨瓦纳**（新增 14% VAT）、**喀麦隆**（新增 3% 显著经济存在税 SEP）、**科特迪瓦**（新增 3% SEP）、**卢旺达**（新增 18% VAT）。英文《付费应用程序协议》附录 B 已于 2026-11-18 更新，载明 Apple 在博茨瓦纳与卢旺达代收代缴适用税款。 |
| **五国店面自动均衡价格更新** | **2026-12-03** | **已过生效日（需复盘核对）** | 若未将**博茨瓦纳、哥伦比亚、埃及、卢旺达或土耳其**设为 App 或一次性 IAP 的**基准店面（Base Storefront）**，这些店面的价格自 2026-12-03 起按汇率与税率更新；若已将其中之一设为基准店面，则该店面价格不变、其他自动均衡店面相应调整。**自动续期订阅**以及**手动管理价格（Manually Managed）**的店面价格保持不变。 |
| **新增 SaaS 税务属性与加州销售及使用税** | 属性已上线；加州征税自 **2027-01-01** 起 | **即将生效（`2027-01-01`）** | App Store Connect「价格与销售范围（Pricing and Availability）」已在以下四个税务类别下新增 **Software as a Service (SaaS)** 属性：`App Store Software`、`Software Training Material`、`Dating`、`Boosting`。自 **2027-01-01** 起，上述类别及 SaaS 在美国**加利福尼亚州**将被征收销售和使用税（Sales and Use Tax）。美国店面展示价格不含税，**开发者收益不变**，加州顾客结账含税总价可能增加。 |

## 2. 边界与待账户内确认事项

- **协议接受状态须在控制台实测确认**：公开公告与[协议摘要页](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)写明英文 Schedule 2 & 3 附录最近更新日期为 **2026-11-18**，但公开页面未写明此次附录更新是否触发 App Store Connect 强制重新点击接受（Click-through acceptance）。请 Account Holder / Admin 登录 **App Store Connect → 商务（Business）** 实地检查是否存在待签署横幅。
- **未列入指南与 Upcoming Requirements**：截至 2026-12-06，《App Review Guidelines》页内日期仍为 2026-10-16，[Upcoming Requirements](https://developer.apple.com/support/upcoming-requirements/) 也未收录本轮税务与价格节点。

## 3. 财务、产品与发版核查清单

- [ ] **复盘 12 月 3 日后的实际线上价格**：前往 **App Store Connect → App → Pricing and Availability**，核对一次性内购与付费 App 在哥伦比亚、埃及、土耳其、博茨瓦纳、卢旺达等店面的现行生效价格是否符合业务预期。
- [ ] **在 2027-01-01 前核对税务类别与 SaaS 属性**：若产品属于软件工具、培训资料、约会交友（Dating）或曝光增益（Boosting），联合财务/税务顾问确认是否需要在 App Store Connect 勾选新增的 `SaaS` 税务属性。
- [ ] **登录 App Store Connect 商务模块**：确认《付费应用程序协议》（Schedule 2 / 3）状态正常、无阻塞提审或结算的待确认附录。

## 4. 官方来源与关联专题

- [Tax and price updates for apps, In-App Purchases, and subscriptions (2026-11-17)](https://developer.apple.com/news/?id=4o5ie73a) · [中文新闻](https://developer.apple.com/cn/news/?id=4o5ie73a)
- [Apple Developer Program License Agreement & Schedules](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) · [Exhibits to Schedule 2 and 3 PDF (Updated 2026-11-18)](https://developer.apple.com/support/downloads/terms/exhibits/Exhibits-to-Schedule-2-and-3-English.pdf)
- [Developer Program 许可协议摘要](../developer-program/license-agreement.zh-CN.md) · [In-App Purchase](in-app-purchase.zh-CN.md) · [自动续期订阅](subscriptions.zh-CN.md)
