import importlib.util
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


if __name__ == "__main__":
    unittest.main()
