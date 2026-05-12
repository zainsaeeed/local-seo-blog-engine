"""Pull Google reviews via SerpAPI Local.

Used by the client-onboard command to seed the existing_review_corpus section
of clients/<slug>.yaml. Saves raw reviews for later structuring.

Requires SERPAPI_KEY env var.

Usage:
    python tools/review_pull.py --place-id <gbp-place-id> --output reviews.json [--max 100]

Output JSON structure:
    {
        "place_id": str,
        "fetched_at": str,
        "name": str,
        "rating": float,
        "reviews_count": int,
        "reviews": [
            {
                "author": str (first name + last initial),
                "rating": int,
                "date": str,
                "text": str,
                "operator_response": str | null,
            }
        ]
    }

Note: SerpAPI returns Google's display data which already typically truncates
last names. We additionally sanitize phone numbers, email addresses, and full
street addresses from the review text before saving.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


PHONE_REGEX = re.compile(r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b")
EMAIL_REGEX = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
ADDRESS_REGEX = re.compile(r"\b\d+\s+[A-Z][a-z]+\s+(Street|St|Road|Rd|Avenue|Ave|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way|Court|Ct|Place|Pl)\b")


def sanitize(text: str) -> str:
    if not text:
        return text
    text = PHONE_REGEX.sub("[phone]", text)
    text = EMAIL_REGEX.sub("[email]", text)
    text = ADDRESS_REGEX.sub("[address]", text)
    return text


def sanitize_author(name: str) -> str:
    parts = (name or "").split()
    if len(parts) <= 1:
        return name or "Anonymous"
    return f"{parts[0]} {parts[-1][0]}."


def fetch_reviews(place_id: str, max_count: int) -> dict:
    api_key = os.environ.get("SERPAPI_KEY")
    if not api_key:
        raise RuntimeError("SERPAPI_KEY env var not set")

    all_reviews: list[dict] = []
    name = None
    rating = None
    reviews_count = None
    next_token = None

    while len(all_reviews) < max_count:
        params = {
            "engine": "google_maps_reviews",
            "place_id": place_id,
            "api_key": api_key,
            "hl": "en",
        }
        if next_token:
            params["next_page_token"] = next_token
        url = "https://serpapi.com/search.json?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": "ss-blog-engine-reviews/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = json.loads(resp.read().decode("utf-8"))

        if name is None:
            place = raw.get("place_info") or {}
            name = place.get("title")
            rating = place.get("rating")
            reviews_count = place.get("reviews")

        page_reviews = raw.get("reviews", []) or []
        if not page_reviews:
            break

        for r in page_reviews:
            all_reviews.append({
                "author": sanitize_author(r.get("user", {}).get("name") if isinstance(r.get("user"), dict) else r.get("user")),
                "rating": r.get("rating"),
                "date": r.get("date") or r.get("iso_date"),
                "text": sanitize(r.get("snippet") or r.get("review") or r.get("description", "")),
                "operator_response": sanitize(r.get("response", {}).get("snippet")) if isinstance(r.get("response"), dict) else None,
            })
            if len(all_reviews) >= max_count:
                break

        next_token = (raw.get("serpapi_pagination") or {}).get("next_page_token")
        if not next_token:
            break

    return {
        "place_id": place_id,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "name": name,
        "rating": rating,
        "reviews_count": reviews_count,
        "captured_count": len(all_reviews),
        "reviews": all_reviews,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--place-id", required=True)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--max", type=int, default=100)
    args = p.parse_args()

    try:
        data = fetch_reviews(args.place_id, args.max)
    except Exception as e:  # noqa: BLE001
        print(f"error: {e}", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Reviews captured: {data['captured_count']}/{args.max}  ({data.get('name')})  rating={data.get('rating')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
