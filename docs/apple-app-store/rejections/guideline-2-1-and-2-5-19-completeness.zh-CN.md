---
id: apple.rejections.completeness-and-hidden-features
platform: apple
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-2-1, guideline-2-5-19, completeness, demo-account]
source_url: https://developer.apple.com/app-store/review/guidelines/#performance
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 2.1 与 2.5.19：完整性、审核访问与隐藏功能排障

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](guideline-2-1-and-2-5-19-completeness.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#performance)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!TIP]
> **实战分流：** 涉及远程开关、A/B 实验或审核员看到的功能差异时，参阅[隐藏功能与 A/B 治理实战手册样章](../../operations/field-playbooks/apple-oct-2026-ab-governance-playbook.zh-CN.md)，并在[商店合规日历](../../operations/deadlines/README.zh-CN.md)记录发布门禁与复核节点。

> [!NOTE]
> 本页是 `operational` 排障摘要，不是 Apple 指南原文。审核员的当前反馈、Resolution Center 和英文官方指南优先。

## 先区分三种 2.1

同一个 `Guideline 2.1` 可能对应完全不同的根因。不要看到 2.1 就立即上传新包。

| 面向 | 常见表现 | 首要验证 |
| --- | --- | --- |
| A. 真实运行失败 | 启动崩溃、空白页、IPv6-only 网络失败、美国审核网络超时 | 干净安装、Release 构建、非中国 IP、无代理设备复现 |
| B. 审核访问不完整 | OTP 锁定、要求地区手机号、空 feed、角色权限不足、IAP 未配置或未随 binary 提交 | 审核备注、演示账号、后端种子数据和提交对象 |
| C. 功能不完整或隐藏 | `Information Needed`、2.3.1/2.5.2 质疑隐藏开关、未展示的地区/设备功能 | 首次启动路径、远程配置、feature flag 和审核视频 |

## A：真实启动与网络失败

用真实的 App Store 安装包而不是 Debug 包验证。记录设备型号、系统版本、语言、店面、网络类型和构建号。

至少做一次 IPv6-only 网络测试；不要只在公司 Wi-Fi 或中国本地代理下测试。

启动崩溃要保留符号化日志、崩溃时间和最后一个用户动作。空白页要区分前端渲染失败、认证循环、后端超时和地区服务未配置。

如果功能依赖区域服务或硬件，必须提供审核员可访问的替代路径，而不是要求审核员联系开发者临时开权限。

## B：Reviewer Access 不完整

审核账号必须能在不依赖真实手机号、短信 OTP、企业 VPN、地区白名单或人工邀请的情况下完成核心流程。

在 App Store Connect 的 Review Notes 中写清：账号、密码、入口、角色、测试数据、订阅/IAP 路径、硬件替代方案和限制说明。

不要把一次性验证码、个人手机号或真实客户资料写入公共文档。交接给审核员的敏感资料只放在受控提交字段。

### 空 feed 与角色问题

- 预置不含真实个人信息的样例数据。
- 为不同角色分别提供账号，并说明预期权限。
- 首次登录后不要让审核员等待人工审核或异步邀请。
- 退出登录、重装和重新登录后仍应能走核心路径。

### IAP 与提交对象

如果审核意见涉及未配置商品、购买失败或恢复购买失败，确认相关 IAP 商品与 App version 一起提交，Sandbox 环境可以完成购买和恢复。

参考[审核材料、提交对象与时间](../review-workflow/review-workflow.zh-CN.md)和[应用内购买](../payments/in-app-purchase.zh-CN.md)。

## C：Information Needed 与隐藏功能疑虑

`Guideline 2.1 - Information Needed` 往往意味着审核员找不到入口、没有足够数据，或看到的行为与商店描述不一致。

审阅以下高风险点：

1. 首次启动是否必须完成地区、手机号或邀请，导致审核员永远进不去。
2. 远程配置是否按国家、IP、设备或账号隐藏菜单。
3. 商店描述是否承诺未出现在提交构建中的功能。
4. Debug 菜单、隐藏手势或开关是否让审核员怀疑存在未申报功能。
5. 2.3.1 元数据和 2.5.2 私有/隐藏能力边界是否被远程开关绕过。

不要为了“给审核员看”而做地区伪装。应提供公开可复现的演示路径并在 Review Notes 中说明条件。

## 硬件、IoT 与地区服务视频清单

Apple 要求需要硬件或特殊环境时提供可验证的演示材料；执行前重新核对[完整审核材料官方帮助](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)。

- [ ] 视频展示真实提交 binary 的版本号和启动路径。
- [ ] 从登录到核心功能逐步展示，不只展示静态截图。
- [ ] 清楚展示设备配对、蓝牙/局域网发现、传感器反馈和失败恢复。
- [ ] 说明审核员如何得到硬件，或给出无需硬件的等价模拟路径。
- [ ] 展示地区服务的进入条件、可用国家和 fallback 状态。
- [ ] 不展示真实客户姓名、手机号、地址、订单或私有工单。
- [ ] 视频链接无需开发者临时批准，且在提交审核期间仍有效。

## 先复现再选择回复方式

禁止在没有复现的情况下与审核员争论“我的设备没问题”。先用干净安装、非中国 IP、Release 构建和真实审核账号做一次记录。

| 证据结果 | 优先路径 | 需要附上的内容 |
| --- | --- | --- |
| 能稳定复现崩溃或空白页 | New Binary | 修复说明、崩溃/网络验证、构建号和回归矩阵 |
| 只是入口或账号说明不足 | Resolution Center reply | 明确路径、账号、样例数据和限制说明 |
| 依赖硬件/地区服务但可以提供替代演示 | Resolution Center reply，必要时补视频 | 视频、设备步骤、模拟路径和可用地区 |
| 商店资料与 binary 不一致 | 元数据修复或 New Binary | 变更前后对照和真实构建入口 |
| 仍无法确定原因 | 先回复求证，不要猜测性重复提交 | 最小复现、时间戳、设备和日志摘要 |

## 最小复现协议

1. 从 App Store 或 TestFlight 安装 Release 构建。
2. 清除本地数据，使用审核账号登录。
3. 使用非中国 IP 与 IPv6-only 网络各测一次。
4. 按 Review Notes 的顺序走核心路径。
5. 记录首屏、认证、网络、权限、IAP、硬件和退出重试结果。
6. 将事实、猜测和修复分成三段，不把猜测写成 Apple 规则。

## 提交前门禁

- [ ] 没有启动崩溃、死循环、空白页或未处理的网络超时。
- [ ] 账号无 OTP、地区手机号、人工邀请和过期风险。
- [ ] feed、商品、权限和硬件状态都已预置或有替代路径。
- [ ] 远程开关不会按审核员地区隐藏核心功能。
- [ ] 商店文案、Review Notes、视频和 binary 一致。
- [ ] 证据已脱敏，且只把必要信息放入受控审核字段。

## 官方入口与后续复核

- [Apple App Review Guidelines：Performance](https://developer.apple.com/app-store/review/guidelines/#performance)
- [Complete review](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review/)
- [审核流程](../review-workflow/review-workflow.zh-CN.md)
- [社区证据的使用边界](../community-evidence/community-evidence.zh-CN.md)

本页只帮助选择下一步操作；个案通知与当前英文官方页面仍是最终依据。
