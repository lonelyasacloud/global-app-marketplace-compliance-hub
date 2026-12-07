---
id: governance.content-coverage-gap-matrix
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-07
review_due: 2027-03-07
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

- **Apple App Store 6 大域与高频拒审拆解**：覆盖审核指南、隐私与 ATT、商业化与订阅、儿童/年龄与 UGC、地区与店面、发布质量与运营；已完成 `2.1/2.5.19`、`3.1.x`、`4.2/4.3`、`4.8`、`1.2/5.1.2(i)` 拒审剧本。
- **Google Play 7 大业务域与拒审排障**：覆盖开发者分发协议、合并版政策、User Data/Data Safety、敏感权限、结算与外部链接、账号与发布、地区与儿童安全；已补齐 `Action Required` 五链路邮件分流与常见拒审剧本。
- **跨平台横向对照矩阵与垂直赛道（`docs/shared/`）**：已完成 6 对横向矩阵（隐私、账号删除、计费外链、第三方 SDK、AIGC/UGC 等）与 5 大高风险出海垂直赛道一页通。
- **全球重点市场与年龄信号地图（`docs/regions/`）**：已完成 9 对地区专题，覆盖中国大陆、欧盟、美国、巴西、日本、韩国、英国、东南亚，以及美国州级年龄保障与双端 Age Signal API 对照。
- **运营与交付资产（`docs/operations/`）**：已完成可复制模板库、代码仓预检 Skill、双周简报与 Webhook、本地 Radar 零空跑门控等自动化闭环。

## 后续持续演进重点

1. **快照专题滚动刷新**：按 `review_due` 队列与 `watch_upstream.py` 监控信号，分批将早期快照专题刷新至最新线上核验状态。
2. **新兴市场按需扩展**：在现有全球地图基础上，按业务与监管变化扩展中东、印度及拉美其他国家专题。
3. **预检规则持续迭代**：跟随 Apple、Google Play 与地区新规持续补充扫描器规则、豁免配置和证据边界。
