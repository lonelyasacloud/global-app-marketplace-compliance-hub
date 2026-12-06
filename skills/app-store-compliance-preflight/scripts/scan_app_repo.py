#!/usr/bin/env python3
"""Read-only static compliance preflight scanner for iOS and Android app repositories."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from typing import Any, Optional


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


def scan_repository(app_root: Path) -> dict[str, Any]:
    files = _walk_files(app_root)
    findings: list[dict[str, str]] = []
    detected_platforms: set[str] = set()

    pbxprojs = [p for p in files if p.name == "project.pbxproj"]
    podfiles = [p for p in files if p.name in {"Podfile", "Podfile.lock", "Package.resolved"}]
    plists = [p for p in files if p.name == "Info.plist"]
    xcprivacies = [p for p in files if p.name == "PrivacyInfo.xcprivacy"]
    entitlements = [p for p in files if p.suffix == ".entitlements"]

    manifests = [p for p in files if p.name == "AndroidManifest.xml"]
    gradles = [p for p in files if p.name in {"build.gradle", "build.gradle.kts", "libs.versions.toml"}]

    is_ios = bool(pbxprojs or plists or xcprivacies or entitlements or any(p.name.startswith("Podfile") for p in podfiles))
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

    severity_rank = {"BLOCKER": 0, "HIGH": 1, "UPCOMING_GATE": 2, "CHECK": 3}
    findings.sort(key=lambda item: (severity_rank.get(item["severity"], 9), item["platform"]))

    return {
        "scanned_root": str(app_root),
        "detected_platforms": sorted(detected_platforms),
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
        "",
        "> Disclaimer: Static preflight checks surface engineering & Console gates early; they do not replace live policy review or legal counsel.",
        "",
    ]
    if not report["findings"]:
        lines.append("No iOS or Android project manifests were detected in the target directory.")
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
    parser.add_argument("target", type=Path, help="Path to target iOS / Android app repository")
    parser.add_argument("--lang", choices=("zh-CN", "en-US", "both"), default="both")
    parser.add_argument("--json", action="store_true", help="Output structured JSON instead of Markdown")
    args = parser.parse_args(argv)

    report = scan_repository(args.target.resolve())
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report, lang=args.lang))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
