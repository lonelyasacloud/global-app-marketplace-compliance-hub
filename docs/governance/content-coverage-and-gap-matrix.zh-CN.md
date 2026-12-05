---
id: governance.content-coverage-gap-matrix
platform: shared
language: zh-CN
authority: editorial
status: current
kb_checked_at: 2026-12-05
review_due: 2027-01-05
regions: [global]
topics: [coverage, gaps, risk, ownership]
source_url: https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub
coverage_status: governance-summary
risk: high
owner: docs-ops
---

# 内容覆盖与缺口矩阵

## 当前基线

仓库当前有 132 对本地化页面：128 对专题页面，加上 4 对内部设计/实施记录页面。内容分布为 Apple 23 对、Google Play 89 对、Shared/运营 16 对（含内部记录）、地区地图 4 对。覆盖只表示存在页面，不表示专题完整，也不表示已经重新核验实时来源。

## 优先级

- **P0：** 来源可追溯性、双语元数据、日期、本地链接、报告和 CI 安全。
- **P1：** 隐私、付款、权限、安全、账户删除、SDK、地区分发和执行等平台义务。
- **P2：** 广度、历史索引、便利导航和未来产品接口。

## 本轮已完成或改善

- Apple 高风险独立专题：隐私清单、Required Reason API、App Privacy Details、ATT、IAP、订阅、外部购买、账户删除、儿童/UGC 和地区条款。
- 确定性的元数据/日期一致性、内部链接检查、覆盖率报告和每周来源健康检查。
- 平台地图、运营索引和治理页面的双语成对页面。

## 仍待补齐

- 为仍缺少 front matter `source_url`、`coverage_status` 或 `owner` 的旧页面补充稳定来源记录和负责人。
- 将现有欧盟、美国、巴西的 partial 地区地图继续扩展为按业务拆分的法规专题。
- 持续让 Google Play 快照页面与实时政策对齐，并把当前规则和未来预告分开。
- 决定未来工作台使用生成的 JSON 报告，还是使用版本化目录。

机器生成报告是度量来源；本页是编辑性解释和优先级列表。
