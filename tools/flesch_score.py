"""Flesch reading ease scoring for the article body.

Flesch reading ease ranges 0-100, higher = easier to read.
Target bands by intent:
    Transactional / local: 60-75
    Informational: 55-70
    Comparison: 55-70
    Regulatory / legal: 50-65 (legal precision lowers ease)

Usage:
    python tools/flesch_score.py --input article.md --output readability.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


VOWELS = "aeiouy"


def count_syllables(word: str) -> int:
    """Approximate syllable count for English words."""
    word = word.lower()
    word = re.sub(r"[^a-z]", "", word)
    if not word:
        return 0
    syl_count = 0
    prev_vowel = False
    for ch in word:
        is_vowel = ch in VOWELS
        if is_vowel and not prev_vowel:
            syl_count += 1
        prev_vowel = is_vowel
    # Silent E adjustment
    if word.endswith("e") and syl_count > 1:
        syl_count -= 1
    return max(syl_count, 1)


def strip_markdown(text: str) -> str:
    """Strip markdown structure that should not count toward readability."""
    # Remove code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    # Remove inline code
    text = re.sub(r"`[^`]+`", "", text)
    # Remove image refs
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    # Replace links with their text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove headings markers but keep heading text
    text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)
    # Remove tables (rough)
    text = re.sub(r"\|.*\|", "", text)
    text = re.sub(r"^-+\s*$", "", text, flags=re.MULTILINE)
    # Remove horizontal rules
    text = re.sub(r"^-{3,}$", "", text, flags=re.MULTILINE)
    # Remove list markers
    text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*\d+\.\s+", "", text, flags=re.MULTILINE)
    return text


def split_sentences(text: str) -> list[str]:
    raw = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in raw if s.strip()]


def flesch(text: str) -> dict:
    clean = strip_markdown(text)
    sentences = split_sentences(clean)
    words = re.findall(r"\b[A-Za-z']+\b", clean)
    if not sentences or not words:
        return {
            "flesch_reading_ease": None,
            "words": len(words),
            "sentences": len(sentences),
            "avg_sentence_length": 0.0,
            "avg_syllables_per_word": 0.0,
            "interpretation": "no measurable text",
        }
    syllables = sum(count_syllables(w) for w in words)
    avg_sl = len(words) / len(sentences)
    avg_syl = syllables / len(words)
    score = 206.835 - 1.015 * avg_sl - 84.6 * avg_syl
    return {
        "flesch_reading_ease": round(score, 2),
        "words": len(words),
        "sentences": len(sentences),
        "avg_sentence_length": round(avg_sl, 2),
        "avg_syllables_per_word": round(avg_syl, 2),
        "interpretation": interpret(score),
    }


def interpret(score: float) -> str:
    if score >= 90:
        return "very easy (5th grade)"
    if score >= 80:
        return "easy (6th grade)"
    if score >= 70:
        return "fairly easy (7th grade)"
    if score >= 60:
        return "plain English (8th-9th grade)"
    if score >= 50:
        return "fairly difficult (10th-12th grade)"
    if score >= 30:
        return "difficult (college)"
    return "very difficult (college graduate)"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--target-min", type=float, default=55.0)
    p.add_argument("--target-max", type=float, default=70.0)
    args = p.parse_args()

    if not args.input.exists():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 2

    text = args.input.read_text(encoding="utf-8")
    result = flesch(text)
    score = result["flesch_reading_ease"]
    in_band = (
        score is not None
        and args.target_min <= score <= args.target_max
    )
    result["target_band"] = [args.target_min, args.target_max]
    result["in_target_band"] = in_band

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    verdict = "PASS" if in_band else "REVIEW"
    print(f"Flesch reading ease: {score} ({result['interpretation']})  [{verdict}]")
    return 0 if in_band else 1


if __name__ == "__main__":
    sys.exit(main())
