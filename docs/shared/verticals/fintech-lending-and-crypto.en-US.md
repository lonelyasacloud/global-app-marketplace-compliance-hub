---
id: shared.verticals.fintech-and-crypto
platform: shared
language: en-US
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

# Fintech Lending, Wallet, and Crypto/NFT Apps: Dual-Store Outbound One-Pager

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](fintech-lending-and-crypto.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/9876821?hl=en) · [English Official](https://developer.apple.com/app-store/review/guidelines/#business)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Category scope and developer-account prerequisites

This page covers personal loans, cash advances, BNPL, digital banking/remittance wallets, investing/trading, crypto wallets/exchanges, and NFT apps. Build a country-by-country matrix for licensing, entity, product, data, and funds flow before entering review.

| Prerequisite | Apple App Store | Google Play | Go/No-Go |
| --- | --- | --- | --- |
| Submitter | `3.2.1(viii)` financial services should be submitted by the real licensed institution or authorized entity; an individual account cannot impersonate it | Financial Services Declaration, developer verification, and licensed-entity records must agree | No organization and license evidence means No-Go |
| Loan type | State product, APR/fees, term, recipient, and governing law | Financial Services Declaration, license/registration proof, and store listing agree | Do not classify lending as an ordinary utility |
| Wallet/trading | Explain custody, exchange, withdrawal, asset risk, and storefront availability | Blockchain-Based Content, financial declarations, and fraud controls agree | No regional license or risk disclosure means No-Go |
| Payment entity | IAP handles only applicable digital features; financial transactions use compliant rails | Separate Play Billing from principal, repayment, and asset transactions | Do not disguise lending or asset trading as digital goods |

The submitter must be the organization providing the financial service or prove authorization. App name, developer name, privacy policy, support, license, payment profile, and store forms must not contradict each other.

## 2. Apple App Store ↔ Google Play control matrix

| Control | Apple App Store | Google Play | Evidence |
| --- | --- | --- | --- |
| Organization account | A licensed financial institution submits through its organization account under `3.2.1(viii)` | Organization account, developer verification, and Financial Services Declaration | Registration, license, account capture |
| Personal-loan term | State actual term, total cost, and governing law; do not hide risk behind cash slogans | Prohibits personal loans requiring full repayment in 60 days or less | Loan contract, term configuration, regional matrix |
| APR and fees | Store metadata, landing page, and application flow clearly show fees and representative example | Follow local caps; for US examples check `<36%` and all applicable fee limits | APR calculation, representative example, legal review |
| Permissions | Do not use contacts, SMS, call logs, or photos for scoring or collection | Hard ban on `READ_CONTACTS`, `READ_SMS`, `READ_CALL_LOG`, `READ_MEDIA_IMAGES/PHOTOS` for lending/collection | Manifest, SDK, runtime permission scan |
| Wallet custody | State key custody, custodian, withdrawal, and loss risk | Data safety, blockchain declaration, and wallet risk copy agree | Data flow, key model, recovery run |
| Exchange | Exchange and conversion are subject to storefront licensing and financial rules | Offer only in compliant regions and name transaction party and risk | License list, storefront config |
| NFT | NFTs cannot unlock app features or digital content around IAP | Blockchain-Based Content declaration must match delivery | NFT matrix, IAP test |
| Mining | No on-device mining or hidden background script | No device mining or concealed resource use | Binary/SDK search, power test |
| Advertising | Do not exaggerate yield, guaranteed approval, or no-risk claims | Do not mislead on APR, yield, approval, or debt relief | Creative approval, A/B versions |
| Account deletion | Separate deletable profile from legally retained transaction records | Data safety, external deletion page, retention reason, and term agree | Deletion run, retention table, support flow |

## 3. Monetization, payment, and funds-flow architecture

- Loan principal, interest, repayment, transfer, exchange, and withdrawal are financial transactions; do not substitute IAP or Play Billing for regulated payment rails.
- If the app has digital membership, financial education, or premium analytics, assess store billing separately and never tie a digital purchase to loan approval.
- Put APR, fees, representative repayment, term, late consequences, auto-debit, refund/cancellation, and support in a conspicuous path before application.
- A prequalification flow must not promise approval, “zero risk,” or better approval after buying membership; rejection reason and appeal path must be traceable.
- Separate custody ledger, on-chain transaction, service fee, network fee, refund, and fraud hold for crypto/NFT flows; do not present an NFT as guaranteed yield.

Do not use WebView, support, invitation codes, or remote configuration to bypass licensing, organization-account, payment, or IAP rules. Reviewers must see the same rates, permissions, funds flow, and risk warnings as ordinary users.

## 4. Content safety, age, privacy, and permission red lines

### Personal-loan red lines

- Google Play personal loans must not require full repayment in 60 days or less; block short-term cash-advance configurations according to the actual market rule.
- Show APR, all fees, representative borrowing example, term, repayment frequency, and late consequences in the store listing, application, and contract.
- Never use `READ_CONTACTS`, `READ_SMS`, `READ_CALL_LOG`, or `READ_MEDIA_IMAGES/PHOTOS` to score, collect, harass contacts, or scrape collateral evidence.
- Third-party SDKs may implicitly read sensitive permissions; inspect Manifest, Info.plist, network requests, logs, and SDK documentation.

### Crypto/NFT safety

- Explain custodial/non-custodial status, key responsibility, recovery, chain irreversibility, fees, volatility, and fraud risk.
- In applicable regions provide exchange license, KYC/AML, sanctions screening, withdrawal limits, and support appeal.
- An NFT may be displayed, minted, or transferred where permitted, but cannot unlock a feature, membership, or digital content that should use IAP.
- Prohibit device mining, hidden scripts, invite kickbacks, and guaranteed returns; route suspicious funds to a freeze and human review.

### Data and age

- Minimize financial identity, income, account, transaction, contact, and document-image data with encryption, access levels, and retention.
- Align loan/investment age, storefront eligibility, and minor exclusion with store metadata.
- Account deletion must separate deletable profile data from legally retained contracts, tax, transaction, and fraud records.

## 5. Regional and storefront landmines

- US states, EU, UK, Latin America, Southeast Asia, mainland China, Japan, and Korea differ on loan APR, licensing, prepaid balance, securities/virtual assets, and data rules; maintain a storefront license matrix.
- `<36%` is an example for some US contexts, not a global rule; confirm the target state/country with the licensed owner.
- Crypto exchange, stablecoin, NFT, custody, and withdrawal features may be disabled by storefront; keep the server-side configuration auditable and never open it secretly after review.
- Provide local-language rate, contract, risk, refund, privacy, and support copy without changing the representative example or legal meaning.
- Ads must not promise no credit check, instant approval, risk-free returns, guaranteed withdrawal, or debt erasure; creative and application flow must be one version.

## 6. Pre-submission evidence and review-notes checklist

- [ ] Provide organization account, licensed entity, registration/license, D-U-N-S or equivalent identity evidence and expiry.
- [ ] Use the [Template Library](../../operations/templates/README.en-US.md) and [Review Notes & Demo Pack](../../operations/templates/review-notes-and-demo-pack.en-US.md) for static access, application, test funds, and fallback.
- [ ] Cross-check the [Dual-Store Billing and External-Link Matrix](../../shared/payments-and-links/billing-and-external-links-matrix.en-US.md) and separate financial transactions from digital membership.
- [ ] Record loan term, APR/fees, representative example, repayment, cancellation, refund, and complaint paths on device.
- [ ] Prove no sensitive permission is used for scoring/collection and that third-party SDK behavior agrees with Manifest/network traffic.
- [ ] Test wallet, exchange, NFT, mining, KYC/AML, withdrawal, and storefront-disable paths on device and server.
- [ ] Record account deletion, legally retained data, tax/transaction records, and fraud-record duration and reason.

### Loan-application state machine

1. The user selects country and product: validate organization license, age, and availability first.
2. Show the offer: display APR, all fees, representative repayment, term, and late consequences.
3. Collect data: read only required fields and record consent scope, source, purpose, and deletion time.
4. Decide/sign: retain model version, human review, rejection reason, contract, and user confirmation.
5. Disburse/repay: separate principal, interest, service fee, refund, late, and complaint status.

Do not bypass licensing or underwriting through an incorrect storefront, unverified individual account, external invitation code, or membership purchase. A failed application must not silently redirect to an unlicensed provider.

### Crypto/NFT asset state machine

| State | Must check | Prohibited behavior |
| --- | --- | --- |
| Onboard | Region, KYC, sanctions screening, custody type | Silent onboarding of minors or restricted regions |
| Fund | Chain, asset, network fee, settlement time | Guaranteed price or return |
| Trade | License, quote, slippage, fee, and risk | Unlicensed exchange or false liquidity |
| NFT feature | Display/mint/transfer purpose and rights | NFT bypassing IAP to unlock a feature |
| Withdraw | Risk hold, limits, freeze, and appeal | Kickback, mining, or hidden fees |

### Minimum review package

- Organization account, license, registration, D-U-N-S, real service provider, and expiry list;
- Data-flow, funds-flow, permission, and SDK dependency diagrams for lending, wallet, trading, and NFT paths;
- A recording of rates, representative example, application, rejection, signing, repayment, withdrawal, freeze, and deletion;
- Regional disablement, KYC/AML, complaints, refund, legal retention, and security-incident response table.

### High-risk regression checklist

- Changing country, device time, network, language, or account type cannot lower APR, license, or age checks.
- Loan quote, contract, repayment, and support show one representative example; retries cannot disburse twice.
- Deletion, refund, freeze, complaint, and legal retention update separately; “deleted” cannot hide retained transactions.
- SDKs, Manifest, network traffic, and logs do not add contact, SMS, call-log, or photo access.
- Crypto withdrawal, NFT transfer, chain failure, and risk hold have user-visible status and appeal paths.
- License, risk, privacy, payments, tax, and security owners confirm responsibility in the review package.

### Credential-change and support-copy review

- License expiry, legal-entity change, provider change, acquisition, or storefront exit triggers store and privacy review.
- Support must not promise approval, guaranteed returns, risk-free withdrawal, debt erasure, or bypass by invitation code.
- Push, email, deep links, and ads must not show a lower APR, different fees, or false approval rate than the listing.
- Server configuration for lending, wallets, trading, and NFTs requires dual approval, rollback, and audit record.
- SDK, permission, domain, or data-field changes update Data safety, privacy, and consent before release.
- Rejection, freeze, refund, appeal, deletion, and legal-retention states export by event ID to compliance owners.

### Release record

- The release record includes product, license, storefront, permission, and vendor versions.
- A refund or deletion request does not erase legally retained contract and transaction evidence.
- A risk hold explains status, reason, and appeal path to the user.
- The licensed owner confirms storefront eligibility before each release change.

If licenses, rates, permissions, and funds flow cannot be proven, mark the release No-Go.
