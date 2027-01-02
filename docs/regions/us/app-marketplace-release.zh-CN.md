---
id: regions.us.app-marketplace-release
platform: regional
language: zh-CN
authority: regulatory
status: partial
kb_checked_at: 2026-12-05
review_due: 2027-01-05
effective_date: 2026-10-01
regions: [US]
topics: [regional, payment, external-content, distribution, compliance]
source_url: https://support.google.com/googleplay/android-developer/answer/15582165?hl=en
source_url_en: https://support.google.com/googleplay/android-developer/answer/15582165?hl=en
source_ids: [regional.us.google-play, regional.us.apple]
coverage_status: entry-map
risk: high
owner: regional
---

# 美国应用商店发布地图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-marketplace-release.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `partial` · **核查日：** `2026-12-05` · **下次复核：** `2027-01-05` · **生效日：** `2026-10-01` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/15582165?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 范围与边界

本页区分美国店面和计划入口与全球政策，不是覆盖五十州的法律调查，也不是审核结论。发布前要确认 App 类别、用户流程、州级要求和平台当前计划条款。

## 平台入口

- **Google Play：** Google 面向美国用户的政策更新说明外部可用性/价格沟通、外部内容链接、替代计费、美国第三方应用商店、报告和服务费。外部内容链接计划只针对美国及其属地用户；已加入美国 ECL 计划的开发者，符合条件的成功应用下载报告及相应服务费截止日为 2027-02-01；其他符合条件交易仍自 2026-10-01 起报告及缴费（[计划说明](https://support.google.com/googleplay/android-developer/answer/16470497?hl=zh-Hans)，2027-01-02 专项复核）。
- **Apple：** 当前 App Review Guidelines 对美国店面的部分按钮、外链、行动号召和购买方式有单独处理。具体规则取决于商品、entitlement、App 类别和当前协议。
- **年龄保障与 API：** [美国州级年龄验证与 Apple DeclaredAgeRange / Google Play Age Signals 对照](state-age-assurance-and-apis.zh-CN.md)集中记录州级法定日期、诉讼/禁令状态与双端工程边界。

## 发布决策记录

记录 App 是否服务美国用户、涉及的店面和平台、链接是数字购买还是下载、是否需要计划注册/entitlement、交易/下载报告要求，以及适用的法律和州级限制。

## 高风险检查

- 不要把美国外部内容或替代计费路径直接套用到其他国家。
- 计划要求时，注册或申报外部 App 和落地页。
- 测试新装和存量安装、交易归因、下载报告、费用计算、用户披露、退款和客服。
- 保存注册确认、条款、报告导出和实际 App 配置。

## 官方来源

- [Google Play 面向美国用户的政策更新](https://support.google.com/googleplay/android-developer/answer/15582165?hl=en)
- [Google Play 美国外部内容链接计划](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en)
- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Google Play 美国专题](../../google-play/us-external-content-links/us-external-content-links.zh-CN.md)

`partial` 是有意保留的状态：美国联邦/州法律、计划资格和 App 事实不在本索引中完整处理。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

**附加快照与子链接元数据：**

- `source_url_apple`: [https://developer.apple.com/app-store/review/guidelines/](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
