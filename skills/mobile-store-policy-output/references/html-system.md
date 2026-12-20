# 中文排版系统参考

本文件用于生成或改造 Apple 政策交互式 HTML。它是内容系统的排版约束，不要求复制 Apple 的颜色或视觉皮肤。

## 共享 token

每个单文件 HTML 都应在内嵌 CSS 中提供同名变量；页面可使用不同颜色，但排版变量和语义类名保持一致：

```css
:root {
  --font-ui: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
  --font-latin: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", "Segoe UI", Arial, sans-serif;
  --text-body: 14px;
  --text-small: 12px;
  --text-title: clamp(28px, 3vw, 43px);
  --leading-body: 1.65;
  --leading-tight: 1.18;
  --measure-body: 72ch;
  --measure-copy: 24ch;
  --tracking-title: -.04em;
}
```

不要下载或引用未经确认授权的外部中文字体。系统字体不可用时，要有正常回退。

## 语义类

```css
body { font-family: var(--font-ui); font-size: var(--text-body); line-height: var(--leading-body); text-autospace: normal; font-kerning: normal; }
.cjk-title { max-width: var(--measure-copy); line-height: var(--leading-tight); letter-spacing: var(--tracking-title); text-wrap: balance; }
.nowrap, .table-key { white-space: nowrap; }
.term { display: inline-block; white-space: nowrap; }
.long-token, .url-token { overflow-wrap: anywhere; word-break: break-word; }
```

使用规则：

- `.nowrap` 用于短产品名、API 名、条款号、版本号、风险标签和 `App Store Connect` 等稳定短语。
- `.term` 用于需要保持完整的短术语；不要包裹长句。
- `.cjk-title` 用于主标题和真正的中文标题，不用于所有段落。
- 长 URL、请求标识符和不可预测 token 局部使用 `.long-token`/`.url-token`。
- 普通正文、表格说明和中文长句使用正常换行，不使用全局 `white-space: nowrap`。

## 混排与标题

- 中英文、数字和中文之间保留必要的人工空格；不要用全局字符串替换自动改写 HTML、URL、属性值或脚本。
- 优先 `text-wrap: balance` 平衡主标题，`text-wrap: pretty` 改善说明段落；不支持时仍应依靠普通 CSS 保持可读。
- 标题尺寸 token 必须在实际胜出的选择器中消费，例如 `.top h1.cjk-title { font-size: var(--text-title); }`，否则原有高特异性选择器可能使 token 无效。
- 移动端优先保证标题、说明、按钮和导航不互相挤压；不使用大量 `<br>` 固定换行。

## 表格

- 复杂矩阵保留横向滚动；不要为了“适配手机”强行把七列内容改成难以扫描的单列卡片。
- 表头、条款号、首列、状态标签可保持不拆分；普通正文自然换行。
- 如果某个完整短语必须保持，应优先包裹 `.nowrap`；若模板是历史长行且无法安全重排，可对确定的单元格使用精确选择器，不要扩大到整张表。
- 继续保留可见的横向滚动提示，但打印时隐藏伪元素提示。

## 响应式和打印

屏幕端示例：

```css
@media screen and (max-width: 760px) {
  .cjk-title { max-width: none; line-height: 1.2; }
  .table-wrap { overflow-x: auto; }
  table { min-width: 720px; }
}
```

打印端至少处理：

```css
@media print {
  .actions, .filters, .searchbar, .toast, .table-wrap::after { display: none !important; }
  table { min-width: 0 !important; table-layout: auto; }
  th, td { white-space: normal; }
  table th:first-child, table td:first-child { position: static; }
}
```

如果页面存在带 ID 的移动端 `min-width: ... !important`，打印规则必须使用同等或更高特异性覆盖，避免窄打印区域继承移动端表格宽度。

## 视觉验收点

- 1440px 左右桌面宽度：主标题、说明和操作按钮不互相挤压；正文段落有合理阅读宽度。
- 390px 左右移动宽度：导航可横向滚动但不溢出；标题可读；表格提示出现；复杂表格可以横向查看。
- 打印：不出现筛选/复制/导航按钮和移动端滚动提示；表格不保留屏幕端 sticky 和不必要的最小宽度。
- 关键短语如 `App Store Connect`、`Retention Messaging API`、`Notes for Review`、条款号、版本号和时间单位没有明显错误拆分。
