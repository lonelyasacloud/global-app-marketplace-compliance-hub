# Upstream Policy Watch Configuration / 上游政策监控配置

📍 **导航 / Navigation:** [返回数据目录 / Data Index](../sources/source-registry.md) · [质量门禁与自动化](../../docs/governance/quality-gates-and-automation.zh-CN.md) · [返回仓库首页 / Repo Home](../../README.md)

本目录承载 `scripts/watch_upstream.py` 与定时工作流 `.github/workflows/source-health.yml` 使用的上游核心源监控定义与状态基线：

- **[sources.json](sources.json)**：定义 44 个高优先级上游监控源（涵盖 Apple/Android 官方 RSS 与 Atom 流、官方政策目录新增链接自动发现 `link_inventory`、Apple Submitting / Upcoming Requirements / 中国大陆合规 / iPhone Duo 截图规格 / 协议与指南、DeclaredAgeRange、年龄保障地区支持页与韩国外部购买，以及 Google Play Trader 身份声明、Age Signals、User Choice Billing、自适应质量博客、政策公告栏、截止日期总表、Product Requirements 目录及技术阈值、敏感权限预览、合并版政策与核心专题），并将每个上游源精确绑定到本地知识库专题 `id`。
- **[baseline.json](baseline.json)**：记录每个监控源最近一次经人工确认的去噪正文指纹（`content_hash`）、页面声明日期（`declared_date`）及已读公告 GUID 集合。

## 本地使用命令 / Commands

```bash
# 仅离线检查本地专题复核期限与监控配置绑定完整性（不发网络请求）
python3 scripts/watch_upstream.py --offline-only

# 联网对比上游实时内容与本地基线，生成监控报告
python3 scripts/watch_upstream.py --output-dir build/policy-watch

# 人工核实并完成双语专题更新后，推进本地基线指纹
python3 scripts/watch_upstream.py --update-baseline
```

2026-12-26 定向新增三条官方正文指纹（Apple 地区年龄保障支持、Google Play Product Requirements 技术阈值及敏感权限预览）。只初始化这三条已复核来源；其余既有基线不推进，雷达候选仍需人工判断。
