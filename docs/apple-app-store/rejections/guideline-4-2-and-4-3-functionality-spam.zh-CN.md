---
id: apple.rejections.minimum-functionality-and-spam
platform: apple
language: zh-CN
authority: operational
status: current
kb_checked_at: 2026-12-06
review_due: 2027-03-06
regions: [global]
topics: [app-review, rejection, guideline-4-2, guideline-4-3, webview, custom-apps]
source_url: https://developer.apple.com/app-store/review/guidelines/#design
coverage_status: detailed-summary
risk: high
owner: platform-apple
---

# Guideline 4.2 与 4.3：最低功能、WebView 套壳与设计垃圾排障

<!-- kb-nav-start -->
🌐 **语言 / Language：** [English](guideline-4-2-and-4-3-functionality-spam.en-US.md) · 📍 **导航：** [Apple 平台地图](../README.zh-CN.md) · [知识库总导航](../../navigation/knowledge-base-map.zh-CN.md) · [仓库首页](../../../README.zh-CN.md)
<!-- kb-nav-end -->

<!-- kb-alert-start -->
> [!NOTE]
> **证据等级：** `operational`（官方操作指南） · **状态：** `current` · **核查日：** `2026-12-06` · **下次复核：** `2027-03-06` · **官方入口：** [主来源](https://developer.apple.com/app-store/review/guidelines/#design)
> 本页为原创合规摘要与执行核对清单，英文官方页面与当前开发者协议是效力基准；发布决策前请重新核对实时原文。
<!-- kb-alert-end -->

> [!CAUTION]
> 不要用地区隐藏、代码混淆或审核员特供开关绕过审核。短期隐藏会把产品问题升级为 2.3.1、账号诚信或终止风险。

## 4.2 的判断核心

Apple 关注的是用户是否获得了足够的原生产品价值，而不是项目里是否存在几个 Swift/Objective-C 文件。

纯 `WKWebView` 或 HTML5 外壳、营销宣传册、静态目录、只把网页包进原生导航栏的应用，都有最低功能风险。

如果强制登录让用户在没有看到核心效用前无法了解产品，也可能形成 `5.1.1(v)` 与 `4.2` 的交叉问题。

### 真实原生价值检查

- [ ] 核心任务在稳定网络下有可用的首屏预览或解释。
- [ ] 原生能力解决了产品问题，而不是只添加 Tab Bar、Splash 或菜单图标。
- [ ] 分享、离线、推送、相机、位置、支付或设备能力都有真实用途和清晰披露。
- [ ] 错误、加载和无网络状态仍能让用户理解下一步。
- [ ] 核心价值不完全依赖网页端的动态脚本。

## WebView 套壳红线

审核前把以下问题当作设计评审，而不是最后一轮文案修补：

1. 打开后只有网页，没有平台适配的交互、导航或系统能力。
2. App Store 描述是营销落地页，App 内却不能完成任何独立任务。
3. 登录墙挡住公开信息、产品目录或免费工具的预览。
4. 不同租户只替换 Logo、颜色、城市和 WebView URL。

改进方式是把用户真实需要的任务设计成可验证的原生工作流，保留 WebView 作为合理的内容承载，而非让它承担全部产品价值。

## 4.3(a) 与 4.3(b) 的设计垃圾风险

多品牌白标应用、按城市复制的克隆包和同一模板的大量变体，可能被认为是重复提交或低差异产品。

风险信号包括：相同二进制结构、同一截图构图、只有品牌和地名变化、相同登录/支付页面，以及为每个合作方建立独立公共应用但没有独立用户价值。

不要把“每个客户都要一个包名”当作 App Store 的默认架构。先判断用户是否真的需要独立公共发现、独立评级和独立更新节奏。

## 架构补救决策

| 业务事实 | 推荐架构 | 需要证明 |
| --- | --- | --- |
| 多租户功能和体验基本相同 | 合并为一个 App Store 应用，用租户配置区分 | 公共应用有完整功能、清晰品牌说明和合规登录 |
| 企业、加盟商或合作方内部使用 | Apple Business Manager / Custom Apps | 受众、分发范围、企业关系和非公共分发理由 |
| 每个品牌确有独立用户任务与内容 | 保留独立应用，但展示真实差异 | 独立功能、内容、用户价值和维护责任 |
| 只是地区/城市名变化 | 不要继续复制 | 重新设计一个共享产品或 Custom App 方案 |

Custom Apps 是官方企业分发路径，参见 [Apple Business Manager Custom Apps](https://developer.apple.com/business/custom-apps/)。

## 4.2 与隐私、账户和付款的交叉点

免费工具也应解释为什么需要登录、收集什么数据和何时删除账号。若核心服务只对已注册企业用户开放，应在商店资料和 Review Notes 说明受众。

如果购买、订阅或企业授权是核心任务，确保 IAP/商业合同路径在审核账号中可复现，而不是把用户送到未解释的网页。

参见[审核材料与提交对象](../review-workflow/review-workflow.zh-CN.md)、[账户删除](../privacy/account-deletion.zh-CN.md)和[应用内购买](../payments/in-app-purchase.zh-CN.md)。

## 严格禁止的绕审方式

不要通过审核员 IP、地区、设备型号、账号邮箱、远程配置或时间窗口隐藏功能。

不要使用代码混淆专门掩盖审核路径，也不要让审核账号看到一个与普通用户不同的产品叙事。

这些做法不是合规的 A/B 测试；社区观察只能作为风险信号，不能替代官方规则，更不能成为绕审依据。

## 提交前自测

- [ ] 干净安装后不登录也能理解产品的核心用途，或商店页已明确说明登录限制。
- [ ] 至少一项原生能力带来真实、可验证的用户收益。
- [ ] WebView 失败、网络断开和空状态有可理解的原生处理。
- [ ] 多品牌/地区应用的差异不是只换 Logo、颜色或 URL。
- [ ] 白标客户已评估合并应用与 Custom Apps。
- [ ] Review Notes、商店素材和线上产品无审核员特供差异。
- [ ] 账号删除、隐私、付款和授权路径可在演示账号中复现。

## 复核材料

准备一段从首次启动到核心任务完成的短视频、产品差异矩阵、白标租户列表和架构决策记录。

每个差异都写事实和用户价值，不写“审核员应该能理解”这种不可验证的结论。

官方来源：[App Review Guidelines：Design](https://developer.apple.com/app-store/review/guidelines/#design)、[Custom Apps](https://developer.apple.com/business/custom-apps/)。
