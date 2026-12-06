import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "app-store-compliance-preflight"
    / "scripts"
    / "scan_app_repo.py"
)
SPEC = importlib.util.spec_from_file_location("scan_app_repo", SCRIPT)
scanner = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(scanner)


class ScanAppRepoTests(unittest.TestCase):
    def test_detects_ios_and_android_compliance_triggers_bilingually(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios_proj = app / "ios" / "Demo.xcodeproj"
            ios_proj.mkdir(parents=True)
            (ios_proj / "project.pbxproj").write_text(
                "IPHONEOS_DEPLOYMENT_TARGET = 14.0;\n",
                encoding="utf-8",
            )
            (app / "ios" / "Demo.entitlements").write_text(
                "<plist><key>com.apple.developer.applesignin</key></plist>\n",
                encoding="utf-8",
            )

            android_dir = app / "android" / "app"
            android_dir.mkdir(parents=True)
            (android_dir / "build.gradle.kts").write_text(
                'android { defaultConfig { targetSdk = 34 } }\ndependencies { implementation("com.android.billingclient:billing:7.0.0") }\n',
                encoding="utf-8",
            )
            (android_dir / "AndroidManifest.xml").write_text(
                '<manifest><application android:appCategory="game"/><uses-permission android:name="android.permission.QUERY_ALL_PACKAGES"/><uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/></manifest>\n',
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)
            md_zh = scanner.render_markdown(report, lang="zh-CN")
            md_en = scanner.render_markdown(report, lang="en-US")

        self.assertEqual(report["detected_platforms"], ["android", "ios"])
        titles = [f["title_en"] for f in report["findings"]]
        self.assertTrue(any("iOS 15" in t for t in titles))
        self.assertTrue(any("PrivacyInfo.xcprivacy" in t for t in titles))
        self.assertTrue(any("Sign in with Apple" in t for t in titles))
        self.assertTrue(any("API 36" in t for t in titles))
        self.assertTrue(any("QUERY_ALL_PACKAGES" in t for t in titles))
        self.assertTrue(any("Foldable" in t for t in titles))
        self.assertTrue(any("Trader Status" in t for t in titles))
        self.assertIn("查看中文实操指南", md_zh)
        self.assertIn("Open English Guide", md_en)

    def test_vague_ios_usage_description_flags_permission_copy_template(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Info.plist").write_text(
                """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>NSCameraUsageDescription</key><string>Need camera</string>
</dict></plist>
""",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-vague-usage-description"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["severity"], "HIGH")
        self.assertEqual(
            matches[0]["topic_stem"],
            "docs/operations/templates/prominent-disclosure-and-permission-modals",
        )

    def test_malformed_ios_plist_uses_fallback_for_vague_description(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "Info.plist").write_text(
                "<plist><dict><key>NSCameraUsageDescription</key>"
                "<string>Need camera</string></dict></plist><truncated>",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertTrue(
            any(
                finding.get("rule_id") == "ios-vague-usage-description"
                for finding in report["findings"]
            )
        )

    def test_vague_ios_usage_description_respects_ignore_rule(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "Info.plist").write_text(
                "<plist><dict><key>NSCameraUsageDescription</key><string>TODO</string></dict></plist>\n",
                encoding="utf-8",
            )
            (app / ".compliance-preflight.json").write_text(
                json.dumps(
                    {
                        "ignore_rules": ["ios-vague-usage-description"],
                        "exemption_reason": "Legacy localized copy is tracked in the release waiver.",
                    }
                ),
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertEqual(report["ignored_finding_count"], 1)
        self.assertEqual(report["ignored_findings"][0]["rule_id"], "ios-vague-usage-description")
        self.assertFalse(
            any(
                finding.get("rule_id") == "ios-vague-usage-description"
                for finding in report["findings"]
            )
        )

    def test_concrete_ios_usage_description_does_not_flag_vague_rule(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "Info.plist").write_text(
                "<plist><dict><key>NSCameraUsageDescription</key>"
                "<string>Scan QR codes on your smart device to pair it over Bluetooth.</string>"
                "</dict></plist>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertFalse(
            any(
                finding.get("rule_id") == "ios-vague-usage-description"
                for finding in report["findings"]
            )
        )

    def test_age_signals_governance_detects_apple_and_android_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Demo.entitlements").write_text(
                "<plist><key>com.apple.developer.declared-age-range</key><true/>"
                "<string>DeclaredAgeRange</string></plist>\n",
                encoding="utf-8",
            )
            android = app / "android"
            android.mkdir()
            (android / "build.gradle").write_text(
                'implementation("com.google.android.play:age-signals:0.0.1")\n'
                "val manager = AgeSignalsManager.create(context)\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "age-signals-api-governance"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["severity"], "CHECK")
        self.assertEqual(matches[0]["platform"], "shared")
        self.assertEqual(
            matches[0]["topic_stem"],
            "docs/regions/us/state-age-assurance-and-apis",
        )
        self.assertIn("declared-age-range", matches[0]["evidence"])
        self.assertIn("age-signals", matches[0]["evidence"])
        self.assertIn("ads", matches[0]["detail_en"])
        self.assertIn("Play Integrity", matches[0]["detail_en"])

    def test_age_signals_governance_respects_ignore_rule(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "AgeSignals.swift").write_text(
                "let service = AgeRangeService()\n",
                encoding="utf-8",
            )
            (app / ".compliance-preflight.json").write_text(
                json.dumps(
                    {
                        "ignore_rules": ["age-signals-api-governance"],
                        "exemption_reason": "Age signals are isolated behind the reviewed platform adapter.",
                    }
                ),
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertEqual(report["ignored_finding_count"], 1)
        self.assertEqual(
            report["ignored_findings"][0]["rule_id"],
            "age-signals-api-governance",
        )
        self.assertFalse(
            any(
                finding.get("rule_id") == "age-signals-api-governance"
                for finding in report["findings"]
            )
        )

    def test_ios_external_payment_sdk_flags_storefront_payment_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Podfile.lock").write_text(
                "PODS:\n  - StripePaymentSheet (23.0.0)\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-external-payment-sdk"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["severity"], "CHECK")
        self.assertEqual(matches[0]["platform"], "apple")
        self.assertEqual(
            matches[0]["topic_stem"],
            "docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering",
        )

    def test_generic_stripe_dependency_signal_flags_ios_payment_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Package.resolved").write_text(
                '{"pins":[{"identity":"stripe","location":"https://github.com/stripe/stripe-ios"}]}',
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-external-payment-sdk"
        ]
        self.assertEqual(len(matches), 1)
        self.assertIn("Stripe", matches[0]["evidence"])

    def test_generic_wechatpay_dependency_signal_flags_cross_platform_payment_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "package.json").write_text(
                json.dumps(
                    {
                        "dependencies": {
                            "react-native": "0.76.0",
                            "wechatpay": "1.0.0",
                        }
                    }
                ),
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-external-payment-sdk"
        ]
        self.assertEqual(len(matches), 1)
        self.assertIn("WechatPay", matches[0]["evidence"])

    def test_wechat_login_sdk_without_payment_signal_does_not_flag_payment_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Podfile.lock").write_text(
                "PODS:\n  - WechatOpenSDK (2.0.0)\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertFalse(
            any(
                finding.get("rule_id") == "ios-external-payment-sdk"
                for finding in report["findings"]
            )
        )

    def test_android_only_external_payment_sdk_does_not_trigger_ios_rule(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            android = app / "android"
            android.mkdir()
            (android / "build.gradle").write_text(
                'implementation("com.stripe:stripe-android:20.0.0")\n',
                encoding="utf-8",
            )
            (android / "AndroidManifest.xml").write_text(
                "<manifest><application /></manifest>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertFalse(
            any(
                finding.get("rule_id") == "ios-external-payment-sdk"
                for finding in report["findings"]
            )
        )

    def test_ios_vpn_or_healthkit_entitlement_flags_vertical_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Demo.entitlements").write_text(
                "<plist><dict>"
                "<key>com.apple.developer.healthkit</key><true/>"
                "<key>com.apple.developer.networking.vpn.api</key><array/>"
                "</dict></plist>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-vpn-or-healthkit-entitlement"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["severity"], "HIGH")
        self.assertEqual(
            matches[0]["topic_stem"],
            "docs/shared/verticals/vpn-utility-and-health-hardware",
        )

    def test_healthkit_only_entitlement_flags_vertical_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Health.entitlements").write_text(
                "<plist><dict><key>com.apple.developer.healthkit</key><true/></dict></plist>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-vpn-or-healthkit-entitlement"
        ]
        self.assertEqual(len(matches), 1)
        self.assertIn("healthkit", matches[0]["evidence"])

    def test_vpn_only_entitlement_flags_vertical_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "VPN.entitlements").write_text(
                "<plist><dict><key>com.apple.developer.networking.vpn.api</key><array/></dict></plist>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        matches = [
            finding
            for finding in report["findings"]
            if finding.get("rule_id") == "ios-vpn-or-healthkit-entitlement"
        ]
        self.assertEqual(len(matches), 1)
        self.assertIn("networking.vpn.api", matches[0]["evidence"])

    def test_flutter_social_login_without_apple_sign_in_flags_guideline_48(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "pubspec.yaml").write_text(
                """name: demo
dependencies:
  flutter:
    sdk: flutter
  google_sign_in: ^6.2.0
  webview_flutter: ^4.8.0
""",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertIn("flutter", report["detected_platforms"])
        self.assertIn("google_sign_in", report["framework_details"]["flutter"]["dependencies"])
        self.assertTrue(
            any(
                f["topic_stem"] == "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
                and f["severity"] == "HIGH"
                for f in report["findings"]
            )
        )

    def test_pure_android_social_login_does_not_flag_guideline_48(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            android_dir = app / "android" / "app"
            android_dir.mkdir(parents=True)
            (android_dir / "build.gradle.kts").write_text(
                'dependencies { implementation("com.google.android.gms:play-services-auth:21.0.0") }\n'
                "// GoogleSignIn is an Android-only login provider in this app.\n",
                encoding="utf-8",
            )
            (android_dir / "AndroidManifest.xml").write_text(
                "<manifest><application /></manifest>\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertEqual(report["detected_platforms"], ["android"])
        self.assertFalse(
            any(
                f["topic_stem"] == "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
                for f in report["findings"]
            )
        )

    def test_compliance_preflight_config_suppresses_finding_with_reason(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "pubspec.yaml").write_text(
                """name: demo
dependencies:
  flutter:
    sdk: flutter
  google_sign_in: ^6.2.0
""",
                encoding="utf-8",
            )
            (app / ".compliance-preflight.json").write_text(
                json.dumps(
                    {
                        "ignore_topics": [
                            "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
                        ],
                        "exemption_reason": "Android-only release; Apple login is not shipped.",
                    }
                ),
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)
            markdown = scanner.render_markdown(report, lang="both")

        self.assertEqual(report["ignored_finding_count"], 1)
        self.assertEqual(report["ignore_config"]["exemption_reason"], "Android-only release; Apple login is not shipped.")
        self.assertFalse(
            any(
                f["topic_stem"] == "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
                for f in report["findings"]
            )
        )
        self.assertIn("Ignored checks / 已忽略项", markdown)
        self.assertIn("guideline-4-8-sign-in-with-apple", markdown)
        self.assertIn("Android-only release; Apple login is not shipped.", markdown)

    def test_react_native_ai_api_flags_aigc_moderation_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            (app / "package.json").write_text(
                json.dumps(
                    {
                        "dependencies": {
                            "react-native": "0.76.0",
                            "@react-native-google-signin/google-signin": "13.0.0",
                            "openai": "4.0.0",
                        }
                    }
                ),
                encoding="utf-8",
            )
            (app / "app.config.js").write_text(
                "module.exports = { extra: { llmHost: 'https://api.openai.com/v1' } };\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertIn("react-native", report["detected_platforms"])
        self.assertTrue(
            any(
                f["topic_stem"] == "docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix"
                and f["severity"] == "HIGH"
                for f in report["findings"]
            )
        )

    def test_ad_or_analytics_lockfiles_flag_sdk_governance_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            ios = app / "ios"
            ios.mkdir()
            (ios / "Podfile.lock").write_text(
                "PODS:\n  - Google-Mobile-Ads-SDK (11.0.0)\n  - FirebaseAnalytics (10.0.0)\n",
                encoding="utf-8",
            )
            android = app / "android"
            android.mkdir()
            (android / "build.gradle.kts").write_text(
                'implementation("com.google.android.gms:play-services-ads:23.0.0")\n',
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertTrue(
            any(
                f["topic_stem"] == "docs/shared/sdk-governance/third-party-sdk-compliance-matrix"
                for f in report["findings"]
            )
        )

    def test_unity_project_targets_are_reported_as_framework_signals(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            settings = app / "ProjectSettings" / "ProjectSettings.asset"
            settings.parent.mkdir()
            settings.write_text(
                "iPhoneTargetOSVersion: 15.0\nAndroidTargetSdkVersion: 36\n",
                encoding="utf-8",
            )

            report = scanner.scan_repository(app)

        self.assertEqual(report["detected_platforms"], ["unity"])
        self.assertEqual(report["framework_details"]["unity"]["iOS targets"], ["15.0"])
        self.assertEqual(report["framework_details"]["unity"]["Android target SDKs"], ["36"])

    def test_fail_on_blocker_returns_two_and_clean_scan_returns_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            clean = root / "clean"
            clean.mkdir()
            (clean / "pubspec.yaml").write_text("name: clean\n", encoding="utf-8")
            clean_report = root / "clean-report.md"
            clean_rc = scanner.main(
                [
                    "--repo",
                    str(clean),
                    "--format",
                    "markdown",
                    "--output",
                    str(clean_report),
                    "--fail-on-blocker",
                ]
            )

            blocked = root / "blocked"
            blocked.mkdir()
            (blocked / "build.gradle.kts").write_text(
                "android { defaultConfig { targetSdk = 34 } }\n",
                encoding="utf-8",
            )
            blocked_report = root / "blocked-report.md"
            blocked_rc = scanner.main(
                [
                    "--repo",
                    str(blocked),
                    "--format",
                    "markdown",
                    "--output",
                    str(blocked_report),
                    "--fail-on-blocker",
                ]
            )
            clean_exists = clean_report.exists()
            blocked_exists = blocked_report.exists()

        self.assertEqual(clean_rc, 0)
        self.assertEqual(blocked_rc, 2)
        self.assertTrue(clean_exists)
        self.assertTrue(blocked_exists)


if __name__ == "__main__":
    unittest.main()
