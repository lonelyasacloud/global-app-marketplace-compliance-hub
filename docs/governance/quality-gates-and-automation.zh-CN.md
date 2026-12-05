---
id: governance.quality-gates-automation
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [quality-gates, ci, source-health, coverage, automation]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-summary
risk: high
owner: docs-ops
---

# 质量门禁与自动化

## PR 确定性门禁

以下检查不依赖网络：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root docs
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

CI 使用 Python 3.12 并上传覆盖率产物。`mkdocs build --strict` 仍是站点渲染门禁，不能由 Markdown 链接检查替代。

## 来源健康

`.github/workflows/source-health.yml` 每周和手动运行。`scripts/check_source_health.py` 以有界并发检查公开 URL，并区分 HTTP 错误、超时、网络失败和限流，同时保持报告顺序确定。它不会改写内容、登录或自动创建 issue。

## 质量契约

- 每个本地化页面都有对应语言页面和稳定核心元数据。
- 新增高风险页面必须有来源、复核日期、范围、证据边界、负责人和风险标签。
- 未来日期不能写成当前义务。
- 外部访问失败是复核信号，不是政策变化。
- 政策含义、翻译强度、地区适用性和法律结论由人工决定。

## 当前度量缺口

截至 2026-12-05，覆盖率报告显示本地化页面缺少 front matter `source_url`、`coverage_status` 或 `owner` 的数量均为 0。后续缺口转为稳定 source ID 目录、锚点语义和逐来源内容变化检测；这些不在本轮的最小可用门禁内。
