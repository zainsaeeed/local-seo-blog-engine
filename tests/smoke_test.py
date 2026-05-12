"""Smoke tests.

Run with: python -m pytest tests/ -v
Or directly: python tests/smoke_test.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def test_imports():
    from tools import (  # noqa: F401
        ai_heuristic,
        benchmark,
        citation_check,
        flesch_score,
        review_pull,
        schema_validate,
        serp_fetch,
        web_fetch_clean,
    )


def test_ai_heuristic_catches_bad_text():
    from tools.ai_heuristic import analyze
    bad = (
        "When it comes to storage, our comprehensive solutions are paramount. "
        "Self-storage is more than just a place to put your stuff. "
        "In today's fast-paced world, let's dive into our cutting-edge facilities."
    )
    r = analyze(bad)
    assert r.composite_score > 8, f"bad text composite was {r.composite_score}"
    assert len(r.tier1_hits) >= 3, f"only {len(r.tier1_hits)} tier1 hits"
    assert len(r.tier3_hits) >= 1


def test_ai_heuristic_passes_clean_text():
    from tools.ai_heuristic import analyze
    clean = (
        "We opened in 2011. The first year was rough - 180 units, mostly empty, no website. "
        "Today our 380-unit site on College Station Rd serves Five Points, Eastside, and Five Forks; "
        "the office still feels small. "
        "Manager Jane handles 287 active tenants every month and runs the SBOA insurance offering, "
        "the ACH rolloff exceptions, and the lien-stage emails that go out at days 5, 14, and 30. "
        "Climate control runs 55-85F as the spec written in the rental agreement, not as a marketing word. "
        "Last year we saw a 12% bump in May from University of Athens move-out, "
        "and a 7% bump in early September from the August leases that roll month-to-month. "
        "We don't run a truck. We don't sell boxes at a markup. "
        "What we do is take the call when a tenant's storage shed leaks at 11pm in July, "
        "drive over with a tarp, and figure out the conversation about damage in the morning. "
        "That is a 14-year-old habit and the reason 287 reviews average 4.8."
    )
    r = analyze(clean)
    # Clean operator-voice text with varied rhythm should score below 30
    assert r.composite_score < 30, f"clean text scored {r.composite_score}"


def test_schema_validate_passes_good():
    from tools.schema_validate import validate
    good = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": "Test",
        "datePublished": "2026-05-10",
        "author": {"@type": "Person", "name": "A"},
        "publisher": {
            "@context": "https://schema.org",
            "@type": "SelfStorage",
            "name": "Test",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "1",
                "addressLocality": "X",
                "addressCountry": "US",
            },
        },
    }
    r = validate(good)
    assert r["status"] == "PASS", f"good schema failed: {r['findings']}"


def test_schema_validate_fails_bad():
    from tools.schema_validate import validate
    bad = {"@type": "Article", "datePublished": "May 10, 2026"}
    r = validate(bad)
    assert r["status"] == "FAIL"
    assert r["error_count"] > 0


def test_flesch_score():
    from tools.flesch_score import flesch
    text = "The quick brown fox jumps over the lazy dog. Self-storage facilities provide rental space."
    r = flesch(text)
    assert r["flesch_reading_ease"] is not None
    assert 0 <= r["flesch_reading_ease"] <= 100


def test_citation_extract():
    from tools.citation_check import extract_urls
    text = "See [SSA](https://www.selfstorage.org/) and <https://example.com>."
    urls = extract_urls(text)
    assert "https://www.selfstorage.org/" in urls
    assert "https://example.com" in urls


def test_seo_scorer_runs():
    from tools.benchmark import score_seo
    text = "# 10x10 Storage Units\n\nA quick guide to 10x10 storage units in Athens.\n\n## Sizes\n\n5x5 and 5x10."
    r = score_seo(text, "10x10 storage units")
    assert "category_scores" in r
    assert 0 <= r["total_score"] <= 100


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    failed = []
    for t in tests:
        try:
            t()
            print(f"  OK   {t.__name__}")
        except AssertionError as e:
            print(f"  FAIL {t.__name__}: {e}")
            failed.append(t.__name__)
        except Exception as e:  # noqa: BLE001
            print(f"  ERR  {t.__name__}: {type(e).__name__}: {e}")
            failed.append(t.__name__)
    print(f"\n{len(tests) - len(failed)}/{len(tests)} tests passed")
    sys.exit(1 if failed else 0)
