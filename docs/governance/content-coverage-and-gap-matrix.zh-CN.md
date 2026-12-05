---
id: governance.content-coverage-gap-matrix
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [coverage, gaps, risk, ownership]
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# 内容覆盖与缺口矩阵

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](content-coverage-and-gap-matrix.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

## 当前覆盖基线

仓库所有面向读者的合规专题、跨平台矩阵、地区地图与治理文档均已实现 **100% 中英成对维护、受控元数据覆盖与页首导航闭环**（实时页面计数与待复核队列由 `scripts/build_coverage_report.py` 在每次 CI 运行时动态输出到 GitHub Actions Job Summary）。

> [!NOTE]
> “存在专题页面”仅代表该领域已建立结构化摘要与官方链接入口，不代表已穷尽所有司法辖区子法规或替代提交前的实时核验。

## 已完成的核心覆盖

- **Apple App Store 核心与高风险专题**：覆盖审核指南总纲、Privacy Manifest、Required Reason API、App Privacy Details、ATT、内购（IAP）、自动续期订阅、外部购买、账户删除、儿童与 UGC、年龄分级、地区条款、提审清单与审核流程。
- **Google Play 7 大业务域专题**：覆盖开发者分发协议、合并版政策、User Data、Data Safety、敏感权限家族、Play 结算与外部链接、儿童安全与 Families、Play Console 账号与发布、申诉及历史政策档案。
- **跨平台横向对照矩阵（`docs/shared/`）**：覆盖跨平台隐私基线、App Privacy Details ↔ Data Safety 映射、双端账户删除差异对照、双端内购与外链合规对照。
- **重点地区上架地图（`docs/regions/`）**：覆盖中国大陆（Apple ICP 要求与社区个案边界）、欧盟（DMA/EEA）、美国与巴西入口地图。

## 后续持续演进重点

1. **快照专题滚动刷新**：按 `review_due` 队列与 `watch_upstream.py` 监控信号，分批将早期快照专题刷新至最新线上核验状态。
2. **Apple 高频拒审细分增补**：按业务需求继续拆细 Guideline 4.2（最低功能）、4.8（第三方登录/Sign in with Apple）与生成式 AI 专项审核案例。
3. **新兴出海市场扩展**：在现有中/欧/美/巴基础上，按需扩展英国（AADC 儿童设计规范）、日韩及东南亚重点市场地图。
