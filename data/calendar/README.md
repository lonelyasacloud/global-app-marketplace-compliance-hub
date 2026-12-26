# 商店合规日历数据 / Store Compliance Calendar Data

`events.json` 是商店合规日历的单一结构化来源。当前包含 47 张纯 Apple App Store / Google Play 官方节点卡：29 张具体日、12 张月份窗口、6 张待定/触发型观察卡。它同时供双语 Markdown 日历与 GitHub Pages 月历使用，并保留稳定的 `event_id`、来源、政策专题和实战手册映射。

`events.json` is the single structured source for the Store Compliance Calendar. It currently contains 47 pure Apple App Store / Google Play official milestone cards: 29 exact-day, 12 month-window, and 6 seasonal/TBD/trigger-based watchlist cards. It feeds both the bilingual Markdown calendar and the GitHub Pages calendar while preserving stable `event_id`, source, policy-topic, and field-playbook mappings.

## Schema / 数据结构

- `schema_version`: 当前为 `1`。
- `snapshot_date`: 倒计时基准日，格式为 `YYYY-MM-DD`。
- `timezone`: 当前为 `Asia/Shanghai`。
- `events`: 47 张独立排期卡数组；`platform` 仅允许 `apple` 或 `google-play`，每张卡必须有全局唯一、不可变的 `event_id`、状态、双语事项、已有 `kb_topic_stem` 与至少一个 Apple/Google 官方来源。

- `schema_version`: currently `1`.
- `snapshot_date`: countdown baseline in `YYYY-MM-DD` format.
- `timezone`: currently `Asia/Shanghai`.
- `events`: 47 atomic work-item cards; `platform` is restricted to `apple` or `google-play`, and every card has a globally unique immutable `event_id`, status, bilingual descriptions, an existing `kb_topic_stem`, and at least one Apple/Google official source.

## Precision rules / 精度规则

- `precision: day`: `date` is a valid ISO date and must match `month`. Only an upcoming day card receives a countdown.
- `precision: month`: `date` must be `null`; `month` is the only announced window. Never invent the first, fifteenth, or last day of a month and never calculate a synthetic countdown.
- `precision: window`: both `date` and `month` must be `null`; non-empty `window_label_zh` and `window_label_en` carry the seasonal, TBD, or trigger-based timing. These cards never occupy a month cell and never receive a countdown.
- `platform`: only `apple` and `google-play`; statutory, regulatory, and standards-only cards are excluded from this store calendar.
- A day card earlier than `snapshot_date` is rendered as a recently passed checkpoint, not as an upcoming deadline.

- `precision: day`：`date` 必须是与 `month` 一致的 ISO 日期；只有即将到来的日期卡显示倒计时。
- `precision: month`：`date` 必须为 `null`，`month` 是唯一已公告窗口。严禁补写月初、月中或月末日期，也不计算假倒计时。
- `precision: window`：`date` 与 `month` 都必须为 `null`，由非空 `window_label_zh` 与 `window_label_en` 表达季节、待公布或触发条件；这类卡不占月历格，也不设置倒计时。
- `platform`：仅允许 `apple` 与 `google-play`；法规、监管和纯标准节点不进入本商店日历。
- 日期早于 `snapshot_date` 的日精度卡渲染为近期已过日期节点（不自动视为已生效），不再进入 upcoming 倒计时。

## In-place promotion / 原地升级

当官方把仅有月份的节点细化到具体日期时，维护同一个 `event_id`，将 `precision` 从 `month` 原地改为 `day`、填入 `date`，并在 `history` 追加变更说明。不要复制出第二张卡，也不要改变政策专题或实战手册映射。

When an official source turns a month-only milestone into a specific day, keep the same `event_id`, promote `precision` from `month` to `day`, populate `date`, and append the change to `history`. Do not create a duplicate card or change its policy/playbook mapping.
