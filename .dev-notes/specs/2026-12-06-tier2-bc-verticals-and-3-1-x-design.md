# Tier-2 (Directions B + C) Compliance Expansion Design: High-Risk Outbound Vertical Playbooks & Apple Guideline `3.1.x` Monetization Rejection Deep-Dive

- **Date:** `2026-12-06`
- **Baseline Commit:** `3308c6c` (`main`, 149 bilingual pairs, 39 unit tests passing)
- **Role Split:** Architect Design & Domain Rule Synthesis (Current Session) → Implementation & Gate Execution (Delegated Coding Agent)
- **Target Post-Release Scale:** **155 paired bilingual topics** (`149` baseline + `1` Apple `3.1.x` playbook + `5` Dual-Store Outbound Vertical one-pagers = `155` pairs / `310` controlled docs).

---

## 1. Strategic Motivation: Why Directions B + C Together

1. **Direction C (`Apple Guideline 3.1.x & 3.2.2` Monetization, Anti-Steering & Business-Model Rejection Playbook)** fills the single largest revenue-blocking gap in `docs/apple-app-store/rejections/`. While `in-app-purchase` and `subscriptions` summarize baseline setup, teams routinely suffer rejections or `2.3.1` enforcement strikes over gray-zone monetization boundaries: Web2App H5 checkout flows, customer-service top-up steering, subordinate billing-price typography on subscription paywalls (`3.1.2`), misclassified `3.1.3(a)` Reader vs `3.1.3(b)` Multiplatform vs `3.1.3(d)` 1-on-1 Live Services vs `3.1.3(c)` B2B Enterprise services, loot-box odds disclosures, and NFT/crypto feature unlocking (`3.1.5`).
2. **Direction B (`docs/shared/verticals/` — 5 High-Risk Outbound Vertical Dual-Store One-Pagers)** turns horizontal policy rules into **product-ready, category-specific Go/No-Go architectures**. A team shipping a Short Drama app, AI Companion, Voice Chat Room, Fintech Loan/Wallet app, or VPN/Health Hardware app no longer has to stitch together 10 separate policy pages: each vertical playbook maps **Account Type Eligibility → Core Product Red Lines → Monetization & Paywall Rules → Permissions & SDK Boundaries → Required Console Declarations & Review Evidence** side-by-side across Apple App Store and Google Play.

---

## 2. Editorial, Legal & Security Invariants

1. **Zero Circumvention / Anti-Cloaking Guardrail (`community` D-tier ban):**
   - Never document or suggest "WebView cloaking", "IP/geo-fencing Apple/Google reviewers", "remote-config post-approval payment switching", or "shell white-label cloning". Explicitly warn that both Apple (`Guideline 2.3.1` / `Developer Program License Agreement`) and Google Play (`Deceptive Behavior` / `Circumvention`) treat hidden payment or content switches as grounds for **immediate Account Termination**.
2. **Strict Separation of Storefront Exceptions from Global Rules:**
   - US App Store external link entitlements, EU DMA Alternative Terms / EEA External Offers, South Korea / Japan statutory billing programs, and US Google Play External Content Links (`ECL`) are **strictly storefront-, program-, and entitlement-scoped**. Never describe Web2App in-app links as globally allowed without enrollment and store-specific fee/disclosure compliance.
3. **1:1 Bilingual Pairing, Controlled Vocabulary & Sanitization (`scripts/kb_core.py`, `SECURITY.md`):**
   - Every topic pair uses valid `kb_core.py` enums, external official `source_url`, same-locale internal links, synthetic `<...>` placeholders, and zero internal engineering words (`交接单`, `handoff plan`, `spec`, `wave`).

---

## 3. Detailed Domain Design

### 3.1 Direction C: `docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.{zh-CN,en-US}.md`
- **ID:** `apple.rejections.monetization-and-steering` (`authority: operational`, `risk: high`, `owner: payments`)
- **Core Architecture:**
  1. **`3.1.1` In-App Purchase Mandatory Scope & Anti-Steering Red Lines:**
     - Digital goods/subscriptions/coins/AI credits/ad-removal MUST use StoreKit IAP unless an explicit `3.1.3` or storefront entitlement applies.
     - Common rejection triggers: external checkout URLs inside `WKWebView`/`SFSafariViewController`, "recharge via official website / WeChat Official Account / Telegram / WhatsApp support" hints, promo-code/gift-card redemption fields inside the app that unlock digital goods bought externally (`3.1.1` gift/code trap), and missing **randomized virtual item (`loot box` / blind box) odds disclosure prior to purchase**.
     - Creator tipping & gifting distinction: synchronous virtual gifts (`coins`/`diamonds` bought to send in live rooms) = **100% IAP required** vs voluntary 100%-pass-through tip for free digital content vs physical-goods checkout (`3.1.3(e)`).
  2. **`3.1.2` Auto-Renewable Subscription Paywall Rejections:**
     - **Most Clear & Conspicuous Billed Amount Rule:** Rejections caused by giant `"$0.99/week"` headline when actually billed `"$51.99/year"` upfront; free-trial duration & auto-renewal price clarity; mandatory `Restore Purchases` action; and working **Terms of Use (EULA)** + **Privacy Policy** links directly on the subscription screen (plus filling the custom EULA field or linking Apple's Standard EULA in App Store Connect / App Description).
  3. **`3.1.3(a)–(f)` Business-Model Decision Matrix (What Qualifies vs What Fails):**
     - `3.1.3(a) "Reader" Apps`: Previously purchased magazines/newspapers/books/audio/music/video only; requires `External Link Account Entitlement` for account-management link; disqualified if selling per-item upgrades or interactive AI/productivity tools.
     - `3.1.3(b) Multiplatform Services`: Users can consume cross-platform subscriptions/coins bought on the web, **provided** the iOS app offers IAP (unless `3.1.3(a)` Reader) and contains **zero** in-app language/buttons steering users to buy on the web (outside approved regional entitlements).
     - `3.1.3(c) Enterprise Services`: Sold **exclusively** to organizations/teams for employee/student use—instant rejection if an individual consumer can sign up and buy a single seat!
     - `3.1.3(d) Person-to-Person Services`: **Real-time, live 1-on-1** sessions between two individuals (e.g., live 1-on-1 tutoring, medical consultation, fitness coaching) may use external payment; **recorded courses, 1-to-many group classes/webinars, or AI tutors** MUST use IAP!
     - `3.1.3(e) Goods and Services Outside of the App` & `3.1.3(f) Free Stand-alone Apps`.
  4. **`3.1.5` Cryptocurrencies & `3.2.2` Unacceptable Monetization:**
     - Wallets, licensed exchanges only in permitted jurisdictions, ban on on-device mining, NFTs may be viewed/minted/transferred but **cannot unlock features or bypass IAP**; ban on incentivized app installs / 5-star review rewards (`3.2.2(vi)`).

### 3.2 Direction B: Five Outbound Vertical Playbooks (`docs/shared/verticals/`)

Each vertical playbook (`platform: shared`, `authority: operational`, `coverage_status: comparison-matrix`, `risk: high`) MUST follow a **unified 6-section operational blueprint** so product and release teams can run a single pre-launch gate:
1. **Category Scope & Developer Account Prerequisites** (Organization vs Individual account mandates, licensing/DUNS/Trader prerequisites)
2. **Apple App Store ↔ Google Play Side-by-Side Control Matrix** (8–10 dimensions)
3. **Monetization, Paywall & Billing Architecture** (IAP / Play Billing vs Web2App / physical / 1v1 boundaries)
4. **Content Safety, Age Gating & Privacy/Permission Red Lines**
5. **Storefront / Regional Landmines** (EU, US, China, LATAM/SEA highlights)
6. **Pre-Submission Evidence & Review Notes Checklist** (linking directly to `docs/operations/templates/`)

#### Vertical 1: `ai-companion-and-generative-apps.{zh-CN,en-US}.md` (`id: shared.verticals.ai-companion-generative`, `owner: trust-safety`)
- **Focus:** AI Companion/Roleplay chatbots, AI photo/avatar/voice/video generators, AI productivity wrappers.
- **Key Controls:** NSFW/erotic roleplay & non-consensual sexual content/deepfake face-swap bans (`Apple 1.1.1 / 1.1.4 / 1.2`, `Google Play Inappropriate Content & AI-Generated Content`); mandatory `Apple 5.1.2(i)` pre-transmission third-party LLM consent modal; per-output AIGC report/thumbs-down + prompt/output safety filtering + red-teaming retention; `17+ / 18+` age rating & `Restrict Minor Access` when romantic/mature themes exist; AI credit/token packs + subscription hybrid IAP (`3.1.1` / `Play Billing`); `Apple 4.2/4.3` thin wrapper differentiation.

#### Vertical 2: `short-drama-and-content-subscriptions.{zh-CN,en-US}.md` (`id: shared.verticals.short-drama-subscriptions`, `owner: payments`)
- **Focus:** Micro-drama (`短剧`), serialized web novels/comics, audio stories with coin-per-episode + weekly auto-renewal passes.
- **Key Controls:** Weekly/monthly auto-renewing pass dark-pattern rejections (`Apple 3.1.2` conspicuous billed total, clear trial-to-paid disclosure, zero-friction cancellation instructions; `Google Play Subscriptions` transparent offer terms & in-console cancellation); virtual coin consumption expiration/refund disclosures (including regional prepaid coin rules); **Web2App H5 ad-campaign attribution boundary** (acquiring users on web is fine under `3.1.3(b)` / Play multiplatform rules, but embedding unapproved H5 payment drawers or steering banners inside the app triggers `3.1.1` / Play Billing enforcement); copyright/licensing proof (`Apple 5.2`, `Google Play Intellectual Property`); ad-creative maturity alignment (`Ads` policy—no sexually suggestive short-drama ad creatives served in general-audience apps).

#### Vertical 3: `voice-chat-live-and-social-tipping.{zh-CN,en-US}.md` (`id: shared.verticals.live-social-tipping`, `owner: trust-safety`)
- **Focus:** Multi-guest voice chat rooms (`语聊房`), live video streaming, 1v1 random/stranger matching, dating & virtual gifting.
- **Key Controls:** **Google Play `Age-Restricted Content` (`answer/16302250`) + `Child Safety Standards` mandatory Console declaration** for Social, Dating, Anonymous Chat & Random Chat (`18+` + enabling **Restrict Minor Access** in `Target audience and content`); `Apple 1.2` + **real-time live audio/video moderation** (24/7 reporting, room shutdown, user blocking) & `Apple 4.3(b)` dating/chat saturation spam rejection; virtual gifts/coins/VIP badges 100% via IAP / Play Billing; **strict ban on cash-out gambling loops / casino mini-games inside voice rooms** (`Apple 5.3`, `Google Play Real-Money Gambling`) + mandatory pre-purchase odds disclosure for lucky boxes/gacha (`Apple 3.1.1`).

#### Vertical 4: `fintech-lending-and-crypto.{zh-CN,en-US}.md` (`id: shared.verticals.fintech-and-crypto`, `owner: payments`)
- **Focus:** Personal loans / cash-advance / BNPL, digital banking/remittance wallets, investment/trading, and Web3 crypto wallets/exchanges/NFTs.
- **Key Controls:** **Mandatory Organization Developer Account** (`Apple 3.2.1(viii)` financial apps must be submitted by the licensed financial institution itself—individual accounts summarily rejected; `Google Play Financial Services Declaration` + regulatory license proof); **Google Play Personal Loans hard red lines** (ban on short-term loans requiring full repayment in **< 60 days**, APR cap compliance e.g. `< 36%` in US and local statutory caps, full fee/APR/representative-example disclosure in Store Listing, **absolute ban on `READ_CONTACTS`, `READ_SMS`, `READ_CALL_LOG`, `READ_MEDIA_IMAGES` for credit scoring or debt collection**); Crypto & NFT boundaries (`Apple 3.1.5` & `Google Play Blockchain-Based Content` declaration: exchange licensing by storefront, zero on-device mining, transparent custodial vs non-custodial disclosure, no NFT-gated functional bypass of IAP).

#### Vertical 5: `vpn-utility-and-health-hardware.{zh-CN,en-US}.md` (`id: shared.verticals.vpn-and-health-hardware`, `owner: privacy`)
- **Focus:** Consumer/enterprise VPN & network security tools, fitness/wellness trackers, telehealth, and BLE smart-ring/watch/scale/medical companion apps.
- **Key Controls:**
  - **VPN Track:** **Google Play Organization Account mandate** for `VpnService` (`answer/12504693`), `VpnService` allowed ONLY when VPN is the core user-facing feature (strictly banned for ad-blocking/proxy-SDK monetization/traffic interception), Prominent Disclosure + end-to-end tunnel encryption, Ban on manipulating ads/streams + **Verified VPN badge** context; **Apple Guideline `5.4`** (`NEVPNManager` official API only, clear privacy/logging disclosure before connection, local telecom/government legality such as China mainland storefront restrictions, zero third-party data selling).
  - **Health & Smart Hardware Track:** **Apple `5.1.3` HealthKit** (zero advertising/marketing/data-broker use of health data, accurate privacy policy) + **`1.4.1` Physical Harm / Medical Accuracy** (apps **cannot** claim to measure blood pressure, blood oxygen, glucose, or body temperature using only iPhone sensors/camera without regulatory clearance; must cite sources & include medical-advice disclaimers) + **`2.1` physical hardware demo video**; **Google Play `Health Connect` & `Health Apps Declaration`** (least-privilege granular data types, Organization account requirement for regulated medical categories, standalone privacy policy).

---

## 4. Navigation Grouping & Preflight Scanner Enhancements

1. **Categorize `docs/shared/README.{zh-CN,en-US,md}` in `scripts/sync_indexes.py`:**
   - Partition `docs/shared/` (`11` pairs total) into two clean sections:
     - **1. 通用控制基线与双端横向矩阵（6 对） / 1. Functional Baselines & Crosswalk Matrices (6 pairs)**
     - **2. 高风险出海垂直赛道双端一页通（5 对） / 2. High-Risk Outbound Vertical Playbooks (5 pairs)** (matching `top_folder == "verticals"`).
2. **Extend `scan_app_repo.py` with 2 Synergistic Static Detectors:**
   - `ios-external-payment-sdk` (`CHECK`, `platform: apple`, links to `docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering`): Detects Stripe / PayPal / Braintree / Alipay / WeChatPay checkout SDKs in iOS or cross-platform lockfiles (`Stripe`, `StripePaymentSheet`, `@stripe/stripe-react-native`, `flutter_stripe`, `Braintree`, `PayPalCheckout`, `AlipaySDK`) to ensure they are gated strictly to `3.1.3(d)/(e)` physical/1v1 services or approved regional programs—never digital goods!
   - `ios-vpn-or-healthkit-entitlement` (`HIGH`, `platform: apple`, links to `docs/shared/verticals/vpn-utility-and-health-hardware`): Detects `com.apple.developer.healthkit` or `com.apple.developer.networking.vpn.api` / `com.apple.developer.networking.networkextension` in iOS `.entitlements` files so iOS Health & VPN apps receive preflight gating alongside Android's `BIND_VPN_SERVICE` and `health` rules.
3. **Clean Repository Archive Commit:**
   - Stage and commit `.dev-notes/` alongside the Direction B + C deliverables so `git status` ends 100% clean.
