import importlib.util
from pathlib import Path
import os
from unittest import mock
import unittest
from urllib.error import URLError


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "notify_webhook.py"
SPEC = importlib.util.spec_from_file_location("notify_webhook", SCRIPT)
notify = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(notify)


class NotifyWebhookTests(unittest.TestCase):
    def test_unconfigured_webhook_exits_cleanly_without_network(self):
        with mock.patch.dict(os.environ, {"COMPLIANCE_WEBHOOK_URL": ""}, clear=False):
            with mock.patch.object(notify.request, "urlopen") as opener:
                result = notify.main(["--title", "Test", "--body", "Hello"])

        self.assertEqual(result, 0)
        opener.assert_not_called()

    def test_rejects_non_https_webhook_urls(self):
        for webhook_url in ["http://example.com/hook", "file:///tmp/hook"]:
            with self.subTest(webhook_url=webhook_url):
                with self.assertRaises(ValueError):
                    notify.detect_provider(webhook_url)

    def test_builds_exact_provider_payloads(self):
        title = "Compliance Alert"
        body = "Policy change detected"
        link = "https://example.com/policy"
        formatted = f"{title}\n\n{body}\n\n{link}"

        cases = {
            "feishu": (
                "https://open.feishu.cn/open-apis/bot/v2/hook/token",
                {"msg_type": "text", "content": {"text": formatted}},
            ),
            "wecom": (
                "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=token",
                {"msgtype": "markdown", "markdown": {"content": formatted[:3800]}},
            ),
            "dingtalk": (
                "https://oapi.dingtalk.com/robot/send?access_token=token",
                {"msgtype": "markdown", "markdown": {"title": title, "text": formatted}},
            ),
            "slack": (
                "https://hooks.slack.com/services/T/B/token",
                {"text": formatted},
            ),
            "discord": (
                "https://discord.com/api/webhooks/123/token",
                {"content": formatted[:1950]},
            ),
            "generic": (
                "https://hooks.example.com/compliance",
                {"title": title, "text": formatted, "url": link},
            ),
        }

        for provider, (webhook_url, expected) in cases.items():
            with self.subTest(provider=provider):
                self.assertEqual(notify.detect_provider(webhook_url), provider)
                self.assertEqual(
                    notify.build_webhook_payload(webhook_url, title, body, link),
                    expected,
                )

        long_body = "x" * 4000
        wecom_payload = notify.build_webhook_payload(
            cases["wecom"][0], title, long_body, ""
        )
        self.assertEqual(len(wecom_payload["markdown"]["content"]), 3800)
        self.assertEqual(
            wecom_payload["markdown"]["content"], f"{title}\n\n{long_body}"[:3800]
        )

        discord_payload = notify.build_webhook_payload(
            cases["discord"][0], title, long_body, ""
        )
        self.assertEqual(len(discord_payload["content"]), 1950)

    def test_non_blocking_network_error_returns_zero_without_exposing_token(self):
        webhook_url = "https://hooks.example.com/compliance?token=secret-token"
        with mock.patch.object(notify.request, "urlopen", side_effect=URLError("offline")) as opener:
            with mock.patch("sys.stderr") as stderr:
                result = notify.main(
                    [
                        "--webhook-url",
                        webhook_url,
                        "--title",
                        "Alert",
                        "--body",
                        "Body",
                        "--non-blocking",
                    ]
                )

        self.assertEqual(result, 0)
        opener.assert_called_once()
        self.assertNotIn("secret-token", "".join(str(call) for call in stderr.write.call_args_list))


if __name__ == "__main__":
    unittest.main()
