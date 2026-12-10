# Tier-2 (Direction A — Finale) Implementation Handoff Plan (For Delegated Coding Agent)

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **Instructions for the Executing Agent:**
> Read [`.dev-notes/specs/2026-12-06-tier2-a-new-markets-and-age-signals-design.md`](../specs/2026-12-06-tier2-a-new-markets-and-age-signals-design.md) first. Execute Tasks 1 through 5 sequentially. Obey all `scripts/kb_core.py` enums, same-locale link rules, Python 3.9 stdlib constraints, and `SECURITY.md` sanitization rules. At Task 5, stage and commit **both** feature changes and `.dev-notes/` so `git status -s` ends 100% empty.

---

## Global Invariants (Zero Exceptions)

1. **Controlled Vocabulary (`scripts/kb_core.py`):**
   - `platform`: `apple | google-play | shared | regional | operations`
   - `authority`: `normative | operational | implementation | editorial | regulatory | historical | implementation-note | community`
   - `status`: `current | future-dated | historical | partial | superseded`
   - `coverage_status`: `detailed-summary | partial-summary | entry-map | editorial-index | governance-doc | historical-record | comparison-matrix`
   - `risk`: `high | medium | low`
   - `owner`: `platform-apple | platform-google | privacy | payments | regional | trust-safety | release | operations | docs-ops`
2. **External `source_url`:** Every page where `authority != editorial` MUST have an external `https://...` official URL in `source_url`.
3. **Same-Locale Relative Links (`scripts/check_links.py`):**
   - `*.zh-CN.md` links ONLY to `*.zh-CN.md` (except explicit `English` / `en-US` language toggle labels).
   - `*.en-US.md` links ONLY to `*.en-US.md` (except explicit `简体中文` / `zh-CN` language toggle labels).
4. **Zero Internal Jargon in Reader Docs:** Never write `"交接单"`, `"handoff plan"`, `"handoff spec"`, or `"wave"` anywhere in `docs/` or root `README*`.
5. **Python 3.9 Compatibility:** `from __future__ import annotations`, stdlib only, no backslashes inside `{...}` f-strings.

---

## Task 1: Author 5 Paired Bilingual Regional & Age-Assurance Playbooks (`10` Files, ~150–210 Lines Each)

Every regional map MUST follow a practical **6-section engineering & compliance layout**:
1. **Jurisdiction Scope & Regulatory Boundary** (distinguishing statutory rules from store program entitlements; not formal legal advice)
2. **Apple App Store ↔ Google Play Local Program & Billing Matrix**
3. **Local Statutory Blockers (Payments / Consumer / Gaming / Telecom / Privacy)**
4. **Age Assurance, Content Ratings & Minor Protection**
5. **Storefront Isolation & Technical Architecture Traps**
6. **Pre-Release Go/No-Go Evidence Checklist & Official Portals**

### 1.1 `docs/regions/japan/app-marketplace-release.{zh-CN,en-US}.md`
```yaml
---
id: regions.jp.app-marketplace-release
platform: regional
language: zh-CN # (en-US in English file)
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [JP]
topics: [regional, japan, msca, alternative-billing, tokushoho, prepaid-coins, gacha]
source_url: https://developer.apple.com/app-store/review/guidelines/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---
```
- **Must cover:**
  - **Japan Mobile Software Competition Act (`MSCA` / スマホソフトウェア競争促進法):** Apple Japan options (Alternative App Marketplaces + Notarization, alternative in-app payment processors & external web purchase links presented alongside Apple IAP under Japan-specific entitlements/terms, child-safety restrictions on external links for Kids/under-13) ↔ Google Play Japan User Choice Billing (`answer/12564438`) & external payment program transitions (`answer/14954497`), side-by-side choice screens, and transaction reporting.
  - **Specified Commercial Transactions Act (`特定商取引法` / Tokushoho):** Mandatory in-app Japanese disclosure page (`特定商取引法に基づく表記`: legal seller name, representative, address, phone/contact, price, delivery timing, defect/cancellation/refund terms).
  - **Payment Services Act (`資金決済法` / PSA):** Prepaid Payment Instruments (`前払式支払手段` / `資金決済法に基づく表示`) — strict ledger separation between **paid coins (`有償コイン`)** and **free bonus coins (`無償コイン`)**, unused balance reporting/security-deposit triggers at statutory record dates (Mar 31 / Sep 30), and statutory advance refund workflow when discontinuing an app or virtual currency in Japan.
  - **JOGA / Consumer Affairs Agency Gacha (`コンプガチャ` ban & item-level probability display) + CERO / IARC ratings + APPI privacy rules.**

### 1.2 `docs/regions/south-korea/app-marketplace-release.{zh-CN,en-US}.md`
```yaml
---
id: regions.kr.app-marketplace-release
platform: regional
language: zh-CN # (en-US in English file)
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [KR]
topics: [regional, south-korea, alternative-billing, grac, probability-items, pipa]
source_url: https://developer.apple.com/support/storekit-external-entitlement-kr/
source_url_google: https://support.google.com/googleplay/android-developer/answer/12564438?hl=en
coverage_status: detailed-summary
risk: high
owner: regional
---
```
- **Must cover:**
  - **South Korea Telecommunications Business Act Alternative Billing:**
    - Apple: `com.apple.developer.storekit.external-purchase` (`KR` storefront only — app binary using this entitlement can ONLY be distributed on the South Korean App Store, requires approved PSPs, mandatory StoreKit External Purchase modal sheet, and monthly commission reporting).
    - Google Play: South Korea alternative billing / User Choice Billing (`Play Console > Monetization settings > Alternative billing`, 4% service fee reduction when user selects alternative billing, PCI-DSS & 24-hour transaction reporting API).
  - **GRAC (`게임물관리위원회`) Game Classification & Statutory Probability-Item (`확률형 아이템`) Law:** Mandatory age-rating certificate requirements for restricted (`19+` / casino-like) games vs IARC self-rating scope; **Game Industry Promotion Act** mandatory numerical probability disclosure inside the game AND on official web/store notices (covering paid, hybrid paid+free, and variable-rate gacha—severe statutory penalties for false odds vs live server config!).
  - **MOGEF Youth Protection Act (`청소년보호법`):** Adult authentication requirements for `19+` apps/content harmful to juveniles.
  - **PIPA (`개인정보 보호법`):** Granular mandatory vs optional consent checkboxes (`[필수]` vs `[선택]` — cannot block core service when user declines optional marketing consent!), cross-border data transfer disclosures (recipient name, country, items, purpose, retention), and domestic representative designation triggers.

### 1.3 `docs/regions/uk/app-marketplace-release.{zh-CN,en-US}.md`
```yaml
---
id: regions.uk.app-marketplace-release
platform: regional
language: zh-CN # (en-US in English file)
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [UK]
topics: [regional, uk, online-safety-act, dmcca, childrens-code, trader-status, subscriptions]
source_url: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---
```
- **Must cover:**
  - **UK Online Safety Act (`OSA` / Ofcom):** Scope covering user-to-user services (UGC, social, chat, multiplayer, interactive AI sharing) and search services accessible to UK users; mandatory **Illegal Harms Risk Assessment**, **Children's Access & Children's Risk Assessment**, and **"Highly Effective Age Assurance" (`HEAA`)** (note: simple self-declaration checkbox or easy-bypass birthday picker fails Ofcom's HEAA standard for primary priority content harmful to children!).
  - **UK DMCCA (`Digital Markets, Competition and Consumers Act`) Subscription & Consumer Rules:** Pre-contract summary information, explicit trial-to-paid and periodic renewal reminder notices, frictionless in-channel cancellation (matching sign-up ease), and strict ban on fake/incentivized consumer reviews.
  - **UK & EEA Trader Status Verification:** Google Play `Trader status declaration` (`answer/17594752` — **2027-02-01** global declaration deadline, **2027-03-01** public address/phone/DUNS display; distributing in the UK makes commercial developers eligible/required to assess Trader obligations rather than taking the "not distributed in EEA/UK" shortcut!) + Apple trader disclosures.
  - **UK GDPR & ICO Age Appropriate Design Code (`Children's Code`):** 15 standards for services "likely to be accessed by under-18s" (geolocation off by default, profiling off by default, no nudge/dark-pattern privacy weakening).

### 1.4 `docs/regions/southeast-asia/app-marketplace-release.{zh-CN,en-US}.md`
```yaml
---
id: regions.sea.app-marketplace-release
platform: regional
language: zh-CN # (en-US in English file)
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [SEA, ID, VN, SG]
topics: [regional, southeast-asia, indonesia, pse, igrs, vietnam, game-license, singapore, imda]
source_url: https://support.google.com/googleplay/android-developer/answer/11950272?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/
coverage_status: detailed-summary
risk: high
owner: regional
---
```
- **Must cover a Country-by-Country Takedown & Licensing Gate Matrix across `Indonesia`, `Vietnam`, and `Singapore`:**
  1. **Indonesia (`ID`):**
     - **Komdigi (formerly Kominfo) `PSE Lingkup Privat` Registration:** Mandatory registration for foreign & domestic private electronic system operators serving Indonesian users/transactions; risk of ISP access blocking or government store-takedown requests for unregistered high-traffic apps.
     - **IGRS (`Indonesia Game Rating System` / PM Kominfo No. 2/2024):** Mandatory Indonesian age classification (`3+`, `7+`, `13+`, `15+`, `18+`) and zero-tolerance takedowns on simulated/online gambling (`judi online` — even non-cash casino mechanics face intense scrutiny in ID!) + **UU PDP** (`Personal Data Protection Law`).
  2. **Vietnam (`VN`):**
     - **Decree 147/2024/ND-CP Online Game Licensing (`G1 / G2 / G3 / G4`):** Cross-border distribution of unlicensed online games directly into Vietnam App Store / Google Play is prohibited—requires a locally established enterprise in Vietnam holding the relevant `G1` decision/license or `G2–G4` certificate and local payment compliance; explain why Apple & Google routinely enforce Vietnam storefront geo-removals upon MIC/ABEI regulatory notice!
     - **Decree 13/2023/ND-CP (`PDPD`)** personal data impact assessment & cross-border transfer dossier triggers.
  3. **Singapore (`SG`):**
     - **IMDA Code of Practice for Online Safety for App Distribution Services:** Designated app store duties (age assurance & anti-child-harm controls, anti-scam/malicious sideload blocking such as Google Play Protect enhanced fraud protection in SG), **PDPA**, and **MAS** Payment Services Act / Digital Payment Token (`DPT`) promotion restrictions.

### 1.5 `docs/regions/us/state-age-assurance-and-apis.{zh-CN,en-US}.md`
```yaml
---
id: regions.us.state-age-assurance-and-apis
platform: regional
language: zh-CN # (en-US in English file)
authority: regulatory
status: current
kb_checked_at: 2026-12-06
review_due: 2027-02-06
regions: [US, BR, global]
topics: [regional, us, age-assurance, declared-age-range, play-age-signals, texas, utah, louisiana, california]
source_url: https://developer.android.com/google/play/age-signals/overview
source_url_en: https://developer.apple.com/documentation/declaredagerange
coverage_status: comparison-matrix
risk: high
owner: regional
---
```
- **Must cover:**
  1. **2026–2027 US State App Store Age-Assurance Landscape Table (with Explicit Litigation / Injunction Honesty Caveat):**
     - **Texas (`SB 2420`)**, **Utah (`SB 142`)**, **Louisiana (`HB 570`)** (2026 statutory windows; explicitly note court challenges / preliminary injunctions / appellate shifts so teams always check live Counsel + Console enforcement banners!) and **California (`AB 1043` / Digital Age Assurance Act — operative `2027-01-01`)**, plus global intersection with **Brazil (`ECA Digital`)**.
  2. **Side-by-Side Technical Crosswalk: Apple `DeclaredAgeRange` ↔ Google `Play Age Signals API`:**
     - **Framework & Capability:** Apple `DeclaredAgeRange` (`com.apple.developer.declared-age-range` entitlement, `AgeRangeService` / SwiftUI `DeclaredAgeRangeAction`, developer-requested threshold gates like `13, 15, 18`) ↔ Google `Play Age Signals API` (`com.google.android.play:age-signals`, default `0–12 / 13–15 / 16–17 / 18+` bands + up to 3 custom Console minimum-age thresholds, `Play Integrity API` anti-spoofing pairing).
     - **Lifecycle Obligations:** Startup/feature-entry signal ingestion, mapping age bands to content/chat/purchase/link restrictions, handling **parental consent revocation signals**, and triggering **Significant Change notifications** in Console when data practices or safety controls materially change for minors.
  3. **Hard Privacy & Anti-Repurposing Red Lines:**
     - Platform terms & state statutes **forbid** using age-signal responses for advertising, marketing, analytics, or user profiling, and forbid retaining raw age-verification payloads beyond what is strictly necessary to enforce the age gate!

---

## Task 2: Update Deadlines, Cross-Links & Indexes (`scripts/sync_indexes.py` + Entry Docs)

1. **Update `docs/operations/deadlines/README.{zh-CN,en-US}.md`:**
   - Add a `2027-01-01` row for **California `AB 1043` (Digital Age Assurance Act) / Platform Age-Signal APIs** linking to `../../regions/us/state-age-assurance-and-apis.{lang}.md` (clearly marked `regulatory` — verify live statutory & platform guidance).
2. **Cross-link Existing US & Brazil Maps:**
   - Add direct links in `docs/regions/us/app-marketplace-release.{zh-CN,en-US}.md` and `docs/regions/brazil/app-marketplace-release.{zh-CN,en-US}.md` pointing to `state-age-assurance-and-apis.{zh-CN,en-US}.md`.
3. **Update `scripts/sync_indexes.py`:**
   - In `_sync_regions_and_shared`: update `regions:` front matter of `docs/regions/README.{zh-CN,en-US}.md` to `[EU, US, CN, BR, JP, KR, UK, SEA, global]`, and add links to Apple South Korea / Japan / Age Range resources under `## 平台侧关联地区规则 / ## Related Platform Regional Rules`.
   - In `_sync_root_navigation`:
     - Update Section 4 (`重点国家与地区合规` / `Regional Compliance Maps`) in `knowledge-base-map.{zh-CN,en-US}.md` to list all **9 regional pairs**!
     - Update the `regions/` row description in `docs/README.{zh-CN,en-US}.md` to mention China, EU, US (+ State Age APIs), Japan, South Korea, UK, Southeast Asia, and Brazil.
   - Update root `README.md`, `README.zh-CN.md`, and `README.en-US.md` to reflect the expanded **9-pair Global Regional & Age-Assurance Maps**.

---

## Task 3: Expand Upstream Policy Radar (`data/watch/sources.json` & `data/watch/baseline.json`)

1. Edit `data/watch/sources.json`:
   - Add keywords to `rss_keywords`: `"japan"`, `"korea"`, `"age"`, `"declaredagerange"`, `"age signals"`, `"uk"`, `"indonesia"`, `"vietnam"`.
   - Append the new regional topic IDs (`regions.jp.app-marketplace-release`, `regions.kr.app-marketplace-release`, `regions.uk.app-marketplace-release`, `regions.sea.app-marketplace-release`, `regions.us.state-age-assurance-and-apis`) to relevant existing watched sources (`apple.developer-news-rss`, `apple.app-review-guidelines`, `google-play.trader-declaration`, `android.developers-blog-feed`, `google-play.policy-announcements`, `google-play.country-distribution` if present).
   - Add **4 high-value official upstream sources** to `sources`:
     - `apple.declared-age-range`: `https://developer.apple.com/documentation/declaredagerange` (`kind: "html_fingerprint"`, `platform: "apple"`, `impacted_topic_ids: ["regions.us.state-age-assurance-and-apis", "apple.age-ratings.questionnaire"]`)
     - `apple.kr-external-purchase`: `https://developer.apple.com/support/storekit-external-entitlement-kr/` (`kind: "html_fingerprint"`, `platform: "apple"`, `impacted_topic_ids: ["regions.kr.app-marketplace-release", "apple.payments.external-purchase"]`)
     - `android.play-age-signals`: `https://developer.android.com/google/play/age-signals/overview` (`kind: "html_fingerprint"`, `platform: "google-play"`, `impacted_topic_ids: ["regions.us.state-age-assurance-and-apis", "google-play.age-restricted-child-safety"]`)
     - `google-play.user-choice-billing`: `https://support.google.com/googleplay/android-developer/answer/12564438?hl=en` (`kind: "html_fingerprint"`, `platform: "google-play"`, `impacted_topic_ids: ["regions.jp.app-marketplace-release", "regions.kr.app-marketplace-release", "shared.payments.billing-matrix"]`)
2. **Baseline Synchronization:**
   - If live network access is available in your environment, run `python3 scripts/watch_upstream.py --update-baseline` to live-verify `200 OK` and record real content hashes in `data/watch/baseline.json` (if any URL redirects or 404s, adjust to its canonical `200 OK` official URL!).
   - Ensure `tests/test_watch_upstream.py` (`test_repo_watch_config_links_only_valid_local_topic_ids`) passes with zero errors, and update source count references in `data/watch/README.md` if hardcoded (`31` → `35`).

---

## Task 4: Extend `scan_app_repo.py` with Age-Signals API Governance Rule + Unit Tests

Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py`:
1. Add rule **`age-signals-api-governance`** (`severity: "CHECK"`, `platform: "shared"`, `topic_stem: "docs/regions/us/state-age-assurance-and-apis"`):
   - Scan `ai_scan_texts` / `dependency_texts` (`.entitlements`, `Podfile*`, `Package.resolved`, `build.gradle*`, `pubspec*`, `package.json`, Swift/Kotlin/Dart/TS source files, excluding `.md/.rst/.txt` and `.compliance-preflight.json`) for exact tokens:
     - `com.apple.developer.declared-age-range`
     - `DeclaredAgeRange`
     - `AgeRangeService`
     - `com.google.android.play:age-signals`
     - `AgeSignalsManager`
   - Emit finding reminding engineers: (1) Strictly prohibit repurposing platform age-range signals for ads, marketing, profiling, or analytics; (2) Minimize/do not retain raw age-verification artifacts unnecessarily; (3) Pair Android `Play Age Signals` with `Play Integrity API`, handle parental approval revocations, and declare Significant Changes in Console when minor data/safety practices change.
2. Document `age-signals-api-governance` in `docs/operations/preflight-skill/preflight-skill.{zh-CN,en-US}.md` and `skills/app-store-compliance-preflight/SKILL.md`.
3. Add unit tests in `tests/test_scan_app_repo.py` covering both Apple `com.apple.developer.declared-age-range` and Android `com.google.android.play:age-signals` detection + `.compliance-preflight.json` `ignore_rules` suppression!

---

## Task 5: Mandatory Verification Gates & Clean Repository Commit

Run all 6 gates below and verify **zero errors**:

```bash
# 1. Normalize UX headers & sync all maps + directory READMEs
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py

# 2. Run full unit test suite (including watch_upstream config validation & new scanner tests)
python3 -m unittest discover -s tests -v

# 3. Validate KB (expect 160 English pages, 160 Chinese pages, 160 pairs, 0 issues)
python3 scripts/validate_kb.py

# 4. Validate all local Markdown links, anchors & same-locale consistency
python3 scripts/check_links.py --root .

# 5. Verify zero internal engineering words leaked into reader docs
python3 -c '
from pathlib import Path
import re, sys
bad = []
for p in sorted(list(Path("docs").rglob("*.md")) + list(Path(".").glob("README*.md"))):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"交接单|handoff plan|handoff spec", line, re.I):
            bad.append(f"{p}:{i}: {line}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print("Clean prose check passed.")
'

# 6. Build coverage report sanity check
python3 scripts/build_coverage_report.py --docs docs --output-dir build/coverage
```

**Git Commit Note:** Stage and commit **all** modified/created files including `data/watch/` and `.dev-notes/`, push to `origin/main`, and confirm `git status -s` is completely empty! **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
