"""Live SERP fetcher.

Pulls Google search results via SerpAPI (preferred) or DataForSEO (fallback).
Returns a structured JSON the serp-researcher agent can parse.

Provider selection (in order):
    1. --provider flag, if set
    2. SERPAPI_KEY env var present -> serpapi
    3. DATAFORSEO_LOGIN + DATAFORSEO_PASSWORD env vars present -> dataforseo
    4. Error.

Usage:
    python tools/serp_fetch.py --query "climate-controlled storage athens ga" \\
        --output output/<slug>/serp_raw.json [--gl us] [--hl en] [--num 10]

Output JSON structure (provider-normalized):
    {
        "query": str,
        "fetched_at": str (ISO 8601),
        "provider": "serpapi" | "dataforseo",
        "engine": "google",
        "location": str,
        "organic_results": [
            {"position": int, "title": str, "url": str, "domain": str, "snippet": str}
        ],
        "local_pack": [...],
        "people_also_ask": [{"question": str, "snippet": str}],
        "featured_snippet": {...} | null,
        "ai_overview": {...} | null,
        "knowledge_graph": {...} | null,
    }
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse


def domain_of(url: str) -> str:
    try:
        return urlparse(url).netloc.lower()
    except Exception:  # noqa: BLE001
        return ""


def fetch_serpapi(query: str, gl: str, hl: str, num: int, location: str | None) -> dict:
    api_key = os.environ.get("SERPAPI_KEY")
    if not api_key:
        raise RuntimeError("SERPAPI_KEY env var not set")
    params = {
        "engine": "google",
        "q": query,
        "gl": gl,
        "hl": hl,
        "num": num,
        "api_key": api_key,
    }
    if location:
        params["location"] = location
    url = "https://serpapi.com/search.json?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "ss-blog-engine-serp/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    return _normalize_serpapi(raw, query)


def _normalize_serpapi(raw: dict, query: str) -> dict:
    organic = []
    for r in raw.get("organic_results", []) or []:
        organic.append({
            "position": r.get("position"),
            "title": r.get("title"),
            "url": r.get("link"),
            "domain": domain_of(r.get("link", "")),
            "snippet": r.get("snippet"),
        })
    local_pack = []
    lp = raw.get("local_results", {}) or {}
    for p in lp.get("places", []) if isinstance(lp, dict) else []:
        local_pack.append({
            "title": p.get("title"),
            "address": p.get("address"),
            "rating": p.get("rating"),
            "reviews": p.get("reviews"),
        })
    paas = []
    for q in raw.get("related_questions", []) or []:
        paas.append({"question": q.get("question"), "snippet": q.get("snippet")})
    fs = raw.get("answer_box")
    aio = raw.get("ai_overview")
    kg = raw.get("knowledge_graph")
    return {
        "query": query,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "provider": "serpapi",
        "engine": "google",
        "location": (raw.get("search_parameters", {}) or {}).get("location_used"),
        "organic_results": organic,
        "local_pack": local_pack,
        "people_also_ask": paas,
        "featured_snippet": fs,
        "ai_overview": aio,
        "knowledge_graph": kg,
    }


def fetch_dataforseo(query: str, gl: str, hl: str, num: int, location: str | None) -> dict:
    login = os.environ.get("DATAFORSEO_LOGIN")
    password = os.environ.get("DATAFORSEO_PASSWORD")
    if not (login and password):
        raise RuntimeError("DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD env vars not set")

    import base64
    auth = base64.b64encode(f"{login}:{password}".encode()).decode()
    body = json.dumps([{
        "language_code": hl,
        "location_name": location or "United States",
        "keyword": query,
        "depth": num,
    }]).encode("utf-8")
    req = urllib.request.Request(
        "https://api.dataforseo.com/v3/serp/google/organic/live/advanced",
        data=body,
        headers={
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    return _normalize_dataforseo(raw, query)


def _normalize_dataforseo(raw: dict, query: str) -> dict:
    tasks = raw.get("tasks", []) or []
    if not tasks:
        return {"query": query, "provider": "dataforseo", "error": "no tasks returned"}
    items = (tasks[0].get("result", []) or [{}])[0].get("items", [])
    organic = []
    paas = []
    fs = None
    local_pack = []
    for item in items:
        t = item.get("type")
        if t == "organic":
            organic.append({
                "position": item.get("rank_absolute"),
                "title": item.get("title"),
                "url": item.get("url"),
                "domain": item.get("domain") or domain_of(item.get("url", "")),
                "snippet": item.get("description"),
            })
        elif t == "people_also_ask_element":
            paas.append({
                "question": item.get("title"),
                "snippet": (item.get("expanded_element", [{}]) or [{}])[0].get("description"),
            })
        elif t == "featured_snippet":
            fs = {
                "title": item.get("title"),
                "url": item.get("url"),
                "description": item.get("description"),
            }
        elif t == "local_pack":
            for p in item.get("items", []) or []:
                local_pack.append({
                    "title": p.get("title"),
                    "rating": p.get("rating", {}).get("value") if isinstance(p.get("rating"), dict) else None,
                    "reviews": p.get("rating", {}).get("votes_count") if isinstance(p.get("rating"), dict) else None,
                })
    return {
        "query": query,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "provider": "dataforseo",
        "engine": "google",
        "location": tasks[0].get("data", {}).get("location_name"),
        "organic_results": organic,
        "local_pack": local_pack,
        "people_also_ask": paas,
        "featured_snippet": fs,
        "ai_overview": None,  # DataForSEO has separate endpoints for AIO
        "knowledge_graph": None,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--query", required=True)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--gl", default="us", help="Country (default: us)")
    p.add_argument("--hl", default="en", help="Language (default: en)")
    p.add_argument("--num", type=int, default=10)
    p.add_argument("--location", default=None, help="City-level location for SerpAPI/DataForSEO")
    p.add_argument("--provider", choices=("serpapi", "dataforseo"), default=None)
    args = p.parse_args()

    provider = args.provider
    if provider is None:
        if os.environ.get("SERPAPI_KEY"):
            provider = "serpapi"
        elif os.environ.get("DATAFORSEO_LOGIN") and os.environ.get("DATAFORSEO_PASSWORD"):
            provider = "dataforseo"
        else:
            print(
                "error: no SERP provider credentials found. Set SERPAPI_KEY or DATAFORSEO_LOGIN/PASSWORD.",
                file=sys.stderr,
            )
            return 2

    try:
        if provider == "serpapi":
            data = fetch_serpapi(args.query, args.gl, args.hl, args.num, args.location)
        else:
            data = fetch_dataforseo(args.query, args.gl, args.hl, args.num, args.location)
    except Exception as e:  # noqa: BLE001
        print(f"error: {provider} fetch failed: {e}", file=sys.stderr)
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"SERP fetched ({provider}): {len(data.get('organic_results', []))} organic, "
          f"{len(data.get('people_also_ask', []))} PAA, "
          f"local_pack={len(data.get('local_pack', []) or [])}, "
          f"AI Overview={'yes' if data.get('ai_overview') else 'no'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
