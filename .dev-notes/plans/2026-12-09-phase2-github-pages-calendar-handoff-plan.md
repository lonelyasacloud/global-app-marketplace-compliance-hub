# Phase-2 Implementation Handoff Plan: Interactive GitHub Pages Store Compliance Calendar

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **🚨 CRITICAL IP & CLEAN-ROOM GUARDRAIL (CONTINUES FROM PHASE 1):**
> 1. **NEVER touch, read, stage, or copy anything from `playbooks/`!** `playbooks/` must remain `.gitignore`d with all 6 private `.html` files untouched on disk.
> 2. You MAY read `demo/index.html` (your own 34-line calendar UI prototype) to carry forward its visual palette (`#f8f7f2` / `#183d38`), accessible focus styles, responsive `2fr + 1fr` grid, and `星屿图鉴 / Star Isles` fictional preview, while keeping `demo/` in `.gitignore` untouched on disk.
> 3. Read [`.dev-notes/specs/2026-12-09-phase2-github-pages-calendar-design.md`](../specs/2026-12-09-phase2-github-pages-calendar-design.md) first, then execute Tasks 1 through 4 sequentially.

---

## Global Invariants

1. **Single Source of Truth:** `calendar/index.html` MUST be deterministically generated/updated by `scripts/sync_calendar.py` from `data/calendar/events.json` (no hand-edited drift). `python3 scripts/sync_calendar.py --check-only` MUST fail if `calendar/index.html` is out of sync with `data/calendar/events.json`.
2. **Zero External Dependencies / Zero CDN / Offline-Safe:** `calendar/index.html` must embed all CSS, JS, and `<script id="calendar-data" type="application/json">` inline so it opens with zero network requests and zero `file://` CORS errors.
3. **Precision Iron Rule in UI:**
   - `precision === "day"` → Placed inside the exact day cell on the monthly grid AND displays live `Asia/Shanghai` day countdown.
   - `precision === "month"` → **NEVER** placed in any day cell (not day 1, not day 30/31) and **NEVER** given a day countdown; rendered exclusively in the dedicated **「本月已公告 · 日期待定 / Announced This Month · Exact Date TBD」** panel (right column on desktop, stacked below monthly grid on mobile).
4. **Python 3.9+ Compatibility &KB Gates:** Keep `from __future__ import annotations`, stdlib only, zero internal jargon (`交接单`, `handoff plan`, `spec`) in `docs/`, `README*`, or `calendar/index.html`.

---

## Task 1: Extend `scripts/sync_calendar.py` to Render `calendar/index.html` (+ Unit Tests)

1. Extend `scripts/sync_calendar.py`:
   - Add `--html-out` flag (default `Path("calendar/index.html")`).
   - Build a clean JSON payload embedded safely in `<script id="calendar-data" type="application/json">` (escape `</script` as `<\/script` for HTML safety!) containing:
     - `snapshot_date`, `timezone` (`Asia/Shanghai`), `repo_blob_base` (`https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main`), `repo_home` (`https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub`),
     - All 16 validated events from `data/calendar/events.json`,
     - The 5 public Field Playbook sample descriptors (`title_zh`, `title_en`, `summary_zh`, `summary_en`, `stem` under `docs/operations/field-playbooks/...`).
   - Render `calendar/index.html` implementing all visual, accessibility, and interactive features in the Design Spec:
     - Header bar: Hub branding link back to GitHub repo, link to Markdown Calendar & Field Playbooks Hub, Print/PDF friendly `@media print` rule, and `简体中文 / English` toggle button (`?lang=en` URL parameter + `localStorage` persistence with safe `try/catch` fallback).
     - **Urgent Countdown Ribbon:** Live `Asia/Shanghai` countdown chips for upcoming `precision === "day"` milestones; clicking a chip navigates the monthly view to that event's month and scrolls/highlights `#<event_id>`.
     - **Filter & Month Navigation Bar:** `← / →` month buttons, quick-jump pills for all active months in `events.json` (showing matching count per month, e.g. `2027-01 (5)`, `2027-02 (1)`, `2027-03 (1)`, `2027-04 (6)`, `2027-08 (2)`), plus `Platform`, `Category`, and `Precision` (`All / Confirmed Date / Month Window`) filters + `Reset` button.
     - **Two-Column Responsive Main Area:**
       - Left (`2fr`): 7-column `Mon–Sun` monthly grid highlighting `precision === "day"` dates (and marking today's date in `Asia/Shanghai` if viewing current month).
       - Right (`1fr`, stacking below grid on mobile): **「本月已公告 · 日期待定 / Announced This Month · Exact Date TBD」** panel for `precision === "month"` cards of the selected month.
     - **Confirmed-Date Cards Section (`本月已定具体日节点`)** below the grid for the selected month's `precision === "day"` cards + an expandable **「跨月全量匹配清单 / All Matching Milestones Across Months」** `<details>` view so users filtering by e.g. `Screenshots` or `Google Play` can see all matching items across `Jan–Aug 2027` at a glance!
     - **Each Event Card:** Shows Platform, Category, Date/Month, `source_tier` badge, live `Asia/Shanghai` countdown (ONLY when `precision === "day"`), Applies-to, Required Action, Checked date, all Official Source links (`target="_blank" rel="noreferrer"`), Hub Policy Topic link (`.zh-CN.md` or `.en-US.md` matching active UI language), and Field Playbook Sample link (when `playbook_stem` is present).
     - **Field Playbooks Directory Footer:** Links all 5 public CC BY 4.0 Field Playbook sample chapters + retains the expandable fictional `星屿图鉴 / Star Isles` preview!
   - Update `--check-only` in `scripts/sync_calendar.py` so it verifies **both** `docs/operations/deadlines/README.{zh-CN,en-US}.md` AND `calendar/index.html` match expected output.
   - Also create `calendar/README.md` (concise bilingual note explaining `calendar/index.html` is auto-generated from `data/calendar/events.json` via `python3 scripts/sync_calendar.py` and deployed via GitHub Pages).

2. Expand `tests/test_sync_calendar.py`:
   - Verify `calendar/index.html` generation embeds all 16 `event_id`s, contains zero external `<script src="http...">` or `<link href="http...">` CDN dependencies, escapes `</script` safely, and fails `--check-only` if `calendar/index.html` is modified manually.

---

## Task 2: Add Zero-Build GitHub Pages Deployment Workflow (`.github/workflows/deploy-calendar-pages.yml`)

Create `.github/workflows/deploy-calendar-pages.yml`:
- Name: `Deploy store compliance calendar`
- Triggers:
  ```yaml
  on:
    push:
      branches: [main]
      paths:
        - "calendar/**"
        - "data/calendar/**"
        - "scripts/sync_calendar.py"
        - ".github/workflows/deploy-calendar-pages.yml"
    workflow_dispatch:
  ```
- Minimal permissions & concurrency:
  ```yaml
  permissions:
    contents: read
    pages: write
    id-token: write

  concurrency:
    group: "pages"
    cancel-in-progress: false
  ```
- Single job (`deploy-calendar`, `runs-on: ubuntu-latest`, `environment: name: github-pages, url: ${{ steps.deployment.outputs.page_url }}`):
  1. `actions/checkout@v4`
  2. `actions/setup-python@v5` (`python-version: "3.12"`)
  3. Verify sync integrity: `python scripts/sync_calendar.py --check-only`
  4. Assemble minimal `_site/` artifact (**ONLY** public calendar files—never workspace root!):
     ```bash
     mkdir -p _site/calendar
     cp calendar/index.html _site/index.html
     cp calendar/index.html _site/calendar/index.html
     cp data/calendar/events.json _site/events.json
     cp data/calendar/events.json _site/calendar/events.json
     touch _site/.nojekyll
     ```
  5. `actions/configure-pages@v5`
  6. `actions/upload-pages-artifact@v4` (`path: _site`)
  7. `id: deployment` → `actions/deploy-pages@v4`

Also check `.github/workflows/biweekly-digest.yml`: since `sync_calendar.py --as-of` updates `calendar/index.html` alongside `docs/`, ensure `git status --porcelain docs/ calendar/ data/calendar/` and `git add docs/ calendar/ data/calendar/` are included in `biweekly-digest.yml` so bi-weekly PRs stay 100% green under `validate-docs.yml`'s `sync_calendar.py --check-only` check! (CRITICAL catch — verify this in `biweekly-digest.yml`!)

---

## Task 3: Add Live Interactive Calendar Links in Entry Docs

Update entry pages with the online interactive calendar URL `https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/` (alongside the local GitHub Markdown calendar link):
1. `scripts/sync_calendar.py` (in `docs/operations/deadlines/README.{zh-CN,en-US}.md` top intro callout): Add a prominent **`🗓️ 在线交互式合规月历（支持月历网格、多维筛选与实时倒计时） / Interactive Monthly Calendar View`** link pointing to `https://lonelyasacloud.github.io/global-app-marketplace-compliance-hub/`!
2. Root `README.md`, `README.zh-CN.md`, `README.en-US.md`, `docs/operations/field-playbooks/README.{zh-CN,en-US}.md`, and `docs/governance/quality-gates-and-automation.{zh-CN,en-US}.md`: Add the interactive GitHub Pages Monthly Calendar URL alongside the Markdown calendar link and document `deploy-calendar-pages.yml`.

---

## Task 4: Mandatory Verification Gates & Clean Commit

Run all 6 gates below and confirm **zero errors**:

```bash
# 1. Regenerate calendar Markdown + HTML, UX headers, and all indexes, then verify check-only
python3 scripts/sync_calendar.py
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py
python3 scripts/sync_calendar.py --check-only

# 2. Run all unit tests
python3 -m unittest discover -s tests -v

# 3. Validate KB (167 pairs, 0 table mismatches, 0 orphans)
python3 scripts/validate_kb.py

# 4. Validate all local Markdown links & anchors
python3 scripts/check_links.py --root .

# 5. Verify clean-room IP isolation, zero external CDN in calendar/index.html, and zero jargon/privacy leaks
python3 -c '
from pathlib import Path
import json, re, subprocess, sys

tracked = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
status = subprocess.check_output(["git", "status", "--porcelain"], text=True)
assert not any(f.startswith(("playbooks/", "Field Playbooks/", "demo/")) for f in tracked), "CRITICAL: playbooks/ or demo/ tracked!"
status_paths = [(line[3:] if len(line) >= 3 else "") for line in status.splitlines()]
assert not any(path.startswith(("playbooks/", "Field Playbooks/", "demo/")) for path in status_paths), f"CRITICAL: private roots changed! {status}"
assert len(list(Path("playbooks").glob("*.html"))) == 6, "Local playbooks/*.html modified!"

html = Path("calendar/index.html").read_text(encoding="utf-8")
assert not re.search(r"<(?:script|link)\b[^>]+(?:src|href)=[\"'\'']https?://", html, re.I), "External CDN found in calendar/index.html!"
m = re.search(r"<script id=\"calendar-data\" type=\"application/json\">(.*?)</script>", html, re.S)
assert m, "Missing embedded calendar-data JSON!"
payload = json.loads(m.group(1))
ev_count = len(payload["events"])
assert ev_count == 16, f"Expected 16 events, got {ev_count}"

for rel in tracked:
    if rel.startswith(".dev-notes/"):
        continue
    p = Path(rel)
    if not p.is_file():
        continue
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for i, line in enumerate(txt.splitlines(), 1):
        if "/Users/" in line:
            raise SystemExit(f"Privacy leak {rel}:{i}")
        if (rel.startswith(("docs/", "calendar/", "README"))) and re.search(r"交接单|handoff plan|handoff spec|clean-room", line, re.I):
            raise SystemExit(f"Internal jargon {rel}:{i}: {line}")
print("Phase-2 calendar HTML, clean-room isolation, and prose checks 100% passed!")
'
```

Stage and commit all intended files (`calendar/`, `scripts/`, `docs/`, `tests/`, `.github/workflows/`, `README*`, `.dev-notes/`), push to `origin/main`, and confirm `git status -s` is completely empty! **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
