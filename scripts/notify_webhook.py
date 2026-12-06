#!/usr/bin/env python3
"""Send provider-adaptive compliance notifications to an HTTPS webhook."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
from typing import Any, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib import request


def detect_provider(webhook_url: str) -> str:
    parsed = urlsplit(webhook_url.strip())
    if parsed.scheme.lower() != "https" or not parsed.netloc:
        raise ValueError("Webhook URL must use https://")

    host = (parsed.hostname or "").lower()
    if "open.feishu.cn" in host or "open.larksuite.com" in host:
        return "feishu"
    if "qyapi.weixin.qq.com" in host:
        return "wecom"
    if "oapi.dingtalk.com" in host:
        return "dingtalk"
    if "hooks.slack.com" in host:
        return "slack"
    if host in {"discord.com", "discordapp.com"} and parsed.path.startswith("/api/webhooks"):
        return "discord"
    return "generic"


def _format_message(title: str, body: str, link_url: str) -> str:
    parts = [title.strip()]
    if body.strip():
        parts.append(body.strip())
    if link_url.strip():
        parts.append(link_url.strip())
    return "\n\n".join(parts)


def build_webhook_payload(
    webhook_url: str, title: str, body: str, link_url: str = ""
) -> dict[str, Any]:
    provider = detect_provider(webhook_url)
    formatted_text = _format_message(title, body, link_url)
    if provider == "feishu":
        return {"msg_type": "text", "content": {"text": formatted_text}}
    if provider == "wecom":
        return {"msgtype": "markdown", "markdown": {"content": formatted_text[:3800]}}
    if provider == "dingtalk":
        return {"msgtype": "markdown", "markdown": {"title": title, "text": formatted_text}}
    if provider == "slack":
        return {"text": formatted_text}
    if provider == "discord":
        return {"content": formatted_text[:1950]}
    return {"title": title, "text": formatted_text, "url": link_url or ""}


def _mask_webhook_url(webhook_url: str) -> str:
    parsed = urlsplit(webhook_url)
    if parsed.scheme and parsed.hostname:
        return f"{parsed.scheme}://{parsed.hostname}/***"
    return "<webhook>"


def _send_webhook(webhook_url: str, payload: dict[str, Any]) -> None:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = request.Request(
        webhook_url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "global-app-marketplace-compliance-hub/notify-webhook",
        },
        method="POST",
    )
    with request.urlopen(req, timeout=10) as response:
        response.read()


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--webhook-url", default=os.environ.get("COMPLIANCE_WEBHOOK_URL", "")
    )
    parser.add_argument("--title", required=True)
    body_group = parser.add_mutually_exclusive_group()
    body_group.add_argument("--body", default="")
    body_group.add_argument("--body-file", type=Path)
    parser.add_argument("--url", default="")
    parser.add_argument("--non-blocking", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    webhook_url = args.webhook_url.strip()
    if not webhook_url:
        print("COMPLIANCE_WEBHOOK_URL not configured; skipping webhook notification.")
        return 0

    body = args.body_file.read_text(encoding="utf-8") if args.body_file else args.body
    provider = detect_provider(webhook_url)
    payload = build_webhook_payload(webhook_url, args.title, body, args.url)
    if args.dry_run:
        print(f"provider: {provider}")
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        return 0

    try:
        _send_webhook(webhook_url, payload)
    except (HTTPError, URLError, TimeoutError) as error:
        if not args.non_blocking:
            raise
        print(
            f"Webhook notification failed for {_mask_webhook_url(webhook_url)} "
            f"({type(error).__name__}); continuing.",
            file=sys.stderr,
        )
        return 0
    print(f"Webhook notification sent via {provider}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
