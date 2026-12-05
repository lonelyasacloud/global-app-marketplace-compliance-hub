---
id: shared.privacy.labels-vs-data-safety
platform: shared
language: en-US
authority: operational
status: current
kb_checked_at: 2026-12-05
review_due: 2027-03-05
regions: [global]
topics: [privacy, app-privacy-details, data-safety, sdk, att]
source_url: https://developer.apple.com/app-store/app-privacy-details/
source_url_google: https://support.google.com/googleplay/android-developer/answer/10787469?hl=en
coverage_status: comparison-matrix
risk: high
owner: privacy
---

# Apple App Privacy Details ↔ Google Play Data Safety Crosswalk

<!-- kb-nav-start -->
🌐 **Language:** [简体中文](privacy-labels-vs-data-safety.zh-CN.md) · 📍 **Navigate:** [Shared Controls](../README.en-US.md) · [Knowledge-Base Map](../../navigation/knowledge-base-map.en-US.md) · [Repo Home](../../../README.en-US.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **Authority:** `operational` (Official operational guidance) · **Status:** `current` · **Checked:** `2026-12-05` · **Review due:** `2027-03-05` · **Official source:** [Primary Source](https://developer.apple.com/app-store/app-privacy-details/)
> Original operational summary—the live English official page and current platform agreements control. Re-verify before making a release decision.
<!-- kb-alert-end -->

Teams shipping on both iOS and Android frequently run into review rejections or inconsistent disclosures because **Apple and Google define "collection," "sharing," "tracking," ephemeral processing, and SDK exclusions differently**. Use this crosswalk to map one unified engineering data-flow inventory into both store consoles accurately.

## 1. Side-by-Side Terminology & Classification Matrix

| Dimension | Apple App Privacy Details (App Store Connect) | Google Play Data Safety (Play Console) | Common Cross-Platform Pitfall |
| --- | --- | --- | --- |
| **Trigger for "Collection"** | Data transmitted off the device in a way that allows Apple/developer/partners to access it for longer than needed to service the request in real time. | Any transmission of user data **off the user's device** (including data sent directly from an integrated SDK to a vendor server). | Assuming "the analytics SDK collects it, not our backend" exempts you—both stores hold the app developer responsible for SDK transmissions. |
| **On-device-only processing** | Local-only processing that never leaves the device generally does not require collection disclosure. | Data kept strictly on the device is not treated as "collected" in Data Safety. | Verify that crash dumps or telemetry payloads do not inadvertently bundle on-device attributes off-device. |
| **Ephemeral processing** | Narrow optional-disclosure conditions: used only to service the immediate request, not linked to user identity, and not retained afterward. | Narrow ephemeral handling rules in memory to service a real-time request without retention beyond that request (still subject to [User Data](../../google-play/user-data/user-data.en-US.md)). | Never assume one platform's ephemeral exemption automatically applies to the other without checking every condition. |
| **"Tracking" vs. "Sharing"** | Focuses on **Tracking**: linking user/device data from your app with third-party data for targeted ads, ad measurement, or data brokers—triggering Tracking labels and [ATT](../../apple-app-store/privacy/app-tracking-transparency.en-US.md). | Focuses on **Sharing**: transferring user data to a third party. Qualified **Service Providers** acting solely on your instructions are excluded from "Sharing" **but still count as "Collection"**. | Ad SDKs building cross-app profiles do **not** qualify as Service Providers on Google Play (must disclose Sharing) and typically trigger ATT + Tracking on iOS. |
| **In-bundle manifest & evidence** | Requires bundled [`PrivacyInfo.xcprivacy`](../../apple-app-store/privacy/privacy-manifest.en-US.md) files and valid [Required Reason API](../../apple-app-store/privacy/required-reason-api.en-US.md) declarations across app and SDK targets. | Console declaration + runtime permissions + [prominent in-app disclosure](../../google-play/user-data/user-data.en-US.md); SDK compliance evidence may be requested on a 2-week deadline. | Minor SDK bumps can introduce new network calls or APIs—audit final `.xcarchive` bundles and merged Android dependency graphs before every release. |
| **Encryption & deletion badges** | Store cards emphasize data categories, purposes, whether data is **Linked to You**, and **Used to Track You**. | Store cards explicitly surface **encryption in transit** and **whether users can request data deletion**. | Supporting account creation while omitting deletion metadata in Data Safety directly conflicts with [Google Account Deletion](../../google-play/account-deletion/account-deletion.en-US.md). |

## 2. Unified Intake Workflow for Dual-Store Releases

1. **Maintain a single engineering data-flow ledger** indexed by `Data Type × Source (First-party / SDK) × Off-device Endpoint × Recipient Role × Purpose`.
2. **Audit third-party SDK documentation** for every ad, attribution, analytics, crash, billing, push, login, and AI dependency—collecting vendor `PrivacyInfo.xcprivacy` files alongside Google Play SDK Data Safety disclosures.
3. **Cross-verify four surfaces before submission:**
   - Public privacy policy webpage (globally reachable URL, non-PDF, naming the developer/app entity)
   - App Store Connect App Privacy questionnaire + archived `PrivacyInfo.xcprivacy`
   - Play Console Data Safety form + prominent in-app consent flows for unexpected/background access

## 3. Related Topics & Primary Sources

- **Apple topics:** [App Privacy Details](../../apple-app-store/privacy/app-privacy-details.en-US.md) · [Privacy Manifest](../../apple-app-store/privacy/privacy-manifest.en-US.md) · [Required Reason API](../../apple-app-store/privacy/required-reason-api.en-US.md) · [App Tracking Transparency](../../apple-app-store/privacy/app-tracking-transparency.en-US.md)
- **Google Play topics:** [Data Safety Baseline](../../google-play/data-safety/data-safety-baseline.en-US.md) · [Data Safety Form](../../google-play/data-safety/data-safety.en-US.md) · [User Data](../../google-play/user-data/user-data.en-US.md) · [Third-Party SDK Requirements](../../google-play/sdk-requirements/sdk-requirements.en-US.md)
- **Official sources:** [Apple App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/) · [Google Play Data Safety Help](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en)
