# Tier-2 (Direction A — Finale) Compliance Expansion Design: Global Growth Markets (JP / KR / UK / SEA), US State Age-Assurance APIs & Upstream Policy Radar Expansion

- **Date:** `2026-12-06`
- **Baseline Commit:** `b660bc1` (`main`, 155 bilingual pairs, 48 unit tests passing)
- **Role Split:** Architect Design & Regulatory/API Crosswalk Synthesis (Current Session) → Implementation & Gate Execution (Delegated Coding Agent)
- **Target Post-Release Scale:** **160 paired bilingual topics** (`155` baseline + `5` Regional & Age-Assurance Playbooks = `160` pairs / `320` controlled docs).

---

## 1. Strategic Objective

Before this wave, `docs/regions/` covered 4 jurisdictions (`China`, `EU`, `US`, `Brazil`). Yet in 2026–2027, outbound mobile teams face sweeping statutory store transformations across **five critical regulatory fronts**:

1. **Japan (`docs/regions/japan/`)**: Implementation of Japan's **Mobile Software Competition Act (`MSCA` / スマホソフトウェア競争促進法)** opening alternative iOS app marketplaces, alternative in-app payment processors, and out-of-app web purchase links alongside IAP/Play Billing—intersecting with classic Japanese blockers: **Specified Commercial Transactions Act (`特定商取引法` Tokushoho)** merchant disclosures and **Payment Services Act (`資金決済法`)** prepaid virtual-coin (`前払式支払手段`) balance/deposit obligations.
2. **South Korea (`docs/regions/south-korea/`)**: **Telecommunications Business Act** alternative billing (`com.apple.developer.storekit.external-purchase` `KR` storefront scoping + Google Play alternative billing with 4% fee adjustment & 24h transaction reporting), **GRAC (`게임물관리위원회`)** game classification, **Game Industry Promotion Act** statutory probability-item (`확률형 아이템`) odds disclosures, MOGEF `19+` youth protection, and **PIPA** domestic privacy agent mandates.
3. **United Kingdom (`docs/regions/uk/`)**: **UK Online Safety Act (`OSA` / Ofcom)** illegal-harms & children's risk assessments + highly effective age assurance for user-to-user / AI / mature features, **UK DMCCA (`Digital Markets, Competition and Consumers Act`)** subscription renewal/exit rules, **UK ICO Children's Code** high-privacy-by-default for under-18s, and UK/EEA **Trader Status** public seller disclosures (`2027-02-01` / `2027-03-01`).
4. **Southeast Asia (`docs/regions/southeast-asia/`)**: The three highest-enforcement SEA takedown gates—**Indonesia** (**Komdigi PSE Lingkup Privat** registration + **IGRS** mandatory game classification), **Vietnam** (**Decree 147/2024/ND-CP** `G1–G4` game licensing & local entity/JV mandate blocking cross-border unlicensed games), and **Singapore** (**IMDA Online Safety Code for App Distribution Services** age assurance & anti-scam rules + MAS payment/DPT boundaries).
5. **US State App Store Age Assurance & Platform Age-Signal APIs (`docs/regions/us/state-age-assurance-and-apis.*`)**: The 2026–2027 wave of US state "App Store Accountability / Digital Age Assurance" laws (**Texas `SB 2420`**, **Utah `SB 142`**, **Louisiana `HB 570`**, and **California `AB 1043` operative `2027-01-01`**) paired with the complete engineering crosswalk between **Apple `DeclaredAgeRange` Framework (`com.apple.developer.declared-age-range`)** and **Google `Play Age Signals API` (`com.google.android.play:age-signals`)** (also relevant to Brazil `ECA Digital` / global rollouts).

---

## 2. Strict Editorial, Legal & Security Invariants

1. **Regulatory Humility & Litigation Volatility Notice (`authority: regulatory` / `operational`):**
   - Regional maps summarize platform programs and statutory triggers for engineering & release planning; **they are NOT formal legal opinions**.
   - Especially for US state age-assurance statutes (e.g., Texas `SB 2420` preliminary injunction history / appeals, California `AB 1043` `2027-01-01` operative date), explicitly separate **(a) statutory text & operative dates**, **(b) active court injunctions / enforcement posture**, and **(c) live Apple / Google developer API obligations**, instructing teams to verify current litigation and Console status before shipping.
2. **Storefront Isolation Principle:**
   - Never generalize Japan `MSCA`, South Korea `KR` external purchase, EU `DMA`, or US `ECL` entitlements to global binaries. Document exact storefront gating, commission/fee reporting APIs, and fallback behavior.
3. **Strict Age-Signal Privacy Guardrail:**
   - Both Apple (`DeclaredAgeRange`) and Google (`Play Age Signals API`) **strictly prohibit** using platform-returned age bands for advertising, marketing, user profiling, or analytics, and state laws forbid retaining unnecessary age-verification artifacts.
4. **Repository Schema & Hygiene (`scripts/kb_core.py`, `SECURITY.md`):**
   - 1:1 `.zh-CN.md` / `.en-US.md` pairing, valid `kb_core.py` controlled vocabularies, external `source_url`, same-locale internal links, synthetic `<...>` placeholders, and zero internal words (`交接单`, `handoff plan`, `handoff spec`, `wave`).

---

## 3. Architecture & Component Summary

### 3.1 Five New Bilingual Pairs in `docs/regions/` (`10` Files)
1. `docs/regions/japan/app-marketplace-release.{zh-CN,en-US}.md` (`id: regions.jp.app-marketplace-release`, `regions: [JP]`)
2. `docs/regions/south-korea/app-marketplace-release.{zh-CN,en-US}.md` (`id: regions.kr.app-marketplace-release`, `regions: [KR]`)
3. `docs/regions/uk/app-marketplace-release.{zh-CN,en-US}.md` (`id: regions.uk.app-marketplace-release`, `regions: [UK]`)
4. `docs/regions/southeast-asia/app-marketplace-release.{zh-CN,en-US}.md` (`id: regions.sea.app-marketplace-release`, `regions: [SEA, ID, VN, SG]`)
5. `docs/regions/us/state-age-assurance-and-apis.{zh-CN,en-US}.md` (`id: regions.us.state-age-assurance-and-apis`, `regions: [US, BR, global]`)

### 3.2 Timeline, Cross-Link & Index Upgrades
- Update `docs/operations/deadlines/README.{zh-CN,en-US}.md` to include **`2027-01-01` California `AB 1043` (Digital Age Assurance Act)** operative milestone alongside existing 2026-12 through 2027-08 platform deadlines.
- Cross-link `docs/regions/us/app-marketplace-release.{zh-CN,en-US}.md` and `docs/regions/brazil/app-marketplace-release.{zh-CN,en-US}.md` to `state-age-assurance-and-apis.{zh-CN,en-US}.md`.
- Update `scripts/sync_indexes.py` (`_sync_regions_and_shared` and `_sync_root_navigation`) + root `README.{md,zh-CN.md,en-US.md}` so all **9 regional compliance pairs** are prominently indexed.

### 3.3 Upstream Policy Radar Expansion (`data/watch/sources.json` & `baseline.json`)
- Expand `rss_keywords` in `data/watch/sources.json` with `"japan"`, `"korea"`, `"age"`, `"declaredagerange"`, `"age signals"`, `"uk"`, `"indonesia"`, `"vietnam"`.
- Bind existing sources (`apple.developer-news-rss`, `apple.app-review-guidelines`, `google-play.trader-declaration`, `android.developers-blog-feed`, `google-play.policy-announcements`) to the new regional topic IDs AND add live-verified official documentation sources for **Apple DeclaredAgeRange**, **Apple South Korea External Purchase**, **Google Play Age Signals API**, and **Google Play User Choice Billing** (updating `baseline.json` via `watch_upstream.py --update-baseline` if network is reachable, or cleanly seeding verified baseline structure).

### 3.4 Preflight Scanner Age-Signal Governance Rule (`scan_app_repo.py`)
- Add `age-signals-api-governance` (`CHECK`, `platform: shared`, `topic_stem: docs/regions/us/state-age-assurance-and-apis`) to `skills/app-store-compliance-preflight/scripts/scan_app_repo.py`:
  - Detects `com.apple.developer.declared-age-range`, `DeclaredAgeRange`, `AgeRangeService`, `com.google.android.play:age-signals`, or `AgeSignalsManager`.
  - Prompts teams to verify strict data-minimization / zero-ads-repurposing compliance, `Play Integrity API` pairing on Android, parental approval revocation handling, and Console Significant Change notifications.
