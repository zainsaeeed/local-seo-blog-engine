"""Benchmark scoring runner.

Takes two article files (engine + vanilla), runs them through the same
scoring rubric, and produces a side-by-side comparison JSON the /benchmark
command turns into a markdown report.

Scoring categories:
    - AI-detection composite (lower = better) via ai_heuristic
    - Word count
    - Concrete-noun anchor density
    - Personal-voice ratio
    - Sentence-length distribution variance
    - Citation count and validity (via citation_check)
    - Flesch reading ease (via flesch_score)
    - SEO heuristic (10-category 100-point rubric, applied locally)

This script delegates to the other tools when possible and adds the SEO
heuristic locally. Final report is JSON; the /benchmark command renders the
markdown comparison from this JSON.

Usage:
    python tools/benchmark.py \\
        --engine output/<slug>/05_cleaned.md \\
        --vanilla benchmarks/<slug>/vanilla/draft.md \\
        --target-keyword "..." \\
        --output benchmarks/<slug>/scores.json
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def run_tool(script: str, args: list[str]) -> tuple[int, str]:
    cmd = [sys.executable, str(HERE / script), *args]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def score_seo(text: str, keyword: str) -> dict:
    """Local 10-category SEO heuristic. 0-10 per category."""
    scores: dict[str, int] = {}
    notes: dict[str, str] = {}
    lower = text.lower()
    keyword_lower = keyword.lower()

    # 1. Keyword targeting and placement
    title_match = re.search(r"^#\s*(.+)$", text, flags=re.MULTILINE)
    title = title_match.group(1) if title_match else ""
    s = 0
    if keyword_lower in title.lower():
        s += 4
    if keyword_lower in lower[:200]:
        s += 3
    occurrences = lower.count(keyword_lower)
    if 2 <= occurrences <= 8:
        s += 3
    elif occurrences > 8:
        s += 1  # over-stuffed
    scores["keyword_targeting"] = min(s, 10)
    notes["keyword_targeting"] = f"in title: {keyword_lower in title.lower()}, count: {occurrences}"

    # 2. Heading hierarchy
    h1_count = len(re.findall(r"^#\s+", text, flags=re.MULTILINE))
    h2_count = len(re.findall(r"^##\s+", text, flags=re.MULTILINE))
    h3_count = len(re.findall(r"^###\s+", text, flags=re.MULTILINE))
    s = 0
    if h1_count == 1:
        s += 3
    if h2_count >= 3:
        s += 4
    if h3_count >= 2:
        s += 3
    scores["heading_hierarchy"] = min(s, 10)
    notes["heading_hierarchy"] = f"h1={h1_count} h2={h2_count} h3={h3_count}"

    # 3. Content depth (word count)
    word_count = len(re.findall(r"\b\w+\b", text))
    if 800 <= word_count <= 2500:
        scores["content_depth"] = 10
    elif 600 <= word_count < 800 or 2500 < word_count <= 3500:
        scores["content_depth"] = 7
    elif word_count < 600:
        scores["content_depth"] = 3
    else:
        scores["content_depth"] = 5
    notes["content_depth"] = f"words={word_count}"

    # 4. Internal linking (count of [text](url) where url is relative or same-domain pattern)
    md_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text)
    internal = sum(1 for _, u in md_links if u.startswith("/") or u.startswith("#"))
    external = len(md_links) - internal
    s = 0
    if internal >= 3:
        s += 5
    elif internal >= 1:
        s += 2
    if external >= 2:
        s += 5
    elif external >= 1:
        s += 2
    scores["linking"] = min(s, 10)
    notes["linking"] = f"internal={internal} external={external}"

    # 5. FAQ presence
    has_faq = bool(re.search(r"##\s*FAQ|##\s*Frequently Asked", text, flags=re.IGNORECASE))
    scores["faq_presence"] = 10 if has_faq else 3
    notes["faq_presence"] = "yes" if has_faq else "no"

    # 6. Image references
    image_count = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", text))
    if image_count >= 3:
        scores["images"] = 10
    elif image_count >= 1:
        scores["images"] = 6
    else:
        scores["images"] = 2
    notes["images"] = f"images={image_count}"

    # 7. Concrete-noun anchors (date markers, prices, place names)
    anchors = (
        len(re.findall(r"\b\d{4}\b", text))  # years
        + len(re.findall(r"\$[\d,]+", text))  # prices
        + len(re.findall(r"\b\d+x\d+\b", text))  # unit sizes
    )
    if anchors >= 8:
        scores["concrete_anchors"] = 10
    elif anchors >= 4:
        scores["concrete_anchors"] = 7
    elif anchors >= 1:
        scores["concrete_anchors"] = 4
    else:
        scores["concrete_anchors"] = 1
    notes["concrete_anchors"] = f"anchors={anchors}"

    # 8. Author / E-E-A-T markers
    eeat_signals = (
        text.lower().count("years of")
        + text.lower().count("our facility")
        + text.lower().count("our manager")
        + text.lower().count("we ")
        + text.lower().count("our ")
    )
    if eeat_signals >= 12:
        scores["eeat_signals"] = 10
    elif eeat_signals >= 6:
        scores["eeat_signals"] = 7
    elif eeat_signals >= 2:
        scores["eeat_signals"] = 4
    else:
        scores["eeat_signals"] = 1
    notes["eeat_signals"] = f"signals={eeat_signals}"

    # 9. CTA (presence and specificity)
    has_cta = bool(re.search(r"\b(reserve|book|call|tour|visit|view\s+units|see\s+pricing)\b", text, re.IGNORECASE))
    has_generic_cta = bool(re.search(r"contact\s+us\s+today|learn\s+more\s+about\s+our", text, re.IGNORECASE))
    if has_cta and not has_generic_cta:
        scores["cta_quality"] = 10
    elif has_cta:
        scores["cta_quality"] = 5
    else:
        scores["cta_quality"] = 2
    notes["cta_quality"] = f"cta={has_cta} generic={has_generic_cta}"

    # 10. AI-template scaffolding penalty (inverse score)
    bad = sum(text.lower().count(p) for p in [
        "in conclusion",
        "to summarize",
        "in today's fast-paced",
        "without further ado",
        "let's dive in",
        "it is worth noting that",
    ])
    scores["scaffolding_avoidance"] = max(0, 10 - bad * 3)
    notes["scaffolding_avoidance"] = f"hits={bad}"

    total = sum(scores.values())
    return {
        "category_scores": scores,
        "category_notes": notes,
        "total_score": total,
    }


def benchmark_one(label: str, article_path: Path, out_dir: Path, keyword: str) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)

    text = article_path.read_text(encoding="utf-8")

    # ai_heuristic
    ai_out = out_dir / f"{label}_ai_heuristic.json"
    run_tool("ai_heuristic.py", ["--input", str(article_path), "--output", str(ai_out)])
    ai = load_json(ai_out) if ai_out.exists() else {}

    # flesch
    fl_out = out_dir / f"{label}_flesch.json"
    run_tool("flesch_score.py", ["--input", str(article_path), "--output", str(fl_out)])
    fl = load_json(fl_out) if fl_out.exists() else {}

    # citations
    cit_out = out_dir / f"{label}_citations.json"
    run_tool("citation_check.py", ["--input", str(article_path), "--output", str(cit_out)])
    cit = load_json(cit_out) if cit_out.exists() else {}

    # SEO
    seo = score_seo(text, keyword)

    word_count = len(re.findall(r"\b\w+\b", text))

    return {
        "label": label,
        "article_path": str(article_path),
        "word_count": word_count,
        "ai_heuristic": {
            "composite_score": ai.get("composite_score"),
            "tier1_hits": len(ai.get("tier1_hits", [])),
            "tier2_hits": len(ai.get("tier2_hits", [])),
            "tier3_hits": len(ai.get("tier3_hits", [])),
            "concrete_noun_density": ai.get("concrete_noun_density"),
            "personal_voice_ratio": ai.get("personal_voice_ratio"),
            "rule_checks_passed": sum(1 for v in (ai.get("rule_checks") or {}).values() if v),
            "rule_checks_total": len(ai.get("rule_checks") or {}),
        },
        "flesch": {
            "score": fl.get("flesch_reading_ease"),
            "interpretation": fl.get("interpretation"),
            "in_target_band": fl.get("in_target_band"),
        },
        "citations": {
            "url_count": cit.get("url_count"),
            "ok_count": cit.get("ok_count"),
            "fail_count": cit.get("fail_count"),
        },
        "seo": seo,
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine", required=True, type=Path)
    p.add_argument("--vanilla", required=True, type=Path)
    p.add_argument("--target-keyword", required=True)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()

    if not args.engine.exists() or not args.vanilla.exists():
        print("error: engine or vanilla path missing", file=sys.stderr)
        return 2

    out_dir = args.output.parent
    engine = benchmark_one("engine", args.engine, out_dir, args.target_keyword)
    vanilla = benchmark_one("vanilla", args.vanilla, out_dir, args.target_keyword)

    delta = {
        "ai_composite": (engine["ai_heuristic"]["composite_score"] or 0) - (vanilla["ai_heuristic"]["composite_score"] or 0),
        "seo_total": engine["seo"]["total_score"] - vanilla["seo"]["total_score"],
        "word_count": engine["word_count"] - vanilla["word_count"],
        "valid_citations": (engine["citations"]["ok_count"] or 0) - (vanilla["citations"]["ok_count"] or 0),
    }

    report = {
        "target_keyword": args.target_keyword,
        "engine": engine,
        "vanilla": vanilla,
        "delta": delta,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Benchmark complete.")
    print(f"  engine SEO: {engine['seo']['total_score']}/100   AI: {engine['ai_heuristic']['composite_score']}")
    print(f"  vanilla SEO: {vanilla['seo']['total_score']}/100   AI: {vanilla['ai_heuristic']['composite_score']}")
    print(f"  delta SEO: {delta['seo_total']}   delta AI: {delta['ai_composite']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
