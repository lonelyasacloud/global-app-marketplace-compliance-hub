# Knowledge Base Operations Upgrade Design / 知识库运营升级设计

语言版本：[English](2026-12-05-knowledge-base-operations-upgrade-design.en-US.md) · [简体中文](2026-12-05-knowledge-base-operations-upgrade-design.zh-CN.md)。本文件保留为内部设计记录，语言版本用于独立阅读。

**设计日期：** 2026-12-05
**设计基线：** `main`，提交 `38e8810`
**适用仓库：** `global-app-marketplace-compliance-hub`

> **实施注记：** 本文的指标和缺口描述固定在设计基线提交；当前落地状态以 [覆盖与缺口矩阵](../../governance/content-coverage-and-gap-matrix.md)、[质量门禁说明](../../governance/quality-gates-and-automation.md) 和实施 ledger 为准。第一轮实现先使用 `data/sources/source-registry.md` 与页面 front matter，独立的 `data/catalog/*.yml` 目录保留为后续稳定 source ID 后的升级项。

## 1. 决策摘要

本项目已经完成双语合规知识库的第一阶段建设：内容目录、平台导航、来源说明、Demo、MkDocs 配置、基础 CI 和贡献模板均已存在。下一阶段不应直接跳到完整 SaaS，而应先把知识库变成可验证、可复核、可持续更新的合规内容基础设施。

采用三段式路线：

1. **A：内容治理优先。** 强化元数据契约、双语一致性、来源健康、链接检查、复核日期和 CI 门禁。
2. **B：结构化运营数据。** 将来源、截止日期、地区和覆盖状态抽取为稳定 ID 和机器可读目录，生成覆盖率和待复核报告。
3. **C：产品化工作台。** 在 A、B 稳定后，再建设按 App、平台、地区和功能生成检查清单的应用层。

这份设计只定义 A、B 的基础，并为 C 保留接口；不在本阶段引入账号系统、数据库、在线评估引擎或第二套内容源。

## 2. 现状与证据基线

截至设计基线，仓库的可观测状态如下：

| 指标 | 当前值 | 证据 |
| --- | ---: | --- |
| Git 跟踪文件 | 228 | `git ls-files` |
| `docs/` Markdown 文件 | 215 | 文件统计 |
| 英文专题页 | 102 | `scripts/validate_kb.py` 输出 |
| 中文专题页 | 102 | `scripts/validate_kb.py` 输出 |
| 双语配对 | 102 | `scripts/validate_kb.py` 输出 |
| 平台分布 | Google Play 86、Apple 12、Shared 4 | 页面 front matter 统计 |
| 当前校验 | 通过 | `python3 scripts/validate_kb.py` |
| 本地 MkDocs | 未安装 | `python3 -m mkdocs --version` 失败；CI 使用 Python 3.12 构建 |

已经存在的主要能力：

- [双语知识库设计](2026-11-27-bilingual-compliance-knowledge-base-design.md) 已定义内容层、导航层和站点层。
- [双语知识库计划](../plans/2026-11-27-bilingual-compliance-knowledge-base.md) 已完成导航、Demo、MkDocs 脚手架、Issue 模板和发布门禁的第一轮落地。
- [来源与编辑政策](../../governance/source-and-editorial-policy.md) 已定义权威级别、来源记录、翻译和公开仓库安全边界。
- [发布就绪清单](../../governance/release-readiness.md) 已定义合并前的人工检查项目。

已确认的结构性缺口：

- 当前校验主要检查字段存在、枚举值、语言后缀、配对文件和 Markdown 来源链接，尚未验证中英文 `id`、平台、权威级别和状态的一致性。
- 目前没有独立的 URL 健康检查、来源内容变更检测、复核队列或覆盖率报告。
- Apple 的 Privacy Manifest、Required Reason API、App Privacy Details、ATT、IAP、订阅、外部购买和区域条款尚未形成独立专题。
- `docs/regions/README.md` 仍把 EU、美国、中国、巴西列为计划覆盖；目前已有的独立地区专题集中在中国大陆 Apple 分发。
- Google Play 主题数量较大，但部分内容依赖 2026-10-24 快照，递归链接图、URL 审计 CSV、登录后页面和若干中文页面仍有明确覆盖边界。
- 仓库目前是文档站，不是带 App 适用性问卷、证据管理、版本关联和团队权限的合规工作台。

## 3. 意图、用户与成功标准

### 3.1 意图

让产品、研发、测试、隐私、法务和发布人员能够回答三类问题：

1. 这条要求来自哪个官方来源，什么时候核查过？
2. 它适用于哪个平台、地区、应用能力和发布阶段？
3. 如果今天要发布，哪些证据已准备、哪些缺口仍未解决？

### 3.2 目标

- 让每个双语专题具备可验证的来源、状态、核查日期、复核日期和覆盖边界。
- 让 CI 在合并前发现结构性错误、配对漂移、坏链接和日期语义错误。
- 让维护者能从机器可读目录生成来源台账、截止日期表、覆盖矩阵和待复核队列。
- 优先补齐 Apple 高风险缺口和区域覆盖缺口，同时保持现有 Google Play 主题的快照边界透明。
- 让文档站、GitHub 仓库和未来工作台使用同一套稳定 ID，而不是复制三份内容。

### 3.3 非目标

- 本阶段不把摘要改写成法律意见或平台批准保证。
- 本阶段不把所有官方页面全文镜像到仓库。
- 本阶段不引入数据库、CMS、账号系统或用户上传的客户合规材料。
- 本阶段不自动修改政策摘要、不自动把未来日期改写为当前要求。
- 本阶段不把社区经验、工程建议或广告/SDK 文档升级为平台规范性要求。

### 3.4 反目标

以下结果即使功能上“能运行”，也视为失败：

- 为了让 CI 变绿而删除 `partial`、`future-dated` 或来源访问失败说明。
- 用一个总的“合规通过”分数替代平台、地区、功能和证据边界。
- 让结构化目录成为与 Markdown 并列的第二份政策正文。
- 把网络抓取失败解释成政策变化。
- 在公开仓库中保存账号、客户 App 细节、签名、支持工单全文或内部证据。

## 4. 方案比较与选择

| 方案 | 做法 | 优点 | 代价与风险 | 结论 |
| --- | --- | --- | --- | --- |
| A 内容治理优先 | 先强化校验、来源、日期、链接、CI、覆盖报告，再补高风险内容 | 最贴合现有仓库；风险和迁移成本最低；能立即提升可信度 | 短期仍是文档产品，不提供在线 App 评估 | **第一阶段采用** |
| B 结构化数据优先 | 先把专题、来源、日期、地区全面迁移到 YAML/JSON，再生成站点 | 可筛选、可统计、易对接 API | 需要迁移 102 组页面；重复字段可能产生双重真相 | **在 A 稳定后采用** |
| C 直接产品化 | 直接开发问卷、数据库、账号、API 和团队工作台 | 产品形态完整，业务价值直观 | 范围扩大；权限、隐私、审计和法律责任显著增加 | **暂缓** |

选择 A → B → C 的原因是：当前最大风险不是缺少前端，而是来源时效、覆盖边界和内容一致性无法被系统验证。先修复这些基础，未来工作台才不会把不可靠的政策数据包装成自动化结论。

## 5. 目标架构

```text
官方来源 / 监管来源
        │
        ├── 人工复核与来源记录
        │       ├── data/sources/source-registry.md
        │       └── data/catalog/sources.yml
        │
        ├── 双语专题正文（唯一内容源）
        │       └── docs/**/*.en-US.md + docs/**/*.zh-CN.md
        │
        ├── 结构化运营目录
        │       ├── data/catalog/deadlines.yml
        │       └── data/catalog/regions.yml
        │
        ├── 确定性质量检查（PR 阻断）
        │       ├── scripts/validate_kb.py
        │       ├── scripts/check_links.py
        │       └── scripts/build_coverage_report.py
        │
        ├── 外部来源健康检查（定期运行）
        │       └── scripts/check_source_health.py
        │
        └── 生成物（不作为第二内容源）
                ├── coverage-report.json
                ├── source-health.json
                └── MkDocs site/
```

### 5.1 内容源边界

- Markdown 继续承载政策摘要、执行建议、证据说明和覆盖边界。
- Markdown front matter 承载该页面的本地元数据。
- `data/catalog/sources.yml` 承载跨页面可复用的来源身份、发布者、来源语言和复核状态。
- `data/catalog/deadlines.yml` 承载生效日期、截止日期、适用对象、地区和来源 ID。
- `data/catalog/regions.yml` 承载司法辖区、店面、适用对象和关联专题。
- 结构化目录不复制政策正文；页面只引用稳定 ID。
- 机器生成的报告放入构建目录或 CI artifact，不直接作为人工编辑的正文。

### 5.2 元数据演进

保留现有字段：

```yaml
id: stable.topic.id
platform: apple | google-play | shared | regional | operations
language: en-US | zh-CN
authority: normative | operational | regulatory | implementation-note | community | historical | editorial
status: current | future-dated | historical | partial | superseded
kb_checked_at: YYYY-MM-DD
review_due: YYYY-MM-DD
regions: [global]
topics: [topic]
```

分阶段新增：

```yaml
source_ids: [apple.app-review-guidelines]
coverage_status: detailed-summary
risk: high | medium | low
owner: platform-apple | platform-google | privacy | regional | operations
```

`implementation` 作为旧别名保留一个迁移周期；新页面统一使用 `implementation-note`。新增字段在第一阶段先对高风险和新建页面强制，完成存量迁移后再对所有本地化页面强制。

### 5.3 来源与日期语义

- `kb_checked_at` 是知识库实际核查日期，不等同于官方页面更新时间。
- `review_due` 是下一次人工复核日期，必须不早于 `kb_checked_at`。
- `effective_date` 是平台或法规生效日期，不得用来替代复核日期。
- `future-dated` 页面必须明确 `effective_date` 或在正文中明确说明日期仍待确认。
- 已过期的日期不删除；应改为 `historical`、`superseded` 或记录当前状态，并保留历史来源。
- 抓取失败、登录墙、缓存未命中和 HTTP 429 只记录为访问状态，不推断政策变化。

## 6. 分阶段交付

### M1：质量契约与自动门禁

交付 Schema 校验、双语元数据一致性、日期语义检查、离线内部链接检查、基础测试和 CI 统一 Python 版本。

**退出条件：** 现有 102 对页面通过；故意破坏配对、日期、来源和状态的 fixture 能稳定失败；PR 不需要访问外网即可完成确定性门禁。

### M2：高风险内容与覆盖矩阵

交付 Apple 隐私/支付/账户删除专题的缺口计划与第一批页面；维护 EU、美国、中国、巴西的区域覆盖矩阵；把 Google Play 快照的部分覆盖边界显式汇总。

**退出条件：** 所有 P0/P1 缺口有负责人、来源类型、复核日期和下一步；新增专题均为双语配对，并链接到覆盖矩阵。

### M3：结构化运营目录

交付来源、截止日期、地区目录和覆盖报告生成器；页面通过稳定 ID 关联来源和日期；CI 上传覆盖报告和来源健康报告。

**退出条件：** 能从仓库生成专题总数、平台分布、状态分布、逾期队列、缺来源队列和区域缺口报告，且不复制政策正文。

### M4：工作台准备

只定义未来应用层的稳定接口：专题 ID、来源 ID、地区 ID、截止日期 ID、证据类型和风险等级。暂不实现账号、数据库或客户数据存储。

**退出条件：** 未来产品可以读取结构化目录而不需要解析 Markdown 标题或依赖文件名猜测语义。

## 7. 约束与安全边界

- 所有政策结论必须可追溯到官方平台、监管机构或明确标注的社区证据。
- 公开仓库不保存凭据、客户 App 细节、内部审查材料、签名或私密支持沟通。
- 网络健康检查只读取公开页面，不自动提交表单、不登录控制台、不运行目标 App。
- CI Actions、Python 和 MkDocs 版本应固定到可审计的主版本/锁定文件；升级必须单独审查。
- 站点部署保持手动触发，直到 Pages、内容审查和回滚流程被维护者批准。

## 8. 验收标准

设计落地后，维护者应能完成以下流程：

1. 新增一组双语页面，校验器能发现缺失配对、元数据漂移和缺来源链接。
2. 更新一个来源，能在来源目录、页面 front matter、核查日期和复核队列中保持一致。
3. 添加一个未来截止日期，报告能区分生效日期、截止日期和内部完成日期。
4. 运行确定性检查时不依赖网络；运行来源健康检查时可单独查看访问失败和内容变化提示。
5. 从覆盖报告中找到 Apple 缺口、区域缺口、部分覆盖专题和即将复核专题。
6. MkDocs 站点仍从 `docs/` 生成，不产生第二份人工维护的政策正文。

