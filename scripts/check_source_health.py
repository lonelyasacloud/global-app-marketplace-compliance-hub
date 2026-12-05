#!/usr/bin/env python3
"""Check public source URLs and classify access failures without editing content."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from typing import Callable, Optional
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\((https?://[^)]+)\)")
FRONT_SOURCE = re.compile(r"^source_url(?:_[A-Za-z-]+)?:\s*[\"']?(https?://[^\"'\s]+)", re.MULTILINE)
Fetcher = Callable[[str], tuple[int, str, str]]


def collect_urls(docs: Path, registry: Optional[Path] = None) -> list[str]:
    urls: set[str] = set()
    for path in sorted(docs.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        urls.update(FRONT_SOURCE.findall(text))
        urls.update(MARKDOWN_LINK.findall(text))
    if registry and registry.exists():
        urls.update(MARKDOWN_LINK.findall(registry.read_text(encoding="utf-8")))
    return sorted(urls)


def fetch_url(url: str, timeout: float = 10.0) -> tuple[int, str, str]:
    request = Request(url, headers={"User-Agent": "global-app-marketplace-compliance-hub/source-health"})
    with urlopen(request, timeout=timeout) as response:
        body = response.read()
        return response.status, response.geturl(), body.decode("utf-8", errors="replace")


def _failure_class(status: int) -> Optional[str]:
    if 200 <= status < 400:
        return None
    if status == 429:
        return "http-429"
    if 400 <= status < 500:
        return "http-4xx"
    if 500 <= status < 600:
        return "http-5xx"
    return "unknown"


def _exception_class(error: Exception) -> str:
    if isinstance(error, TimeoutError):
        return "timeout"
    if isinstance(error, URLError):
        reason = str(error.reason).lower()
        return "timeout" if "timed out" in reason else "dns-or-network"
    return "unknown"


def check_sources(
    urls: list[str], fetcher: Optional[Fetcher] = None, workers: int = 8
) -> list[dict]:
    fetcher = fetcher or fetch_url
    checked_at = datetime.now(timezone.utc).isoformat()
    def check_one(url: str) -> dict:
        try:
            status, final_url, body = fetcher(url)
            failure_class = _failure_class(status)
            if failure_class is None and final_url != url:
                failure_class = "redirect"
            body_bytes = body.encode("utf-8") if isinstance(body, str) else body
            content_hash = hashlib.sha256(body_bytes).hexdigest() if body_bytes else None
            return {
                "url": url,
                "http_status": status,
                "final_url": final_url,
                "checked_at": checked_at,
                "content_hash": content_hash,
                "failure_class": failure_class,
                "needs_review": failure_class is not None,
            }
        except HTTPError as error:
            failure_class = _failure_class(error.code)
            return {
                "url": url,
                "http_status": error.code,
                "final_url": getattr(error, "url", url),
                "checked_at": checked_at,
                "content_hash": None,
                "failure_class": failure_class,
                "needs_review": True,
            }
        except Exception as error:  # network classification must not stop the batch
            return {
                "url": url,
                "http_status": None,
                "final_url": None,
                "checked_at": checked_at,
                "content_hash": None,
                "failure_class": _exception_class(error),
                "needs_review": True,
            }

    if not urls:
        return []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        # executor.map preserves the sorted input order for deterministic reports.
        return list(executor.map(check_one, urls))


def render_markdown(results: list[dict]) -> str:
    lines = [
        "# Source Health Report / 来源健康报告",
        "",
        "| URL | HTTP | Failure | Needs review |",
        "| --- | ---: | --- | --- |",
    ]
    for result in results:
        lines.append(
            f"| {result['url']} | {result['http_status'] or ''} | "
            f"{result['failure_class'] or ''} | {'yes' if result['needs_review'] else 'no'} |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=Path("docs"))
    parser.add_argument("--registry", type=Path, default=Path("data/sources/source-registry.md"))
    parser.add_argument("--output-dir", type=Path, default=Path("build/source-health"))
    parser.add_argument("--limit", type=int, default=0, help="Check only the first N URLs; 0 means all.")
    parser.add_argument(
        "--workers",
        type=int,
        default=8,
        help="Maximum concurrent URL checks; reports remain in URL order.",
    )
    args = parser.parse_args(argv)
    urls = collect_urls(args.docs, args.registry)
    if args.limit > 0:
        urls = urls[: args.limit]
    results = check_sources(urls, workers=args.workers)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "source-health.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (args.output_dir / "source-health.md").write_text(render_markdown(results), encoding="utf-8")
    print(f"Source health report written for {len(results)} URLs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

