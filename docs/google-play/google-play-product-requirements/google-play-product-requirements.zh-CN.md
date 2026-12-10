---
id: google-play.google-play-product-requirements
platform: google-play
language: zh-CN
authority: normative
status: current
kb_checked_at: 2026-12-10
review_due: 2027-02-01
effective_date: 2027-02-15
regions: [global]
topics: [app-quality, android-vitals, memory, dex]
source_url: https://support.google.com/googleplay/android-developer/answer/19029379
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play 产品要求：内存占用与 DEX 优化

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](google-play-product-requirements.en-US.md) · 📍 **导航：** [Google Play 专题地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `normative`（官方强制规则） · **状态：** `current` · **核查日：** `2026-12-10` · **下次复核：** `2027-02-01` · **生效日：** `2027-02-15` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/19029379)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

**公告：2026-12-09。开始执行：2027-02-15。** 这是 Google Play 产品质量要求，不是 Android 17 系统内存限制，也不是隐私权限政策。[查看商店月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)。

## 内存：在 Android vitals 检查生产版本

手机和平板适用；有关指标在 Android 16+ 设备上报告。Google 使用滚动 7 天的每日 P90。不要用单台设备的本地样本代替 Play Console 数据。

- **Anonymous RSS + Swap** 是合计指标。按 App/游戏、设备 RAM 档及进程状态看官方阈值。例如 4 GB 档应用前台 2 GB，游戏前台 2.25 GB。设备广告标称 RAM 可能不同于系统报告的 Total Memory；其余档位及 N/A 以[技术说明](https://support.google.com/googleplay/android-developer/answer/18852573?hl=en)为准。
- **Bitmap**：用户可感知服务和后台各 200 MB，缓存 400 MB，前台不适用。不要把 Bitmap 的缓存阈值套用到 Anonymous RSS + Swap。

## DEX：在 App Bundle Explorer 检查已上传 AAB

所有设备形态适用。普通应用 DEX **超过 10 MB**、游戏 DEX **超过 50 MB** 才触发此门槛。对 Google Play 显示的优化、缩减、混淆指标**分别**核验至少 25%，不能取平均。因构建方式无指标时按官方可用性口径记录，不把空字段记为通过。R8 可用，但不是唯一工具；以实际上传的版本为准。

## 产研自查、复测和关单

1. 发布负责人列出上架包、应用/游戏类别、生产及待发布版本、轨道和负责人。
2. Android/游戏团队留存 Vitals 日期区间、设备档位、状态、指标及阈值对照；没有足够数据记为「待观测」，不是「通过」。预留滚动观测和灰度时间。
3. 构建负责人保存 App Bundle Explorer 中的版本号、DEX 大小、各可用覆盖率和整改前后对照；QA 回归受混淆、缩减影响的功能。
4. 修复后复查上传包和实际 Vitals；记录例外、回归结论、负责人及复查日。不要在公开仓库上传 Console 截图或自有 App 明细。

不达标**可能**导致可见度受限、更新受限或暂停新增安装。执行指引还列出警告、限制地区、拒审及移除等措施；不是到期自动下架。有处置时查看 Google 邮件，按说明整改或申诉。

[12 月 9 日公告](https://support.google.com/googleplay/android-developer/answer/19029379) · [截止日期表](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) · [执行说明](https://support.google.com/googleplay/android-developer/answer/18948494?hl=en)
