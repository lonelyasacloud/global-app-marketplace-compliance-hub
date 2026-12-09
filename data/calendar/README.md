# 商店合规日历数据 / Store Compliance Calendar Data

`events.json` 是商店合规日历的单一结构化来源。它同时供静态双语 Markdown 日历使用，也为后续月历界面保留稳定的 `event_id`、来源、政策专题和实战手册映射。

`events.json` is the single structured source for the Store Compliance Calendar. It feeds the bilingual Markdown calendar and preserves stable `event_id`, source, policy-topic, and field-playbook mappings for a later monthly UI.

## Schema / 数据结构

- `schema_version`: 当前为 `1`。
- `snapshot_date`: 倒计时基准日，格式为 `YYYY-MM-DD`。
- `timezone`: 当前为 `Asia/Shanghai`。
- `events`: 独立排期卡数组；每张卡必须有全局唯一、不可变的 `event_id`、`precision`、`month`、状态、双语事项与至少一个官方来源。

- `schema_version`: currently `1`.
- `snapshot_date`: countdown baseline in `YYYY-MM-DD` format.
- `timezone`: currently `Asia/Shanghai`.
- `events`: atomic work-item cards; every card has a globally unique immutable `event_id`, `precision`, `month`, status, bilingual descriptions, and at least one official source.

## Precision rules / 精度规则

- `precision: day`: `date` is a valid ISO date and must match `month`. Only an upcoming day card receives a countdown.
- `precision: month`: `date` must be `null`; `month` is the only announced window. Never invent the first, fifteenth, or last day of a month and never calculate a synthetic countdown.
- A day card earlier than `snapshot_date` is rendered as a recently passed checkpoint, not as an upcoming deadline.

- `precision: day`：`date` 必须是与 `month` 一致的 ISO 日期；只有即将到来的日期卡显示倒计时。
- `precision: month`：`date` 必须为 `null`，`month` 是唯一已公告窗口。严禁补写月初、月中或月末日期，也不计算假倒计时。
- 日期早于 `snapshot_date` 的日精度卡渲染为近期已生效节点，不再进入 upcoming 倒计时。

## In-place promotion / 原地升级

当官方把仅有月份的节点细化到具体日期时，维护同一个 `event_id`，将 `precision` 从 `month` 原地改为 `day`、填入 `date`，并在 `history` 追加变更说明。不要复制出第二张卡，也不要改变政策专题或实战手册映射。

When an official source turns a month-only milestone into a specific day, keep the same `event_id`, promote `precision` from `month` to `day`, populate `date`, and append the change to `history`. Do not create a duplicate card or change its policy/playbook mapping.
