---
id: apple.rejections.ai-and-ugc-moderation
platform: apple
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-1-2, guideline-5-1-2, ai, ugc, privacy]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 1.2 与 5.1.2(i)：UGC、AIGC 审核与第三方 AI 数据共享

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](guideline-1-2-and-5-1-2-ai-ugc.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#safety)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!CAUTION]
> AI 输出也属于产品输出面。不能因为内容由模型生成，就把过滤、举报、封禁、删除和数据共享同意交给供应商默认处理。

## Guideline 1.2 的四件套

提供用户生成内容或生成式 AI 输出时，至少准备以下四个可在应用内验证的支柱：

1. 用户发布前看到并同意 EULA/Terms，明确禁止的内容和处置后果。
2. 对帖子、图片、音频、视频、提示词和模型输出做自动化不当内容过滤。
3. 在单条 UGC 或 AI 输出旁提供应用内举报入口，并把对象、原因和时间提交到后台。
4. 用户可以屏蔽其他用户；开发者可以删除滥用内容，并提供可达的联系信息。

只在网站提供举报邮箱、只让用户举报整个账号、或只写“我们会人工审核”，都不能证明四件套已落地。

## AI 特有的产品控制

模型输出可能变化、可被提示词绕过，也可能被用户复制到公共空间。每条输出都要有可见的报告/反馈动作，不要只在设置页提供总开关。

过滤应覆盖输入、输出、图片/音频附件、公共分享和搜索索引。高风险类别要有升级、人工复核、限流和审计记录。

用户封禁、内容删除、申诉和误报恢复要有状态机，不能只删除客户端缓存。

## Guideline 5.1.2(i)：第三方 AI 数据共享

如果把个人数据发送给 OpenAI、Anthropic、Gemini 或其他第三方 AI/LLM 服务，首次使用前应明确说明：

- 发送哪些字段，是否包含提示词、附件、账号标识、位置或诊断数据。
- 发送给哪一家供应商、用于什么功能、是否用于模型训练或人工复核。
- 保存多久、如何删除、哪些地区或子处理者会接触。
- 用户如何拒绝、撤回同意或继续使用不依赖该共享的功能。

隐私政策文字本身不足以替代传输前的明确用户许可。权限弹窗、同意文案和实际 API payload 必须一致。

### 同意弹窗门禁

- [ ] 第一次触发 AI 功能前出现，而不是注册后默认勾选。
- [ ] “继续”是明确的肯定操作，拒绝不会被伪装成关闭按钮。
- [ ] 同意文本写出数据类别、供应商和用途。
- [ ] 用户可在设置中查看、撤回或改变选择。
- [ ] 服务端在无同意状态下拒绝向第三方发送个人数据。
- [ ] 版本化保存同意文本、时间、地区和策略版本。

## 年龄分级与儿童安全

AI 聊天、开放网页、公开 UGC 和陌生人互动会影响年龄分级和目标受众判断。

将实际的提示词、输出、举报、私聊、搜索和广告行为对照[年龄分级](../age-ratings/age-ratings.zh-CN.md)重新填写，不要沿用“工具类”默认答案。

儿童或年轻用户场景还应复核[儿童与 UGC 安全](../safety/children-and-ugc.zh-CN.md)，包括年龄门槛、家长控制、儿童数据和地区举报要求。

## 端到端架构清单

| 控制面 | 最小落地 | 审核证据 |
| --- | --- | --- |
| 条款 | 首次发布/生成前接受 Terms | 版本化条款、时间和账号状态 |
| 过滤 | 输入与输出自动分类、阻断或降级 | 规则版本、抽样结果、人工升级 |
| 举报 | 每条消息/帖子/输出可举报 | UI 录屏、事件 schema、处理 SLA |
| 屏蔽 | 用户级屏蔽和内容隐藏 | 账号 A/B 测试、删除后状态 |
| 删除 | 开发者能删除违规内容和账号关联数据 | 后台审计、恢复/申诉记录 |
| 数据共享 | 首次使用前明示供应商和字段并取得同意 | consent log、API payload、撤回测试 |
| 儿童安全 | 年龄、内容、广告和互动适配 | 分级问卷、规则矩阵、地区差异 |

## 申诉证据与隐私边界

审核日志可记录对象 ID、规则版本、动作、操作者和时间，但不要在公共仓库放真实提示词、儿童内容、客户姓名或私有模型响应。

对误报提供可审计的申诉路径；对严重违法内容准备升级到受训团队和适用地区报告渠道的流程。

参见[跨平台 AIGC/UGC 矩阵](../../shared/ai-and-ugc/aigc-and-ugc-moderation-matrix.zh-CN.md)，它用于对照 Apple 与 Google Play 的控制面，不替代两端政策。

## 提交前门禁

- [ ] Terms、过滤、举报、屏蔽/删除和联系方式全部可在应用内找到。
- [ ] 每条 AI 输出和 UGC 都有报告入口。
- [ ] 第三方 AI 传输前弹出明确同意，拒绝路径可用。
- [ ] 实际 API payload 与同意文本和隐私政策一致。
- [ ] 年龄分级、儿童安全和广告设置按实际体验更新。
- [ ] 申诉、审计和地区升级流程已演练。

官方来源：[Guideline 1.2](https://developer.apple.com/app-store/review/guidelines/#safety)、[Guideline 5.1.2](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage)。
