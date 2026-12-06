---
id: shared.verticals.vpn-and-health-hardware
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, vpn, vpnservice, healthkit, health-connect, hardware, medical]
source_url: https://developer.apple.com/app-store/review/guidelines/#legal
source_url_google: https://support.google.com/googleplay/android-developer/answer/12504693?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# VPN、网络工具与健康硬件应用双端出海一页通

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](vpn-utility-and-health-hardware.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#legal)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## 1. 类别范围与开发者账号前置条件

本页覆盖消费级/企业 VPN、网络安全工具、健身追踪、远程健康、BLE 戒指/手表/秤和医疗伴侣应用。先拆分 VPN 轨道与健康硬件轨道，再确认账号主体、硬件真实性、医疗许可、隐私责任人和目标店面。

| 前置问题 | Apple App Store | Google Play | Go/No-Go |
| --- | --- | --- | --- |
| VPN 主体 | **Apple Guideline 5.4 硬性要求：VPN App 只能由已加入 Organization（组织）开发者计划的开发者提供**；并明确 `NEVPNManager` 功能和日志责任 | 使用 `VpnService` 的应用需要组织账号及合规服务主体 | 个人账号或广告 SDK 壳不得冒充 VPN 服务；缺少 Apple 组织账号即 No-Go |
| 健康/医疗主体 | HealthKit、医疗建议和硬件测量要有真实产品/责任主体 | Health Apps Declaration、隐私政策和受监管类别可能要求组织账号 | 未完成健康声明与许可评估不得上线 |
| 硬件 | `2.1` 审核要能看到真实设备、配对和关键功能 | BLE、Health Connect 和设备数据权限最小化 | 没有可操作设备或模拟路径不完整即 No-Go |
| 数据责任 | VPN 流量、健康数据和诊疗信息分别列出收集、处理和删除 | Data safety、Health Connect 声明和隐私政策一致 | 不把 VPN/健康数据交给广告或数据经纪商 |

VPN 与健康功能不能共用一个模糊的“安全工具”叙述。商店元数据、权限、SDK、网络端点、硬件视频和实际核心功能必须能互相证明。

## 2. Apple App Store ↔ Google Play 双端控制矩阵

| 控制维度 | Apple App Store | Google Play | 证据 |
| --- | --- | --- | --- |
| VPN 核心功能 | 使用官方 `NEVPNManager`/Network Extension API，先披露数据收集和日志 | `VpnService` 仅用于 VPN 是核心用户功能的应用 | 架构图、API、功能入口 |
| VPN 账号 | **5.4 组织账号硬门槛：不得用 Individual 账号提供 VPN**；服务主体、隐私责任和分发账号一致 | `VpnService` 组织账号要求、验证和政策声明 | Organization 账号、主体与资格材料 |
| VPN 流量 | 说明路由范围、端点、加密、日志和第三方共享 | Prominent Disclosure、Data safety、隧道加密和最小范围 | 流量矩阵、披露录屏 |
| VPN 广告/拦截 | 不卖或滥用流量、DNS、广告数据 | 禁止广告欺诈、代理 SDK 变现、篡改广告或媒体流 | SDK 清单、网络测试 |
| HealthKit | `5.1.3` 健康数据不得用于广告、营销或数据经纪 | 对应 Health Connect 数据类型和用途必须明确 | HealthKit/Connect 申报 |
| 医疗准确性 | `1.4.1` 不得用手机传感器虚称血压、血氧、血糖或体温 | Health Apps 规则、医疗声明和风险说明一致 | 计量验证、引用、免责声明 |
| BLE 硬件 | `2.1` 视频展示真机、配对、传感器和核心操作 | BLE/健康权限按最小数据类型申请 | 未剪辑视频、设备型号 |
| 账号和删除 | 删除健康资料、设备关联和 VPN 账号，区分法定保留 | 外部删除页、Data safety、保留期一致 | 删除结果、保留表 |
| 权限请求 | 相机、蓝牙、位置、HealthKit、麦克风按用户动作请求 | Health Connect、附近设备、VPN 权限和醒目披露顺序一致 | 权限路径、录屏 |
| 区域合法性 | VPN、远程医疗和医疗器械功能按店面法律评估 | 受监管健康类别和 VPN 计划逐店面确认 | 地区矩阵、阻断配置 |

## 3. 商业化、订阅与设备服务架构

### VPN 轨道

- VPN 订阅、带宽、节点、设备数和高级网络功能是数字服务，默认使用 IAP 与 Play Billing。
- 不能把广告拦截、代理 SDK、流量转售或第三方数据交易包装成 VPN 核心功能。
- 付费墙显示实际账单金额、周期、试用转付费、取消、EULA/隐私政策和恢复购买。
- 连接前必须完成醒目披露；用户点击连接前不启动隧道、不发送第一批流量。

### 健康硬件轨道

- 硬件购买、线下检测和面对面服务按实体/线下规则评估；数字报告、云端分析和会员功能单独评估商店计费。
- 设备配对、同步、历史报告和导出功能要区分免费核心能力与付费数字权益。
- 不以订阅付款替代医疗建议、诊断或法规认证；不承诺“医学级”结果，除非有适用的验证和授权。

严禁审核时使用模拟设备、空数据、临时 VPN 节点或隐藏日志，审核通过后再切换真实流量和健康功能。远程配置必须与审核 build 的安全边界一致。

## 4. 内容安全、年龄、隐私与权限红线

### VPN 与网络安全

- 使用官方 Network Extension/`NEVPNManager`，记录 VPN 配置、端点、加密方式、路由范围和日志策略。
- 在连接前说明是否读取、保留、共享 DNS、流量元数据、设备标识和诊断信息；默认不出售第三方数据。
- 不拦截、篡改或注入其他应用广告、视频流、搜索结果或支付页面；不把 VPN 变成广告欺诈或流量套利工具。
- Prominent Disclosure 必须写出数据类型、用途、共享方、保留期限和“连接/暂不连接”选择。

### 健康、医疗与 BLE

- `5.1.3`：HealthKit/Health Connect 数据不得用于广告、营销、数据经纪、与无关账号画像或未披露的模型训练。
- `1.4.1`：只用 iPhone 相机/传感器不能宣称测量血压、血糖、血氧或体温；需要监管许可、验证依据、来源引用和医疗建议免责声明。
- 对健康设备、BLE 戒指/手表/秤记录型号、校准、测量误差、连接失败和数据删除；不要把 wellness 越界说成诊断。
- `NSBluetoothAlwaysUsageDescription`、位置、相机、HealthKit 和通知文案写明用户动作与收益，使用最小权限和最小数据类型。
- 远程医疗、处方、诊疗建议和紧急场景有独立监管边界；App 不应替代专业医疗服务。

## 5. 地区与店面高风险点

- Google Play `VpnService` 组织账号、VPN 核心功能和 Verified VPN/政策上下文要按当前目标店面核对；不同国家对 VPN/加密服务的合法性可能不同。
- Apple `5.4` 的硬门槛是：VPN App 只能由已加入 Organization（组织）开发者计划的开发者提供；另须分别评估中国大陆等地区的电信、网络、加密、医疗器械和远程诊疗规则，地区禁用应可审计。
- HealthKit/Health Connect 数据跨境、医疗器械许可、健康声明和数据保留可能按 EU、美国、中国大陆、日本、韩国和拉美不同。
- 医疗广告、健康报告、设备电商、订阅价格和免责声明必须本地化；不使用全球“医学级”“保证准确”素材。
- 设备固件、供应商、SDK、VPN 节点或健康数据字段改变时，重新进行权限、隐私、硬件视频和地区审查。

## 6. 提审证据与审核备注清单

- [ ] 使用 [模板库总入口](../../operations/templates/README.zh-CN.md) 和 [提审备注与演示模板](../../operations/templates/review-notes-and-demo-pack.zh-CN.md) 写明 VPN 节点、硬件型号、模拟/真机路径和账号。
- [ ] 用 [醒目披露与权限弹窗模板](../../operations/templates/prominent-disclosure-and-permission-modals.zh-CN.md) 展示连接前 VPN 披露、蓝牙、相机、位置和麦克风文案。
- [ ] 提供未剪辑或轻量剪辑的物理设备视频：开机、配对、用户动作、传感器/同步结果、失败回退和数据删除。
- [ ] 附上 HealthKit/Health Connect 数据类型、最小权限、隐私政策、Health Apps Declaration 和医疗许可/验证引用。
- [ ] 证明 VPN 使用官方 API、**Apple 5.4 Organization 开发者账号（Individual 账号不得提供 VPN）**、加密隧道、流量范围、日志/共享边界和不篡改广告/视频。
- [ ] 录制订阅购买、恢复、取消、VPN 连接前同意、健康数据撤回和账号删除。
- [ ] 为每个地区记录 VPN/医疗合法性、实体责任主体、数据出口、禁用配置和复核人。

### VPN 连接状态机

1. 用户点击连接：显示数据收集、共享、日志和路由范围披露。
2. 用户明确确认：再请求系统 VPN 权限，不预取 DNS 或首包流量。
3. 隧道建立：显示状态、端点、加密和停止按钮。
4. 连接运行：只路由已声明范围，记录异常但不出售流量元数据。
5. 用户断开/删除：停止隧道、清理临时密钥并按保留规则删除记录。

### 健康设备状态机

| 状态 | 必须发生 | 必须阻断 |
| --- | --- | --- |
| 配对 | 显示设备型号、蓝牙用途和失败回退 | 未授权设备读取全部健康数据 |
| 同步 | 请求最小 HealthKit/Health Connect 类型 | 以健康数据换广告画像 |
| 测量 | 展示校准、误差、来源和时间 | 无依据宣称医学诊断 |
| 报告 | 提供导出、删除、免责声明和专业建议边界 | 用订阅解锁“保证准确” |
| 删除 | 解除设备、删除历史或说明法定保留 | 保留未披露的健康画像 |

### 提审包最小组成

- 一段物理设备配对与核心操作视频，以及蓝牙、健康、VPN 和数据删除路径；
- 一张 VPN 端点、路由、加密、日志、共享、连接前同意和断开清理表；
- 一张 HealthKit/Health Connect 数据类型、最小权限、校准、验证、引用和医疗免责声明表；
- 一份店面合法性、组织账号、医疗许可、供应商、SDK 和远程配置变更记录。

### 高风险回归清单

- 用户拒绝连接前，VPN 不建立隧道、不发送 DNS/首包、不读取未声明的流量元数据。
- 切换节点、断线重连、后台恢复和订阅退款不会扩大路由范围或恢复已删除日志。
- 健康权限拒绝、设备解绑、账号删除和数据导出都遵守最小类型和保留规则。
- 固件、SDK、HealthKit/Health Connect 类型和医疗文案改变时，重新验证测量准确性。
- 区域禁用、组织账号失效、医疗许可到期和端点异常都有明确的安全回退。
- VPN、健康、硬件、隐私、医疗和发布负责人在提审包中确认边界。

### 数据字段与供应商复核

- VPN 端点、DNS、流量元数据、HealthKit/Health Connect 类型和 BLE 设备字段建立白名单。
- 第三方 VPN、广告、分析、医疗 SDK 变更时，重新核对网络域名、共享方、训练用途和保留期。
- 客服不得指导用户关闭系统披露、旁路设备配对、导出未授权健康数据或使用未验证测量。
- 设备固件、校准参数、健康报告和订阅权益改变时，重新录制审核路径。
- 远程配置只能缩小功能或安全地降级，不能在审核通过后扩大路由、数据类型或医疗承诺。
- 连接、测量、同步、删除、退款和供应商事件按版本保留，便于店面申诉。

### 版本发布记录

- 发版记录包含 VPN API、节点、健康数据类型、设备固件和医疗声明版本。
- 退款或删除请求不会恢复已撤回的健康权限或隐藏日志。
- 端点或传感器异常必须进入安全降级，而不是继续输出确定性医疗结论。
- 每次恢复服务前由隐私或医疗负责人确认配置已回到声明范围。

若无法证明真实设备、官方 VPN API、健康数据零广告边界或医疗准确性，发布状态为 No-Go。
