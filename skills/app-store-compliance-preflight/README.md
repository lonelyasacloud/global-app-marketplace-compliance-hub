# App Store & Google Play Compliance Preflight Skill / 双端提审预检技能包

📍 **导航 / Navigation:** [详细双语使用指南（docs）](../../docs/operations/preflight-skill/preflight-skill.zh-CN.md) · [English Guide](../../docs/operations/preflight-skill/preflight-skill.en-US.md) · [返回仓库首页](../../README.md)

本目录封装了面向 AI 编程助手（Antigravity、Claude Code、Cursor、Codex、Gemini CLI 等）与本地 CI 的**双端代码仓提审合规预检技能**：

- **[SKILL.md](SKILL.md)** — 标准 Agent Skill 指令文件（只读脱敏审计工作流）。
- **[scripts/scan_app_repo.py](scripts/scan_app_repo.py)** — 零第三方依赖的 iOS / Android 工程静态合规扫描脚本，自动识别 `IPHONEOS_DEPLOYMENT_TARGET`、`PrivacyInfo.xcprivacy`、Sign in with Apple、ATT、`targetSdk`、9 类 Android 高风险权限、Play Billing 及游戏折叠屏要求，并精确输出指向本知识库双语专题的修复指南链接。

## 快速运行 / Quick Start

```bash
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-mobile-app --lang both
```
