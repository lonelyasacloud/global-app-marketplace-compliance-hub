---
id: shared.ai-ugc.moderation-matrix
platform: shared
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, ai, aigc, ugc, moderation, child-safety, privacy]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
source_url_google: https://support.google.com/googleplay/android-developer/answer/13837418?hl=en
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---

# AIGC 与 UGC 双端审核风控矩阵

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](aigc-and-ugc-moderation-matrix.en-US.md) · 📍 **导航：** [共性合规控制](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#safety)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!IMPORTANT]
> AI 输出和用户帖子都属于产品内容面。Apple 的 1.2/5.1.2(i) 与 Google Play 的 UGC、AI 生成内容、用户数据和儿童安全要求应分别核对，再用本矩阵做架构交叉检查。

## 十维 Apple ↔ Google Play 对照

| 维度 | Apple 关注点 | Google Play 关注点 | 共同交付物 |
| --- | --- | --- | --- |
| 1. Terms/EULA | 发布或生成前接受条款，说明禁止内容与后果 | UGC 条款、用户数据和内容政策披露 | 版本化 Terms、同意日志 |
| 2. 生成前过滤 | Prompt、上传物和公开入口的前置控制 | AI 生成内容和用户数据的风险控制 | 分类器、阻断规则、降级策略 |
| 3. 生成后过滤 | 输出、帖子、图片和搜索索引审核 | UGC、AI 输出和广告内容审核 | 自动化检测 + 人工升级 |
| 4. 单条举报 | 每条输出/帖子要有应用内举报 | 每条 UGC/AI 内容要可报告 | 对象 ID、原因、状态、SLA |
| 5. 用户屏蔽 | 屏蔽用户、移除滥用内容、开发者联系方式 | 用户安全、举报、封禁和儿童保护 | 屏蔽状态机与通知 |
| 6. 第三方 AI 数据同意 | 5.1.2(i)：供应商、字段、用途和发送前明确许可 | User Data、Prominent Disclosure、敏感数据与第三方共享 | consent log、payload、撤回 |
| 7. 红队与安全测试 | 证明模型/社区控制可持续运行 | 证明不当内容、滥用和绕过风险有测试 | 测试集、规则版本、修复记录 |
| 8. CSAM/儿童安全 | 儿童内容零容忍、年龄与地区升级 | 儿童安全政策、举报和适龄体验 | 升级流程、保留与报告矩阵 |
| 9. 年龄分级/IARC | AI 聊天、开放 UGC、互动影响年龄分级 | 内容分级、目标受众、Families/儿童问卷 | 分级答案与版本差异 |
| 10. 克隆/深伪/冒充 | 安全、隐私、知识产权和审核完整性 | 冒充、误导、AI 生成内容与滥用 | 水印/标签、限制、申诉 |

## 产品架构最低基线

### 每条消息都有控制

在每个 AI 消息气泡、UGC 帖子、评论、图片或音频详情页显示报告入口；不要把它藏在全局设置。

报告至少携带内容对象 ID、用户选择的原因、语言/地区、时间和当前审核状态，服务端负责去重和限流。

### 首次 AI 使用前的共享同意

在第一次把个人数据、提示词或附件发送给第三方模型前，明确显示数据类别、供应商、用途、保留和拒绝路径。

隐私政策链接可以提供更多细节，但不能替代明确许可；无同意状态下服务端不应发送个人数据。

### 服务端审核审计日志

日志记录对象、规则版本、模型版本、分类结果、动作、人工处理者、时间和申诉结果。

日志不得存入公共仓库；真实提示词、儿童内容、客户姓名和模型私有响应只在受控系统按最小权限保存。

## 过滤与处置状态机

```text
输入/上传
  ↓ 前置分类 → 允许 / 降级 / 阻断
模型或用户发布
  ↓ 后置分类 → 可见 / 限流 / 隐藏 / 人工升级
举报
  ↓ 去重与证据冻结 → 处理 / 删除 / 封禁 / 申诉
复核
  ↓ 规则或模型更新 → 回归测试与审计
```

不要只依赖供应商默认安全过滤。对公共内容、儿童风险、深伪、仇恨、性内容、个人数据暴露和自伤等高风险类别定义更严格的产品动作。

## 儿童和地区差异

将目标受众、年龄门槛、家长控制、广告、私聊、搜索和开放网页行为放在同一矩阵中评估。

如果 AI 聊天或 UGC 可能被未成年人使用，按[Apple 儿童与 UGC 安全](../../apple-app-store/safety/children-and-ugc.zh-CN.md)、[Google Play AI 生成内容](../../google-play/ai-generated-content/ai-generated-content.zh-CN.md)和[年龄/儿童安全](../../google-play/age-restricted-child-safety/age-restricted-child-safety.zh-CN.md)分别复核。

地区法律、报告渠道和保留期限可能不同；产品不应因为一个地区配置而让其他地区失去举报或封禁能力。

## 发布前 AI/UGC 清单

- [ ] Terms/EULA 在发布或生成前展示并获得同意。
- [ ] 输入、输出、附件、公开分享和搜索都有过滤。
- [ ] 每个消息气泡、帖子和 AI 输出都有举报入口。
- [ ] 用户可以屏蔽；开发者可以删除、封禁并联系用户。
- [ ] 第三方 AI 传输前有明确同意，拒绝和撤回可以验证。
- [ ] 服务端审计日志能支持审核、申诉和回归测试。
- [ ] 年龄分级、儿童安全、广告和地区报告流程与实际功能一致。
- [ ] 深伪、冒充和克隆功能有标签、限制和申诉方案。

## 证据包模板

```text
Feature surface: <chat / post / image / audio / search>
Providers and data fields: <sanitized inventory>
Pre/post controls: <rules, model versions, fallback>
Report/block/delete flow: <states and SLA>
Consent version and withdrawal: <version, time, region>
Child-safety and regional escalation: <owner and channel>
Next review: <date>
```

官方来源：[Apple Safety](https://developer.apple.com/app-store/review/guidelines/#safety)、[Apple Data Collection and Storage](https://developer.apple.com/app-store/review/guidelines/#data-collection-and-storage)、[Google Play AI-generated content](https://support.google.com/googleplay/android-developer/answer/13837418?hl=en)。
