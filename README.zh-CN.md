# 全球应用商店合规知识库（Global App Marketplace Compliance Hub）

🌐 **语言切换：** [English](README.en-US.md) · [双语总门面](README.md)

[![Validate knowledge base](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/validate-docs.yml)
[![Policy radar & source health](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml/badge.svg)](https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/actions/workflows/source-health.yml)
[![License: CC BY 4.0 & MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%26%20MIT-blue.svg)](LICENSE)

面向产品、研发、测试、法务、隐私和发版团队的 **Apple App Store 与 Google Play 双语合规知识库**。所有专题均支持在 GitHub 网页端直接阅读、一键中英互切、按业务域检索，并通过自动化门禁与上游政策雷达持续保鲜。

> [!IMPORTANT]
> **边界声明：** 本仓库提供原创合规运营摘要、发布前证据清单与官方来源导航，**不替代** Apple、Google、监管机构实时原文或正式法律意见，也**不承诺**应用审核通过。做出上架或商业化决策前，请务必点击页内官方链接核对最新原文。

---

## 🚀 按场景快速进入

| 你的当前任务 | 推荐阅读入口 |
| --- | --- |
| 第一次了解全库内容 | [知识库总导航](docs/navigation/knowledge-base-map.zh-CN.md) · [文档根目录](docs/README.zh-CN.md) |
| 🗓️ 查询商店合规节点与倒计时 | [商店合规日历与关键节点倒计时](docs/operations/deadlines/README.zh-CN.md) · [在线交互式合规月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/) |
| 🧭 按场景执行分流与证据闭环 | [实战手册（方法论署名样章）](docs/operations/field-playbooks/README.zh-CN.md) |
| App 即将提审，做最后核查 | [提交前快速检查清单](docs/operations/pre-submission/quick-check.zh-CN.md) |
| 同时发 iOS 与 Android，对比差异 | [跨平台共性控制与双端对照矩阵](docs/shared/README.zh-CN.md) |
| 查询 Apple App Store 审核与合规规则 | [Apple App Store 分组专题地图](docs/apple-app-store/README.zh-CN.md) |
| 查询 Google Play 政策、权限与表单 | [Google Play 7 大业务域专题地图](docs/google-play/README.zh-CN.md) |
| 评估中国大陆、欧盟、美国、巴西及新市场上架要求 | [9 对全球地区与年龄保障地图](docs/regions/README.zh-CN.md) |
| 收到拒审、下架、警告或需要申诉 | [拒审响应与申诉实操指南](docs/operations/rejection-and-appeals/README.zh-CN.md) |
| 排查即将生效的新规与迁移截止日 | [政策截止日期与未来预告](docs/operations/deadlines/README.zh-CN.md) |
| 查看近期平台更新并一键复制发产研群 | [双周合规动态简报中心](docs/operations/digests/README.zh-CN.md) · [最新一期（2026-12-06）](docs/operations/digests/2026-12-06-biweekly-digest.zh-CN.md) |
| 配置政策雷达、双周 PR 与群推送 | [自动化巡检与群推送](docs/operations/automation/automation-and-webhooks.zh-CN.md) |
| 用 AI / 脚本直接扫描本地 iOS & Android 代码仓 | [App 代码仓提审合规预检 Skill 与扫描器](docs/operations/preflight-skill/preflight-skill.zh-CN.md) |
| 直接复制提审、申诉与合规弹窗文案 | [可复制模板库](docs/operations/templates/README.zh-CN.md) |

---

## ✨ 第一梯队提审能力

- **🗓️ 商店合规日历 ↔ 🧭 实战手册：** 先用[商店合规日历](docs/operations/deadlines/README.zh-CN.md)确认何时处理，再用[实战手册署名样章](docs/operations/field-playbooks/README.zh-CN.md)完成分流、决策与最小证据闭环；也可直接打开[在线交互式合规月历](https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/)使用月份跳转、多维筛选与实时倒计时。
- **Apple 高频拒审拆解：** [拒审专题地图](docs/apple-app-store/rejections/README.md) 覆盖完整性与硬件演示、WebView/模板应用、Sign in with Apple，以及 UGC 与第三方大模型数据共享同意。
- **Google Play `Action Required` 分流：** [邮件分流手册](docs/google-play/action-required-email-triage/action-required-email-triage.zh-CN.md) 区分 5 类处置链路、30 秒钓鱼验真、倒计时阶梯；[常见拒审剧本](docs/google-play/common-rejection-playbooks/common-rejection-playbooks.zh-CN.md) 覆盖测试轨道残包、测试账号、敏感权限、Data Safety、SDK 与元数据排障。
- **双端横向矩阵：** [第三方 SDK 治理矩阵](docs/shared/sdk-governance/third-party-sdk-compliance-matrix.zh-CN.md) 与 [AIGC/UGC 审核风控矩阵](docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md) 对照 Apple Privacy Manifest/ATT 与 Google Play SDK Index/Data Safety。
- **GitHub Action 一行接入：** `uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main`；详见 [Action 定义](.github/actions/compliance-preflight/action.yml)。

## 🚦高风险垂直赛道与商业化拒审

- **Apple `3.1.x` 商业化拒审拆解：** [付费墙、IAP、`3.1.3` 资格与反规避边界](docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md)。
- **五大出海垂直赛道一页通：** [AI 伴侣与生成式应用](docs/shared/verticals/ai-companion-and-generative-apps.zh-CN.md) · [短剧与内容订阅](docs/shared/verticals/short-drama-and-content-subscriptions.zh-CN.md) · [语聊直播与社交打赏](docs/shared/verticals/voice-chat-live-and-social-tipping.zh-CN.md) · [金融借贷与 Crypto/NFT](docs/shared/verticals/fintech-lending-and-crypto.zh-CN.md) · [VPN、网络工具与健康硬件](docs/shared/verticals/vpn-utility-and-health-hardware.zh-CN.md)。

## 🌏 全球地区与年龄保障地图（9 对双语专题）

- [中国大陆](docs/regions/china/apple-app-store-release.zh-CN.md) · [欧盟 / EEA](docs/regions/eu/app-marketplace-release.zh-CN.md) · [美国店面](docs/regions/us/app-marketplace-release.zh-CN.md) · [美国州级年龄验证与 Age Signal API](docs/regions/us/state-age-assurance-and-apis.zh-CN.md)
- [日本](docs/regions/japan/app-marketplace-release.zh-CN.md) · [韩国](docs/regions/south-korea/app-marketplace-release.zh-CN.md) · [英国](docs/regions/uk/app-marketplace-release.zh-CN.md) · [东南亚（印尼 / 越南 / 新加坡）](docs/regions/southeast-asia/app-marketplace-release.zh-CN.md) · [巴西](docs/regions/brazil/app-marketplace-release.zh-CN.md)
- 年龄保障专题对照 Apple `DeclaredAgeRange` 与 Google Play `Age Signals`，并将州级法定日期、诉讼/禁令状态、平台接口与隐私边界分开记录；它是工程与发版入口，不是法律意见。

## 🗂️ 仓库目录导航

- **[docs/apple-app-store/](docs/apple-app-store/README.zh-CN.md)**：覆盖《App 审核指南》摘要、Privacy Manifest、Required Reason API、App 隐私详情、ATT、内购（IAP）、自动续期订阅、外部购买、账号删除、儿童与 UGC、年龄分级、地区店面条款及提审流程。
- **[docs/google-play/](docs/google-play/README.zh-CN.md)**：按 7 大业务域收录开发者分发协议、合并版政策、用户数据（User Data）、Data Safety、敏感权限、Play 结算与外部链接、未成年人保护、Play Console 账号与提审、违规申诉及历史政策档案。
- **[docs/shared/](docs/shared/README.zh-CN.md)**：跨平台隐私基线，以及双端隐私申报映射、双端账号删除对比、双端支付与外链合规对比矩阵。
- **[docs/regions/](docs/regions/README.zh-CN.md)**：9 对地区专题覆盖中国大陆、欧盟、美国（含州级年龄 API）、日本、韩国、英国、东南亚（印尼 / 越南 / 新加坡）与巴西。
- **[docs/operations/](docs/operations/)**：提审前门禁检查、截止日期管理规则、拒审证据包、申诉路径与双周简报自动化闭环。
- **[docs/governance/](docs/governance/)**：[来源与编辑政策](docs/governance/source-and-editorial-policy.zh-CN.md)、[内容覆盖与缺口矩阵](docs/governance/content-coverage-and-gap-matrix.zh-CN.md)、[质量门禁与自动化](docs/governance/quality-gates-and-automation.zh-CN.md)、[发布就绪检查](docs/governance/release-readiness.zh-CN.md)。
- **[data/](data/)**：[来源台账](data/sources/source-registry.md)、上游政策监控配置（`data/watch/`）及快照审计清单。
- **[scripts/](scripts/README.md)**：零第三方依赖的 Python 3.12 质量校验、全库链接/锚点检查、GitHub 阅读体验标准化、简报草稿生成、覆盖率报表与上游政策变更监控工具。
- **[skills/](skills/README.md)**：开箱即用的双端代码仓提审合规预检技能（[app-store-compliance-preflight](skills/app-store-compliance-preflight/README.md)）与静态配置扫描器。

---

## 🏷️ 权威等级与阅读约定

每篇专题成对维护 `.zh-CN.md` 与 `.en-US.md`，当官方中文页滞后于英文页时，页内会明确标注版本差距与编辑译文边界：

- `normative`：现行官方强制规则或开发者协议
- `operational`：官方控制台帮助、申报步骤或审核流程说明
- `regulatory`：法律法规或监管机构指引
- `implementation-note`：Android / Apple 技术实现建议（不自动构成政策审核豁免）
- `community`：社区或从业者个案经验（仅作排查线索，绝不等同于官方规则）
- `historical`：历史变更记录或已退役项目
- `editorial`：导航地图、对照索引与仓库治理文档

---

## 🛡️ 本地验证与持续监控

每次内容修改均需通过离线确定性检查：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root .
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

此外，仓库通过 `scripts/watch_upstream.py` 与定时工作流 `.github/workflows/source-health.yml` 持续监控 Apple Developer News RSS、App Review Guidelines、Google Play 政策公告与截止日期表的增量变化及本地到期复核队列，自动输出 GitHub Actions 可视化摘要并创建去重维护 Issue。

日常闭环见[自动化巡检与群推送](docs/operations/automation/automation-and-webhooks.zh-CN.md)：可选配置 GitHub Secret `COMPLIANCE_WEBHOOK_URL` 接收策略雷达和简报 PR 通知，`biweekly-digest.yml` 自动打开可审阅 PR；本地 `local_radar_agent_sync.py` 在无告警时零 Token 快速退出。

参与贡献前请阅读 [贡献指南](CONTRIBUTING.zh-CN.md) 与 [安全及脱敏规范](SECURITY.md)。

---

## 关于 LonelyCloud Labs

本项目由 **LonelyCloud Labs** 发起并维护，专注于隐私合规、监管研究与实用开发者工具。文档采用 CC BY 4.0 协议，脚本与工具代码采用 MIT 协议（详见 [LICENSE](LICENSE)）。
