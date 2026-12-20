# Apple App Store / Google Play 平台路由

## 平台判定

先按请求和材料判断：

- Apple-only：结论只写 Apple 适用事实。
- Google-Play-only：结论只写 Google Play 适用事实。
- 双端对照：分别写 Apple 与 Google Play，再单独写有来源支持的共性控制。
- 平台未明：如果平台选择会改变结论，标为“待确认”。

共享产品、共享 SDK、共享后端或共享商业化流程不能自动推出共享政策义务。

## 官方来源入口

### Apple App Store

- Developer News：<https://developer.apple.com/news/>
- App Review Guidelines：<https://developer.apple.com/app-store/review/guidelines/>
- App Store Connect Help：<https://developer.apple.com/help/app-store-connect/>
- Developer Agreements and Terms：<https://developer.apple.com/support/terms/>

### Google Play

- Developer Policy Center：<https://play.google.com/developer-content-policy/>
- Developer Program Policy：<https://support.google.com/googleplay/android-developer/answer/18977446>
- Prepare your app for review / App content：<https://support.google.com/googleplay/android-developer/answer/9859455>
- Play Console Requirements：<https://support.google.com/googleplay/android-developer/answer/10788890>
- Developer Distribution Agreement：<https://play.google.com/about/developer-distribution-agreement/>
- Android distribution guidance：<https://developer.android.com/distribute>

链接是来源入口，不是对当前政策内容的替代。使用时必须打开并核对当前页面、相关章节、适用范围和日期。

## 双端对照字段

每个影响项至少记录：

| 字段 | 说明 |
| --- | --- |
| 平台 | Apple App Store / Google Play / 内部共性控制 |
| 规则域 | 隐私、账号删除、年龄/儿童、UGC、支付、权限、SDK、元数据、审核访问等 |
| 官方事实 | 来源直接支持的内容 |
| 平台差异 | 不能互相套用的条件、声明或控制台字段 |
| 内部动作 | 产品、代码、后台、QA、运营或法务动作 |
| 最小证据 | 能证明动作完成的截图、配置、测试或记录 |
| 截止/状态 | 生效、执行、宽限期或待确认 |
| 来源 | [S1]、[S2] 等 |

## 常见共享控制

可以作为内部共性控制，但仍要分别核对平台来源：

- 隐私政策与数据收集/共享披露
- 账号创建、登录和删除路径
- UGC/社交关系/举报和未成年人安全
- 年龄分级、目标年龄、内容分级和地区差异
- 订阅、支付、外部链接和退款/取消路径
- 第三方 SDK、广告、分析和动态内容
- 审核账号、演示数据、截图、商店元数据和版本一致性

## 证据边界

- “双端都要做”必须有两个官方来源，或明确标为内部共性控制。
- “Google Play 需要填写某声明”不能转写成 Apple 的审核要求。
- “Apple 允许某能力”不能转写成 Google Play 的资格或豁免。
- 同一事实若存在地区、账户或版本条件，矩阵中必须保留这些条件。
