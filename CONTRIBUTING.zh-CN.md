# 贡献指南

[English](CONTRIBUTING.en-US.md) · [双语入口](CONTRIBUTING.md)

本仓库是公开的双语合规知识库。提交前请完成脱敏，并为重要结论提供可访问的来源。

## 文档要求

- 每个专题使用稳定 ID，并维护 `.en-US.md` 与 `.zh-CN.md` 两个版本。
- 标注平台、地区、证据等级、来源更新时间、知识库核查日期和下次复核日期。
- 分开记录官方规则、官方操作说明、监管要求、实施建议和社区经验。
- 不复制第三方代码或长篇原文；使用原创摘要并链接原始来源。
- 不把社区案例、内部经验或法律意见写成 Apple 或 Google 的强制要求。
- 明确记录冲突、翻译滞后、页面不可访问和历史要求。

## 提交流程

1. 同时更新两个语言版本。
2. 检查专题配对和核心元数据一致性。
3. 检查来源链接和日期语义。
4. 运行 `python3 scripts/validate_kb.py` 和 `python3 scripts/check_links.py --root docs`。
5. 在变更说明中写明影响的平台、地区、风险和主题。

可以使用 [新专题](.github/ISSUE_TEMPLATE/new-topic.yml)、[来源刷新](.github/ISSUE_TEMPLATE/source-refresh.yml) 和 [翻译复核](.github/ISSUE_TEMPLATE/translation-review.yml) Issue 表单。Pull Request 还应在 CI 环境中通过 `mkdocs build --strict`。

不得提交账号、密码、访问令牌、客户数据、内部 App 细节、未公开漏洞或未经批准的法律意见。
