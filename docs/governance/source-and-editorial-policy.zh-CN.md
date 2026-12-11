---
id: governance.source-editorial-policy
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [sources, editorial, translation, public-repository]
coverage_status: governance-doc
risk: high
owner: docs-ops
---

# 来源与编辑政策

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](source-and-editorial-policy.en-US.md) · 📍 **导航：** [文档目录](../README.zh-CN.md) · [知识库总导航](../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../README.zh-CN.md)
<!-- kb-nav-end -->

## 证据等级

- **Normative：** 当前 Apple/Google 规则、协议或官方政策。
- **Operational：** 官方帮助、Console、提交或流程说明。
- **Regulatory：** 法律、监管机构或政府来源。
- **Implementation note：** 基于来源形成、并明确标为建议的实践说明。
- **Community evidence：** 只用于发现测试场景。
- **Historical：** 已被替代、归档或较旧译文，仅用于变更历史。

## 来源记录

高风险结论应记录 URL、发布者/标题、来源语言、来源更新时间、知识库核查日期、状态、平台/地区、复核人和未决问题。页面可以写摘要，但官方来源仍是效力依据。

专题 frontmatter 的 `status` 表示规则页面生命周期（如 `current` / `future-dated`），`data/sources/source-registry.md` 的 `status` 表示上游源核验/监测状态；两套词表相互独立，不应混用。

Google 中文官方链接参数规范：`support.google.com` 优先使用实际可读的 `hl=zh-Hans`，`developer.android.com` 使用 `hl=zh-cn`；这些中文便利链接仅放入 `source_url_zh` 或正文便利引用，主 `source_url` 恒为英文。

## 翻译与冲突

中英文页面共享稳定 ID，但不假设完全相同。官方本地化页面落后时，要说明差距并标明编辑译文。来源冲突时分别保留义务，不能把平台政策、当地法律、社区证据和内部控制合成一条规则。

## 公开仓库安全

绝不发布凭据、客户数据、私密法律意见、未公开的执行细节、私密支持通知或保密供应商材料。
