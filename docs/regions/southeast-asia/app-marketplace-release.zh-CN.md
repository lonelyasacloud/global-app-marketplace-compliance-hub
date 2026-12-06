---
id: regions.sea.app-marketplace-release
platform: regional
language: zh-CN
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [SEA, ID, VN, SG]
topics: [regional, southeast-asia, indonesia, pse, igrs, vietnam, game-license, singapore, imda]
source_url: https://support.google.com/googleplay/android-developer/answer/11950272?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---

# 东南亚（印尼 / 越南 / 新加坡）应用商店发布地图

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](app-marketplace-release.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/11950272?hl=en) · [英文原文](https://developer.apple.com/app-store/review/guidelines/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 司法辖区范围与监管边界

本页覆盖在 Indonesia（ID）、Vietnam（VN）和 Singapore（SG）提供游戏、社交、支付、UGC、广告或数字商品的 App。三个国家的注册、游戏分级、跨境数据和支付边界不同；必须按国家建立产品、主体、商店店面、数据流和下架响应记录。

平台商店并不替代本地许可或监管通知。Apple / Google 可能依据当地机关通知、平台政策或消费者风险采取下架、限流或区域移除；团队应保存正式通知、申诉、主体联系人和回退计划，不把“商店还可下载”当作合法结论。

| 发布问题 | Apple App Store | Google Play | Go / No-Go 证据 |
| --- | --- | --- | --- |
| 国家隔离 | 以 storefront、内容、支付和隐私声明隔离 ID/VN/SG | Country distribution、Play Console 声明和本地支付配置隔离 | 国家矩阵、包体开关、回退名单 |
| 账号主体 | 商业主体、内容权利、客服和退款责任一致 | Trader、开发者验证、支付资料和本地责任人一致 | 主体/代理/客服文件 |
| 游戏/支付 | 内容分级、概率、支付与 App Review 事实一致 | 游戏许可、金融声明、年龄和国家分发一致 | 证书、登记、声明和审核包 |

## 2. Apple App Store ↔ Google Play 本地计划与计费矩阵

| 控制点 | Apple App Store | Google Play | 工程实现 |
| --- | --- | --- | --- |
| 数字商品 | IAP、订阅、虚拟币和外部链接按店面资格与当前条款判断 | Play Billing、替代计费和外部内容计划按国家资格判断 | `ID` / `VN` / `SG` 服务端店面策略，不使用一个 SEA 开关 |
| 游戏内容 | Apple 年龄分级、UGC、赌博/欺诈和隐私规则仍适用 | IGRS、越南 G1-G4、内容分级和 Play 政策分别检查 | 游戏版本、概率配置、商店元数据独立归档 |
| 支付/金融 | 实体、DPT、钱包、代收和退款路径要说明 | MAS/本地支付边界与 Play Financial Services / User Data 申报分开 | 支付主体、牌照、PSP、退款及报告链 |
| 下架响应 | 准备区域停售、数据导出/删除和用户通知 | 预置国家撤回、更新、客服和监管联系人 | 演练通知到商店回退的时间线 |

相关入口：[Google 国家/地区分发](../../google-play/country-specific-distribution/country-specific-distribution.zh-CN.md) · [Apple 地区店面条款](../../apple-app-store/regional/terms-and-storefronts.zh-CN.md) · [双端隐私标签矩阵](../../shared/privacy-data-protection/privacy-labels-vs-data-safety.zh-CN.md)。

## 3. 国家法定阻断项：注册、游戏许可、支付与数据

### 3.1 Indonesia（ID）

- 面向印尼用户/交易的外国或本地私人电子系统运营者评估 Komdigi（原 Kominfo）`PSE Lingkup Privat` 注册；未注册、高流量或收到主管机关通知可能触发 ISP 阻断或商店下架请求。
- 游戏评估 IGRS（Indonesia Game Rating System，PM Kominfo No. 2/2024）年龄分类 `3+ / 7+ / 13+ / 15+ / 18+`；模拟或线上赌博（`judi online`）即使不现金结算也需要高强度审查。
- 依据 UU PDP 分离隐私政策、跨境数据、儿童、广告和供应商处理；登记主体和 App 隐私声明不能互相矛盾。

### 3.2 Vietnam（VN）

- Decree 147/2024/ND-CP 的 G1/G2/G3/G4 游戏路径要求本地企业、相应决定/许可或证书和本地支付合规；未经许可的跨境在线游戏不能把直接分发到越南店面当作默认合法。
- 预留 MIC / ABEI 通知、区域移除、申诉和本地责任人流程；不要把一次商店上架当作越南许可证明。
- Decree 13/2023/ND-CP（PDPD）触发个人数据影响评估、跨境转移档案、处理者/控制者合同和删除响应的，提前留档。

### 3.3 Singapore（SG）

- 评估 IMDA Online Safety Code for App Distribution Services 对应用商店年龄保障、儿童伤害、诈骗/恶意侧载和平台响应的影响；应用本身仍要做好内容与举报控制。
- PDPA 要求目的限制、通知、同意/例外、访问更正、保留和跨境转移判断；广告与画像不能默认合规。
- 涉及支付服务、数字支付代币（DPT）或推广时，按 MAS Payment Services Act 和当前许可/广告边界评估；不要把加密资产宣传功能藏在普通钱包描述中。

## 4. 年龄保障、内容分级与未成年人保护

1. ID、VN、SG 逐国维护年龄分级、目标受众、成人内容、游戏概率和儿童数据状态；全球年龄分级只提供输入，不替代本地门槛。
2. 年龄保障要覆盖安装、启动、私聊、直播、抽卡、购买、外链、广告和客服改标；游客、重装、家庭设备与多账号都要测试。
3. 使用平台年龄信号时，只为适龄内容、功能和法律门控服务；不得用于广告、营销、分析或用户画像，也不长期保留原始验证载荷。
4. 未成年人不可通过 `judi online` 样式机制、推送奖励、外部充值或成人深链获得受限功能；对青少年投诉和家长请求设有升级 SLA。
5. 越南许可、印尼 IGRS 和新加坡儿童安全要求分别记录，不能用一个“SEA age gate”状态表示全部国家已通过。

## 5. 店面隔离与技术架构陷阱

- 国家、语言、币种和 PSP 不能直接代表法规资格；服务端判断国家/许可/版本/年龄后再决定商品与入口。
- 游戏概率、IGRS、G1-G4 许可、PSE 注册、PDPA/PDPD/MAS 文案和商店元数据要能按版本回溯；热更新前要触发国家评估。
- 收到监管或商店区域移除通知时，不能只屏蔽下载；还要停新购、处理退款、支持存量用户、导出/删除数据并记录恢复条件。
- 不向广告或分析 SDK 发送平台年龄信号、游戏概率、儿童标签或本地身份证件验证结果；日志按最小化留存。
- 为每一国家准备本地客服、语言、时区、法务联系人和 `<Local Representative>` 占位符；真实个人信息不得写入知识库。

## 6. 发布前 Go / No-Go 证据清单与官方入口

- [ ] ID：PSE 注册评估/证明、IGRS 分级、赌博机制审查、UU PDP 数据流和本地联系人完成。
- [ ] VN：G1-G4 许可/证书、本地企业/支付链、Decree 13 数据档案和区域回退演练完成。
- [ ] SG：IMDA 在线安全、PDPA 保留/跨境转移、MAS 支付/DPT 许可与宣传边界完成。
- [ ] 三国家分别完成年龄、成人内容、抽卡概率、UGC、广告、购买、退款和客服测试。
- [ ] 国家店面包体、商店元数据、隐私声明、SDK 配置和更新/下架响应可回溯。
- [ ] 使用[审核备注与演示包模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md)，用 `<App Name>`、`<Legal Entity>` 和 `<Local Representative>` 替换真实提交系统中的占位符。

### 6.1 国家证据包字段

| 国家 | 最小证据 | 复核人 |
| --- | --- | --- |
| Indonesia | PSE 注册判断、IGRS、赌博机制审查、UU PDP 数据流、当地客服 | ID legal + regional |
| Vietnam | G1-G4 许可/证书、本地企业/支付、Decree 13 档案、MIC 联系人 | VN legal + release |
| Singapore | IMDA/PDPA 评估、MAS 许可/宣传判断、诈骗举报与年龄控制 | SG legal + trust-safety |
| 共用 | 包体、店面、SDK、隐私、年龄、退款和下架演练版本 | platform owners |

### 6.2 故障与区域撤回演练

对每个国家模拟注册缺失、许可过期、商店通知、支付失败、监管下架和年龄供应商不可用。系统应先阻断新购和高风险功能，再提供退款、存量用户支持、数据导出/删除和公开通知；恢复必须有法务批准和新证据。

发布记录至少保存 `<Country Code>`、`<Release Version>`、`<License Snapshot>`、`<Data Review Date>`、`<Local Owner>` 和 `<Rollback Ticket>`。真实政府编号、个人地址和案件信息只写入受控系统。

### 6.3 国家场景回归表

| 场景 | 预期结果 | 必须留档 |
| --- | --- | --- |
| ID PSE/IGRS 未完成 | 不发布或阻断高风险游戏/交易，升级当地责任人 | 登记判断、分级和阻断 |
| VN 许可过期 | 停止越南新购/分发并启动本地通知与退款 | G1-G4 状态、回退日志 |
| SG 诈骗/儿童风险 | 加强举报、年龄和支付安全控制 | IMDA/PDPA/MAS 评估 |
| 监管下架通知 | 先停止新购，再处理存量支持、退款和数据请求 | 通知、时间线、申诉 |
| 年龄供应商不可用 | 采用严格默认，不能直接开放成人/抽卡 | 状态机、错误和恢复 |

法规、平台或主管机关页面变化时，更新国家矩阵、版本和责任人再调整开关。不要把一个国家的执法新闻写成整个东南亚的统一结论。

官方入口：[Komdigi Indonesia](https://www.komdigi.go.id/) · [IGRS](https://igrs.id/) · [Vietnam MIC](https://mic.gov.vn/) · [Singapore IMDA](https://www.imda.gov.sg/) · [MAS](https://www.mas.gov.sg/) · [Google Play 国家分发](https://support.google.com/googleplay/android-developer/answer/11950272?hl=zh-CN)。本页不构成任何东南亚国家的法律意见。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

- `source_url_google`: [Google Play Country Distribution](https://support.google.com/googleplay/android-developer/answer/11950272?hl=zh-CN)
- `source_url_apple`: [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

</details>
<!-- kb-audit-end -->
