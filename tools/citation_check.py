"""Citation checker.

Walks the article body, extracts every URL cited, and verifies:
    - URL is well-formed
    - URL responds with 2xx (HEAD; falls back to GET if HEAD blocked)
    - Optional: capture the page title and last-modified header

Used by the quality-auditor agent. A failed citation either:
    - Triggers a regenerate of the section that depends on the source
    - Is downgraded to a non-cited claim if the fact is verified by another source

Usage:
    python tools/citation_check.py --input article.md --output citations.json [--timeout 8]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def extract_urls(text: str) -> list[str]:
    """Extract markdown links and bare URLs."""
    urls = set()
    # Markdown links
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", text):
        urls.add(m.group(2))
    # Angle-bracket URLs
    for m in re.finditer(r"<(https?://[^\s>]+)>", text):
        urls.add(m.group(1))
    # Bare URLs (best-effort; trim trailing punctuation)
    for m in re.finditer(r"(?<!\()(?<!\[)\bhttps?://[^\s)\]>]+", text):
        u = m.group(0).rstrip(".,;:!?")
        urls.add(u)
    return sorted(urls)


def check_url(url: str, timeout: float) -> dict:
    result = {
        "url": url,
        "status": None,
        "ok": False,
        "final_url": None,
        "error": None,
    }
    headers = {
        "User-Agent": "self-storage-blog-engine-citation-checker/1.0 (+https://example.com)",
    }
    try:
        req = urllib.request.Request(url, method="HEAD", headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            result["status"] = resp.status
            result["final_url"] = resp.url
            result["ok"] = 200 <= resp.status < 400
    except urllib.error.HTTPError as e:
        # HEAD is sometimes 405; try GET range
        if e.code in (405, 501):
            try:
                req = urllib.request.Request(url, method="GET", headers={**headers, "Range": "bytes=0-1023"})
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    result["status"] = resp.status
                    result["final_url"] = resp.url
                    result["ok"] = 200 <= resp.status < 400
            except Exception as ex:
                result["error"] = f"GET fallback failed: {ex}"
        else:
            result["status"] = e.code
            result["error"] = f"HTTP {e.code}"
    except urllib.error.URLError as e:
        result["error"] = f"URL error: {e.reason}"
    except Exception as e:  # noqa: BLE001
        result["error"] = f"{type(e).__name__}: {e}"
    return result


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--timeout", type=float, default=8.0)
    p.add_argument("--max-workers", type=int, default=8)
    args = p.parse_args()

    if not args.input.exists():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 2

    text = args.input.read_text(encoding="utf-8")
    urls = extract_urls(text)
    results: list[dict] = []
    if not urls:
        report = {
            "url_count": 0,
            "ok_count": 0,
            "fail_count": 0,
            "results": [],
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print("No URLs cited.")
        return 0

    with ThreadPoolExecutor(max_workers=args.max_workers) as ex:
        futures = {ex.submit(check_url, u, args.timeout): u for u in urls}
        for fut in as_completed(futures):
            results.append(fut.result())

    ok = [r for r in results if r["ok"]]
    fail = [r for r in results if not r["ok"]]
    report = {
        "url_count": len(urls),
        "ok_count": len(ok),
        "fail_count": len(fail),
        "results": sorted(results, key=lambda r: (not r["ok"], r["url"])),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Citations checked: {len(urls)}  ok: {len(ok)}  failed: {len(fail)}")
    for r in fail[:10]:
        print(f"  FAIL  {r['url']}  ({r.get('error') or r.get('status')})")
    return 0 if not fail else 1


if __name__ == "__main__":
    sys.exit(main())
