---
id: internal.design.bilingual-compliance-knowledge-base
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [architecture, bilingual, docs-as-code, mkdocs]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main/docs/superpowers/specs/2026-11-27-bilingual-compliance-knowledge-base-design.md
coverage_status: internal-design-summary
risk: low
owner: docs-ops
---

# 双语合规知识库设计

[English](2026-11-27-bilingual-compliance-knowledge-base-design.en-US.md) · [原始混合语言设计](2026-11-27-bilingual-compliance-knowledge-base-design.md)

这是原始设计记录的中文阅读入口。设计将仓库定义为唯一人工内容源，将 GitHub 作为协作审查层，将 MkDocs 作为阅读和搜索层。

## 产品形态

公开阅读体验包含四个入口：Apple App Store、Google Play、地区要求和运营流程。专题页面展示平台、语言、权威级别、状态、复核日期、生效日期、来源链接、覆盖边界和相关发布控制。

## 内容契约

每个本地化页面使用稳定 ID，并以 `.en-US.md` / `.zh-CN.md` 成对存在。规范性摘要必须链接官方来源；未来生效要求必须保持未来状态；官方中文页面与英文存在差异时，要明确标注编辑译文。

## 交付阶段

原设计覆盖内容契约、双语导航与 Demo、静态文档站和运营模型。明确不在首版引入数据库、CMS、客户证据存储、上架保证或自动政策结论。

## 当前状态

后续的运营升级设计和计划已取代首版实施细节。本页是内部开发记录，不是平台政策来源。
