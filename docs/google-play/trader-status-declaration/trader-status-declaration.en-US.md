---
id: google-play.trader-status-declaration
platform: google-play
language: en-US
authority: normative
status: future-dated
kb_checked_at: 2026-12-06
review_due: 2027-01-15
effective_date: 2027-02-01
regions: [global, EEA, EU, UK]
topics: [play-console, trader-status, developer-verification, contact-details, dsa, eea, uk]
source_url: https://support.google.com/googleplay/android-developer/answer/17594752?hl=en
source_url_zh: https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans
coverage_status: detailed-summary
risk: high
owner: platform-google
---

# Google Play Trader Status Declaration & Global Contact Disclosure

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](trader-status-declaration.zh-CN.md) · 📍 **Navigate:** [Google Play Map](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!WARNING]
> **Authority:** `normative` (Official normative rule) · **Status:** `future-dated` · **Checked:** `2026-12-06` · **Review due:** `2027-01-15` · **Effective:** `2027-02-01` · **Official source:** [Primary Source](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [Simplified Chinese](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans)
> This page documents **upcoming or preview requirements**—keep future effective dates separate from current enforcement and verify the live official source before release.
<!-- kb-alert-end -->

To support Google Play's transition to an online marketplace model in the European Economic Area (EEA) and the United Kingdom effective **March 1, 2027**, Google Play's global developer policies require **all active developer accounts worldwide—regardless of where apps are targeted or distributed—to declare whether they are a trader or non-trader by February 1, 2027**.

## 1. Key Deadlines & Enforcement Consequences

| Milestone | Scope | Requirement & Enforcement |
| --- | --- | --- |
| **Immediate (New accounts)** | Newly created Google Play developer accounts | Must submit the trader/non-trader declaration upon account creation. |
| **2027-02-01 (Mandatory account & app deadline)** | **All existing active developer accounts worldwide** | Complete the account-level declaration and (if a trader) confirm status per app. **Missing this deadline may trigger app update blocks and removal from Google Play globally.** |
| **2027-03-01 (Global public display begins)** | All accounts declared as **Trader** | Contact details (**including phone number and address for personal accounts**), D-U-N-S number (if applicable), and Terms of Service links become visible to **users everywhere**, with additional disclosures shown in the EEA and UK. |

## 2. Determining Trader vs. Non-Trader Status

- **Explicit non-EEA / non-UK option:** Official Play Console Help states: **If you do not distribute apps in the European Economic Area or the United Kingdom, you can declare as a non-trader.**
- **Criteria when distributing in the EEA or UK** (referencing European Commission guidance Section 2.2; Google does not provide legal determinations):
  - **Profit-seeking motive:** Receiving or intending to receive remuneration on a regular or commercial basis (paid apps, IAP, or ad-sponsored monetization).
  - **Transaction volume:** High or consistent number, amount, or frequency of transactions.
  - **Business setup:** Managing app development and publishing as a business.
  - **Legal status:** Holding a legal business registration or D-U-N-S number.
- **Anti-misrepresentation rule:** Falsely claiming non-trader status when acting commercially violates **DDA Section 11.4** and EU UCPD / UK DMCCA rules, and may result in **global account suspension or termination under DDA Section 10.3(a)**.

## 3. Public Storefront Disclosures & Personal Account Privacy Warning

> [!WARNING]
> **Privacy risk for Personal Developer Accounts:** If you operate an **individual/personal developer account** and declare as a **Trader**, you must provide a display phone number, and **both your phone number and physical address will be publicly displayed to Google Play users worldwide starting March 1, 2027**. Assess personal privacy exposure early—either verify whether you distribute in the EEA/UK, prepare dedicated business contact channels, or evaluate migrating to an organization account.

Starting **March 1, 2027**, Trader declarations surface:
- **To users everywhere:** Public contact details (including phone number and address for personal Trader accounts), your existing verified D-U-N-S number in "App support" (no repeat D-U-N-S verification required), and your app's Terms of Service link (if provided).
- **Additionally to users in the EEA & UK:** Your developer/trader name replaces Google in "Offered by" ("About this app") alongside your legal compliance self-certification (or, for Non-traders, a notice to consumers that statutory consumer-protection rights do not apply).

## 4. Two-Step Play Console Execution Checklist

1. **Step 1 — Account-level setting:** Sign in to Play Console → **Manage account > Account details > About you** and submit your overall trader or non-trader declaration.
2. **Step 2 — Per-app confirmation (Traders):** For each app, go to **Monitor and improve > Policy and programs > App content**, confirm trader status, complete self-certification, and supply the app's Terms of Service URL.
3. **Pre-deadline audit:**
   - [ ] Audit every Play Console account (personal vs. organization) and check EEA/UK country distribution targeting across all apps.
   - [ ] Review the exact address, phone number, D-U-N-S record, and Terms of Service URLs that will become globally public on March 1, 2027.
   - [ ] Complete and archive confirmation screenshots well ahead of **February 1, 2027**.

## 5. Official Sources & Related Topics

- [Trader status declaration (English)](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) · [Simplified Chinese (`zh-Hans`)](https://support.google.com/googleplay/android-developer/answer/17594752?hl=zh-Hans)
- [Play Console Requirements](../play-console-requirements/play-console-requirements.en-US.md) · [Developer Distribution Agreement](../developer-distribution-agreement/developer-distribution-agreement.en-US.md) · [EEA General Conditions](../eea-general-conditions/eea-general-conditions.en-US.md) · [EU Release Map](../../regions/eu/app-marketplace-release.en-US.md)
