---
id: operations.preflight-skill.guide
platform: operations
language: zh-CN
authority: implementation-note
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [preflight, agent-skill, static-scan, ios, android, automation]
source_url: https://developer.apple.com/app-store/submitting/
source_url_google: https://play.google.com/about/developer-content-policy/
coverage_status: detailed-summary
risk: medium
owner: operations
---

# App 代码仓提审合规预检 Skill 与静态扫描工具

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](preflight-skill.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `implementation-note`（工程实现参考） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/submitting/)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

为了把知识库中的规则直接接入日常研发提审流程，仓库内置了零外部依赖的 **只读静态合规预检扫描器与 AI Agent Skill**（位于仓库 [`skills/app-store-compliance-preflight/`](../../../skills/app-store-compliance-preflight/README.md)），并提供可复用的 GitHub Composite Action。

## 1. 能自动发现哪些提审隐患？

| 平台 | 自动扫描的目标文件 | 识别的合规门禁与新规预警 |
| --- | --- | --- |
| **iOS / Apple** | `project.pbxproj`、`Info.plist`、`PrivacyInfo.xcprivacy`、`*.entitlements`、`Podfile*`、`Package.resolved` | • `IPHONEOS_DEPLOYMENT_TARGET` 低于现行 `iOS 13` 阻断，或低于 **2027-04 `iOS 15` 新门槛**预警<br>• 缺失 `PrivacyInfo.xcprivacy` 隐私清单预警<br>• 启用 `Sign in with Apple` 时的 App 内删除与服务端令牌吊销红线提醒<br>• `NSUserTrackingUsageDescription` 与 ATT / 隐私标签一致性核查<br>• `ios-vague-usage-description`：空白、占位或过于笼统的 `NS*UsageDescription` 文案，链接到[可复制权限模板](../templates/prominent-disclosure-and-permission-modals.zh-CN.md)<br>• `ios-external-payment-sdk`：检测 Pod、Flutter、Node 或跨端配置中的外部支付 SDK，转人工核对 3.1.x 适用例外与数字商品禁区<br>• `ios-vpn-or-healthkit-entitlement`：检测 HealthKit / VPN Network Extension entitlement，转人工核对数据、权限、硬件演示和地区资格 |
| **Android / Google Play** | `AndroidManifest.xml`、`build.gradle`、`build.gradle.kts`、`libs.versions.toml` | • `targetSdk` 低于手机/平板 `API 36` 提交门槛阻断<br>• 9 类敏感/受限权限（后台位置、短信/通话、`QUERY_ALL_PACKAGES`、照片/视频 Picker、联系人/位置 `2027-01-27` 预览、`VpnService` 组织账号、前台服务、AAID、Health Connect）精准映射<br>• 游戏工程自动提示 **2027-04 折叠屏截图**与 **2027-08 Tier 3 大屏基线**<br>• **2027-02-01 Trader 交易者身份声明**提醒 |
| **Flutter / React Native / Expo / Unity** | `pubspec.yaml`、`pubspec.lock`、`package.json`、`app.json`、`app.config.*`、`ProjectSettings/ProjectSettings.asset` | • 输出 `detected_platforms` 和框架依赖信号<br>• 检测第三方登录缺少 Apple 登录的 4.8 风险<br>• 检测广告/归因/分析锁文件并链接双端 SDK 矩阵<br>• 检测 OpenAI、Anthropic、Gemini SDK 或 API 域名并链接 AIGC/UGC 矩阵<br>• 检测 Apple `DeclaredAgeRange` / Google Play `Age Signals` 依赖与源码信号<br>• Unity 读取 iOS target 与 Android target SDK，不替代原生构建验证 |

命中 `ios-external-payment-sdk` 时，扫描器只提供“需要复核”的信号，不把 SDK 本身判定为违规：请按 [Apple 3.1.x 商业化与引流拆解](../../apple-app-store/rejections/guideline-3-1-x-monetization-and-steering.zh-CN.md) 判断是否属于实时一对一真人服务、实体/线下服务或已获批地区 entitlement；数字商品、虚拟币和订阅仍须走适用的商店内购。命中 `ios-vpn-or-healthkit-entitlement` 时，请结合 [VPN 与健康硬件一页通](../../shared/verticals/vpn-utility-and-health-hardware.zh-CN.md) 检查 **Apple Guideline 5.4 的 Organization 账号硬门槛（VPN 只能由组织账号开发者提供）**、最小权限、隐私披露、数据用途、硬件演示和地区限制。

命中 `age-signals-api-governance` 时，请阅读[美国州级年龄验证与 Apple DeclaredAgeRange / Google Play Age Signals 对照](../../regions/us/state-age-assurance-and-apis.zh-CN.md)：年龄信号只能用于必要的年龄门禁，禁止复用于广告、营销、画像或分析；最小化原始验证材料；Android 还要配合 Play Integrity API、处理家长批准撤回，并在未成年人数据或安全实践发生重大变化时声明 Significant Change。该规则扫描 `.entitlements`、`Podfile*`、`Package.resolved`、Gradle、Flutter/Node 配置及 Swift/Kotlin/Dart/TypeScript 等源码，不扫描 Markdown 或 `.compliance-preflight.json`。

## 2. 方式一：命令行一键本地扫描（无需联网、零依赖）

在任意包含 Python 3.9+ 的机器或 CI 流水线中运行：

```bash
# 输出中英双语 Markdown 预检报告
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py --repo /path/to/your-app-repo --lang bilingual --format markdown

# 仅输出中文报告 / 仅输出英文报告 / 输出 JSON
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --lang zh-CN
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py /path/to/your-app-repo --json

# 在 CI 中写报告并在发现 BLOCKER 时返回 2
python3 skills/app-store-compliance-preflight/scripts/scan_app_repo.py \
  --repo /path/to/your-app-repo --lang bilingual --format markdown \
  --output compliance-preflight-report.md --fail-on-blocker
```

### 可选：项目级忽略配置

如果业务仓库存在已经评审并留痕的明确例外，可在被扫描仓库根目录放置 `.compliance-preflight.json`：

```json
{
  "ignore_topics": [
    "docs/apple-app-store/rejections/guideline-4-8-sign-in-with-apple"
  ],
  "ignore_rules": ["guideline-4-8-sign-in-with-apple"],
  "exemption_reason": "Android-only release; Apple login is not shipped."
}
```

`ignore_topics` 按知识库专题 stem 匹配，`ignore_rules` 按扫描器规则 ID 匹配。报告会显示已忽略检查项的数量、对应规则和豁免原因；配置错误会以警告保留，不会静默扩大豁免范围。该配置只适用于已审核的例外，不会替代政策判断。Apple Guideline 4.8 社交登录检查仅在识别到 iOS 或 Flutter、React Native、Expo、Unity 等跨端目标时触发，纯 Android 原生仓库不会因为 Google/微信等第三方登录被误报。

## 3. 方式二：复用 GitHub Composite Action

在业务仓库的 workflow 中调用本仓库的 Action。Action 会把报告写入 `compliance-preflight-report.md`，并在 GitHub Job Summary 中追加 Markdown；设置 `fail-on-blocker: 'true'` 后，命中 `BLOCKER` 返回退出码 2。

```yaml
steps:
  - uses: actions/checkout@v4
  - name: Marketplace compliance preflight
    uses: lonelyasacloud/global-app-marketplace-compliance-hub/.github/actions/compliance-preflight@main
    with:
      target-dir: .
      lang: bilingual
      fail-on-blocker: 'true'
```

## 4. 方式三：挂载为 AI 编程助手的 Agent Skill

将 [`skills/app-store-compliance-preflight`](../../../skills/app-store-compliance-preflight/SKILL.md) 软链接或复制到你的编码助手技能目录（如 `.agents/skills/` 或 `.claude/skills/`）：

```bash
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/app-store-compliance-preflight" ~/.agents/skills/app-store-compliance-preflight
```

随后在你的 iOS / Android 业务代码仓中直接对 Agent 说：
> “请使用 `app-store-compliance-preflight` 对当前项目做一次双端提审前合规预检，并列出需要整改的配置与排期风险。”

## 5. 安全与使用边界

- 脚本与技能全程**只读本地工程配置文件**，不读取密钥内容，也不向任何外部服务器上传代码。
- 静态扫描结果用于提前拦截高频工程配置遗漏，不能替代真机运行时抓包测试、[提交前快速检查](../pre-submission/quick-check.zh-CN.md)或官方实时条文复核。
