# 贡献指南

🌐 [English](CONTRIBUTING.en-US.md) · [双语入口](CONTRIBUTING.md) · 🏠 [返回中文首页](README.zh-CN.md)

本仓库是面向 GitHub 原生阅读构建的公开双语合规知识库。提交前请完成脱敏（参见 [SECURITY.md](SECURITY.md)），并为重要结论提供可访问的官方或权威来源。

## 文档要求

- 每个专题使用稳定 `id`，并同步维护 `.en-US.md` 与 `.zh-CN.md` 两个文件。
- 页面标题下方统一保留语言切换与返回上级地图的导航条，且新专题必须加入对应平台/地区地图。
- 标注平台、地区、权威级别、状态、知识库核查日期（`kb_checked_at`）和下次复核日期（`review_due`）。
- 分开记录官方规则、官方操作说明、监管要求、实施建议和社区经验。
- 不复制第三方代码或长篇原文；使用原创摘要并链接原始来源。
- 明确记录冲突、官方翻译滞后、页面不可访问和历史要求。

## 提交流程

1. 同步创建或更新中英文配对文件，并确保核心元数据一致。
2. 检查来源链接、日期语义以及页首导航链接。
3. 在对应平台/地区地图中补充该专题入口（避免孤儿页面）。
4. 运行本地确定性质量门禁：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

可以使用 [新专题](.github/ISSUE_TEMPLATE/new-topic.yml)、[来源刷新](.github/ISSUE_TEMPLATE/source-refresh.yml) 和 [翻译复核](.github/ISSUE_TEMPLATE/translation-review.yml) Issue 表单。严禁提交账号密码、访问令牌、客户数据、内部 App 细节、未公开漏洞或私密审核邮件。
