---
id: regions.us.state-age-assurance-and-apis
platform: regional
language: zh-CN
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-02-06
regions: [US, BR, global]
topics: [regional, us, age-assurance, declared-age-range, play-age-signals, texas, utah, louisiana, california]
source_url: https://developer.android.com/google/play/age-signals/overview
source_url_en: https://developer.apple.com/documentation/declaredagerange
coverage_status: comparison-matrix
risk: high
owner: regional
---

# 美国州级年龄保障与双端 Age Signal API 对照

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](state-age-assurance-and-apis.en-US.md) · 📍 **导航：** [地区合规地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `regulatory`（法规与监管来源） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-02-06` · **官方入口：** [主来源](https://developer.android.com/google/play/age-signals/overview) · [英文原文](https://developer.apple.com/documentation/declaredagerange)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 司法辖区范围与监管边界

本页覆盖美国州级应用商店年龄保障、儿童/青少年功能、成人内容和 Apple `DeclaredAgeRange` / Google Play Age Signals API 的工程交叉点，也记录其与巴西 ECA Digital 的全球化交集。年龄信号不是身份认证、广告标签或用户画像接口。

| 证据层 | 必须回答的问题 | 不可作出的推断 |
| --- | --- | --- |
| 成文法 | 哪个州、哪个服务类型、哪个用户年龄、何时生效 | 不能把法案标题当作已生效的统一全国规则 |
| 法院/执法 | 是否存在初步禁令、上诉、暂缓、执法声明或待决案件 | 不能把新闻报道或旧律师备忘录当作当前结论 |
| 平台/API | 当前店面、账号、API 版本、Console 声明和通知要求是什么 | 不能把获得 API 访问当作法律合规证明 |
| 产品事实 | 年龄敏感功能、数据流、广告、聊天、购买和家长控制如何运行 | 不能用一个全局 `adult=true` 标志代替州级判断 |

### 2026-12-26 定向复核：Apple 地区 API 与账户更新（12 月 23 日公告）

本节仅复核 [Apple 新闻](https://developer.apple.com/news/age-assurance-frameworks-and-updates) 与 [年龄保障支持页](https://developer.apple.com/support/age-assurance/)，不是整个美国法规表的再核验。

- **加州**：2027-01-01 起，未满 18 岁的新 Apple Accounts 需家长或监护人确认年龄。该日起创建的新账户，在开发者请求时可自动提供年龄类别；支持 iOS/iPadOS/macOS 27.3+。不推断存量账号或所有 App 的提交截止。年龄类别不是实际生日。
- **阿拉巴马州**：Apple 指出 HB161 以 2027-01-01 为法定日期，但规则制定尚未完成，因此 Apple 暂缓自家合规方案。法定日期与平台上线必须独立判断；未公告新的平台日期。
- **印度尼西亚、阿联酋**：Apple 预告账户年龄保障要求即将适用，未给具体月份或日；仅观察正式地区账号规则及范围。两国各自的法定义务须单独核验。
- 使用支持页的 eligibility、系统版本及 Sandbox 测试指引；开发者承担适用年龄门控责任，Apple 明确本次未变更 App Review 流程。

## 2. 2026–2027 美国州级年龄保障与诉讼动态表

下表只提供发布规划入口。对法院禁令、上诉和执行姿态采用客观状态描述；每次发版都要打开州政府/法院记录、外部律师意见和 App Store / Play Console 当前页面确认。

| 州 / 法案 | 法定触发与工程关注点 | 诉讼 / 执行边界 | Go / No-Go 证据 |
| --- | --- | --- | --- |
| Texas `SB 2420` | 年龄保障、应用商店/平台责任和未成年人功能按法条生效窗口评估 | 记录初步禁令、上诉或执行暂停的法院文书；不要用“通过”/“被推翻”二元标签 | 州用户识别、年龄分支、家长控制、版本记录 |
| Utah `SB 142` | 核对应用商店年龄信号、家长批准、未成年人访问与数据最小化要求 | 记录法院挑战、暂缓和州机构最新说明，单独标记法律与平台状态 | Utah 店面测试、家长撤回、删除和申诉证据 |
| Louisiana `HB 570` | 按年龄敏感内容、州居民、验证方式和生效窗口建立门控 | 诉讼或执行姿态可能改变实际排期；由法务确认生效与救济范围 | 州级策略、年龄信号处理、留存上限 |
| California `AB 1043` | Digital Age Assurance Act 的 operative date 为 **2027-01-01**；提前完成年龄信号、儿童体验和供应商评估 | 把法定日期、法院变化和平台 API 发布状态分开；不要提前宣称全国生效 | 2027-01-01 发布分支、数据流评审、Console 记录 |
| Brazil `ECA Digital` 交集 | 巴西儿童/青少年保护与年龄保障可能使用相似的最小化和平台信号设计 | 巴西法定指南和执法姿态另行核对，不把美国州法外推到巴西 | [巴西地区地图](../brazil/app-marketplace-release.zh-CN.md)、葡萄牙语通知、年龄/家长测试 |

## 3. Apple App Store ↔ Google Play Age Signal API 对照矩阵

| 控制点 | Apple `DeclaredAgeRange` | Google Play Age Signals API | 工程合同 |
| --- | --- | --- | --- |
| 能力 | `com.apple.developer.declared-age-range` entitlement；`AgeRangeService` / `DeclaredAgeRangeAction` 请求用户年龄范围 | `com.google.android.play:age-signals`；默认 `0–12 / 13–15 / 16–17 / 18+`，可在 Console 配置最多 3 个最低年龄阈值 | 仅按年龄适配内容/功能和法律门控使用 |
| 数据来源 | 年龄由用户、家长或监护人声明，可能由 Apple 以付款方式/政府证件等方式确认 | Play 根据账号、地区与平台流程返回适龄信号；应用需遵守 API ToS 与 User Data policy | 只保存完成门控所需的派生状态 |
| 防伪与家长 | 家庭共享中家长/家庭组织者可决定始终分享、每次询问或不分享 | 用 `Play Integrity API` 配合反篡改/请求完整性；处理家长批准撤回 | 撤回立即降低功能权限并记录版本/时间 |
| 重大变化 | 使用 `SignificantUpdateAction` / 重大变化流程重新说明年龄相关权限 | 当数据实践或未成年人安全控制有重大变化，按 Console Significant Change 通知流程处理 | 变更评估、通知、重新同意和回滚 |
| 失败回退 | 无信号、拒绝或状态不确定时走更严格的内容/购买/聊天限制 | API 错误、不可用、年龄阈值未满足时不得默认放行成人功能 | 可解释的阻断、申诉和客服路径 |

官方开发者入口：[Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange) · [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview) · [Google Play 儿童/年龄限制](../../google-play/age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)。版本、地域和测试资格以官方实时文档为准。

## 4. 年龄保障、内容分级与隐私红线

### 4.1 生命周期状态机

建议至少实现 `unknown`、`child`、`teen`、`adult`、`parent-approved`、`revoked` 和 `expired`。在 App 启动、敏感功能入口、聊天/直播、购买、成人内容、外链和家长设置变化时重新读取适用信号；不要只在首次安装读取一次。

### 4.2 禁止重新利用年龄信号

- Apple / Google 平台年龄响应不得用于广告、营销、用户画像、分析、推荐排序或向第三方出售。
- 不要把原始年龄范围、家长批准响应、设备标识和账号 ID 合并成可逆的年龄档案；只保留门控所需的最小布尔/版本结果。
- 年龄信号拒绝、撤回、过期和 API 错误都应触发更严格的安全默认；不能通过客服、深链或远程配置绕过。
- 日志只记录 `<Age Gate Version>`、门控结果、时间和必要申诉引用，不记录真实身份证件、付款信息或完整 API payload。

## 5. 店面隔离与技术架构陷阱

1. 不要把 Texas、Utah、Louisiana、California 或 Brazil 的州/国家开关合并成一个全球 `isMinor` 值；服务端按用户州、店面、API 资格、法定日期和当前法院/平台状态计算。
2. Apple entitlement、Google Maven 依赖、Play Console 自定义阈值和后端年龄状态要版本化；升级 API 不得静默改变成人内容、聊天、购买或外链权限。
3. 先做年龄门控再初始化广告、画像、分析和推荐 SDK；年龄信号结果不得作为广告请求参数或分析维度。
4. 家长撤回、重大变更、删除请求和供应商故障要有回滚/降级路径；不要依赖单一平台回调来证明另一端已更新。
5. 美国法律、平台政策、诉讼和 Console 状态变化时，更新法务记录、数据保护评估、测试矩阵和发布门禁，不在读者文档写确定性的诉讼结论。

## 6. 发布前 Go / No-Go 证据清单与官方入口

- [ ] 逐州核对法定文本、生效日、法院禁令/上诉/执法姿态，并记录核查日期与责任律师。
- [ ] Apple entitlement、Google Age Signals 访问、Play Integrity、Console 阈值和 Significant Change 流程已验证。
- [ ] `unknown/child/teen/adult/parent-approved/revoked` 在启动、敏感功能、购买、聊天、外链和删除场景通过测试。
- [ ] 年龄信号未进入广告、营销、分析、画像或第三方数据流；原始载荷最小化、短期化并可删除。
- [ ] 加州 AB 1043 `2027-01-01` 分支、巴西 ECA Digital 交叉影响和区域回退已纳入排期。
- [ ] 使用[审核备注与演示包模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md)，只在真实系统填入 `<App Name>`、`<Team Contact>` 等合成占位符。

### 6.1 年龄信号证据包字段

| 证据包 | 最小字段 | 复核人 |
| --- | --- | --- |
| 法律状态 | 州、法案、核查日期、生效文本、法院/上诉记录、律师负责人 | US legal |
| Apple API | entitlement、请求阈值、家庭共享分支、重大变化文案、失败回退 | platform-apple |
| Google API | Maven 版本、Console 阈值、Play Integrity、撤回通知、错误码 | platform-google |
| 隐私与产品 | 年龄状态、广告/分析初始化顺序、原始载荷删除、申诉与数据主体请求 | privacy + trust-safety |

### 6.2 故障与重大变化演练

模拟 API 不可用、用户拒绝、家长撤回、阈值变化、重大功能更新、州法日期变化、供应商泄露和删除请求。系统必须降级到更严格的内容/聊天/购买/外链限制，并能重建不含原始年龄载荷的审计记录。

发布记录至少保存 `<State Policy Snapshot>`、`<API Version>`、`<Age Gate Version>`、`<Console Change Date>`、`<Data Retention Decision>` 和 `<Rollback Ticket>`。法院案件号、真实身份证件和用户年龄数据不能进入知识库。

### 6.3 关键场景回归表

| 场景 | 预期结果 | 必须留档 |
| --- | --- | --- |
| 无年龄信号 | `unknown` 采用严格内容、聊天、购买和外链策略 | API 错误、状态和版本 |
| 家长撤回 | 立即移除需批准的功能并触发通知 | 撤回事件、通知和回滚 |
| 重大功能更新 | 评估数据/安全变化，提交 Significant Change 流程 | 变更评估、Console 记录 |
| 州法日期变化 | 只更新适用州分支，不改全球用户 | 法条、日期、发布审批 |
| 广告 SDK 初始化 | 年龄门控先完成，广告/分析不读取年龄结果 | 初始化顺序和网络证据 |

法规或平台文档变化时，先核对法院与 Console 状态，再更新策略。不要把某一州的临时救济、某一 API 版本或某一测试账号结果写成全国性结论。

官方入口：[Apple Age Assurance Q&A](https://developer.apple.com/support/age-assurance/) · [Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange) · [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview) · [California Legislature](https://leginfo.legislature.ca.gov/) · [Texas Legislature](https://capitol.texas.gov/) · [巴西地区地图](../brazil/app-marketplace-release.zh-CN.md)。本页不构成法律意见。

<!-- kb-audit-start -->
<details>
<summary>📋 查看来源快照、批次说明与附加元数据（点击展开）</summary>

- `source_url_google`: [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview)
- `source_url_apple`: [Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange)

</details>
<!-- kb-audit-end -->
