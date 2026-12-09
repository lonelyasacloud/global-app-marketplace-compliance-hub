# Interactive Store Compliance Calendar

`index.html` is a deterministic, single-file bilingual calendar generated from [`data/calendar/events.json`](../data/calendar/events.json) by:

```bash
python3 scripts/sync_calendar.py
```

`calendar/index.html` embeds the validated 16-card dataset and five public Field Playbook descriptors, so it works on GitHub Pages and offline via `file://` without a CDN or build step. The `deploy-calendar-pages.yml` workflow publishes only the calendar HTML and public calendar JSON.

`index.html` 是由 [`data/calendar/events.json`](../data/calendar/events.json) 经 `python3 scripts/sync_calendar.py` 确定性生成的双语单文件月历；它内嵌 16 张排期卡与 5 篇公开实战手册元数据，在 GitHub Pages 和本地 `file://` 下均无需外部 CDN 或构建步骤。`deploy-calendar-pages.yml` 只部署公开日历 HTML 与 JSON。
