# 全球应用商店合规中心

[English](README.en-US.md) · [双语根入口](README.md)

面向全球移动应用发布的双语、来源支撑型合规知识库，覆盖 Apple App Store 与 Google Play。

## 从这里开始

- [双语知识库导航](docs/navigation/knowledge-base-map.zh-CN.md)
- [提交前快速检查](docs/operations/pre-submission/quick-check.zh-CN.md)
- [Apple App Store 地图](docs/apple-app-store/README.zh-CN.md)
- [Google Play 地图](docs/google-play/README.zh-CN.md)
- [共性控制](docs/shared/README.zh-CN.md)
- [地区要求](docs/regions/README.zh-CN.md)
- [拒审与申诉](docs/operations/rejection-and-appeals/README.zh-CN.md)

## 本仓库包含什么

- 原创运营摘要，不复制平台政策长文。
- 官方来源导航和带日期的证据边界。
- 发布清单、截止日期、来源记录和双语专题。
- 自动校验、本地链接检查、覆盖率报告和定期来源健康检查。

当前内容包含 128 对本地化专题页面，以及已经本地化的设计和实施记录。快照只是证据清单，不保证实时政策不变；发布前必须重新打开当前官方来源。

## 治理文档

- [内容覆盖与缺口矩阵](docs/governance/content-coverage-and-gap-matrix.zh-CN.md)
- [质量门禁与自动化](docs/governance/quality-gates-and-automation.zh-CN.md)
- [发布就绪检查](docs/governance/release-readiness.zh-CN.md)
- [来源与编辑政策](docs/governance/source-and-editorial-policy.zh-CN.md)
- [运营升级设计](docs/superpowers/specs/2026-12-05-knowledge-base-operations-upgrade-design.zh-CN.md)
- [按任务拆解的开发计划](docs/superpowers/plans/2026-12-05-knowledge-base-operations-upgrade.zh-CN.md)

## 质量门禁

```bash
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root docs
python3 -m unittest discover -s tests -v
mkdocs build --strict
```

新增或修改内容前请阅读 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。本项目是运营指导，不是法律意见或上架通过保证。
