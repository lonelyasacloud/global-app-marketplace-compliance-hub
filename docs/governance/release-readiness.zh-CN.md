---
id: governance.release-readiness
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [release, review, bilingual, evidence]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-checklist
risk: high
owner: release
---

# 知识库发布就绪

政策导入、翻译更新、导航变化或站点配置变化合并前使用本清单。

## 内容与证据

- [ ] 官方来源可访问，或已记录失败原因。
- [ ] 页面写明知识库核查日期，并把生效日期与预告分开。
- [ ] 权威级别、状态、范围、遗漏和访问限制准确。
- [ ] 未复制第三方正文；摘要为原创并标注来源。

## 双语一致性

- [ ] 每个 `.en-US.md` 都有匹配的 `.zh-CN.md`。
- [ ] 两页共享稳定 ID、平台、权威级别和状态。
- [ ] 日期、范围、义务、证据等级和语言差异一致或已解释。

## 导航与验证

- [ ] 页面已从对应地图链接。
- [ ] `python3 -m unittest discover -s tests -v` 通过。
- [ ] `python3 scripts/validate_kb.py` 通过。
- [ ] `python3 scripts/check_links.py --root docs` 通过。
- [ ] 在 CI 文档环境中 `mkdocs build --strict` 通过。

## 发布决定

产品、工程、隐私/法务和发布负责人都知道变更内容。高风险专题有后续复核日期。最终决定重新核对当前的 [Apple App Review Guidelines](https://developer.apple.com/cn/app-store/review/guidelines/) 或 [Google Play Policy Center](https://play.google.com/about/developer-content-policy/)。
