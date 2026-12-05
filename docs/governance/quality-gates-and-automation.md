# Quality Gates and Automation / 质量门禁与自动化优化方案

语言版本：[English](quality-gates-and-automation.en-US.md) · [简体中文](quality-gates-and-automation.zh-CN.md)。本文件保留双语方案兼容入口。

**基线日期：** 2026-12-05
**适用范围：** Markdown 内容、front matter、来源目录、截止日期、地区目录、MkDocs 构建和 GitHub Actions
**原则：** 自动化验证结构与可追溯性；人工判断政策含义、适用范围和法律结论。

## 1. 当前门禁基线

当前仓库已经有：

- `python3 scripts/validate_kb.py`：检查双语文件配对、核心 front matter、枚举值、日期语义、追踪字段、Markdown 来源链接和双语元数据 parity。
- `python3 -m unittest discover -s tests -v`：验证校验器、链接检查、覆盖率报告和来源健康分类器。
- `python3 scripts/check_links.py --root docs`：离线检查本地 Markdown 目标。
- `python3 scripts/build_coverage_report.py`：生成平台、状态、复核队列、来源字段和 owner 覆盖率报告。
- `python3 scripts/check_source_health.py`：检查专题正文、front matter 和来源台账中的公开外部 URL。
- `mkdocs build --strict`：在 `docs-site.yml` 中执行严格文档站构建。
- `validate-docs.yml`：在 Push 和 Pull Request 时运行知识库校验。
- `docs-site.yml`：在 Pull Request 和 `main` Push 时构建站点，Pages 部署由 `workflow_dispatch` 触发。
- 新专题、来源刷新和翻译复核 Issue 表单。

当前不足：

- 校验器已经严格比较双语页面的 `id`、平台、权威级别和状态；source ID 目录和锚点语义仍是后续增强项。
- 本地链接检查已独立，外部来源检查在单独的定时工作流中运行。
- 覆盖率、待复核和来源健康报告已经自动生成；截至 2026-12-05，覆盖报告显示本地化页面的 `source_url`、`coverage_status` 和 `owner` 缺口均为 0。
- 定期外部来源健康工作流已经建立；其结果默认是审查信号，不自动改写内容。
- 校验和站点工作流已统一到 Python 3.12。
- 文档依赖使用兼容范围，尚未形成经过审查的锁定升级流程。

## 2. 目标门禁分层

| 门禁 | 检查内容 | 运行时机 | 阻断级别 | 目标命令/产物 |
| --- | --- | --- | --- | --- |
| G1 页面结构 | front matter、字段类型、枚举、日期格式 | 本地、PR、main | 阻断 | `python3 scripts/validate_kb.py` |
| G2 双语一致性 | 文件配对、`id`、平台、权威、状态、语言链接 | 本地、PR、main | 阻断 | G1 输出 parity errors |
| G3 来源身份 | front matter 来源 URL、正文官方链接、来源台账和高风险页面的来源字段 | 本地、PR、main | 新页面阻断；来源家族和稳定 source ID 仍由后续目录化增强 | `data/sources/source-registry.md` + coverage report |
| G4 内部链接 | 本地路径、锚点、语言切换、导航目标 | 本地、PR、main | 阻断 | `python3 scripts/check_links.py --root docs` |
| G5 复核日期 | `review_due`、未来日期、逾期页面、owner | PR、main、月度报告 | 高风险逾期阻断；其他生成待办 | `build/coverage/coverage-report.md` 的 Review queue |
| G6 来源健康 | HTTP 状态、重定向、超时、访问失败、内容变化提示 | 每周定时、手动 | 默认不阻断，生成审查项 | `build/source-health/source-health.json` |
| G7 覆盖率 | 平台、地区、风险、状态、来源、缺口 | PR、main、月度复核 | 报告；P0 缺失可阻断 | `build/coverage/coverage-report.md` |
| G8 站点构建 | MkDocs strict、导航和渲染 | PR、main | 阻断 | `mkdocs build --strict` |
| G9 依赖/Actions | Python、MkDocs、Actions 版本和升级差异 | 依赖变更 PR | 阻断 | CI 配置审查 |
| G10 内容判断 | 政策语义、翻译、适用范围、法律边界 | 人工评审 | 阻断合并 | PR 模板与 CODEOWNERS |

## 3. 确定性检查与网络检查分离

### 3.1 PR 必须通过的离线门禁

PR 门禁不应因外部网站临时超时而不稳定。以下检查只使用仓库文件：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_kb.py
python3 scripts/check_links.py --root docs
python3 scripts/build_coverage_report.py \
  --docs docs \
  --output-dir build/coverage
mkdocs build --strict
```

这些命令应在本地和 CI 使用相同的 Python 主版本和依赖集合。报告写入 `build/`，不得提交生成站点或临时报告。

### 3.2 独立的来源健康检查

来源健康检查由 `.github/workflows/source-health.yml` 每周运行，也允许手动触发。它使用有界并发访问公开 URL，并保持报告顺序确定；不登录、不提交表单、不读取私有控制台数据。

每个来源至少记录：

```json
{
  "url": "https://developer.apple.com/app-store/review/guidelines/",
  "checked_at": "2026-12-05T00:00:00Z",
  "http_status": 200,
  "final_url": "https://developer.apple.com/app-store/review/guidelines/",
  "failure_class": null,
  "content_hash": "optional",
  "needs_review": false
}
```

访问失败的分类至少包括：`timeout`、`dns`、`http-4xx`、`http-5xx`、`redirect-loop`、`robots-or-access-limit`、`parse-error` 和 `unknown`。HTTP 429、缓存未命中、登录墙或页面访问限制不能自动转换为政策变更。

## 4. 脚本与数据目录职责

| 文件 | 职责 | 是否人工维护 |
| --- | --- | --- |
| `scripts/validate_kb.py` | 页面 Schema、双语配对、日期和字段语义 | 是，代码维护 |
| `scripts/check_links.py` | 本地 Markdown、锚点和语言链接解析 | 是，代码维护 |
| `scripts/check_source_health.py` | 公开来源可达性和变化提示 | 是，代码维护 |
| `scripts/build_coverage_report.py` | 生成平台、地区、状态、风险、复核和缺口报告 | 是，代码维护 |
| `data/sources/source-registry.md` | 来源家族、入口 URL、平台、权威和快照基线 | 是，内容维护 |
| 页面 front matter | `source_url`、`source_ids`、日期、地区、覆盖状态和 owner | 是，内容维护；coverage report 统计缺口 |
| `docs/operations/deadlines/README*.md` | 日期语义和核对规则；平台专题保存具体日期证据 | 是，内容维护 |
| `docs/regions/README*.md` | 司法辖区、店面、适用范围和负责人字段规则 | 是，内容维护 |
| `build/` | CI 临时报告和站点构建输出 | 否，生成目录 |

机器可读目录只保存可复用的结构和引用，不保存完整政策正文。Markdown 页面仍是读者看到的解释、边界和证据说明。

## 5. GitHub Actions 优化

### 5.1 `validate-docs.yml`

建议调整为：

1. 使用 Python 3.12。
2. 安装经过审查的文档依赖。
3. 运行标准库单元测试。
4. 运行 `validate_kb.py`。
5. 运行 `check_links.py`。
6. 生成覆盖报告并上传 artifact。
7. 在需要时运行 `mkdocs build --strict`，或由站点工作流负责构建并设置依赖关系。

所有确定性错误都应阻断合并，并输出文件路径、字段名、期望值和实际值。

### 5.2 `docs-site.yml`

建议调整为：

- 与校验工作流统一 Python 3.12。
- 先依赖知识库校验成功，再构建站点。
- 保持 Pages 部署为手动触发，直到发布审核流程正式启用。
- 构建失败时保留日志和必要的诊断报告。
- 生成站点不提交到仓库，不把 `site/` 当作内容源。

### 5.3 `source-health.yml`

建议配置：

- `schedule`：每周一次；另提供 `workflow_dispatch`。
- 权限：默认只读 `contents`，不允许自动写入正文。
- 产物：`source-health.json`、`source-health.md`；覆盖报告提供 `review_queue`。
- 失败策略：网络错误生成审查项；同一来源连续两次失败才建议升级为阻断；内容变化只标记 `needs_review`。
- 后续如需自动创建 Issue，必须单独审查 token 权限和脱敏规则。

## 6. 内容质量门禁

### 6.1 新页面

新建专题必须具备：

- 稳定 `id` 和双语文件。
- 平台、语言、权威级别、状态、地区和主题。
- `kb_checked_at`、`review_due` 和来源身份。
- 至少一个官方或明确标识的证据来源。
- 适用范围、排除范围、日期语义和访问限制。
- 发布证据或验证材料建议。
- 相关专题、下一步行动和回到官方原文的链接。

### 6.2 来源刷新

来源刷新 PR 必须说明：

- 原来源 URL 和新 URL（如发生变化）。
- 官方页面更新日期与知识库核查日期。
- 当前、未来、历史、部分或取代状态。
- 是否影响中文页面、平台地图、截止日期和发布清单。
- 访问失败是否为网络/权限限制，而不是政策变化。
- 未解决问题和下一次复核触发条件。

### 6.3 翻译复核

翻译复核必须分别检查：

- 义务强度是否改变。
- 日期和适用地区是否一致。
- 官方语言差异是否明确。
- 编辑翻译是否被误写成官方文本。
- `future-dated`、`partial`、`historical` 和社区证据边界是否保留。

## 7. 报告指标与目标

第一阶段先记录基线，不把所有指标立即设置为零容忍：

| 指标 | 目标 |
| --- | --- |
| 双语配对缺失 | 0 |
| 双语核心元数据漂移 | 0 |
| 确定性内部坏链接 | 0 |
| 无来源的规范性新页面 | 0 |
| 高风险页面逾期且无 owner/解释 | 0 |
| `partial` 页面隐瞒访问边界 | 0 |
| 未标注的未来生效日期 | 0 |
| 来源健康报告覆盖率 | 100% 的已登记高风险来源 |
| 区域缺口有负责人和下一触发条件 | 100% |
| 站点严格构建 | 每次 PR 和 main Push 通过 |

建议每月查看一次：新增专题数、刷新来源数、逾期页面数、部分覆盖页面数、坏链接数、区域覆盖变化、翻译复核项和 CI 失败原因。

## 8. 失败处理与升级

1. **确定性校验失败：** 修复页面或脚本后重新运行，不允许带错误合并。
2. **外部来源暂时不可访问：** 记录失败分类和时间；保留旧来源证据，不改写为新结论。
3. **来源内容发生变化：** 创建来源复核任务，比较义务、日期、地区和语言差异后再改页面。
4. **来源被重定向或删除：** 记录最终 URL、历史链接和替代来源；不凭标题猜测页面等价性。
5. **政策含义不确定：** 保持 `partial` 或 `unknown` 边界，要求平台/隐私/法务角色人工复核。
6. **站点构建失败：** 先检查导航、相对链接和依赖版本，不直接删除页面或降低 `strict`。

## 9. 分阶段落地

### 阶段一：确定性质量门禁

实现 `validate_kb.py` parity/date 检查、`check_links.py`、单元测试、统一 Python 版本和 PR artifact。

### 阶段二：来源与覆盖运营

维护来源台账、页面日期/地区字段、覆盖报告和每周来源健康报告；待页面规模和字段稳定后再引入独立机器目录。

### 阶段三：内容缺口治理

按 [内容覆盖与缺口矩阵](content-coverage-and-gap-matrix.md) 补 Apple 高风险专题和区域专题；每一批内容都必须通过阶段一和阶段二门禁。

### 阶段四：产品读取接口

在不引入客户数据和账号的前提下，为未来工作台定义稳定 ID、风险等级、证据类型和适用性字段。

## 10. 完成定义

质量自动化升级完成的最低条件：

- PR 无网络也能完成确定性校验。
- 双语页面的核心元数据可以被自动比较。
- 内部链接、来源 ID 和日期语义有明确失败输出。
- 每周能生成来源健康和复核队列报告。
- 每月能生成覆盖与缺口报告。
- CI、站点和报告都不产生第二套人工维护的政策正文。
- 所有自动化都保留人工判断边界，不把访问状态、社区证据或未来日期误写成当前政策结论。

