# Tier-2 (Directions B + C) Implementation Handoff Plan (For Delegated Coding Agent)

> [!IMPORTANT]
> **历史归档防呆：** 本计划已执行归档。文中的 `push to main` / `push to origin/main` 仅是当时一次性历史记录，后续严禁照做；现行变更必须新建分支、提 Pull Request，等待人工审阅与仓库所有者批准后合并。

> **Instructions for the Executing Agent:**
> Read [`.dev-notes/specs/2026-12-06-tier2-bc-verticals-and-3-1-x-design.md`](../specs/2026-12-06-tier2-bc-verticals-and-3-1-x-design.md) first. Execute Tasks 1 through 5 sequentially. Follow all controlled vocabulary, same-locale link, Python 3.9, and sanitization invariants. At Task 5, stage and commit **both** the feature files and `.dev-notes/` so the working tree ends completely clean.

---

## Global Invariants (Zero Exceptions)

1. **Controlled Vocabulary (`scripts/kb_core.py`):**
   - `platform`: `apple | google-play | shared | regional | operations`
   - `authority`: `normative | operational | implementation | editorial | regulatory | historical | implementation-note | community`
   - `status`: `current | future-dated | historical | partial | superseded`
   - `coverage_status`: `detailed-summary | partial-summary | entry-map | editorial-index | governance-doc | historical-record | comparison-matrix`
   - `risk`: `high | medium | low`
   - `owner`: `platform-apple | platform-google | privacy | payments | regional | trust-safety | release | operations | docs-ops`
2. **External `source_url`:** Every page with `authority != editorial` MUST set an external official `https://...` URL in `source_url`.
3. **Same-Locale Relative Links (`scripts/check_links.py`):**
   - `*.zh-CN.md` links ONLY to `*.zh-CN.md` (except explicit `English` / `en-US` toggle labels).
   - `*.en-US.md` links ONLY to `*.en-US.md` (except explicit `简体中文` / `zh-CN` toggle labels).
4. **Zero Internal Engineering Words in Reader Docs:** Never write `"交接单"`, `"handoff plan"`, `"handoff spec"`, or `"wave"` in `docs/` or root `README*`.
5. **Anti-Circumvention & `SECURITY.md`:** Never suggest cloaking, geo-hiding features from reviewers, or post-review payment switches—always warn that circumvention triggers `2.3.1` / Play Account Termination. Use synthetic placeholders (`<App Name>`, `<com.example.app>`).
6. **Python 3.9 Compatibility:** `from __future__ import annotations`, stdlib only, no backslashes inside `{...}` f-strings.

---

## Task 1: Direction C — Author Apple `3.1.x` Monetization & Anti-Steering Rejection Playbook (`1` Pair = `2` Files)

Create `docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.{zh-CN,en-US}.md` (~160–220 lines each):

```yaml
---
id: apple.rejections.monetization-and-steering
platform: apple
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-3-1-1, guideline-3-1-2, guideline-3-1-3, iap, subscriptions, reader-apps, crypto]
source_url: https://developer.apple.com/app-store/review/guidelines/#business
coverage_status: detailed-summary
risk: high
owner: payments
---
```

**Required Sections:**
1. **`# Guideline 3.1.x 商业化、订阅付费墙与外部支付拒审拆解` / `# Guideline 3.1.x Monetization, Subscription Paywall & Anti-Steering Rejection Playbook`**
2. **`3.1.1` In-App Purchase Red Lines & Steering Traps:**
   - Digital unlocking (VIP, coins, AI credits, ad removal, cloud unlocks) requires StoreKit IAP unless an explicit `3.1.3` category or storefront entitlement applies.
   - Top rejection triggers: embedded H5/`WKWebView` third-party checkout, customer-support recharge prompts ("Contact WhatsApp/WeChat/Telegram to top up" — warn of `2.3.1` hidden-switch escalation!), in-app gift/redeem-code fields unlocking externally sold digital goods, missing pre-purchase **loot-box / blind-box item odds disclosure**, and synchronous live-stream virtual gifts vs voluntary creator tips.
3. **`3.1.2` Auto-Renewable Subscription Paywall Rejections:**
   - Billed amount must be the **most clear and conspicuous** price element (e.g., cannot emphasize `$0.99/week` over `$51.99/year` billed upfront); free-trial conversion clarity; `Restore Purchases` button; working **Terms of Use (EULA)** + **Privacy Policy** links on the paywall itself + App Store Connect EULA configuration.
4. **`3.1.3(a)–(f)` Business-Model Qualification & Rejection Matrix:**
   - Clear table covering `(a) Reader Apps` (eligible media types + `External Link Account Entitlement`), `(b) Multiplatform Services` (cross-platform consumption allowed, in-app web-checkout steering prohibited outside regional programs), `(c) Enterprise Services` (B2B org-only sales—no individual sign-up!), `(d) Person-to-Person Services` (**live real-time 1-on-1 human-to-human** = external payment allowed vs **recorded courses / 1-to-many group classes / AI coach** = IAP required!), `(e) Goods & Services Outside the App`, `(f) Free Stand-alone Apps`.
5. **`3.1.5` Cryptocurrencies/NFTs & `3.2.2` Incentivized Behavior Bans:**
   - Exchange jurisdiction licensing, ban on on-device mining, NFTs cannot unlock app features bypassing IAP, ban on offerwall/task-wall incentivized installs or paid 5-star reviews.
6. **Regional Entitlements Boundary & Cross-Links:**
   - Point to `../payments/external-purchase.{lang}.md`, `../regional/terms-and-storefronts.{lang}.md`, `../../shared/payments-and-links/billing-and-external-links-matrix.{lang}.md`, and `../../operations/templates/rejection-reply-and-appeal-templates.{lang}.md`.

---

## Task 2: Direction B — Author 5 Outbound Vertical Dual-Store Playbooks (`5` Pairs = `10` Files)

Create directory `docs/shared/verticals/` with **5 paired bilingual playbooks** (~160–210 lines each). Every playbook MUST include the 6 standard operational sections from the Design Spec (Scope & Account Prerequisites → Dual-Store Side-by-Side Control Matrix → Monetization & Paywall Architecture → Content/Age/Privacy/Permissions Red Lines → Regional Landmines → Pre-Submission Evidence & Review Notes Checklist linking to `../../operations/templates/`):

### 2.1 `docs/shared/verticals/ai-companion-and-generative-apps.{zh-CN,en-US}.md`
```yaml
---
id: shared.verticals.ai-companion-generative
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, ai-companion, aigc, moderation, guideline-5-1-2, iap, age-restriction]
source_url: https://developer.apple.com/app-store/review/guidelines/#safety
source_url_google: https://support.google.com/googleplay/android-developer/answer/13837418?hl=en
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---
```
- **Must cover:** Erotic/NSFW roleplay & non-consensual likeness/deepfake voice/face swap bans; `Apple 5.1.2(i)` pre-request named-provider AI consent modal; per-message AIGC report + block + safety filter + red-teaming audit logs; `17+ / 18+` age gating & Google Play `Restrict Minor Access` when romantic/companion personas exist; AI credit/token IAP + subscription hybrid rules (`3.1.1` / Play Billing); avoiding `Apple 4.2 / 4.3` generic wrapper rejections.

### 2.2 `docs/shared/verticals/short-drama-and-content-subscriptions.{zh-CN,en-US}.md`
```yaml
---
id: shared.verticals.short-drama-subscriptions
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, short-drama, subscriptions, paywall, web2app, copyright, ads]
source_url: https://developer.apple.com/app-store/review/guidelines/#subscriptions
source_url_google: https://support.google.com/googleplay/android-developer/answer/9900533?hl=en
coverage_status: comparison-matrix
risk: high
owner: payments
---
```
- **Must cover:** Episode coin-pack IAP vs weekly/monthly auto-renewing VIP pass paywall compliance (`Apple 3.1.2` conspicuous billed total, zero dark-pattern trial traps, EULA/Privacy links on paywall; `Google Play Subscriptions` transparent recurring terms & easy cancellation); **Web2App acquisition vs in-app steering boundary** (`3.1.3(b)` cross-platform consumption allowed, in-app H5 payment links prohibited outside eligible regional programs); chain-of-title copyright/authorization documentation (`Apple 5.2` / Google IP); short-drama ad creative maturity matching (`Google Play Ads` / `Families` target audience rules); Japan/regional prepaid coin validity notes.

### 2.3 `docs/shared/verticals/voice-chat-live-and-social-tipping.{zh-CN,en-US}.md`
```yaml
---
id: shared.verticals.live-social-tipping
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, live-streaming, voice-chat, dating, tipping, child-safety, loot-box]
source_url: https://support.google.com/googleplay/android-developer/answer/16302250?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/#safety
coverage_status: comparison-matrix
risk: high
owner: trust-safety
---
```
- **Must cover:** Google Play **`Age-Restricted Content` (`answer/16302250`) + `Restrict Minor Access`** for Dating, Random Stranger Chat & Anonymous Chat + mandatory **`Child Safety Standards` Console declaration** for Social & Dating categories (`../../google-play/age-restricted-child-safety/age-restricted-child-safety.{lang}.md`); `Apple 1.2` real-time audio/video room reporting, blocking & moderator SLA + `Apple 4.3(b)` dating/chat clone rejection risk; synchronous virtual gifts/diamonds/VIP mandatory IAP/Play Billing; **strict ban on cash-out casino mini-games inside voice rooms** (`Apple 5.3` / `Google Play Real-Money Gambling`) + mandatory pre-purchase odds disclosure for lucky boxes/gacha (`Apple 3.1.1`); foreground microphone/camera service disclosures.

### 2.4 `docs/shared/verticals/fintech-lending-and-crypto.{zh-CN,en-US}.md`
```yaml
---
id: shared.verticals.fintech-and-crypto
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, fintech, personal-loans, crypto, nft, organization-account, permissions]
source_url: https://support.google.com/googleplay/android-developer/answer/9876821?hl=en
source_url_en: https://developer.apple.com/app-store/review/guidelines/#business
coverage_status: comparison-matrix
risk: high
owner: payments
---
```
- **Must cover:** **Mandatory Organization Account & Direct Entity Submission** (`Apple 3.2.1(viii)` licensed financial institution must submit under its own corporate developer account—individual accounts banned; `Google Play Financial Services Declaration` + regulatory license/registration proof); **Google Play Personal Loans red lines** (prohibition on short-term loans requiring full repayment in **60 days or less**, local APR caps such as `< 36%` in US, mandatory APR/fee/representative-example Store Listing disclosure, **hard ban on `READ_CONTACTS`, `READ_SMS`, `READ_CALL_LOG`, `READ_MEDIA_IMAGES/PHOTOS` for lending/collection**); **Web3 / Crypto / NFT rules** (`Apple 3.1.5` & `Google Play Blockchain-Based Content` declaration: storefront exchange licensing, zero on-device mining, custodial vs non-custodial clarity, NFTs cannot bypass IAP to unlock features). Cross-link `../../google-play/financial-services-and-loans/financial-services-and-loans.{lang}.md` and `../../google-play/crypto-assets-and-nfts/crypto-assets-and-nfts.{lang}.md`.

### 2.5 `docs/shared/verticals/vpn-utility-and-health-hardware.{zh-CN,en-US}.md`
```yaml
---
id: shared.verticals.vpn-and-health-hardware
platform: shared
language: zh-CN # (en-US in English file)
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [shared, verticals, vpn, vpnservice, healthkit, health-connect, hardware, medical]
source_url: https://developer.apple.com/app-store/review/guidelines/#legal
source_url_google: https://support.google.com/googleplay/android-developer/answer/12504693?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---
```
- **Must cover:**
  - **VPN & Network Utilities:** Google Play **Organization Account requirement** + `VpnService` restricted strictly to apps whose core user-facing purpose is VPN (banning ad-fraud/proxy-monetization SDKs & ad/traffic manipulation) + Prominent Disclosure + tunnel encryption; `Apple 5.4` official `NEVPNManager` API mandate, pre-connection data-collection disclosure, zero third-party data selling, and regional telecom legality (e.g., China mainland storefront restrictions).
  - **Health, Medical & BLE Smart Hardware:** `Apple 5.1.3` HealthKit (zero ad/data-broker usage) + **`Apple 1.4.1` Physical Harm** (ban on claiming cuffless blood-pressure / glucose / SpO2 / thermometer readings using only phone camera/sensors without regulatory clearance; mandatory citations & medical disclaimer) + **`Apple 2.1` physical hardware pairing video**; `Google Play Health Connect` granular least-privilege permissions + `Health Apps Declaration` + Organization account requirements for regulated medical categories. Cross-link `../../google-play/vpnservice-policy-and-implementation/vpnservice-policy-and-implementation.{lang}.md` and `../../google-play/health-apps-and-health-connect/health-apps-and-health-connect.{lang}.md`.

---

## Task 3: Update Navigation & Categorized Shared Map (`scripts/sync_indexes.py` + Entry Docs)

1. **Update `_sync_regions_and_shared` in `scripts/sync_indexes.py`:**
   - Split `sh_topics` (`docs/shared/`, now `11` pairs) into two categorized tables in `docs/shared/README.{zh-CN,en-US,md}`:
     - `matrix_topics = [t for t in sh_topics if t["top_folder"] != "verticals"]` → **`## 1. 通用控制基线与双端横向对照矩阵（{len(matrix_topics)} 对）` / `## 1. Functional Baselines & Crosswalk Matrices ({len(matrix_topics)} pairs)`**
     - `vertical_topics = [t for t in sh_topics if t["top_folder"] == "verticals"]` → **`## 2. 高风险出海垂直赛道双端一页通（{len(vertical_topics)} 对）` / `## 2. High-Risk Outbound Vertical Playbooks ({len(vertical_topics)} pairs)`**
2. **Update `_sync_root_navigation` in `scripts/sync_indexes.py`:**
   - Add `[3.1.x 商业化拒审](../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.{lang}.md)` to Section 2 (Apple Highlights) in `knowledge-base-map.{zh-CN,en-US}.md`.
   - Add a curated bullet in Section 1 of `knowledge-base-map.{zh-CN,en-US}.md` highlighting the 5 Outbound Vertical Playbooks (`AI 伴侣` · `短剧订阅` · `语聊直播` · `金融与 Web3` · `VPN 与健康硬件`).
3. **Update `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md` & Root `README.{md,zh-CN.md,en-US.md}`:**
   - In `docs/operations/rejection-and-appeals/README.{zh-CN,en-US}.md` Table 1 (`3.1.1` row), point directly to `../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.{lang}.md` (alongside `in-app-purchase`) and add `3.1.2 / 3.1.3` coverage!
   - Update root `README.md`, `README.zh-CN.md`, and `README.en-US.md` to showcase `guideline-3-1-x` and the 5 Outbound Vertical One-Pagers (`docs/shared/verticals/`).

---

## Task 4: Extend `scan_app_repo.py` with 2 Commercial/Vertical Rules + Unit Tests

Extend `skills/app-store-compliance-preflight/scripts/scan_app_repo.py`:
1. **`ios-external-payment-sdk` (`CHECK`, `platform: apple`, `topic_stem: docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering`):**
   - Only when `is_ios or is_flutter or is_react_native or is_expo or bool(unity_settings)` is True, scan `dependency_texts` (`Podfile*`, `Package.resolved`, `pubspec*`, `package.json`, `app.json`) for external payment checkout SDKs: `StripePaymentSheet`, `StripeApplePay`, `@stripe/stripe-react-native`, `flutter_stripe`, `Braintree`, `PayPalCheckout`, `AlipaySDK`, `WechatOpenSDK` (or dedicated payment SDK list `EXTERNAL_PAYMENT_SDK_PATTERNS` excluding pure login). Warn that external checkout SDKs on iOS are permitted ONLY for `3.1.3(d)` real-time 1v1 human services, `3.1.3(e)` physical goods/services, or enrolled regional entitlements—never digital goods/coins/subscriptions!
2. **`ios-vpn-or-healthkit-entitlement` (`HIGH`, `platform: apple`, `topic_stem: docs/shared/verticals/vpn-utility-and-health-hardware`):**
   - Scan iOS `.entitlements` files for `com.apple.developer.healthkit`, `com.apple.developer.networking.vpn.api`, or `com.apple.developer.networking.networkextension`. Emit a `HIGH` finding reminding the team of `5.1.3` HealthKit zero-ads/broker rules + `1.4.1` medical accuracy + `2.1` hardware video (for HealthKit) and `5.4` `NEVPNManager` + regional legality + privacy disclosure (for VPN).
3. Document both rule IDs (`ios-external-payment-sdk`, `ios-vpn-or-healthkit-entitlement`) in `docs/operations/preflight-skill/preflight-skill.{zh-CN,en-US}.md` and `skills/app-store-compliance-preflight/SKILL.md`, and add unit tests in `tests/test_scan_app_repo.py` (including ensuring Android-only repos do NOT trigger `ios-external-payment-sdk`).

---

## Task 5: Mandatory Verification Gates & Clean Repository Commit

Run every command below and ensure **zero errors**:

```bash
# 1. Normalize UX headers & sync all categorized maps + README cards
python3 scripts/normalize_github_ux.py
python3 scripts/sync_indexes.py

# 2. Run all unit tests
python3 -m unittest discover -s tests -v

# 3. Validate KB (expect 155 English pages, 155 Chinese pages, 155 pairs, 0 issues)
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

**Git Commit Note:** Stage and commit **both** all new/modified feature files AND `.dev-notes/` (`git add docs scripts skills tests README* .dev-notes`) so `git status -s` is **100% empty** after pushing to `origin/main`! **（历史归档批注：仅为当时一次性记录，后续不得直推 `main`。）**
