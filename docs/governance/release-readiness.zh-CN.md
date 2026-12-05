---
id: governance.release-readiness
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [release, review, bilingual, evidence]
coverage_status: governance-doc
risk: high
owner: release
---

# 知识库发布就绪检查清单

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](release-readiness.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

在合并新增政策专题、官方来源刷新、双语修订或目录重构 PR 前，请逐项核对本清单。

## 1. 内容与证据边界

- [ ] 官方来源链接可公开访问，或已在折叠审计说明中记录访问限制原因。
- [ ] 页面标明知识库核查日期（`kb_checked_at`）与下次复核日期（`review_due`），并将未来预告（`future-dated`）与现行义务严格分开。
- [ ] `authority`、`status`、`coverage_status`、`risk` 与 `owner` 准确反映页面性质。
- [ ] 全文为原创合规摘要，未复制第三方代码或长篇原文，且不含任何未脱敏凭据或私密审核通知。

## 2. 双语一致性与 GitHub 阅读体验

- [ ] 每个 `.en-US.md` 均有配对的 `.zh-CN.md`，且共享相同的 `id`、`platform`、`authority`、`status`、`risk`、`owner` 与 `regions`。
- [ ] 两页均包含顶部的语言切换与返回上级地图导航条，在 GitHub 网页首屏展示清晰。
- [ ] 官方中文滞后于英文原文的差异已在正文中明确说明。

## 3. 导航收录与自动化验证

- [ ] 新增专题已收录进对应的平台地图、共性控制地图或地区地图（无孤儿页）。
- [ ] `python3 -m unittest discover -s tests -v` 全部通过。
- [ ] `python3 scripts/validate_kb.py` 零报错通过。
- [ ] `python3 scripts/check_links.py --root .` 零断链、零锚点错误、零跨语言误链。

## 4. 业务发布决策提醒

产品、研发、隐私/法务与发版负责人知悉相关变更；实际提交 App 审核前，仍须重新打开实时 [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) 或 [Google Play Developer Policy Center](https://play.google.com/about/developer-content-policy/) 核对最新条文。
