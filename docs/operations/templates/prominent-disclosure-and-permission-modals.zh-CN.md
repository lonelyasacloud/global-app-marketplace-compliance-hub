---
id: operations.templates.prominent-disclosure-modals
platform: operations
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [templates, prominent-disclosure, permissions, info-plist, background-location, accessibility, vpn]
source_url: https://support.google.com/googleplay/android-developer/answer/10144311?hl=en
coverage_status: detailed-summary
risk: high
owner: privacy
---

# 醒目披露与权限弹窗可复制模板

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](prominent-disclosure-and-permission-modals.en-US.md) · 📍 **导航：** [文档目录](../../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

## Google Play Prominent Disclosure 五条 UI 规则

1. 在应用内、系统运行时权限弹窗之前展示；不能只放在 Privacy Policy 或 Terms of Service。
2. 写出具体数据或权限名称、具体功能目的，以及是否传给 `<Named Third Party>`。
3. 使用独立、可读的弹窗或页面；不要把关键内容埋在长页面底部。
4. 必须有明确肯定操作，例如 `Continue` / `Allow`；`Not now`、点击空白或返回键都应视为拒绝，不能触发系统弹窗。
5. 文案必须与 Data safety、隐私政策、Manifest 和实际网络行为一致。

## 推荐状态机

```text
FEATURE_REQUESTED
  -> DISCLOSURE_VISIBLE
  -> [user taps Continue / Allow] -> OS_PERMISSION_REQUEST
  -> [granted] -> FEATURE_ACTIVE
  -> [user taps Not now, outside tap, Back, or denied] -> FEATURE_DECLINED

No network request or OS permission prompt may start from DISCLOSURE_VISIBLE without affirmative action.
```

## 模板 1：后台位置权限

```text
标题：后台位置用于 <功能名称>

<App Name> 会收集位置数据，以便在应用关闭或未使用时仍支持 <feature>。这用于 <具体用户收益，例如在用户主动开始的路线中持续记录到达时间>。

数据处理：位置数据会发送给 <Named Service Provider>，用于 <具体用途>；不会用于 <不适用用途>。

请选择：
- 继续：我同意后继续请求系统位置权限。
- 暂不允许：不启用 <功能名称>，也不会弹出系统权限请求。
```

中文文案旁边应提供同义的英文版本，且必须保留“应用关闭或未使用时”这一用户可理解的后台场景。

```text
Title: Background location for <Feature Name>

<App Name> collects location data to enable <feature> even when the app is closed or not in use. This supports <specific user benefit, such as recording arrival time during a route the user started>.

Data handling: Location data is sent to <Named Service Provider> for <specific purpose>; it is not used for <inapplicable purpose>.

Choose an action:
- Continue: I agree and continue to the system location permission request.
- Not now: Do not enable <Feature Name> and do not open the system permission prompt.
```

## 模板 2：联系人、媒体、麦克风或敏感数据上传

```text
标题：访问 <联系人 / 照片和视频 / 麦克风> 用于 <功能名称>

为了完成 <具体功能>，<App Name> 需要访问 <具体数据类型>。例如，当你执行 <用户主动动作> 时，应用会读取 <具体字段或文件类型>，并将其发送给 <Named Third Party> 以完成 <具体目的>。

我们不会访问 <明确不访问的范围>。你可以选择“继续”授权，或选择“暂不允许”继续使用不需要该权限的功能。

按钮：继续 / 暂不允许
```

**English UI copy:**

```text
Title: <Contacts / Photos and videos / Microphone> for <Feature Name>

To complete <specific feature>, <App Name> needs access to <specific data type>. When you take <user-initiated action>, the app reads <specific fields or file type> and sends it to <Named Third Party> for <specific purpose>.

We do not access <explicitly excluded scope>. You can choose Continue to grant access or Not now to keep using features that do not require it.

Buttons: Continue / Not now
```

如果实际只需选取一张照片或一个联系人，应优先迁移到系统 Picker，不要用广泛读取权限替代窄范围 API。

## 模板 3：AccessibilityService API

```text
标题：辅助功能服务用于 <核心辅助功能>

启用后，<App Name> 会读取 <具体屏幕元素或操作，例如按钮标签和焦点变化>，以执行 <核心辅助或自动化目的>。服务只在你主动开启 <功能名称> 时运行，并在你关闭后停止。

个人数据边界：<App Name> 不会将 <明确的个人数据范围> 离开设备；如果确实需要上传，请列出字段、接收方 <Named Third Party>、用途和保留期限 <RETENTION_DAYS>。

请选择：
- 继续：打开系统辅助功能设置。
- 暂不允许：保持功能关闭，不读取屏幕元素。
```

**English UI copy:**

```text
Title: Accessibility service for <Core Assistive Feature>

When enabled, <App Name> reads <specific screen elements or actions, such as button labels and focus changes> to perform <core assistive or automation purpose>. It runs only after you turn on <Feature Name> and stops when you turn it off.

Personal-data boundary: <App Name> does not send <explicit personal-data scope> off the device. If upload is required, name the fields, recipient <Named Third Party>, purpose, and retention period <RETENTION_DAYS>.

Choose an action:
- Continue: Open the system Accessibility settings.
- Not now: Keep the feature off and do not read screen elements.
```

不要用“提升体验”概括屏幕读取范围；必须说明读什么、为什么读以及是否离开设备。

## 模板 4：VpnService

```text
标题：VPN 连接用于 <核心 VPN 功能>

<App Name> 会通过 <本地或远程> VPN 隧道将 <明确的流量范围，例如用户选择的工作应用流量> 路由到 <Tunnel Endpoint>。连接使用 <Encryption Method> 加密，用于 <核心 VPN 目的>。

流量处理：
- 会路由：<具体域名、应用或网络范围>
- 不会路由：<排除范围>
- 服务方：<Named VPN Provider>
- 保留：<RETENTION_DAYS> 天，或说明“不保留”。

只有你点击“连接”后才会发起系统 VPN 授权；点击“暂不连接”不会启动隧道。
```

**English UI copy:**

```text
Title: VPN connection for <Core VPN Function>

<App Name> routes <explicit traffic scope, such as selected work-app traffic> through a <local or remote> VPN tunnel to <Tunnel Endpoint>. The connection uses <Encryption Method> for <core VPN purpose>.

Traffic handling:
- Routed: <specific domains, apps, or network range>
- Not routed: <excluded scope>
- Service provider: <Named VPN Provider>
- Retention: <RETENTION_DAYS> days, or state “not retained”.

System VPN authorization starts only after you tap Connect; tapping Not now does not start the tunnel.
```

## iOS `Info.plist` 权限文案

下面是应按真实功能修改的具体示例。XML 中的 `&lt;...&gt;` 是需要替换的占位符，不要把尖括号实体当成最终文案。

```xml
<!-- English strings: replace every escaped placeholder with a truthful fact. -->
<key>NSCameraUsageDescription</key>
<string>Use the camera to scan QR codes on &lt;device or document&gt; and attach the result to &lt;feature&gt;.</string>
<key>NSPhotoLibraryUsageDescription</key>
<string>Select a photo from your library to create &lt;profile or project item&gt;; the app does not read unrelated photos.</string>
<key>NSPhotoLibraryAddUsageDescription</key>
<string>Save the exported &lt;receipt, report, or image&gt; to your Photos library after you tap Save.</string>
<key>NSLocationWhenInUseUsageDescription</key>
<string>Use your location while &lt;feature&gt; is open to show &lt;nearby result or route&gt; that you requested.</string>
<key>NSLocationAlwaysAndWhenInUseUsageDescription</key>
<string>Continue recording the route you started for &lt;feature&gt; when the screen is locked; a visible status indicator remains on.</string>
<key>NSMicrophoneUsageDescription</key>
<string>Use the microphone during &lt;call or recording feature&gt; so the people you selected can hear your audio.</string>
<key>NSContactsUsageDescription</key>
<string>Find contacts you choose to invite to &lt;feature&gt;; the app does not upload your full address book.</string>
<key>NSUserTrackingUsageDescription</key>
<string>Allow tracking to measure campaigns for &lt;App Name&gt; across other companies' apps; you can decline without losing core features.</string>
```

```xml
<!-- 简体中文文案：请将实体占位符替换为真实事实。 -->
<key>NSCameraUsageDescription</key>
<string>使用相机扫描&lt;设备或文档&gt;上的二维码，并将结果添加到&lt;功能&gt;。</string>
<key>NSPhotoLibraryUsageDescription</key>
<string>从照片图库选择图片来创建&lt;资料或项目&gt;；应用不会读取无关照片。</string>
<key>NSPhotoLibraryAddUsageDescription</key>
<string>在你点击“保存”后，将导出的&lt;收据、报告或图片&gt;保存到照片图库。</string>
<key>NSLocationWhenInUseUsageDescription</key>
<string>在&lt;功能&gt;打开时使用位置，为你请求的&lt;附近结果或路线&gt;提供服务。</string>
<key>NSLocationAlwaysAndWhenInUseUsageDescription</key>
<string>屏幕锁定后继续记录你为&lt;功能&gt;主动开始的路线，并持续显示状态指示。</string>
<key>NSMicrophoneUsageDescription</key>
<string>在&lt;通话或录音功能&gt;中使用麦克风，让你选择的联系人听到你的声音。</string>
<key>NSContactsUsageDescription</key>
<string>查找你选择邀请到&lt;功能&gt;的联系人；应用不会上传完整通讯录。</string>
<key>NSUserTrackingUsageDescription</key>
<string>允许跟踪以衡量&lt;App Name&gt;在其他公司应用中的推广效果；拒绝不会影响核心功能。</string>
```

## ❌ 高频踩坑反例（切勿照抄）

```text
WRONG: "App needs camera"
WRONG: "Used for features"
WRONG: "需要相机权限"
WRONG: Privacy Policy-only disclosure with no in-app affirmative action.
WRONG: Showing the OS permission prompt before the prominent disclosure.
WRONG: Treating an outside tap or the Back button as consent.

REPLACE WITH: The exact data, user-visible feature, concrete benefit, sharing boundary, and explicit Continue / Not now choice.
```
