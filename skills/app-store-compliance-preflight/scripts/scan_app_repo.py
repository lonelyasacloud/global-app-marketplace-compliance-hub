#!/usr/bin/env python3
"""Read-only static compliance preflight scanner for iOS and Android app repositories."""

from __future__ import annotations

import argparse
import json
import plistlib
from pathlib import Path
import re
from typing import Any, Optional
from xml.parsers.expat import ExpatError
from xml.etree import ElementTree


REPO_BLOB = "https://github.com/lonelyasacloud/global-app-marketplace-compliance-hub/blob/main"
SKIP_DIRS = {".git", "node_modules", "build", "DerivedData", ".gradle", ".idea", "Pods", ".dart_tool"}

ANDROID_PERMISSION_RULES = [
    (
        "ACCESS_BACKGROUND_LOCATION",
        "HIGH",
        "后台位置权限（ACCESS_BACKGROUND_LOCATION）",
        "Background Location Permission (ACCESS_BACKGROUND_LOCATION)",
        "须具备核心后台定位场景、独立应用内醒目披露、肯定同意及 Play Console 权限声明视频。",
        "Requires core background-feature justification, prominent in-app disclosure, affirmative consent, and Play Console declaration video.",
        "docs/google-play/background-location/background-location",
    ),
    (
        r"(?:READ_SMS|RECEIVE_SMS|SEND_SMS|READ_CALL_LOG|WRITE_CALL_LOG|PROCESS_OUTGOING_CALLS)",
        "BLOCKER",
        "短信与通话记录受限权限（SMS / Call Log）",
        "Restricted SMS / Call Log Permissions",
        "仅限默认短信/电话/助理处理器或获批核心例外场景，且需注意 2027-01-27 电话验证相关变更。",
        "Restricted to default SMS/phone/assistant handlers or narrow approved exceptions; note 2027-01-27 verification preview.",
        "docs/google-play/sms-call-log/sms-call-log",
    ),
    (
        r"(?:READ_CONTACTS|WRITE_CONTACTS|ACCESS_FINE_LOCATION|ACCESS_COARSE_LOCATION)",
        "UPCOMING_GATE",
        "联系人与前台位置权限（含 2027-01-27 最小范围新规预告）",
        "Contacts & Foreground Location Permissions (2027-01-27 Preview)",
        "评估是否可改用系统 Contact Picker / Location Button，并核对 2027-01-27 最小范围政策预览。",
        "Evaluate Contact Picker / Location Button alternatives and review the 2027-01-27 minimum-scope policy preview.",
        "docs/google-play/contacts-location-permissions/contacts-location-permissions",
    ),
    (
        r"(?:READ_MEDIA_IMAGES|READ_MEDIA_VIDEO|READ_MEDIA_VISUAL_USER_SELECTED)",
        "HIGH",
        "照片与视频读取权限（Photo / Video Permissions）",
        "Photo & Video Permissions",
        "一次性或低频选图场景须迁移至 Android Photo Picker；保留广泛访问权限须在 Play Console 获批声明。",
        "One-time or infrequent selection must migrate to Android Photo Picker; broad access requires approved Play Console declaration.",
        "docs/google-play/photo-video-permissions/photo-video-permissions",
    ),
    (
        "QUERY_ALL_PACKAGES",
        "BLOCKER",
        "全量已安装应用查询权限（QUERY_ALL_PACKAGES）",
        "Broad Package Visibility (QUERY_ALL_PACKAGES)",
        "高拒审权限：非设备搜索/安全/文件管理等获批核心用途严禁声明，普通互调请改用 `<queries>` 白名单。",
        "High-rejection permission: prohibited unless core app purpose qualifies; use targeted `<queries>` declarations instead.",
        "docs/google-play/sensitive-permissions/sensitive-permissions",
    ),
    (
        "BIND_VPN_SERVICE",
        "BLOCKER",
        "VpnService 权限与组织账号门槛",
        "VpnService Policy & Organization Account Requirement",
        "仅限以 VPN 为核心功能的应用使用，且必须使用企业/组织（Organization）开发者账号上架。",
        "Permitted only when VPN is the core user-facing functionality and requires an Organization developer account.",
        "docs/google-play/vpnservice-policy-and-implementation/vpnservice-policy-and-implementation",
    ),
    (
        "FOREGROUND_SERVICE",
        "CHECK",
        "前台服务类型声明与地理围栏迁移（Foreground Service）",
        "Foreground Service Types & Geofencing Migration",
        "核对 Android 14+ 前台服务类型声明及 2027-01-27 地理围栏前台服务变更预告。",
        "Verify foregroundServiceType declarations and the 2027-01-27 geofencing FGS preview.",
        "docs/google-play/foreground-services-and-geofencing/foreground-services-and-geofencing",
    ),
    (
        r"com\.google\.android\.gms\.permission\.AD_ID",
        "CHECK",
        "Google 广告 ID（AAID）与隐私申报一致性",
        "Advertising ID (AAID) & Data Safety Alignment",
        "须在 Play Console 填写广告 ID 声明，且与 Data Safety 收集/分享选项及儿童受众规则一致。",
        "Complete the Play Console Advertising ID declaration and align with Data Safety and Families rules.",
        "docs/google-play/advertising-id/advertising-id",
    ),
    (
        r"android\.permission\.health\.",
        "HIGH",
        "Health Connect 健康权限与组织账号要求",
        "Health Connect Permissions & Declaration",
        "须提交健康应用声明、满足细粒度数据最小化，且部分医疗/健康类别强制要求组织账号。",
        "Requires Health apps declaration, data minimization, and Organization account eligibility where applicable.",
        "docs/google-play/health-apps-and-health-connect/health-apps-and-health-connect",
    ),
]

FRAMEWORK_DEPENDENCIES = {
    "flutter": {
        "google_mobile_ads",
        "sign_in_with_apple",
        "google_sign_in",
        "flutter_facebook_auth",
        "webview_flutter",
        "geolocator",
        "permission_handler",
        "openai_dart",
    },
    "react-native": {
        "@invertase/react-native-apple-authentication",
        "@react-native-google-signin/google-signin",
        "react-native-fbsdk-next",
        "react-native-webview",
        "react-native-google-mobile-ads",
        "openai",
        "@anthropic-ai/sdk",
        "@google/generative-ai",
    },
}

SOCIAL_LOGIN_PATTERNS = (
    "GoogleSignIn",
    "FBSDKLoginKit",
    "WechatOpenSDK",
    "google_sign_in",
    "flutter_facebook_auth",
    "@react-native-google-signin",
    "react-native-fbsdk",
)

APPLE_SIGN_IN_PATTERNS = (
    "com.apple.developer.applesignin",
    "sign_in_with_apple",
    "apple-authentication",
    "@invertase/react-native-apple-authentication",
)

SDK_SUPPLY_CHAIN_PATTERNS = (
    "Google-Mobile-Ads-SDK",
    "google_mobile_ads",
    "react-native-google-mobile-ads",
    "AppsFlyerFramework",
    "appsflyer",
    "Adjust",
    "FirebaseAnalytics",
    "firebase_analytics",
    "FacebookCore",
    "com.google.android.gms:play-services-ads",
)

AI_LLM_PATTERNS = (
    "openai",
    "api.openai.com",
    "anthropic",
    "api.anthropic.com",
    "gemini",
    "generativelanguage.googleapis.com",
    "openai_dart",
    "@google/generative-ai",
    "@anthropic-ai/sdk",
)

AGE_SIGNAL_API_PATTERNS = (
    "com.apple.developer.declared-age-range",
    "DeclaredAgeRange",
    "AgeRangeService",
    "com.google.android.play:age-signals",
    "AgeSignalsManager",
)

EXTERNAL_PAYMENT_SDK_PATTERNS = (
    "Stripe",
    "StripePaymentSheet",
    "StripeApplePay",
    "@stripe/stripe-react-native",
    "flutter_stripe",
    "Braintree",
    "PayPalCheckout",
    "AlipaySDK",
    "WechatPay",
    "WechatOpenSDK",
)

TEXT_SUFFIXES = {
    ".asset",
    ".c",
    ".cpp",
    ".cs",
    ".dart",
    ".entitlements",
    ".gradle",
    ".h",
    ".hpp",
    ".java",
    ".js",
    ".jsx",
    ".json",
    ".kt",
    ".kts",
    ".lock",
    ".m",
    ".mm",
    ".plist",
    ".properties",
    ".pbxproj",
    ".resolved",
    ".swift",
    ".toml",
    ".ts",
    ".tsx",
    ".xcprivacy",
    ".xml",
    ".yaml",
    ".yml",
}
TEXT_NAMES = {
    "AndroidManifest.xml",
    "Podfile",
    "ProjectSettings.asset",
    "pubspec.yaml",
    "app.config.js",
    "app.config.ts",
    "app.json",
}
USAGE_DESCRIPTION_KEY_RE = re.compile(r"^NS[A-Za-z0-9]+UsageDescription$")
USAGE_PLACEHOLDER_RE = re.compile(
    r"\b(?:todo|tbd|fixme|placeholder|description\s+here)\b", flags=re.IGNORECASE
)
GENERIC_USAGE_RE = re.compile(
    r"^(?:(?:app|the\s+app)\s+)?(?:need|needs|require|requires|allow|allows|enable|enables|access|accesses|use|uses)\s+[a-z\s]{1,24}$|^for\s+app\s+use$",
    flags=re.IGNORECASE,
)
GENERIC_CJK_USAGE_RE = re.compile(r"^(?:需要|允许访问|获取|使用).{0,6}权限$")


def _walk_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for p in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in p.relative_to(root).parts):
            continue
        if p.is_file():
            files.append(p)
    return files


def _parse_version_float(raw: str) -> Optional[float]:
    m = re.match(r"^(\d+(?:\.\d+)?)", raw.strip().strip("\"'"))
    return float(m.group(1)) if m else None


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _is_text_candidate(path: Path) -> bool:
    return path.name in TEXT_NAMES or path.suffix.lower() in TEXT_SUFFIXES


def _relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _match_inventory(
    texts: dict[Path, str],
    patterns: tuple[str, ...],
    root: Path,
) -> list[dict[str, str]]:
    matches: list[dict[str, str]] = []
    for path, text in texts.items():
        for pattern in patterns:
            if re.search(re.escape(pattern), text, flags=re.IGNORECASE):
                matches.append({"path": _relative(path, root), "signal": pattern})
    return matches


def _match_external_payment_sdks(
    texts: dict[Path, str],
    root: Path,
) -> list[dict[str, str]]:
    """Find checkout SDKs without treating a pure WeChat login SDK as payment."""
    matches: list[dict[str, str]] = []
    for path, text in texts.items():
        for pattern in EXTERNAL_PAYMENT_SDK_PATTERNS:
            if not re.search(re.escape(pattern), text, flags=re.IGNORECASE):
                continue
            if pattern == "WechatOpenSDK" and not re.search(
                r"(?:wechat\s*pay|wxpay|payment|pay)", text, flags=re.IGNORECASE
            ):
                continue
            matches.append({"path": _relative(path, root), "signal": pattern})
    return matches


def _known_dependencies(text: str, names: set[str]) -> list[str]:
    found: list[str] = []
    for name in sorted(names):
        if re.search(re.escape(name), text, flags=re.IGNORECASE):
            found.append(name)
    return found


def _extract_plist_usage_descriptions(text: str) -> dict[str, str]:
    """Read NS*UsageDescription strings, tolerating Xcode XML variants."""
    try:
        payload = plistlib.loads(text.encode("utf-8"))
    except (plistlib.InvalidFileException, ExpatError, OSError, ValueError, TypeError):
        payload = None
    if isinstance(payload, dict):
        values = {
            key: value if isinstance(value, str) else str(value)
            for key, value in payload.items()
            if isinstance(key, str) and USAGE_DESCRIPTION_KEY_RE.fullmatch(key)
        }
        if values:
            return values

    try:
        root = ElementTree.fromstring(text)
        values: dict[str, str] = {}
        for dict_element in root.iter("dict"):
            children = list(dict_element)
            for index, child in enumerate(children[:-1]):
                if child.tag != "key" or not USAGE_DESCRIPTION_KEY_RE.fullmatch(child.text or ""):
                    continue
                value_element = children[index + 1]
                values[child.text or ""] = value_element.text or ""
        if values:
            return values
    except ElementTree.ParseError:
        pass

    values = {}
    non_empty_pattern = re.compile(
        r"<key>\s*(NS[A-Za-z0-9]+UsageDescription)\s*</key>\s*"
        r"<string(?:\s[^>]*)?>(.*?)</string\s*>",
        flags=re.IGNORECASE | re.DOTALL,
    )
    for match in non_empty_pattern.finditer(text):
        values[match.group(1)] = match.group(2)
    empty_pattern = re.compile(
        r"<key>\s*(NS[A-Za-z0-9]+UsageDescription)\s*</key>\s*<string\s*/\s*>",
        flags=re.IGNORECASE,
    )
    for match in empty_pattern.finditer(text):
        values.setdefault(match.group(1), "")
    return values


def _is_vague_usage_description(value: str) -> bool:
    normalized = re.sub(r"\s+", " ", value).strip()
    if not normalized or USAGE_PLACEHOLDER_RE.search(normalized):
        return True
    has_cjk = bool(re.search(r"[\u3400-\u9fff]", normalized))
    if len(normalized) < (6 if has_cjk else 12):
        return True
    return bool(GENERIC_USAGE_RE.fullmatch(normalized) or GENERIC_CJK_USAGE_RE.fullmatch(normalized))


def _load_ignore_config(app_root: Path) -> dict[str, Any]:
    config_path = app_root / ".compliance-preflight.json"
    config: dict[str, Any] = {
        "path": str(config_path) if config_path.is_file() else None,
        "ignore_topics": set(),
        "ignore_rules": set(),
        "exemption_reason": "",
        "error": None,
    }
    if not config_path.is_file():
        return config

    try:
        payload = json.loads(_read_text(config_path))
    except json.JSONDecodeError as exc:
        config["error"] = f"Invalid JSON: {exc.msg}"
        return config
    if not isinstance(payload, dict):
        config["error"] = "The root value must be a JSON object"
        return config

    for key in ("ignore_topics", "ignore_rules"):
        values = payload.get(key, [])
        if isinstance(values, list):
            config[key] = {str(value).strip() for value in values if str(value).strip()}
        elif values:
            config["error"] = f"{key} must be a JSON array"
    reason = payload.get("exemption_reason", "")
    if isinstance(reason, str):
        config["exemption_reason"] = reason.strip()
    elif reason:
        config["error"] = "exemption_reason must be a JSON string"
    return config


def _public_ignore_config(config: dict[str, Any]) -> dict[str, Any]:
    return {
        "path": config["path"],
        "ignore_topics": sorted(config["ignore_topics"]),
        "ignore_rules": sorted(config["ignore_rules"]),
        "exemption_reason": config["exemption_reason"],
        "error": config["error"],
    }


def scan_repository(app_root: Path) -> dict[str, Any]:
    files = _walk_files(app_root)
    findings: list[dict[str, str]] = []
    detected_platforms: set[str] = set()
    framework_details: dict[str, dict[str, Any]] = {}
    ignore_config = _load_ignore_config(app_root)
    ignore_config_path = app_root / ".compliance-preflight.json"

    text_by_path = {
        path: _read_text(path)
        for path in files
        if _is_text_candidate(path) and path != ignore_config_path
    }

    pbxprojs = [p for p in files if p.name == "project.pbxproj"]
    podfiles = [p for p in files if p.name in {"Podfile", "Podfile.lock", "Package.resolved"}]
    plists = [p for p in files if p.name == "Info.plist"]
    xcprivacies = [p for p in files if p.name == "PrivacyInfo.xcprivacy"]
    entitlements = [p for p in files if p.suffix == ".entitlements"]

    manifests = [p for p in files if p.name == "AndroidManifest.xml"]
    gradles = [p for p in files if p.name in {"build.gradle", "build.gradle.kts", "libs.versions.toml"}]

    pubspecs = [p for p in files if p.name in {"pubspec.yaml", "pubspec.lock"}]
    package_jsons = [p for p in files if p.name == "package.json"]
    cross_platform_configs = [
        p for p in files if p.name in {"app.json", "app.config.js", "app.config.ts"}
    ]
    unity_settings = [
        p for p in files if p.as_posix().endswith("ProjectSettings/ProjectSettings.asset")
    ]

    # --- Cross-platform framework discovery ---
    for pubspec in [p for p in pubspecs if p.name == "pubspec.yaml"]:
        text = text_by_path[pubspec]
        if re.search(r"(?m)^\s*flutter\s*:\s*$", text) or re.search(r"sdk\s*:\s*flutter", text):
            detected_platforms.add("flutter")
            framework_details["flutter"] = {
                "files": [_relative(pubspec, app_root)],
                "dependencies": _known_dependencies(text, FRAMEWORK_DEPENDENCIES["flutter"]),
            }

    package_text = "\n".join(text_by_path[p] for p in package_jsons + cross_platform_configs)
    package_dependencies: set[str] = set()
    for package_json in package_jsons:
        try:
            payload = json.loads(text_by_path[package_json])
        except json.JSONDecodeError:
            payload = {}
        for key in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
            values = payload.get(key, {}) if isinstance(payload, dict) else {}
            if isinstance(values, dict):
                package_dependencies.update(str(name) for name in values)

    is_react_native = bool(
        "react-native" in package_dependencies
        or re.search(r"react-native", package_text, flags=re.IGNORECASE)
    )
    is_expo = bool("expo" in package_dependencies or re.search(r"\bexpo\b", package_text, flags=re.IGNORECASE))
    if is_react_native:
        detected_platforms.add("react-native")
        framework_details["react-native"] = {
            "files": [_relative(p, app_root) for p in package_jsons + cross_platform_configs],
            "dependencies": sorted(
                dependency
                for dependency in package_dependencies
                if dependency in FRAMEWORK_DEPENDENCIES["react-native"] or dependency == "react-native"
            ),
            "config_signals": sorted(
                signal
                for signal in ("ios.infoPlist", "android.permissions")
                if re.search(re.escape(signal), package_text, flags=re.IGNORECASE)
            ),
        }
    if is_expo:
        detected_platforms.add("expo")
        framework_details["expo"] = {
            "files": [_relative(p, app_root) for p in package_jsons + cross_platform_configs],
            "dependencies": sorted(dependency for dependency in package_dependencies if dependency == "expo"),
            "config_signals": sorted(
                signal
                for signal in ("ios.infoPlist", "android.permissions")
                if re.search(re.escape(signal), package_text, flags=re.IGNORECASE)
            ),
        }

    for settings in unity_settings:
        text = text_by_path[settings]
        ios_targets = re.findall(r"(?m)^iPhoneTargetOSVersion:\s*([^\s]+)", text)
        android_targets = re.findall(r"(?m)^AndroidTargetSdkVersion:\s*(\d+)", text)
        detected_platforms.add("unity")
        framework_details["unity"] = {
            "files": [_relative(settings, app_root)],
            "iOS targets": ios_targets,
            "Android target SDKs": android_targets,
        }

    is_ios = bool(
        pbxprojs
        or plists
        or xcprivacies
        or entitlements
        or any(p.name.startswith("Podfile") or p.name == "Package.resolved" for p in podfiles)
    )
    is_android = bool(manifests or gradles)

    # --- iOS Checks ---
    if is_ios:
        detected_platforms.add("ios")
        min_targets: list[tuple[float, str]] = []
        for pbx in pbxprojs:
            txt = pbx.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"IPHONEOS_DEPLOYMENT_TARGET\s*=\s*([0-9.]+)\s*;", txt):
                ver = _parse_version_float(m.group(1))
                if ver is not None:
                    min_targets.append((ver, pbx.relative_to(app_root).as_posix()))

        if min_targets:
            lowest_ver, src_file = min(min_targets, key=lambda x: x[0])
            if lowest_ver < 13.0:
                findings.append(
                    {
                        "severity": "BLOCKER",
                        "platform": "apple",
                        "evidence": f"`{src_file}` (`IPHONEOS_DEPLOYMENT_TARGET = {lowest_ver}`)",
                        "title_zh": "iOS 最低目标系统低于当前 App Store 上传门槛（iOS 13）",
                        "title_en": "iOS Deployment Target Below Current Upload Floor (iOS 13)",
                        "detail_zh": "自 2026-09-09 起上传至 App Store Connect 须至少 target iOS 13；且自 2027 年 4 月起须升至 iOS 15 + 27 SDK。",
                        "detail_en": "Uploads currently require targeting iOS 13+, and starting April 2027 must target iOS 15+ with the 27 SDK.",
                        "topic_stem": "docs/apple-app-store/pre-submission/sdk-and-os-requirements",
                    }
                )
            elif lowest_ver < 15.0:
                findings.append(
                    {
                        "severity": "UPCOMING_GATE",
                        "platform": "apple",
                        "evidence": f"`{src_file}` (`IPHONEOS_DEPLOYMENT_TARGET = {lowest_ver}`)",
                        "title_zh": "2027 年 4 月预警：iOS 最低目标系统低于即将生效的 iOS 15 门槛",
                        "title_en": "April 2027 Gate Warning: iOS Deployment Target Below iOS 15",
                        "detail_zh": "当前满足 iOS 13，但自 2027 年 4 月起上传到 App Store Connect 的构建必须使用 27 SDK+ 且 target iOS 15+。",
                        "detail_en": "Meets today's iOS 13 floor, but starting April 2027 uploads to App Store Connect must use the 27 SDK+ and target iOS 15+.",
                        "topic_stem": "docs/apple-app-store/pre-submission/sdk-and-os-requirements",
                    }
                )

        if not xcprivacies:
            findings.append(
                {
                    "severity": "HIGH",
                    "platform": "apple",
                    "evidence": "No `PrivacyInfo.xcprivacy` file found in repository",
                    "title_zh": "未检测到 iOS `PrivacyInfo.xcprivacy` 隐私清单文件",
                    "title_en": "Missing `PrivacyInfo.xcprivacy` Privacy Manifest",
                    "detail_zh": "请核查主工程及第三方 SDK 是否使用 Required Reason API 或采集数据，并按规定内置有效的 `PrivacyInfo.xcprivacy`。",
                    "detail_en": "Verify Required Reason API usage and data collection across app and third-party SDKs, and bundle `PrivacyInfo.xcprivacy`.",
                    "topic_stem": "docs/apple-app-store/privacy/privacy-manifest",
                }
            )

        for pl in plists:
            for key, value in _extract_plist_usage_descriptions(text_by_path[pl]).items():
                if not _is_vague_usage_description(value):
                    continue
                shown_value = re.sub(r"\s+", " ", value).strip() or "<empty>"
                findings.append(
                    {
                        "severity": "HIGH",
                        "platform": "apple",
                        "evidence": f"`{pl.relative_to(app_root).as_posix()}` (`{key}` = `{shown_value[:160]}`)",
                        "title_zh": "iOS `Info.plist` 权限用途说明为空或过于模糊",
                        "title_en": "Vague or Empty iOS `Info.plist` Usage Description",
                        "detail_zh": "请具体说明用户可见功能、实际数据和用途；不要使用 `Need camera`、`For app use` 或 `TODO` 等通用/占位文案。可复制的中英文示例见权限披露模板。",
                        "detail_en": "State the user-visible feature, actual data, and purpose; do not use generic or placeholder copy such as `Need camera`, `For app use`, or `TODO`. See the permission-copy templates for bilingual examples.",
                        "topic_stem": "docs/operations/templates/prominent-disclosure-and-permission-modals",
                        "rule_id": "ios-vague-usage-description",
                    }
                )

        for ent in entitlements:
            ent_txt = ent.read_text(encoding="utf-8", errors="ignore")
            if "com.apple.developer.applesignin" in ent_txt:
                findings.append(
                    {
                        "severity": "HIGH",
                        "platform": "apple",
                        "evidence": f"`{ent.relative_to(app_root).as_posix()}` (`com.apple.developer.applesignin`)",
                        "title_zh": "检测到 Sign in with Apple：须实现 App 内账号删除与服务端令牌吊销",
                        "title_en": "Sign in with Apple Detected: Verify Account Deletion & Token Revocation",
                        "detail_zh": "支持建号须提供 App 内删除入口，且注销时必须调用 Apple REST API 吊销用户令牌（Guideline 5.1.1(v)）。",
                        "detail_en": "Apps with Sign in with Apple must provide in-app account deletion AND call Apple's REST API to revoke tokens upon deletion.",
                        "topic_stem": "docs/shared/account-lifecycle/account-deletion-matrix",
                    }
                )
                break

        entitlement_signals: list[tuple[str, str]] = []
        for ent in entitlements:
            ent_txt = ent.read_text(encoding="utf-8", errors="ignore")
            for signal in (
                "com.apple.developer.healthkit",
                "com.apple.developer.networking.vpn.api",
                "com.apple.developer.networking.networkextension",
            ):
                if signal in ent_txt:
                    entitlement_signals.append((ent.relative_to(app_root).as_posix(), signal))
        if entitlement_signals:
            evidence = ", ".join(f"`{path}` ({signal})" for path, signal in entitlement_signals[:8])
            has_health = any("healthkit" in signal for _, signal in entitlement_signals)
            has_vpn = any("networking" in signal for _, signal in entitlement_signals)
            health_zh = "核对 HealthKit 健康数据零广告/数据经纪使用、医疗准确性与来源引用。" if has_health else ""
            vpn_zh = "核对 Apple Guideline 5.4 仅组织账号可提供 VPN 的硬门槛、`NEVPNManager`、连接前隐私披露、隧道范围与地区合法性。" if has_vpn else ""
            health_en = "Verify zero-ad/data-broker use of HealthKit data, medical accuracy, and citations." if has_health else ""
            vpn_en = "Verify Apple's Guideline 5.4 hard gate that VPN apps may only be offered by developers enrolled as an Organization, plus `NEVPNManager`, pre-connection privacy disclosure, tunnel scope, and regional legality." if has_vpn else ""
            findings.append(
                {
                    "severity": "HIGH",
                    "platform": "apple",
                    "evidence": evidence,
                    "title_zh": "检测到 HealthKit 或 VPN Network Extension entitlement：执行垂直赛道门禁",
                    "title_en": "HealthKit or VPN Network Extension Entitlement Detected: Run Vertical Gate",
                    "detail_zh": f"{health_zh} {vpn_zh} 同时核对硬件配对视频（Guideline 2.1）、隐私政策、数据最小化和账号/地区资格。",
                    "detail_en": f"{health_en} {vpn_en} Also verify the hardware-pairing video (Guideline 2.1), privacy policy, data minimization, and account/storefront eligibility.",
                    "topic_stem": "docs/shared/verticals/vpn-utility-and-health-hardware",
                    "rule_id": "ios-vpn-or-healthkit-entitlement",
                }
            )

        for pl in plists:
            pl_txt = pl.read_text(encoding="utf-8", errors="ignore")
            if "NSUserTrackingUsageDescription" in pl_txt:
                findings.append(
                    {
                        "severity": "CHECK",
                        "platform": "apple",
                        "evidence": f"`{pl.relative_to(app_root).as_posix()}` (`NSUserTrackingUsageDescription`)",
                        "title_zh": "检测到 ATT 跟踪权限文案：核对授权前零跟踪与隐私标签映射",
                        "title_en": "ATT Usage Description Detected: Verify Pre-Consent Blocking & Privacy Labels",
                        "detail_zh": "确保用户拒绝或未弹窗前不发生跨 App 跟踪，且 App Privacy Details 勾选 Tracking 与实际一致。",
                        "detail_en": "Ensure zero tracking occurs before user consent or after denial, and align App Privacy Details Tracking answers.",
                        "topic_stem": "docs/shared/privacy-data-protection/privacy-labels-vs-data-safety",
                    }
                )
                break

    # --- Android Checks ---
    if is_android:
        detected_platforms.add("android")
        target_sdks: list[tuple[int, str]] = []
        has_billing = False
        is_game = False

        for gr in gradles:
            g_txt = gr.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"\btargetSdk(?:Version)?\s*[=:(]?\s*(\d{2})\b", g_txt):
                target_sdks.append((int(m.group(1)), gr.relative_to(app_root).as_posix()))
            if "com.android.billingclient" in g_txt:
                has_billing = True
            if any(eng in g_txt.lower() for eng in ("unity", "unreal", "games-activity", "agdk")):
                is_game = True

        if target_sdks:
            lowest_sdk, sdk_file = min(target_sdks, key=lambda x: x[0])
            if lowest_sdk < 36:
                findings.append(
                    {
                        "severity": "BLOCKER",
                        "platform": "google-play",
                        "evidence": f"`{sdk_file}` (`targetSdk = {lowest_sdk}`)",
                        "title_zh": "Android `targetSdk` 低于手机/平板提交门槛（API 36）",
                        "title_en": "Android `targetSdk` Below Phone/Tablet Submission Requirement (API 36)",
                        "detail_zh": "自 2026-08-31 起手机与平板新应用及更新须满足 API 36+（2026-11-01 延期窗口已结束）；穿戴/电视/车载请核对各自形态表。",
                        "detail_en": "Phone/tablet new apps and updates require API 36+ (the Nov 1, 2026 extension cutoff has passed); check form-factor exceptions if Wear/TV/Auto.",
                        "topic_stem": "docs/google-play/target-api/target-api-level",
                    }
                )

        all_manifest_text = "\n".join(m.read_text(encoding="utf-8", errors="ignore") for m in manifests)
        if 'appCategory="game"' in all_manifest_text:
            is_game = True

        for pattern, sev, zh_t, en_t, zh_d, en_d, stem in ANDROID_PERMISSION_RULES:
            match = re.search(pattern, all_manifest_text)
            if match:
                findings.append(
                    {
                        "severity": sev,
                        "platform": "google-play",
                        "evidence": f"`AndroidManifest.xml` (`{match.group(0)}`)",
                        "title_zh": zh_t,
                        "title_en": en_t,
                        "detail_zh": zh_d,
                        "detail_en": en_d,
                        "topic_stem": stem,
                    }
                )

        if has_billing:
            findings.append(
                {
                    "severity": "CHECK",
                    "platform": "google-play",
                    "evidence": "`com.android.billingclient` dependency",
                    "title_zh": "检测到 Google Play Billing：核对订阅披露与外链反引流边界",
                    "title_en": "Google Play Billing Detected: Verify Subscription Disclosures & External Link Rules",
                    "detail_zh": "核对试用转付费显著披露、跨端权益消费反引流规则，以及欧盟 EEA / 美国 ECL 专项资格隔离。",
                    "detail_en": "Verify recurring billing disclosures, anti-steering rules in WebViews/FAQs, and EEA/US ECL storefront gating.",
                    "topic_stem": "docs/shared/payments-and-links/billing-and-external-links-matrix",
                }
            )

        if is_game:
            findings.append(
                {
                    "severity": "UPCOMING_GATE",
                    "platform": "google-play",
                    "evidence": "Game category or game-engine configuration detected",
                    "title_zh": "游戏专项排期：2027-04 折叠屏截图与 2027-08 Tier 3 大屏质量基线",
                    "title_en": "Game Roadmap Preview: Foldable Screenshots (Apr 2027) & Tier 3 Quality (Aug 2027)",
                    "detail_zh": "官方博客预告：2027 年 4 月起新游或改商店页须传折叠屏截图；2027 年 8 月起须达 Tier 3（折叠展开不断档、触控对齐）。",
                    "detail_en": "Official blog preview: dedicated foldable screenshots required Apr 2027; Tier 3 fold/unfold continuity required Aug 2027.",
                    "topic_stem": "docs/google-play/games-foldables-and-large-screens/games-foldables-and-large-screens",
                }
            )

        findings.append(
            {
                "severity": "UPCOMING_GATE",
                "platform": "google-play",
                "evidence": "Active Google Play developer account check",
                "title_zh": "2027-02-01 账号红线：完成 Google Play Trader / Non-trader 身份声明",
                "title_en": "2027-02-01 Account Deadline: Complete Google Play Trader Status Declaration",
                "detail_zh": "全球活跃账号须在 2027-02-01 前声明（不在 EEA/UK 分发可报 Non-trader）；个人 Trader 账号自 2027-03-01 起将全球公开电话与地址。",
                "detail_en": "All active accounts must declare by Feb 1, 2027 (non-EEA/UK may declare Non-trader); personal Trader phone & address go globally public Mar 1, 2027.",
                "topic_stem": "docs/google-play/trader-status-declaration/trader-status-declaration",
            }
        )

    # --- Cross-platform SDK, authentication, and AI checks ---
    dependency_paths = set(
        podfiles
        + gradles
        + pubspecs
        + package_jsons
        + cross_platform_configs
        + entitlements
        + manifests
    )
    dependency_texts = {path: text_by_path[path] for path in dependency_paths}

    payment_dependency_paths = set(
        podfiles + pubspecs + package_jsons + cross_platform_configs
    )
    payment_dependency_texts = {
        path: text_by_path[path] for path in payment_dependency_paths
    }

    social_matches = _match_inventory(dependency_texts, SOCIAL_LOGIN_PATTERNS, app_root)
    apple_sign_in_matches = _match_inventory(dependency_texts, APPLE_SIGN_IN_PATTERNS, app_root)
    apple_or_cross_platform = any(
        platform in detected_platforms for platform in ("ios", "flutter", "react-native", "expo", "unity")
    )
    external_payment_matches = _match_external_payment_sdks(
        payment_dependency_texts, app_root
    )
    if external_payment_matches and apple_or_cross_platform:
        evidence = ", ".join(
            f"`{item['path']}` ({item['signal']})"
            for item in external_payment_matches[:8]
        )
        findings.append(
            {
                "severity": "CHECK",
                "platform": "apple",
                "evidence": evidence,
                "title_zh": "检测到 iOS/跨端外部支付 SDK：核对 Guideline 3.1.x 商业化边界",
                "title_en": "iOS/Cross-Platform External Payment SDK Detected: Review Guideline 3.1.x Boundaries",
                "detail_zh": "Stripe、Braintree、PayPal、支付宝或微信支付等 SDK 只能用于适用的 `3.1.3(d)` 实时一对一真人服务、`3.1.3(e)` 实体/线下服务或已获批的地区 entitlement；不得用来销售数字商品、coins 或订阅。",
                "detail_en": "Stripe, Braintree, PayPal, Alipay, or WeChat checkout SDKs are permitted only for eligible `3.1.3(d)` live one-to-one human services, `3.1.3(e)` physical/offline services, or enrolled regional entitlements—not digital goods, coins, or subscriptions.",
                "topic_stem": "docs/apple-app-store/rejections/guideline-3-1-x-monetization-and-steering",
                "rule_id": "ios-external-payment-sdk",
            }
        )
    if social_matches and not apple_sign_in_matches and apple_or_cross_platform:
        evidence = ", ".join(
            f"`{item['path']}` ({item['signal']})" for item in social_matches[:6]
        )
        findings.append(
            {
                "severity": "HIGH",
                "platform": "apple",
                "evidence": evidence,
                "title_zh": "检测到第三方社交登录但未检测到 Sign in with Apple",
                "title_en": "Third-Party Social Login Detected Without Sign in with Apple",
                "detail_zh": "若第三方登录用于创建或认证主要账号，须评估 Guideline 4.8 的触发条件、官方豁免、按钮层级及 Private Email Relay；不要把登录按钮藏在二级菜单作为规避方案。",
                "detail_en": "If social login creates or authenticates the primary account, assess Guideline 4.8, official exemptions, button prominence, and Private Email Relay; hiding the button is not a workaround.",
                "topic_stem": "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple",
                "rule_id": "guideline-4-8-sign-in-with-apple",
            }
        )

    sdk_matches = _match_inventory(dependency_texts, SDK_SUPPLY_CHAIN_PATTERNS, app_root)
    if sdk_matches:
        evidence = ", ".join(
            f"`{item['path']}` ({item['signal']})" for item in sdk_matches[:8]
        )
        findings.append(
            {
                "severity": "CHECK",
                "platform": "shared",
                "evidence": evidence,
                "title_zh": "检测到高风险广告/归因/分析 SDK：执行双端供应链审计",
                "title_en": "High-Risk Ad/Attribution/Analytics SDK Detected: Run Dual-Store Supply-Chain Audit",
                "detail_zh": "对照 Apple Privacy Manifest、Required Reason API、ATT 与 Google Play SDK Index、Data Safety、AD_ID 和合并 Manifest；儿童/家庭受众还要核对广告 SDK 资格。",
                "detail_en": "Reconcile Apple Privacy Manifest, Required Reason API, ATT, Google Play SDK Index, Data Safety, AD_ID, and the merged manifest; review Families eligibility for child-directed apps.",
                "topic_stem": "docs/shared/sdk-governance/third-party-sdk-compliance-matrix",
                "rule_id": "third-party-sdk-compliance-matrix",
            }
        )

    ai_scan_texts = {
        path: text
        for path, text in text_by_path.items()
        if path.suffix.lower() not in {".md", ".rst", ".txt"} and path != ignore_config_path
    }
    age_signal_matches = _match_inventory(ai_scan_texts, AGE_SIGNAL_API_PATTERNS, app_root)
    if age_signal_matches:
        evidence = ", ".join(
            f"`{item['path']}` ({item['signal']})"
            for item in age_signal_matches[:8]
        )
        findings.append(
            {
                "severity": "CHECK",
                "platform": "shared",
                "evidence": evidence,
                "title_zh": "检测到 Apple/Google 年龄信号 API：执行年龄治理与隐私门禁",
                "title_en": "Apple/Google Age-Signal API Detected: Run Governance & Privacy Gate",
                "detail_zh": "平台返回的年龄范围只能用于必要的年龄门禁：严禁用于广告、营销、画像或分析；最小化并避免不必要地保留原始年龄验证材料。Android 还须与 Play Integrity API 配对，处理家长批准撤回，并在未成年人数据或安全实践发生重大变化时在 Play Console 声明 Significant Change。",
                "detail_en": "Use platform age ranges only for the necessary age gate: never repurpose them for advertising (ads), marketing, profiling, or analytics, and minimize or avoid unnecessary retention of raw age-verification artifacts. On Android, pair Age Signals with the Play Integrity API, handle parental approval revocations, and declare Significant Changes in Play Console when minor-data or safety practices materially change.",
                "topic_stem": "docs/regions/us/state-age-assurance-and-apis",
                "rule_id": "age-signals-api-governance",
            }
        )
    ai_matches = _match_inventory(ai_scan_texts, AI_LLM_PATTERNS, app_root)
    if ai_matches:
        evidence = ", ".join(
            f"`{item['path']}` ({item['signal']})" for item in ai_matches[:8]
        )
        findings.append(
            {
                "severity": "HIGH",
                "platform": "shared",
                "evidence": evidence,
                "title_zh": "检测到第三方 AI/LLM 客户端或 API：核对数据共享同意与 AIGC 举报",
                "title_en": "Third-Party AI/LLM Client or API Detected: Verify Sharing Consent and AIGC Reporting",
                "detail_zh": "Apple 5.1.2(i) 要求在传输前明确说明供应商、字段和用途并取得许可；同时为每条 AI 输出提供 Guideline 1.2 举报、过滤、屏蔽和删除控制。",
                "detail_en": "Apple 5.1.2(i) requires pre-transmission disclosure and permission for provider, fields, and purpose; every AI output also needs Guideline 1.2 reporting, filtering, blocking, and removal controls.",
                "topic_stem": "docs/shared/ai-and-ugc/aigc-and-ugc-moderation-matrix",
                "rule_id": "aigc-and-ugc-moderation-matrix",
            }
        )

    ignored_findings: list[dict[str, str]] = []
    active_findings: list[dict[str, str]] = []
    for finding in findings:
        matched_by: list[str] = []
        if finding["topic_stem"] in ignore_config["ignore_topics"]:
            matched_by.append("ignore_topics")
        if finding.get("rule_id") in ignore_config["ignore_rules"]:
            matched_by.append("ignore_rules")
        if matched_by:
            ignored_findings.append(
                {
                    "severity": finding["severity"],
                    "topic_stem": finding["topic_stem"],
                    "rule_id": finding.get("rule_id", ""),
                    "matched_by": ", ".join(matched_by),
                }
            )
        else:
            active_findings.append(finding)
    findings = active_findings

    severity_rank = {"BLOCKER": 0, "HIGH": 1, "UPCOMING_GATE": 2, "CHECK": 3}
    findings.sort(key=lambda item: (severity_rank.get(item["severity"], 9), item["platform"]))

    return {
        "scanned_root": str(app_root),
        "detected_platforms": sorted(detected_platforms),
        "framework_details": framework_details,
        "ignore_config": _public_ignore_config(ignore_config),
        "ignored_finding_count": len(ignored_findings),
        "ignored_findings": ignored_findings,
        "finding_count": len(findings),
        "findings": findings,
    }


def render_markdown(report: dict[str, Any], lang: str = "both") -> str:
    platforms = ", ".join(report["detected_platforms"]) or "none detected"
    lines = [
        "# 🛡️ App Store & Google Play Compliance Preflight Report / 提审合规预检报告",
        "",
        f"- **Scanned project / 扫描目录:** `{report['scanned_root']}`",
        f"- **Detected platforms / 识别平台:** `{platforms}`",
        f"- **Triggered checks / 命中检查项:** `{report['finding_count']}`",
        f"- **Ignored checks / 已忽略项:** `{report.get('ignored_finding_count', 0)}`",
        "",
        "> Disclaimer: Static preflight checks surface engineering & Console gates early; they do not replace live policy review or legal counsel.",
        "",
    ]
    ignore_config = report.get("ignore_config", {})
    if ignore_config.get("path"):
        lines.append(f"- **Ignore config / 忽略配置:** `{ignore_config['path']}`")
        if ignore_config.get("exemption_reason"):
            lines.append(f"- **Exemption reason / 豁免原因:** {ignore_config['exemption_reason']}")
        if ignore_config.get("error"):
            lines.append(f"- **Ignore config warning / 忽略配置警告:** {ignore_config['error']}")
        lines.append("")
    for ignored in report.get("ignored_findings", []):
        identifier = ignored.get("rule_id") or ignored.get("topic_stem")
        lines.append(
            f"- **Ignored rule / 已忽略规则:** `{identifier}` ({ignored.get('matched_by', 'configured')})"
        )
    if report.get("ignored_findings"):
        lines.append("")
    for framework, details in sorted(report.get("framework_details", {}).items()):
        signals: list[str] = []
        for key in ("dependencies", "config_signals", "iOS targets", "Android target SDKs"):
            values = details.get(key, [])
            if values:
                signals.append(f"{key}: {', '.join(str(value) for value in values)}")
        suffix = f" — {'; '.join(signals)}" if signals else ""
        lines.append(f"- **Framework signal / 跨端框架信号:** `{framework}`{suffix}")
    if report.get("framework_details"):
        lines.append("")
    if not report["findings"]:
        if report.get("ignored_finding_count", 0):
            lines.append("No active compliance findings were detected; review the ignored checks above.")
        else:
            lines.append("No compliance findings were detected in the target directory.")
        return "\n".join(lines) + "\n"

    badge = {"BLOCKER": "🔴 BLOCKER", "HIGH": "🟠 HIGH", "UPCOMING_GATE": "🗓️ UPCOMING", "CHECK": "🟡 CHECK"}
    for idx, f in enumerate(report["findings"], 1):
        sev_label = badge.get(f["severity"], f["severity"])
        zh_link = f"{REPO_BLOB}/{f['topic_stem']}.zh-CN.md"
        en_link = f"{REPO_BLOB}/{f['topic_stem']}.en-US.md"
        if lang == "zh-CN":
            lines.extend(
                [
                    f"### {idx}. [{sev_label}] {f['title_zh']}",
                    f"- **触发证据：** {f['evidence']}",
                    f"- **合规要求：** {f['detail_zh']}",
                    f"- **知识库专题：** [查看中文实操指南]({zh_link})",
                    "",
                ]
            )
        elif lang == "en-US":
            lines.extend(
                [
                    f"### {idx}. [{sev_label}] {f['title_en']}",
                    f"- **Evidence:** {f['evidence']}",
                    f"- **Requirement:** {f['detail_en']}",
                    f"- **Hub Playbook:** [Open English Guide]({en_link})",
                    "",
                ]
            )
        else:
            lines.extend(
                [
                    f"### {idx}. [{sev_label}] {f['title_zh']} / {f['title_en']}",
                    f"- **Evidence / 触发证据:** {f['evidence']}",
                    f"- **中文说明:** {f['detail_zh']}（[中文专题]({zh_link})）",
                    f"- **English:** {f['detail_en']} ([English Guide]({en_link}))",
                    "",
                ]
            )
    return "\n".join(lines)


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="?", type=Path, help="Path to target iOS / Android app repository")
    parser.add_argument("--repo", type=Path, help="Path to target app repository (named form)")
    parser.add_argument("--lang", choices=("zh-CN", "en-US", "both", "bilingual"), default="both")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output", type=Path, help="Write the report to this file instead of stdout")
    parser.add_argument("--json", action="store_true", help="Output structured JSON instead of Markdown")
    parser.add_argument(
        "--fail-on-blocker",
        action="store_true",
        help="Return exit code 2 when at least one BLOCKER finding is present",
    )
    args = parser.parse_args(argv)

    target = args.repo or args.target
    if target is None:
        parser.error("a target path or --repo is required")

    report = scan_repository(target.resolve())
    output_format = "json" if args.json else args.format
    if output_format == "json":
        output_text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    else:
        render_lang = "both" if args.lang == "bilingual" else args.lang
        output_text = render_markdown(report, lang=render_lang)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output_text, encoding="utf-8")
    else:
        print(output_text, end="")

    if args.fail_on_blocker and any(f["severity"] == "BLOCKER" for f in report["findings"]):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
