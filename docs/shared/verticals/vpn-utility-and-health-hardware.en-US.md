---
id: shared.verticals.vpn-and-health-hardware
platform: shared
language: en-US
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

# VPN, Network Utility, and Health Hardware Apps: Dual-Store Outbound One-Pager

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](vpn-utility-and-health-hardware.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-06` · **Review due:** `2027-03-06` · **Official source:** [Primary Source](https://developer.apple.com/app-store/review/guidelines/#legal)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

## 1. Category scope and developer-account prerequisites

This page covers consumer/enterprise VPNs, network-security utilities, fitness trackers, remote health, BLE rings/watches/scales, and medical companion apps. Split the VPN and health-hardware tracks before confirming entity, device reality, medical authorization, privacy owner, and storefront.

| Prerequisite | Apple App Store | Google Play | Go/No-Go |
| --- | --- | --- | --- |
| VPN entity | **Apple Guideline 5.4 hard requirement: a VPN app may only be offered by a developer enrolled as an Organization**; explain `NEVPNManager` use and logging | `VpnService` apps need an organization account and compliant service entity | An individual account or ad-SDK shell cannot impersonate a VPN provider; no Apple Organization account means No-Go |
| Health/medical entity | HealthKit, medical advice, and device measurements need a real product and responsible entity | Health Apps Declaration, privacy policy, and regulated categories may require an organization account | No health declaration or license review means No-Go |
| Hardware | `2.1` review must show a real device, pairing, and core feature | BLE, Health Connect, and device data permissions are least privilege | No operable device or incomplete simulation path means No-Go |
| Data responsibility | Separate VPN traffic, health data, and clinical information collection, processing, and deletion | Data safety, Health Connect declaration, and privacy policy agree | Do not send VPN/health data to advertising or data brokers |

VPN and health functions must not share a vague “security utility” story. Store metadata, permissions, SDKs, network endpoints, hardware video, and actual core features must prove one another.

## 2. Apple App Store ↔ Google Play control matrix

| Control | Apple App Store | Google Play | Evidence |
| --- | --- | --- | --- |
| VPN core | Use official `NEVPNManager`/Network Extension APIs and disclose collection/logging before connection | `VpnService` only when VPN is the core user-facing function | Architecture, API, entry point |
| VPN account | **5.4 organization-account gate: an Individual account may not offer a VPN**; provider, privacy owner, and distribution account agree | Organization-account requirement, verification, and policy declaration | Organization account, entity, and eligibility material |
| VPN traffic | State routing scope, endpoint, encryption, logging, and sharing | Prominent Disclosure, Data safety, tunnel encryption, and minimum scope | Traffic matrix, disclosure recording |
| Ads/interception | Do not sell or abuse traffic, DNS, or advertising data | Ban ad-fraud, proxy-SDK monetization, ad or media manipulation | SDK inventory, network test |
| HealthKit | `5.1.3`: no advertising, marketing, or data-broker use of health data | Health Connect data types and purposes are explicit | HealthKit/Connect declaration |
| Medical accuracy | `1.4.1`: no unsupported blood-pressure, oxygen, glucose, or temperature claims from phone sensors | Health Apps rules, medical declarations, and risk copy agree | Validation, citations, disclaimer |
| BLE hardware | `2.1` video shows real device, pairing, sensor, and core action | BLE/health permissions request only minimum data types | Unedited video, device model |
| Account/deletion | Delete health profile, device link, and VPN account; separate legal retention | External deletion, Data safety, and retention agree | Deletion result, retention table |
| Permissions | Request camera, Bluetooth, location, HealthKit, and microphone on user action | Health Connect, nearby-device, VPN, and prominent disclosure order agree | Permission path, recording |
| Regional legality | VPN, telehealth, and medical-device features require storefront legal review | Regulated health categories and VPN program vary by storefront | Regional matrix, block config |

## 3. Monetization, subscription, and device-service architecture

### VPN track

- VPN subscriptions, bandwidth, nodes, device count, and premium network functions are digital services and normally use IAP and Play Billing.
- Do not present ad blocking, proxy-SDK monetization, traffic resale, or third-party data trading as the VPN core function.
- Paywalls show actual billed amount, period, trial conversion, cancellation, EULA/privacy, and restore action.
- Complete prominent disclosure before connection; no tunnel or first packet may start before the user taps Connect.

### Health hardware track

- Hardware purchase, offline measurement, and in-person services are assessed as physical/offline services; digital reports, cloud analytics, and memberships are assessed separately for store billing.
- Pairing, synchronization, history, and export must distinguish free core operation from paid digital benefits.
- Do not substitute a subscription payment for medical advice, diagnosis, or regulatory clearance; do not claim “medical grade” without applicable validation and authorization.

Never use a simulated device, empty data, temporary VPN node, or hidden log for review and switch to real traffic or health behavior after approval. Remote configuration must preserve the submitted build's safety boundary.

## 4. Content safety, age, privacy, and permission red lines

### VPN and network security

- Use official Network Extension/`NEVPNManager` APIs and record VPN configuration, endpoint, encryption, route scope, and logging policy.
- Before connection, disclose whether DNS, traffic metadata, device identifiers, or diagnostics are collected, retained, or shared; do not sell third-party data.
- Do not intercept, modify, or inject into other apps' ads, video streams, search results, or payment pages; a VPN cannot be an ad-fraud or traffic-arbitrage tool.
- Prominent Disclosure names data, purpose, recipient, retention, and the `Connect`/`Not now` choice.

### Health, medical, and BLE

- `5.1.3`: HealthKit/Health Connect data must not be used for advertising, marketing, data brokerage, unrelated profiling, or undisclosed model training.
- `1.4.1`: An iPhone camera or sensor alone cannot support blood-pressure, glucose, oxygen, or temperature claims; use regulatory clearance, validation evidence, citations, and a medical-advice disclaimer.
- For health devices and BLE rings/watches/scales, record model, calibration, error, pairing failure, and deletion; do not turn wellness into diagnosis language.
- `NSBluetoothAlwaysUsageDescription`, location, camera, HealthKit, and notification copy must name the user action and benefit, using minimum permission and data types.
- Telehealth, prescriptions, medical advice, and emergency paths have separate regulatory boundaries; an app must not replace professional care.

## 5. Regional and storefront landmines

- Check Google Play `VpnService` organization-account, VPN-core, and verified-VPN/policy context for each target storefront; VPN and encryption legality varies.
- Apple `5.4` is a hard gate: a VPN app may only be offered by a developer enrolled as an Organization; separately review telecom, network, encryption, medical-device, and telehealth requirements for mainland China and every target market, with auditable regional blocks.
- HealthKit/Health Connect transfer, medical-device licensing, health declarations, and retention can differ across EU, US, mainland China, Japan, Korea, and Latin America.
- Localize medical advertising, health reports, device commerce, subscription price, and disclaimers; do not ship global “medical grade” or “guaranteed accuracy” creative.
- Re-run permission, privacy, hardware-video, and regional review when firmware, vendor, SDK, VPN node, or health data fields change.

## 6. Pre-submission evidence and review-notes checklist

- [ ] Use the [Template Library](../../operations/templates/README.en-US.md) and [Review Notes & Demo Pack](../../operations/templates/review-notes-and-demo-pack.en-US.md) for VPN nodes, device model, simulated/physical paths, and account.
- [ ] Use the [Prominent Disclosure & Permission Modal Templates](../../operations/templates/prominent-disclosure-and-permission-modals.en-US.md) for pre-connection VPN, Bluetooth, camera, location, and microphone copy.
- [ ] Provide an unedited or lightly edited physical-device video: boot, pairing, user action, sensor/sync result, failure fallback, and deletion.
- [ ] Attach HealthKit/Health Connect data types, minimum permissions, privacy policy, Health Apps Declaration, and medical license/validation citations.
- [ ] Prove official VPN APIs, **an Apple 5.4 Organization developer account (an Individual account may not offer a VPN)**, encrypted tunnel, traffic scope, logging/sharing boundary, and no ad/video manipulation.
- [ ] Record subscription purchase, restore, cancellation, pre-connection consent, health-data withdrawal, and account deletion.
- [ ] Record VPN/medical legality, responsible entity, data transfer, disable configuration, and owner for each storefront.

### VPN connection state machine

1. The user taps Connect: show collection, sharing, logging, and route-scope disclosure.
2. The user affirmatively confirms: request system VPN permission only then; do not prefetch DNS or first-packet traffic.
3. The tunnel starts: show status, endpoint, encryption, and a stop action.
4. The connection runs: route only declared scope, record faults, and never sell traffic metadata.
5. The user disconnects/deletes: stop the tunnel, clear temporary keys, and delete records by policy.

### Health-device state machine

| State | Must happen | Must be blocked |
| --- | --- | --- |
| Pairing | Show device model, Bluetooth purpose, and failure fallback | Reading all health data from an unauthorized device |
| Sync | Request minimum HealthKit/Health Connect types | Turning health data into ad profiles |
| Measurement | Show calibration, error, source, and time | Unsupported medical-diagnosis claim |
| Report | Provide export, deletion, disclaimer, and professional-care boundary | “Guaranteed accuracy” behind a subscription |
| Deletion | Unlink device, delete history, or state legal retention | Keeping an undisclosed health profile |

### Minimum review package

- A physical-device pairing and core-action video plus Bluetooth, health, VPN, and deletion paths;
- A VPN endpoint, route, encryption, logging, sharing, pre-connection consent, and disconnect-cleanup table;
- A HealthKit/Health Connect data-type, minimum-permission, calibration, validation, citation, and medical-disclaimer table;
- A storefront-legality, organization-account, medical-license, vendor, SDK, and remote-configuration change record.

### High-risk regression checklist

- Before connection is accepted, the VPN does not establish a tunnel, send DNS/first-packet traffic, or read undeclared metadata.
- Node switching, reconnect, background resume, and subscription refund cannot widen routes or restore deleted logs.
- Health-permission denial, device unlink, account deletion, and export honor minimum data types and retention.
- Firmware, SDK, HealthKit/Health Connect type, or medical-copy changes trigger accuracy revalidation.
- Storefront disablement, organization-account loss, license expiry, and endpoint failure have a safe fallback.
- VPN, health, hardware, privacy, medical, and release owners confirm the boundary in the review package.

### Data-field and vendor review

- Maintain allowlists for VPN endpoint, DNS, traffic metadata, HealthKit/Health Connect types, and BLE device fields.
- When VPN, advertising, analytics, or medical SDKs change, recheck domains, recipients, training use, and retention.
- Support must not guide users to suppress system disclosure, bypass pairing, export unauthorized health data, or use an unvalidated measurement.
- Firmware, calibration, health reports, and subscription changes trigger a new review-path recording.
- Remote configuration may narrow or safely degrade behavior; it cannot expand routes, data types, or medical claims after approval.
- Retain connection, measurement, sync, deletion, refund, and vendor events by release for storefront appeals.

### Release record

- The release record includes VPN API, node, health-data type, firmware, and medical-claim versions.
- Refund or deletion cannot restore withdrawn health permission or hidden logs.
- Endpoint or sensor failure enters safe degradation rather than producing a definitive medical conclusion.
- A privacy or medical owner confirms declared scope before service restoration.

If physical hardware, official VPN API, zero-ad health-data boundary, or medical accuracy cannot be proven, mark the release No-Go.
