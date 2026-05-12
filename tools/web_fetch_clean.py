"""Fetch a URL and extract clean readable content.

Used by the serp-researcher to inspect competitor pages: H1 / H2 hierarchy,
word count, schema indicators, primary keyword density.

Uses stdlib only (urllib + html.parser). For deeper extraction the user can
install `readability-lxml` or `trafilatura` and the agent will detect them.

Usage:
    python tools/web_fetch_clean.py --url <url> --output extract.json [--timeout 15]

Output JSON structure:
    {
        "url": str,
        "fetched_at": str,
        "status": int,
        "title": str | null,
        "h1": list[str],
        "h2": list[str],
        "h3": list[str],
        "word_count_estimate": int,
        "schema_types_found": list[str],
        "external_link_count": int,
        "internal_link_count": int,
    }
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


class StructureExtractor(HTMLParser):
    def __init__(self, base_domain: str):
        super().__init__()
        self.base_domain = base_domain
        self.in_h1 = False
        self.in_h2 = False
        self.in_h3 = False
        self.in_title = False
        self.in_script_ld = False
        self.in_body_text = True  # body text accumulates by default
        self.skip_depth = 0  # for skipping <script>, <style> blocks

        self.title_buf: list[str] = []
        self.h1: list[str] = []
        self.h2: list[str] = []
        self.h3: list[str] = []
        self.body_words: int = 0
        self.schema_types: set[str] = set()
        self.external_links: int = 0
        self.internal_links: int = 0
        self._cur_buf: list[str] = []
        self._ld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str]]) -> None:
        attrs_d = dict(attrs)
        if tag in ("script", "style", "noscript", "svg"):
            if tag == "script" and attrs_d.get("type") == "application/ld+json":
                self.in_script_ld = True
            else:
                self.skip_depth += 1
            return
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
            self._cur_buf = []
        elif tag == "h2":
            self.in_h2 = True
            self._cur_buf = []
        elif tag == "h3":
            self.in_h3 = True
            self._cur_buf = []
        elif tag == "a":
            href = attrs_d.get("href", "")
            if href.startswith("http"):
                d = urlparse(href).netloc.lower()
                if d and d != self.base_domain:
                    self.external_links += 1
                else:
                    self.internal_links += 1
            elif href.startswith("/"):
                self.internal_links += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style", "noscript", "svg"):
            if tag == "script" and self.in_script_ld:
                self._consume_ld()
                self.in_script_ld = False
            else:
                self.skip_depth = max(0, self.skip_depth - 1)
            return
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.h1.append(" ".join("".join(self._cur_buf).split()).strip())
            self.in_h1 = False
        elif tag == "h2":
            self.h2.append(" ".join("".join(self._cur_buf).split()).strip())
            self.in_h2 = False
        elif tag == "h3":
            self.h3.append(" ".join("".join(self._cur_buf).split()).strip())
            self.in_h3 = False

    def handle_data(self, data: str) -> None:
        if self.in_script_ld:
            self._ld_buf.append(data)
            return
        if self.skip_depth > 0:
            return
        if self.in_title:
            self.title_buf.append(data)
        if self.in_h1 or self.in_h2 or self.in_h3:
            self._cur_buf.append(data)
        # Body word count: rough; counts every text node tokenized.
        if data.strip():
            self.body_words += len(data.split())

    def _consume_ld(self) -> None:
        raw = "".join(self._ld_buf).strip()
        self._ld_buf = []
        if not raw:
            return
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            return
        # Walk the tree picking up @type values
        def walk(node):
            if isinstance(node, dict):
                t = node.get("@type")
                if isinstance(t, str):
                    self.schema_types.add(t)
                elif isinstance(t, list):
                    self.schema_types.update(s for s in t if isinstance(s, str))
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)
        walk(payload)


def fetch(url: str, timeout: float) -> tuple[int, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; ss-blog-engine-fetch/1.0)",
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        ct = resp.headers.get_content_charset() or "utf-8"
        body = resp.read().decode(ct, errors="replace")
        return resp.status, body


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--url", required=True)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--timeout", type=float, default=15.0)
    args = p.parse_args()

    base_domain = urlparse(args.url).netloc.lower()
    try:
        status, body = fetch(args.url, args.timeout)
    except urllib.error.HTTPError as e:
        result = {"url": args.url, "status": e.code, "error": str(e)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"HTTP {e.code} fetching {args.url}", file=sys.stderr)
        return 1
    except Exception as e:  # noqa: BLE001
        result = {"url": args.url, "status": None, "error": f"{type(e).__name__}: {e}"}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"fetch error: {e}", file=sys.stderr)
        return 1

    parser = StructureExtractor(base_domain)
    parser.feed(body)
    title = " ".join("".join(parser.title_buf).split()).strip()

    result = {
        "url": args.url,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "title": title or None,
        "h1": parser.h1,
        "h2": parser.h2,
        "h3": parser.h3,
        "word_count_estimate": parser.body_words,
        "schema_types_found": sorted(parser.schema_types),
        "external_link_count": parser.external_links,
        "internal_link_count": parser.internal_links,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Fetched {args.url}: status={status} h1={len(parser.h1)} h2={len(parser.h2)} "
          f"words~{parser.body_words} schema={','.join(sorted(parser.schema_types))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
