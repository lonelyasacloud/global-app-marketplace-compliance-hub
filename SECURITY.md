# Security & Sensitive-Data Policy / 安全与敏感信息策略

## Scope / 适用范围

`global-app-marketplace-compliance-hub` 是一个完全公开的合规知识库仓库。所有提交、Issue、Pull Request 和讨论对互联网公开可见。

`global-app-marketplace-compliance-hub` is a public compliance knowledge base. Every commit, issue, pull request, and comment is publicly visible.

## Prohibited Material / 严禁提交的内容

请勿在本仓库的任何文件、Issue 或 Pull Request 中包含以下内容 / Never submit any of the following in files, issues, or pull requests:

- Apple Developer / App Store Connect / Google Play Console 账号凭据、API Key、私钥、证书或签名文件（Credentials, API keys, tokens, signing certificates, or provisioning profiles）。
- 未脱敏的客户或内部 App 包名、私有后端域名、测试账号密码、验证码通道或安全上传链接（Unsanitized internal app identifiers, private endpoints, review demo credentials, or Apple/Google secure upload URLs）。
- 平台审核团队下发的私密拒审邮件全文、案件编号（Case ID）隐私通信、未公开安全漏洞细节或受保密协议约束的第三方 SDK 报告（Confidential rejection correspondence, private support threads, undisclosed vulnerabilities, or NDA-covered vendor material）。
- 未经授权的客户个人信息或用户数据样本（Personal data or customer records）。

## Reporting Accidental Exposure or Security Issues / 报告敏感信息泄露或安全问题

如果你发现仓库历史、Issue 或脚本中存在意外提交的凭据、隐私数据或代码安全隐患：

1. **不要在公开 Issue 中贴出敏感详情**（Do not post sensitive details in a public issue）。
2. 请优先通过 GitHub Security Advisories（仓库 **Security -> Report a vulnerability**）私密联系维护者 `@lonelyasacloud`。
3. 如涉及已泄露的密钥或测试账号，请先在对应控制台立即吊销/轮换（Revoke or rotate exposed credentials immediately before reporting）。
