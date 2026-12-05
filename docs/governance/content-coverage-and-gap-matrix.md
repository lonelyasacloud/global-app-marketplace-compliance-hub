# Content Coverage and Gap Matrix / 内容覆盖与缺口矩阵

语言版本：[English](content-coverage-and-gap-matrix.en-US.md) · [简体中文](content-coverage-and-gap-matrix.zh-CN.md)。本文件保留双语矩阵兼容入口。

**基线日期：** 2026-12-05
**设计基线提交：** `38e8810`（升级前）
**当前工作区核验：** 2026-12-05
**覆盖口径：** 本矩阵描述仓库当前是否有独立专题、当前证据边界和下一步动作；“有页面”不等于“覆盖完整”或“当前政策已重新核验”。

## 1. 读法与优先级

| 优先级 | 定义 | 处理要求 |
| --- | --- | --- |
| P0 | 影响内容可信度、来源可追溯性或合并安全 | 先于新增政策专题完成；应进入 CI 或维护流程 |
| P1 | 高风险平台义务、支付/隐私/权限、区域发布要求 | 下一轮内容建设优先；必须有官方来源和复核日期 |
| P2 | 广度、导航、历史和便利性增强 | 在 P0/P1 稳定后推进 |

## 2. 当前规模概览

| 维度 | 当前状态 | 依据 |
| --- | --- | --- |
| 本地化页面总量 | 132 对英文/中文页面（128 对专题 + 4 对内部设计/计划记录） | `python3 scripts/validate_kb.py` 和 coverage report |
| Apple | 23 对页面 | `docs/apple-app-store/` 页面 front matter |
| Google Play | 89 对页面 | `docs/google-play/` 页面 front matter |
| Shared/运营 | 16 对页面（14 对 shared + 2 对 operations，含 4 对内部记录） | shared、root、governance、operations、superpowers localized pages |
| Current | 119 对页面 | 页面 `status` 统计 |
| Partial | 12 对页面 | 页面 `status: partial` 统计 |
| Historical | 1 对页面 | 页面 `status: historical` 统计 |
| 独立地区专题 | 中国大陆 Apple、EU、US、Brazil 地图共 4 对；Apple 条款索引另计 | `docs/regions/` 和 `docs/apple-app-store/regional/` |
| 计划地区 | EU、美国、巴西已建立 partial 双语地图；仍需按业务补法规专题 | `docs/regions/` |

## 3. 平台与主题矩阵

| ID | 平台/领域 | 当前覆盖 | 证据边界 | 缺口或风险 | 下一步 | 优先级 | 责任角色 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| APPLE-CORE | Apple App Review 核心规则 | 有双语指南摘要、审核准备、上架清单、审核流程 | 主要来自 2026-11-10 Apple 快照；摘要不是 Apple 原文 | 快照后需要持续复核 | 维护摘要与高风险专题互链 | P1 | platform-apple |
| APPLE-PRIVACY-MANIFEST | Privacy Manifest | 已有独立双语专题 | 2026-12-05 对照实时官方文档；仍不是 schema 全文 | SDK 清单、最终归档和第三方供应商证据需按项目维护 | 按 SDK 变更和 Apple 公告触发复核 | P1 | privacy + platform-apple |
| APPLE-REQUIRED-REASON | Required Reason API | 已有独立双语专题 | 实时文档核查；API/理由清单可能继续变化 | 依赖扫描、理由映射和最终 manifest 仍需工程证据 | 每次 SDK/系统升级重新检查 | P1 | platform-apple + engineering |
| APPLE-APP-PRIVACY | App Privacy Details | 已有独立双语专题 | 实时页面核查；摘要不替代 App Store Connect 问卷 | 数据流、SDK、隐私政策和商店答案仍需逐 App 映射 | 建立数据流→申报的项目模板 | P1 | privacy |
| APPLE-ATT | App Tracking Transparency | 已有独立双语专题 | 实时用户隐私页核查；欧盟行为按系统/店面限定 | 同意、拒绝、撤回、地区和广告 SDK 需实测 | 维护系统/地区测试矩阵 | P1 | privacy + platform-apple |
| APPLE-PAYMENTS | IAP、订阅、外部购买 | 已拆为 3 对专题 | 付款资格、entitlement、店面和协议仍有范围条件 | 购买、恢复、退款、状态和地区证据需逐 App 维护 | 以协议/entitlement 变更触发复核 | P1 | platform-apple + payments |
| APPLE-ACCOUNT-KIDS | 账户删除、儿童与 UGC | 已有账户删除、儿童/UGC、年龄分级专题 | 平台摘要不替代儿童法律和产品事实分析 | 删除、审核、年龄限制和 SDK 证据需项目化 | 连接共享控制矩阵和发布证据包 | P1 | privacy + platform-apple |
| APPLE-REGIONAL | Apple 区域条款与店面差异 | 有中国大陆、EU、US、Brazil 地区地图和 Apple 条款索引 | 页面是 partial 入口地图，不是地区法律全集 | 具体资格、协议、税费、许可和店面状态仍需逐地区复核 | 按业务地区补充法规专题 | P1 | regional + platform-apple |
| GOOGLE-POLICY | Google Play 基础政策 | 有广泛双语专题和 Developer Program Policy | 主要基于 2026-10-24 快照；部分专题未重开线上页面 | 来源内容变化无法自动发现 | 建立来源 ID、健康检查和复核队列 | P0/P1 | platform-google |
| GOOGLE-DATA-SAFETY | Data Safety 与 User Data | 有 baseline、表单、User Data 和相关页面 | 表单页面标记 `partial`；登录后 Console、技术后代和部分语言页面有访问边界 | 申报字段、SDK、后端数据流和证据仍需人工映射 | 生成 App 数据流映射模板；保持表单与政策分层 | P1 | privacy + platform-google |
| GOOGLE-PERMISSIONS | 敏感权限、短信、通话、联系人、位置 | 有多个权限和政策专题 | 未来日期与当前政策已部分分开；部分中文页面和后代访问受限 | 权限资格、声明、测试证据和 2027 变化需要统一索引 | 将权限能力、来源、截止日期纳入结构化目录 | P1 | platform-google + engineering |
| GOOGLE-PAYMENTS | Payments、订阅、Billing、地区计划 | 有付款与订阅专题 | EEA、印度、外部内容链接和 Billing 实现存在不同层级和语言边界 | 运营计划、API 实现和规范性要求容易混淆 | 按规范、操作、实现、地区计划拆分来源 ID | P1 | payments + platform-google |
| GOOGLE-RELEASE | 测试、审核、发布、Console | 有发布流程、审核准备、发布准备和 Console 页面 | 登录后页面不能公开验证；部分流程依赖当前 Console | 缺少版本、轨道、证据和拒审记录的可复用模板 | 将发布证据包和拒审流程与版本 ID 对接 | P1 | operations + release |
| GOOGLE-ENFORCEMENT | 执行、申诉、EEA mediation | 有执行与申诉专题 | 申诉流程不能替代协议和 Developer Program Policy；个案状态仍需 Console 验证 | 缺少拒审通知、版本、环境和响应证据的结构化记录 | 增加拒审/申诉证据模板，不保存私密通知正文 | P1 | operations + legal/privacy |
| GOOGLE-REGIONAL | Google Play 地区和专项计划 | EU、US、Brazil 地图链接到 EEA、美国外部内容和儿童安全专题 | 地区页面仍是 partial 入口，账户资格和 Console 状态不能公开验证 | 容易把单地区计划泛化为全球规则 | 继续用地区地图、来源台账和专题证据维护 | P1 | regional + platform-google |
| SHARED-PRIVACY | 跨平台隐私与数据保护 | 有隐私基线 | Shared 页面是控制目标，不等同于 Apple/Google 具体义务 | 缺少从数据流到平台表单/商店申报的映射 | 增加控制目标→平台证据的映射表 | P1 | privacy |
| SHARED-ACCOUNT | 账户创建、删除和数据删除 | Google 和 Apple 都有独立账户删除专题 | 平台删除语义、保留例外和订阅处理仍不同 | 不同平台证据和用户流程需要统一复核 | 建立跨平台账户生命周期模板，链接平台专题 | P1 | privacy + operations |
| SHARED-UGC | UGC、审核、举报、屏蔽 | Google 有独立 UGC，Apple 主要在指南摘要 | UGC 规则按平台、年龄、AI、地区分散 | 缺少统一控制目标和平台差异表 | 先做共享控制矩阵，再保留平台独立义务 | P2 | privacy + trust-safety |
| SHARED-SDK | 第三方 SDK、供应链和数据透明度 | Google 有 SDK requirements，Apple 有清单级提醒 | 两个平台的 SDK 清单、隐私声明和商店申报尚未汇总 | SDK 变更可能影响多个页面和发布门禁 | 引入 SDK 证据记录模板和来源关联 | P1 | engineering + privacy |

## 4. 地区覆盖矩阵

| 地区 | 当前状态 | 已有内容 | 主要缺口 | 计划动作 | 优先级 |
| --- | --- | --- | --- | --- | --- |
| 中国大陆 | Partial / Apple 店面聚焦 | ICP 备案、App Store Connect 合规状态、社区个案边界 | Google Play、中国监管横向专题和更多 App 类别仍分散 | 保持 Apple 官方要求与社区记录分离；根据业务再补平台/法规专题 | P1 |
| 欧盟 | Partial | [EU 双语地图](../regions/eu/app-marketplace-release.zh-CN.md)、Apple EU、Google EEA 专题 | 成员国法律、账户资格、协议/费用和 Console 状态仍需逐项核对 | 按具体业务补法规和平台计划明细 | P1 |
| 美国 | Partial | [US 双语地图](../regions/us/app-marketplace-release.zh-CN.md)、Google 外部内容链接、Apple 美国店面指南 | 联邦/州法律、计划资格、报告与费用仍需逐 App 核对 | 按付款、下载和州级触发条件拆分 | P1 |
| 巴西 | Partial | [Brazil 双语地图](../regions/brazil/app-marketplace-release.zh-CN.md)、ANPD ECA Digital、平台儿童安全入口 | 产品适用性、年龄保障、葡萄牙语通知和实施规则仍需法律复核 | 按儿童、隐私、年龄和平台控制扩展 | P2 |

## 5. 维护与工程缺口矩阵

| 缺口 | 当前表现 | 目标状态 | 验收证据 | 优先级 |
| --- | --- | --- | --- | --- |
| 双语元数据漂移 | 校验主要按文件 stem 配对 | 比较 `id`、平台、权威级别、状态和语言 | 故意破坏 fixture 能稳定失败 | P0 |
| 日期语义错误 | 没有完整日期和顺序校验 | ISO 日期、复核顺序、未来状态和过期队列可验证 | `unittest` + coverage report | P0 |
| 来源身份不稳定 | 页面已统一补 `source_url`，来源家族仍由人类台账维护 | 高风险页有来源 URL、日期、覆盖状态和 owner；独立 source-ID 目录后续再引入 | coverage report + `data/sources/source-registry.md` | P0 |
| 内部链接风险 | MkDocs strict 负责部分构建链接 | 本地链接、锚点和语言链接单独检查 | `scripts/check_links.py` | P0 |
| 外部来源时效 | 快照和人工核查日期分散 | 定期生成来源健康报告，不自动改文 | `source-health` artifact | P0 |
| 覆盖率不可量化 | 主要靠 README 和人工阅读 | 按平台、地区、状态、风险和负责人生成报告 | `coverage-report.json` / Markdown | P0 |
| 复核责任不明确 | 旧页面已补角色级 owner，具体团队仍需认领 | 高风险页面有角色 owner 和触发条件 | coverage report owner 统计 + PR checklist | P1 |
| CI 版本漂移 | 一个工作流使用 `3.x` | 校验和站点统一 Python 3.12，依赖升级可审计 | 工作流配置和构建日志 | P1 |
| 贡献流程不完整 | 已加入 CODEOWNERS 和 PR checklist；具体个人 owner 仍可细化 | 责任、来源、双语和边界检查可重复 | `.github/CODEOWNERS` + PR template | P1 |
| 产品层缺失 | 只有静态文档站 | 未来可从稳定 ID 读取结构化内容 | 不要求本阶段实现 UI/API | P2 |

## 6. 下一轮执行顺序

1. P0：元数据、日期、来源 URL、内部链接和报告生成器（已落地，持续迁移旧页面）。
2. P1：Apple 隐私/支付/安全专题和 Google 高风险页面的复核队列（专题已落地，证据按项目补齐）。
3. P1：EU、美国、中国、巴西的区域地图与适用性矩阵（地图已落地，法规专题继续按业务扩展）。
4. P1：CI 版本、CODEOWNERS、PR 模板和来源健康工作流（已落地）。
5. P2：面向未来工作台的稳定 ID、API 读取边界和交互式筛选（暂不进入本轮）。

矩阵中的“有页面”只代表有可链接的仓库内容；发布决策仍必须重新核对当前 Apple、Google、监管机构或法律来源。

