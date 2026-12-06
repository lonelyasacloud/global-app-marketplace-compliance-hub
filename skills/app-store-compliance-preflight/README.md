# App Store & Google Play Compliance Preflight Skill / 双端提审预检技能包

📍 **导航 / Navigation:** [详细双语使用指南（docs）](../../docs/operations/preflight-skill/preflight-skill.zh-CN.md) · [English Guide](../../docs/operations/preflight-skill/preflight-skill.en-US.md) · [返回仓库首页](../../README.md)

本目录封装了面向 AI 编程助手（Antigravity、Claude Code、Cursor、Codex、Gemini CLI 等）与本地 CI 的**双端代码仓提审合规预检技能**：

- **[SKILL.md](SKILL.md)** — 标准 Agent Skill 指令文件（只读脱敏审计工作流）。
- **[scripts/scan_app_repo.py](scripts/scan_app_repo.py)** — 零第三方依赖的 iOS / Android / Flutter / React Native / Expo / Unity 工程静态合规扫描脚本，自动识别目标系统、隐私清单、`NS*UsageDescription` 模糊文案、登录、ATT、`targetSdk`、高风险权限、Play Billing、第三方 SDK 锁文件、AI/LLM API 和游戏配置，并输出指向本知识库双语专题的修复指南链接。
- **[Reusable GitHub Action](../../.github/actions/compliance-preflight/action.yml)** — 在 PR workflow 中写入 Job Summary 和 `compliance-preflight-report.md`，可选在 `BLOCKER` 时失败。

扫描目标仓库可选提供根目录 `.compliance-preflight.json`，使用 `ignore_topics` 或 `ignore_rules` 配置经过审核的例外，并填写 `exemption_reason`。报告会显示被忽略的检查数量；纯 Android 原生工程不会因第三方社交登录触发 Apple Guideline 4.8。

## 快速运行 / Quick Start

```bash
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py --repo /path/to/your-mobile-app --lang bilingual --format markdown

# CI / local gate: write a report and return 2 for BLOCKER findings
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py \
  --repo /path/to/your-mobile-app --lang bilingual \
  --output compliance-preflight-report.md --fail-on-blocker
```
