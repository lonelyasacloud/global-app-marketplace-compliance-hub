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

### Disabled Hub-owned source replay adapter

`shared_source_replay.py` is a **manual, local-only candidate adapter**. It
does not fetch HTTP, install a scheduler, replace `watch_upstream.py`, run
publication code, send notifications, or change the production baseline.

```bash
python scripts/shared_source_replay.py --plan
mkdir -m 700 -p .private
python scripts/shared_source_replay.py \
  --sources apple.asc-release-notes google-play.policy-announcements \
  --manifest /absolute/path/to/replay-fixtures/manifest.json \
  --checked-at 2026-12-26T06:05:00Z \
  --state .private/shared-state.json --output .private/shared-report.json
```

The fixture manifest is keyed by exact HTTPS transport URL. Each value contains
`file` (a sibling UTF-8 capture basename), `status`, `final_url`,
`captured_at` (time-zone-aware capture timestamp), and optional `headers`.
The adapter reuses the existing Hub radar parsers with one capture read per
transport key. It retains path, query including locale, and all query IDs, and
strips only fragments for transport. It does not guess redirects or aliases.
An optional `--p1-replay` accepts an existing extension replay checkpoint and
projects only the two Hub-owned route pending records; P1's Jiangsu sources are
excluded. The Apple RSS and Android Atom Hub routes expose candidate metadata
for their P1 replay consumers but do not run or schedule the older P1 detector.

Source ownership and exact endpoints are checked. Candidate identity is a
source observation identity, not an event ID. Distinct GUIDs or native item
identities sharing a URL remain separate. All three fact dates are null;
index/feed/page date annotations remain explicitly unclassified or retain their
source-specific roles. Original announcement bodies and P1 excerpts are not
exported. All outputs have `publication_allowed=false`, and replay does not
report a live success. Existing link-inventory results may have dropped query
parameters; they are expressly marked for locator review. No calendar or RSS
promotion is supported.

Captured 429 responses honor bounded Retry-After; failed transport, challenge,
unreviewed redirect or parser failure is held, not a policy signal. A 304 only
means replay-not-modified after a previous successful parse in the same replay
checkpoint. Identical response replays do not requeue the same version. Pending
metadata still requires editorial verification. Each source-selection plan has
its own checkpoint; changing source ownership or plan requires a separate
checkpoint. Use separate files for state and candidate report. Both reside
under the ignored `.private/` directory and are written with mode 0600.

The current 44 configured Hub subscriptions yield 42 distinct transport
resources; there are two exact duplicate URLs used by different radar parsers.
This replay demonstrates potential shared-read savings; **it does not reduce
the existing scheduled live radar's requests**. A separately reviewed transport
handoff/lock and actual live deployment would be needed before claiming that.

### Disabled manual shared transport pilot

`shared_source_transport.py` builds on the replay adapter and uses the
existing watch evaluator. There is no automatic entry point. Only explicitly
selected existing Hub source IDs may be requested, at most **two distinct
transport URLs per manual run**. Do not launch multiple cache roots to bypass
the minimum interval. P1 remains a candidate consumer, not a second owner.

```bash
mkdir -m 700 -p .private .private/shared-cache
python scripts/shared_source_transport.py --manual-live \
  --sources apple.app-review-guidelines apple.guidelines-link-inventory \
            google-play.consolidated-policy google-play.policy-center-link-inventory \
  --cache-dir .private/shared-cache \
  --state .private/manual-live-state.json --output .private/manual-live-report.json
```

The strict canonical transport URL retains locale/query identity; same-key
in-flight requests share one future, and an OS file lock plus atomic mode-0600
private cache prevents cross-process duplicate requests within the same cache
root. Different keys can run concurrently. The default 15-minute minimum fresh
interval reuses the same validated representation, preserving the capture
timestamp. Conditional requests after that interval use cached ETag/
Last-Modified values; a 304 requires a verified prior representation and
validator, and parser-input 200 is not the actual HTTP 304. HTTP 429 respects
bounded Retry-After; other failures, challenge shells and redirects are held
with backoff, no stale body is presented as a fresh success. A deferred skip
never increments the source parser failure counter or pretends a new request. Redirects are
not automatically followed. A separate editorial check must approve any
canonical source/alias migration. Failed parsing is distinct from successful
transport; no policy candidate is generated for failures.

The per-source watch parser results are separate even when the transport URL
was shared. Candidate metadata records live/cached/conditional transport status
and capture time; official first publication, decision and effective dates
remain null. Earlier pending metadata may remain reviewable after a failed
transport but is not a new candidate or proof of current availability. The
tool writes only a private cache, separate live-candidate state and report.
No publication mode, workflow, notification or scheduler is called.

The Dec 26 manual proof used exactly two official GET attempts for four
subscriptions. Apple Review Guidelines returned HTTP 200 and both independent
parsers reported unchanged relative to prior baseline; Google Play consolidated
policy returned HTTP 301 on the configured original URL, was not followed,
and both parser subscriptions were held. The immediate second run reused
Apple's validated cache and deferred Google's redirect, with zero HTTP
requests and zero new candidates. The earlier Google baseline had a different
final URL; this is a source-migration review gap, not evidence of the
destination's current contents. These measurements are on the manual pilot,
not the existing scheduled production workflow.

#### Explicit Play canonical-only review switch (default off)

The original Play consolidated policy URL returned 301 in the Dec 26 pilot.
A separately authorized direct verification of the exact new canonical
`https://play.google/developer-content-policy/` at 06:16:17 UTC returned 200,
self-declared that canonical URL, and exposed actual policy text. The normalized
fingerprint matched the old baseline; 67 historical and 67 current inventory
URLs overlapped by 65. Two newly visible URLs (18977446 and 19029379) are
already covered by an existing Hub monitor and three existing calendar nodes
respectively. Two previously seen links were not listed; this is not a
withdrawal. No policy or date was newly established.

The optional `--reviewed-play-canonical` flag is **off by default** and is
accepted only with **exactly** the two existing original subscriptions:

- `google-play.consolidated-policy` (fingerprint)
- `google-play.policy-center-link-inventory` (inventory)

The source registry retains the original URL and source IDs. The manual
transport maps only that exact configured pair to the exact reviewed canonical,
without broadening the regular replay host allowlist, permitting another URL,
query or fragment, or following an arbitrary redirect. It cannot be mixed
with other source IDs. The existing scheduled watch is unchanged.

After separate approval to perform a live canary, use the authorized original
manual candidate state from the same checkout's private directory; do not
refetch the old 301 merely to construct a seed. This is a future opt-in command,
not an instruction to start a canary now:

```bash
python scripts/shared_source_transport.py --manual-live \
  --sources google-play.consolidated-policy google-play.policy-center-link-inventory \
  --cache-dir .private/shared-cache \
  --state .private/shared-cache/play-canonical-v1/state.json \
  --output .private/shared-cache/play-canonical-v1/report.json \
  --reviewed-play-canonical \
  --canonical-from-state .private/manual-live-state.json
```

The specified original state must be the already-existing ordinary manual
candidate state (copy that file privately into this checkout if authorized and
necessary; do not use an actual production baseline as the state argument).
The first canonical invocation requires this read-only seed. Later invocations
use the same canonical state path and omit `--canonical-from-state`. The
canonical cache namespace is separate, so no old ETag/Last-Modified crosses the
origin boundary. It preserves the original fingerprint/inventory entries in a
private comparison, leaves the old held status/cache unchanged, retains stable
IDs, and remembers old pending version IDs solely as deduplication tombstones,
without exporting the old pending rows. Known migration inventory URLs are
marked already covered. Other genuinely observed changes remain metadata leads
only, all fact dates unknown and publication disabled.

Rollback is to omit the flag and seed argument and use the original manual
state/output paths and shared cache root. Default mode rejects canonical
namespace state/cache paths. A rollback does not automatically follow the
301 or retry while the original resource is held. No mode may overwrite
transport cache files/locks with candidate state/report. There is no scheduled
activation or publishing route.

To validate without network, including the actual CLI entry with an injected
synthetic request, exact mapping, origin validators, retained old hold,
same-window concurrent one-request and rollback, run:

```bash
python -m unittest discover -s tests -p test_play_canonical_switch.py -v
python -m unittest discover -s tests -v
```

The previous actual direct canonical verification retained response metadata
but did not retain the raw publisher HTML; these flag tests intentionally use
synthetic captures and make no additional live requests.
