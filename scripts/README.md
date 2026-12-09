# Automation & Validation Scripts / 自动化校验与监控工具

📍 **返回仓库首页 / Repo Home:** [README.md](../README.md) · [中文首页](../README.zh-CN.md) · [English Home](../README.en-US.md)

所有脚本均仅依赖 **Python 3.9+ 标准库**（零第三方依赖；CI 运行于 Python 3.12），可直接在本地或 CI 运行：

| 脚本文件 / Script | 用途 / Purpose | 常用命令 / Typical Command |
| --- | --- | --- |
| [kb_core.py](kb_core.py) | 公共 YAML Front Matter 解析、受控词表定义与 GitHub GFM 锚点计算 | 内部公共模块 |
| [validate_kb.py](validate_kb.py) | 校验中英双语成对、全局稳定 ID、受控枚举、日期顺序、页首双语切换及零孤儿专题 | `python3 scripts/validate_kb.py` |
| [check_links.py](check_links.py) | 离线检查全库 Markdown 相对链接、GFM 标题 `#anchor` 与同语言互链一致性 | `python3 scripts/check_links.py --root .` |
| [normalize_github_ux.py](normalize_github_ux.py) | 幂等注入页首双语/地图导航条、标准化提示卡并收拢底部 `<details>` 审计折叠块 | `python3 scripts/normalize_github_ux.py` |
| [sync_calendar.py](sync_calendar.py) | 从结构化事件卡生成商店合规日历、精确日期倒计时与按月预告分组，并校验专题/实战手册链接 | `python3 scripts/sync_calendar.py --check-only` |
| [sync_indexes.py](sync_indexes.py) | 自动同步 Apple 6 大领域、Google Play 7 大业务域专题地图及全目录 `README.md` 引导卡 | `python3 scripts/sync_indexes.py` |
| [build_coverage_report.py](build_coverage_report.py) | 生成平台/风险/状态分布与 30 天待复核队列报告（JSON + Markdown） | `python3 scripts/build_coverage_report.py` |
| [watch_upstream.py](watch_upstream.py) | 监控 Apple/Google 官方 RSS、目录新增链接（`link_inventory`）、核心规范去噪指纹及到期复核队列 | `python3 scripts/watch_upstream.py --offline-only` |
| [build_digest_draft.py](build_digest_draft.py) | 汇总指定日期以来更新或即将生效的双语专题，成对落盘双周简报、幂等更新归档并生成 IM 发群通知卡 | `python3 scripts/build_digest_draft.py --auto-since --write-docs --skip-if-empty --broadcast-out build/digest/broadcast.txt` |
| [notify_webhook.py](notify_webhook.py) | 自适应飞书、企微、钉钉、Slack、Discord 与通用 HTTPS Webhook；未配置时静默退出 | `python3 scripts/notify_webhook.py --dry-run --webhook-url https://example.invalid/hook --title Test --body Hello` |
| [local_radar_agent_sync.py](local_radar_agent_sync.py) | 无告警零 Token 本地门控；有 `[Policy Radar]` 告警时生成固定任务提示词并可调用本地 Agent CLI | `python3 scripts/local_radar_agent_sync.py --print-launchd` |
| [check_source_health.py](check_source_health.py) | 并发巡检文档正文与来源台账中的全量公开 URL 可达性 | `python3 scripts/check_source_health.py --limit 50` |
| [backfill_metadata.py](backfill_metadata.py) | 为新增页面幂等补齐默认元数据与受控覆盖状态 | `python3 scripts/backfill_metadata.py --dry-run` |

云端闭环由 [`source-health.yml`](../.github/workflows/source-health.yml) 与 [`biweekly-digest.yml`](../.github/workflows/biweekly-digest.yml) 驱动；在 GitHub Actions Secret 中设置 `COMPLIANCE_WEBHOOK_URL` 即可接收策略雷达和简报 PR 通知。完整配置见[自动化巡检与群推送](../docs/operations/automation/automation-and-webhooks.zh-CN.md)。
