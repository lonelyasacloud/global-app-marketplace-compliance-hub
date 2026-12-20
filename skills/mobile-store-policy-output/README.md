# Mobile Store Policy Output Skill

面向 Apple App Store 与 Google Play 的政策结论、跨平台影响矩阵、行动清单、Dot 摘要和版本化单文件 HTML 产出 skill。

## 适用范围

- Apple App Store / App Review / App Store Connect 政策变化
- Google Play Developer Program Policy / Play Console / Data safety / 权限声明 / 提审要求
- iOS 与 Android 双端政策对照、发布门禁和内部 SOP
- 有来源的短结论、行动矩阵和离线交互式 HTML

## 目录

- SKILL.md：主工作流与边界
- references/platform-routing.md：Apple / Google Play 来源入口和平台路由
- references/evidence-and-status.md：证据标签、交付状态和来源绑定
- references/report-types.md：报告形态选择
- references/output-template.md：Markdown 和 HTML 骨架
- references/html-system.md：中文排版 token、表格和打印规则
- references/interaction-patterns.md：低依赖交互模式
- references/quality-checklist.md：交付前验收清单
- scripts/validate_policy_report.py：单文件 HTML 静态检查

## 显式调用

~~~text
Use the $mobile-store-policy-output skill to analyze this Google Play policy change and produce a cross-platform action matrix plus a versioned HTML report.
~~~

本 skill 不替代 Apple、Google、监管机构实时原文或法律意见，也不承诺审核通过。
