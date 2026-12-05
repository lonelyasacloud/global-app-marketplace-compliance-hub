# Contributing / 贡献指南

🌐 [English](CONTRIBUTING.en-US.md) · [简体中文](CONTRIBUTING.zh-CN.md) · 🏠 [返回仓库首页 / Home](README.md)

本仓库是一个面向 GitHub 原生阅读体验构建的公开双语合规知识库。提交内容前，请确保材料已经完成脱敏（参见 [SECURITY.md](SECURITY.md)），并且所有重要结论都有可核验的来源。

## 文档与双语规范

- 每条专题使用稳定 `id`，并成对维护 `.zh-CN.md` 与 `.en-US.md` 两个版本。
- 每篇专题页面顶部提供双语切换与返回上级地图的导航条，便于在 GitHub 网页直接跳转阅读。
- 明确标注平台、地区、权威等级（`authority`）、当前状态（`status`）、知识库核查日期（`kb_checked_at`）和下次复核日期（`review_due`）。
- 严格区分官方强制规则、官方操作说明、法律法规、工程实现建议和社区个案经验。
- 不复制第三方代码或长篇政策原文；使用原创摘要并附带官方链接。
- 明确标注规则冲突、官方译文滞后、页面访问受限和历史已废止要求。

## 提交流程与本地校验

提交 Pull Request 前，请在本地运行离线确定性门禁：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

欢迎使用仓库 Issue 表单发起协作：
- [新增知识库专题 / New topic](.github/ISSUE_TEMPLATE/new-topic.yml)
- [官方来源刷新 / Source refresh](.github/ISSUE_TEMPLATE/source-refresh.yml)
- [双语翻译复核 / Translation review](.github/ISSUE_TEMPLATE/translation-review.yml)

完整的合并前检查标准请参见 [知识库发布就绪清单](docs/governance/release-readiness.zh-CN.md) · [English](docs/governance/release-readiness.en-US.md)。
