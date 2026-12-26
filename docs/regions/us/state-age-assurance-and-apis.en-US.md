---
id: regions.us.state-age-assurance-and-apis
platform: regional
language: en-US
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

# US State Age Assurance & Dual-Store Age Signal API Crosswalk

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](state-age-assurance-and-apis.zh-CN.md) · 📍 **Navigate:** [Regional Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `regulatory` (Regulatory / legal source) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-02-06` · **Official source:** [Primary Source](https://developer.android.com/google/play/age-signals/overview) · [English Official](https://developer.apple.com/documentation/declaredagerange)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Jurisdiction scope and regulatory boundary

This map covers US state app-store age assurance, child/teen features, mature content, and the engineering intersection of Apple `DeclaredAgeRange` and Google Play Age Signals. It also records the global intersection with Brazil’s ECA Digital. Age signals are not identity-verification, advertising-label, or user-profiling APIs.

| Evidence layer | Questions to answer | Inference that is not allowed |
| --- | --- | --- |
| Statute | Which state, service type, user age, and operative date apply? | A bill title is not a uniform nationwide rule |
| Court/enforcement | Is there an injunction, appeal, stay, agency statement, or pending case? | A news article or old memo is not the current posture |
| Platform/API | What are the current storefront, account, API version, Console declaration, and notice requirements? | API access is not proof of legal compliance |
| Product facts | How do age-sensitive features, data, ads, chat, purchases, and parental controls work? | One global `adult=true` flag is not a state-by-state decision |

### December 26, 2026 targeted check: Apple regional account and API updates (December 23 announcement)

This subsection checks [Apple News](https://developer.apple.com/news/age-assurance-frameworks-and-updates) and its [age-assurance support page](https://developer.apple.com/support/age-assurance/); it does not revalidate the entire US statute matrix.

- **California:** From January 1, 2027, new under-18 Apple Accounts need parent/guardian age confirmation. When developers request age categories for accounts created from that day, automatic sharing is supported on iOS/iPadOS/macOS 27.3+. Do not infer automatic sharing for existing accounts or an all-app submission deadline. An age category is not a birthdate.
- **Alabama:** Apple identifies January 1, 2027 as the HB161 date but pauses its compliance solution pending rulemaking. Keep statutory timing and the platform rollout separate; a new platform date is not announced.
- **Indonesia and UAE:** Apple says account age-assurance changes are forthcoming without a specific month or date. Monitor actual regional account rules and scope, and separately assess each jurisdiction’s law.
- Test eligibility and OS/account conditions in Sandbox. Developers remain responsible for applicable age gating; Apple says its App Review process has not changed.

## 2. 2026–2027 US state age-assurance and litigation-status table

This table is a release-planning entry point only. Litigation and enforcement are described objectively; for every release, open state/court records, current counsel advice, and the App Store / Play Console surfaces.

| State / law | Statutory trigger and engineering concern | Litigation / enforcement boundary | Go / No-Go evidence |
| --- | --- | --- | --- |
| Texas `SB 2420` | Assess age assurance, app-store/platform duties, and minor-feature controls within the statutory window | Record any preliminary injunction, appeal, or enforcement pause from court documents; do not use a binary “passed/struck down” label | State routing, age branch, parental control, version record |
| Utah `SB 142` | Assess store age signal, parental approval, minor access, and minimization requirements | Record court challenges, stays, and the latest state-agency explanation separately from platform behavior | Utah storefront test, parental revocation, deletion, appeal |
| Louisiana `HB 570` | Build a gate for age-sensitive content, state residents, verification method, and operative window | Litigation or enforcement posture can change the schedule; counsel confirms the effective and remedial scope | State policy, age-signal handling, retention cap |
| California `AB 1043` | Digital Age Assurance Act operative date is **2027-01-01**; complete age-signal, child-experience, and vendor assessment early | Keep the date, court changes, and platform API rollout separate; do not claim nationwide effect | 2027-01-01 release branch, data review, Console record |
| Brazil `ECA Digital` intersection | Brazilian child/teen protection and age assurance may use similar minimization and platform-signal patterns | Verify Brazilian statutory guidance and enforcement separately; do not export US state law to Brazil | [Brazil regional map](../brazil/app-marketplace-release.en-US.md), Portuguese notice, age/parent tests |

## 3. Apple `DeclaredAgeRange` ↔ Google Play Age Signals crosswalk

| Control | Apple `DeclaredAgeRange` | Google Play Age Signals API | Engineering contract |
| --- | --- | --- | --- |
| Capability | `com.apple.developer.declared-age-range` entitlement; `AgeRangeService` / `DeclaredAgeRangeAction` requests the person’s age range | `com.google.android.play:age-signals`; default `0–12 / 13–15 / 16–17 / 18+` bands and up to 3 Console-configured minimum-age thresholds | Use only for age-appropriate content/features and legal gates |
| Data source | The person, parent, or guardian declares the range; Apple may confirm it using payment, government ID, or another method | Play returns an age signal under the API ToS and User Data policy based on account, region, and platform flow | Retain only the derived state needed for the gate |
| Anti-spoofing and parent | Family Sharing parent/family organizer can choose always share, ask every time, or never share | Pair with `Play Integrity API` for request/tamper integrity and handle parental-approval revocation | Revoke access immediately and record version/time |
| Significant change | Use `SignificantUpdateAction` / significant-change flow to explain age-related permission updates | When data practices or minor-safety controls materially change, use the Console Significant Change notification process | Change assessment, notice, renewed permission, rollback |
| Failure fallback | No signal, refusal, or uncertain state takes the stricter content/purchase/chat path | API error, unavailable signal, or unmet threshold must not default to adult access | Explainable block, appeal, support |

Official developer entries: [Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange) · [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview) · [Google Play child safety and age-restricted content](../../google-play/age-restricted-child-safety/age-restricted-child-safety.en-US.md). API version, region, and test eligibility are live documentation values.

## 4. Age assurance, content ratings, and hard privacy red lines

### 4.1 Lifecycle state machine

At minimum model `unknown`, `child`, `teen`, `adult`, `parent-approved`, `revoked`, and `expired`. Read the applicable signal at startup, sensitive-feature entry, chat/live use, purchase, mature-content, external-link, and parental-setting changes; do not read it only once at install.

### 4.2 No repurposing of age signals

- Apple and Google age responses must not be used for advertising, marketing, user profiling, analytics, recommendation ranking, or sale to a third party.
- Do not combine raw age range, parental approval, device identifiers, and account IDs into a reversible age profile; keep only the minimum boolean/version result needed for the gate.
- Refusal, revocation, expiry, and API errors take the stricter safety default; support, deep links, and remote configuration must not bypass it.
- Log only `<Age Gate Version>`, gate outcome, time, and a necessary appeal reference—not identity documents, payment information, or complete API payloads.

## 5. Storefront isolation and technical architecture traps

1. Do not collapse Texas, Utah, Louisiana, California, or Brazil into one global `isMinor` switch; compute state, storefront, API eligibility, operative date, and live court/platform status server-side.
2. Version Apple entitlements, Google Maven dependencies, Play Console custom thresholds, and backend age state. An API upgrade must not silently change mature content, chat, purchase, or link permissions.
3. Complete age gating before initializing ad, profiling, analytics, or recommendation SDKs; age results must never be ad-request parameters or analytics dimensions.
4. Provide rollback/degradation for parental revocation, significant change, deletion, and vendor failure; a callback from one platform does not prove the other platform is updated.
5. When US statutes, platform policy, litigation, or Console status changes, update counsel records, data-protection assessment, test matrix, and release gate. Do not write a definitive litigation conclusion into reader guidance.

## 6. Pre-release Go / No-Go evidence checklist and official portals

- [ ] For each state, verify statutory text, operative date, injunction/appeal/enforcement posture, check date, and counsel owner.
- [ ] Apple entitlement, Google Age Signals access, Play Integrity, Console thresholds, and Significant Change workflow are verified.
- [ ] `unknown/child/teen/adult/parent-approved/revoked` passes startup, sensitive-feature, purchase, chat, link, and deletion tests.
- [ ] Age signals are absent from advertising, marketing, analytics, profiling, and third-party data flows; raw payloads are minimized, short-lived, and deletable.
- [ ] California AB 1043 `2027-01-01`, Brazil ECA Digital intersection, and regional fallback are on the release plan.
- [ ] Use the [Review Notes & Demo Pack template](../../operations/templates/review-notes-and-demo-pack.en-US.md), filling `<App Name>` and `<Team Contact>` only in the real submission system.

### 6.1 Age-signal evidence packet fields

| Evidence packet | Minimum fields | Review owner |
| --- | --- | --- |
| Legal status | State, law, check date, operative text, court/appeal record, counsel owner | US legal |
| Apple API | Entitlement, requested threshold, Family Sharing branch, significant-change copy, fallback | platform-apple |
| Google API | Maven version, Console thresholds, Play Integrity, revocation notice, error codes | platform-google |
| Privacy/product | Age states, ad/analytics initialization order, raw-payload deletion, appeals/data-subject requests | privacy + trust-safety |

### 6.2 Failure and significant-change drills

Simulate API unavailability, refusal, parental revocation, threshold change, major feature update, state-date change, vendor incident, and deletion request. The system must degrade to stricter content/chat/purchase/link controls and rebuild an audit record without raw age payloads.

Release records should at least contain `<State Policy Snapshot>`, `<API Version>`, `<Age Gate Version>`, `<Console Change Date>`, `<Data Retention Decision>`, and `<Rollback Ticket>`. Court case numbers, identity documents, and user age data do not belong in the knowledge base.

### 6.3 Critical scenario regression table

| Scenario | Expected result | Evidence to retain |
| --- | --- | --- |
| No age signal | `unknown` uses strict content, chat, purchase, and link controls | API error, state, version |
| Parent revokes | Remove approval-dependent features immediately and notify | Revocation event, notice, rollback |
| Major feature update | Assess data/safety change and use Significant Change flow | Change assessment, Console record |
| State-date change | Update only the affected state branch, not global users | Statute, date, release approval |
| Ad SDK initialization | Complete age gate first; ad/analytics never reads age result | Init order and network evidence |

When a statute or platform document changes, check court and Console status before updating policy. A state-specific temporary remedy, one API version, or one test account is not a nationwide conclusion.

Official portals: [Apple Age Assurance Q&A](https://developer.apple.com/support/age-assurance/) · [Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange) · [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview) · [California Legislature](https://leginfo.legislature.ca.gov/) · [Texas Legislature](https://capitol.texas.gov/) · [Brazil regional map](../brazil/app-marketplace-release.en-US.md). This page is not legal advice.

<!-- kb-audit-start -->
<details>
<summary>📋 View source snapshot, import batch notes & additional metadata (Click to expand)</summary>

- `source_url_google`: [Google Play Age Signals](https://developer.android.com/google/play/age-signals/overview)
- `source_url_apple`: [Apple Declared Age Range](https://developer.apple.com/documentation/declaredagerange)

</details>
<!-- kb-audit-end -->
