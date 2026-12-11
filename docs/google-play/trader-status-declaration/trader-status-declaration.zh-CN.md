---
id: google-play.trader-status-declaration
platform: google-play
language: zh-CN
authority: normative
status: future-dated
kb_checked_at: 2026-12-06
review_due: 2027-01-15
effective_date: 2027-02-01
regions: [global, EEA, EU, UK]
topics: [play-console, trader-status, developer-verification, contact-details, dsa, eea, uk]
source_url: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play 交易者身份声明（Trader Status）与全球联系信息公开要求

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](trader-status-declaration.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **证据等级：** `normative`（官方强制规则） · **状态：** `future-dated` · **核查日：** `2026-12-06` · **下次复核：** `2027-01-15` · **生效日：** `2027-02-01` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [中文官方页](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans)
> 本页包含**尚未全面生效的政策预告/迁移期限**，请勿直接混同为当前已生效强制要求；发版前请核对实时官方原文。
<!-- kb-alert-end -->

为配合 Google Play 自 **2027-03-01** 起在欧洲经济区（EEA）和英国向在线市场模式过渡，Google Play 全局开发者政策要求**全球所有活跃开发者账号（无论应用分发到哪些国家或地区）**必须在 **2027-02-01** 前完成交易者（Trader）或非交易者（Non-trader）身份声明。

## 1. 关键时间节点与强制后果

| 时间节点 | 适用对象 | 强制要求与后果 |
| --- | --- | --- |
| **立即生效（新建账号）** | 所有新注册的 Google Play 开发者账号 | 创建账号时即须提交 Trader / Non-trader 声明。 |
| **2027-02-01（存量强制截止日）** | **全球所有现有活跃开发者账号**（不论目标市场在哪里） | 必须完成账号级声明；若声明为 Trader，还须逐个 App 确认并补充服务条款链接。**逾期未完成可能会引发违规处置，包括禁止应用更新以及将应用从全球各地的 Play 商店下架。** |
| **2027-03-01（全球公开展示生效日）** | 所有声明为 **Trader** 的开发者账号 | 向**全球所有地区用户**公开展示联系信息（**含个人开发者账号的电话号码和地址**）、D-U-N-S 编号（如有）及应用服务条款链接；EEA 与英国用户还会看到额外交易者承诺信息。 |

## 2. 如何判定 Trader vs Non-trader（含非欧英分发规则）

- **不在 EEA 或英国分发的明确规则**：官方帮助页明确注明——**如果你的应用不在欧洲经济区（EEA）或英国（UK）分发，你可以声明为非交易者（Non-trader）**。
- **在 EEA 或英国分发时的判定参考**（基于欧盟委员会指南第 2.2 节，Google 不代做法律认定）：
  - **营利动机**：通过付费应用、应用内购买（IAP）或广告变现等方式经常性或商业性获取报酬；
  - **交易规模与频次**：存在持续或较高频次的交易；
  - **商业化运作**：以商业主体方式运营研发与发行；
  - **法律实体属性**：持有 D-U-N-S 编码等商业登记身份。
- **严禁虚假申报**：若实际在 EEA/UK 从事商业变现却虚假申报为 Non-trader 以规避信息披露或自认证，将违反《开发者分发协议》（DDA）第 11.4 条陈述与保证，并可能依据 DDA 第 10.3(a) 条及欧盟《不公平商业行为指令》（UCPD）/ 英国《数字市场、竞争与消费者法》（DMCCA）导致**账号在全球被暂停或终止**；若申报为 Non-trader 但 Google 检测到商业特征，也可能限期要求重新确认，逾期不回同样会下架应用。

## 3. 声明为 Trader 后的展示范围与个人账号隐私风险预警

> [!WARNING]
> **个人开发者账号隐私高风险提示：** 如果你使用**个人开发者账号（Personal Account）**且声明为 **Trader**，你必须提供展示在 Google Play 上的联系电话，且**你的个人地址与电话号码将自 2027-03-01 起面向全球所有用户公开显示**（不局限于欧洲用户）！如不希望公开住宅地址或私人手机号，请提前评估是否不在 EEA/UK 分发（按规则申报 Non-trader），或提前规划迁移至企业组织账号及合规商务联系地址/专线号码。

自 **2027-03-01** 起，声明为 Trader 的账号在商店详情页展示如下：
- **全球所有用户可见**：公开联系详情（个人 Trader 含电话与地址）、D-U-N-S 编码（展示在“应用支持”栏，复用既有开发者身份验证数据，无需重做邓白氏认证）、应用服务条款（Terms of Service）链接（如有提供）。
- **EEA 与英国用户额外可见**：“关于此应用（About this app）”中的“提供方（Offered by）”字段将由开发者/交易者名称替代 Google，并展示开发者承诺仅提供符合当地法律的产品与服务的自我认证声明（若声明为 Non-trader，则会向欧英消费者提示消费者保护法相关权利不适用于双方的合同）。

## 4. Play Console 两步实操与核查清单

1. **第一步（账号级设置）**：登录 Play Console → **管理账号（Manage account） > 账号详情（Account details） > 关于你（About you）**，完成整体账号的 Trader / Non-trader 声明。
2. **第二步（逐个 App 确认与补充条款链接，仅 Trader 需执行）**：进入每个应用 → 左侧导航 **监控和改进（Monitor and improve） > 政策和计划（Policy and programs） > 应用内容（App content）**，逐一确认该应用的交易者状态、完成合规自认证并填写应用的服务条款（Terms of Service）URL。
3. **团队协同核查表**：
   - [ ] 盘点名下所有 Google Play 账号类型（个人 vs 组织）及各 App 是否勾选了 EEA / 英国国家分发。
   - [ ] 若在 EEA/UK 分发且存在商业变现（含广告变现），确认对外公开的地址、展示电话、D-U-N-S 与各 App 服务条款 URL 准确可用。
   - [ ] 在 **2027-02-01** 前完成全部活跃账号及旗下 App 的双层确认并截图留档。

## 5. 官方来源与关联专题

- [Trader status declaration (English)](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [交易者身份声明（简体中文）](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans)
- [Play Console 要求](../play-console-requirements/play-console-requirements.zh-CN.md) · [开发者分发协议（DDA）](../developer-distribution-agreement/developer-distribution-agreement.zh-CN.md) · [EEA 通用访问条件](../eea-general-conditions/eea-general-conditions.zh-CN.md) · [欧盟发布地图](../../regions/eu/app-marketplace-release.zh-CN.md)
