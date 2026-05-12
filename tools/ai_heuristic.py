"""Local AI-tells detector.

Runs the heuristic checks the engine cares about and returns a JSON report
that the ai-detector agent reads. Catches the obvious LLM tells before
Originality.ai is called, which saves money and time.

Usage:
    python tools/ai_heuristic.py --input <article.md> --output <report.json>

Output JSON structure:
    {
        "composite_score": float (0-100, lower is better; <8 passes),
        "tier1_hits": [{"phrase": str, "line": int, "context": str}, ...],
        "tier2_hits": [...],
        "tier3_hits": [{"pattern": str, "line": int, "context": str}, ...],
        "rhythm_score": float (0-100; lower is better, more uniform = worse),
        "concrete_noun_density": float (0-1; fraction of 100w windows with >=1),
        "personal_voice_ratio": float (0-1; we/our/I/manager vs corporate-voice),
        "rule_checks": {rule_1: bool, ..., rule_8: bool}
    }
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path


# ---------------------------------------------------------------------------
# Vocabulary lists (keep in sync with knowledge/01_brand_voice/vocabulary_blocklist.md)
# ---------------------------------------------------------------------------

TIER1_WORDS = [
    # Verbs (metaphorical use only; many of these have legitimate literal uses
    # so we additionally check phrase context where indicated)
    "delve", "delves", "delving",
    "leverage", "leverages", "leveraging",
    "embark", "embarks", "embarking",
    "unleash", "unleashes", "unleashing",
    "revolutionize", "revolutionizes", "revolutionizing",
    # Adjectives
    "robust", "comprehensive", "holistic", "paramount", "intricate",
    "myriad", "multifaceted", "pivotal", "cutting-edge", "state-of-the-art",
    "bespoke", "curated",
    # Nouns and metaphors
    "tapestry", "synergy", "paradigm",
]

TIER1_PHRASES = [
    "in today's fast-paced world",
    "in today's digital age",
    "in today's competitive market",
    "in the realm of",
    "at the forefront of",
    "on the cutting edge",
    "when it comes to",
    "in conclusion",
    "to summarize",
    "it's important to note that",
    "it is worth noting that",
    "it should be noted that",
    "without further ado",
    "let's dive in",
    "let's dive into",
    "let's explore",
    "the importance of",
    "the rise of",
    "in this day and age",
    "a game-changer",
    "game-changing",
    "the perfect blend of",
    "perfectly balanced",
    # Generic local-business AI tells (vertical-agnostic)
    "whether you're a homeowner or a business owner",
    "from small businesses to growing families",
    "your one-stop solution",
    "solutions tailored to your needs",
    "we've got you covered",
    "stress-free experience",
    "premium service",
    "top-of-the-line",
    "where convenience meets",
    "your trusted partner",
    "your trusted choice",
]

# Niche-specific tells loaded at runtime via --niche-blocklist flag (see CLI)
NICHE_PHRASES: list[str] = []

TIER2_WORDS = [
    "ensure", "utilize", "comprise", "subsequently",
    "numerous", "various", "significant", "substantial",
    "plethora", "copious",
]

TIER3_PATTERNS = [
    # "X is more than just Y"
    (r"\b(\w+\s+){0,3}is\s+more\s+than\s+just\b", "more-than-just formula"),
    # Tricolons of obvious synonyms
    (r"\breliable,?\s+trustworthy,?\s+and\s+dependable\b", "synonym tricolon"),
    (r"\bexpert,?\s+knowledgeable,?\s+and\s+experienced\b", "synonym tricolon"),
    (r"\baffordable,?\s+budget-friendly,?\s+and\s+cost-effective\b", "synonym tricolon"),
    # Setup-payoff filler
    (r"\bbut\s+here's\s+the\s+thing\b", "setup-payoff filler"),
    (r"\bhere's\s+the\s+kicker\b", "setup-payoff filler"),
    # Empty intros
    (r"\bwhen\s+considering\s+\w+,?\s+there\s+are\s+several\s+factors\b", "empty intro"),
    # Hedge stack
    (r"\bmay\s+potentially\s+help\s+to\b", "hedge stack"),
    (r"\bcould\s+possibly\s+be\s+considered\b", "hedge stack"),
    # Em dash
    (r"—", "em dash"),
]

PERSONAL_VOICE_TOKENS = re.compile(
    r"\b(we|our|us|i|my|me|the\s+manager|our\s+facility|our\s+team|our\s+staff)\b",
    re.IGNORECASE,
)
CORPORATE_VOICE_TOKENS = re.compile(
    r"\b(providers\s+in\s+this\s+space|the\s+industry|facilities\s+like|operators\s+nationwide|"
    r"customers\s+today|consumers\s+today|businesses\s+like\s+ours|professionals\s+in\s+this\s+field)\b",
    re.IGNORECASE,
)

# Concrete-noun cues. These are markers that some kind of named entity is
# present in the window. Real concrete-noun detection requires NER, but for
# the heuristic gate we approximate via these anchor patterns.
CONCRETE_NOUN_CUES = re.compile(
    r"("
    r"\b\d{1,4}\b"  # any number; price, year, count
    r"|\b[A-Z][a-z]+\s+[A-Z][a-z]+\b"  # Title Case bigrams (place / brand names)
    r"|\b\d+x\d+\b"  # unit sizes
    r"|\b\d+%\b"  # percentages
    r"|\$[\d,]+\b"  # dollar amounts
    r"|\b\d{4}\b"  # years
    r")"
)


# ---------------------------------------------------------------------------
# Report dataclass
# ---------------------------------------------------------------------------

@dataclass
class Hit:
    phrase: str
    line: int
    context: str


@dataclass
class Report:
    composite_score: float = 0.0
    tier1_hits: list[Hit] = field(default_factory=list)
    tier2_hits: list[Hit] = field(default_factory=list)
    tier3_hits: list[Hit] = field(default_factory=list)
    rhythm_score: float = 0.0
    concrete_noun_density: float = 0.0
    personal_voice_ratio: float = 0.0
    sentence_length_distribution: dict[str, int] = field(default_factory=dict)
    rule_checks: dict[str, bool] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["tier1_hits"] = [asdict(h) for h in self.tier1_hits]
        d["tier2_hits"] = [asdict(h) for h in self.tier2_hits]
        d["tier3_hits"] = [asdict(h) for h in self.tier3_hits]
        return d


# ---------------------------------------------------------------------------
# Detection logic
# ---------------------------------------------------------------------------

def split_sentences(text: str) -> list[str]:
    # Naive but adequate: split on .?! followed by whitespace.
    raw = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in raw if s.strip()]


def length_bucket(words: int) -> str:
    if words <= 12:
        return "short"
    if words <= 20:
        return "medium"
    if words <= 30:
        return "long"
    return "very_long"


def find_word_hits(words_lookup: list[str], lines: list[str]) -> list[Hit]:
    hits: list[Hit] = []
    word_pattern = re.compile(
        r"\b(" + "|".join(re.escape(w) for w in words_lookup) + r")\b",
        re.IGNORECASE,
    )
    for i, line in enumerate(lines, start=1):
        for m in word_pattern.finditer(line):
            ctx_start = max(0, m.start() - 30)
            ctx_end = min(len(line), m.end() + 30)
            hits.append(
                Hit(phrase=m.group(0), line=i, context=line[ctx_start:ctx_end])
            )
    return hits


def find_phrase_hits(phrases: list[str], lines: list[str]) -> list[Hit]:
    hits: list[Hit] = []
    for i, line in enumerate(lines, start=1):
        lower = line.lower()
        for p in phrases:
            idx = lower.find(p)
            if idx >= 0:
                ctx_start = max(0, idx - 20)
                ctx_end = min(len(line), idx + len(p) + 20)
                hits.append(
                    Hit(phrase=p, line=i, context=line[ctx_start:ctx_end])
                )
    return hits


def find_pattern_hits(patterns: list[tuple[str, str]], lines: list[str]) -> list[Hit]:
    hits: list[Hit] = []
    compiled = [(re.compile(p, re.IGNORECASE), label) for p, label in patterns]
    for i, line in enumerate(lines, start=1):
        for rx, label in compiled:
            m = rx.search(line)
            if m:
                ctx_start = max(0, m.start() - 20)
                ctx_end = min(len(line), m.end() + 20)
                hits.append(
                    Hit(phrase=label, line=i, context=line[ctx_start:ctx_end])
                )
    return hits


def compute_rhythm_score(text: str) -> tuple[float, dict[str, int]]:
    sentences = split_sentences(text)
    if not sentences:
        return 0.0, {"short": 0, "medium": 0, "long": 0, "very_long": 0}
    counts = {"short": 0, "medium": 0, "long": 0, "very_long": 0}
    for s in sentences:
        words = len(s.split())
        counts[length_bucket(words)] += 1
    # rhythm score: 0 = highly varied (good), 100 = uniform (bad)
    total = len(sentences)
    fractions = [counts[k] / total for k in counts]
    # Standard deviation across buckets; 0 means perfectly uniform across buckets
    # (which we'd actually want), but uniformity within ONE bucket is bad.
    # So measure max-fraction: if 70%+ of sentences are in one bucket, that's bad.
    max_frac = max(fractions)
    rhythm = max(0.0, (max_frac - 0.4) * 200)  # >40% in one bucket = penalty
    rhythm = min(rhythm, 100.0)
    return rhythm, counts


def compute_concrete_density(text: str) -> float:
    words = text.split()
    if len(words) < 100:
        return 1.0
    windows = 0
    hits = 0
    for start in range(0, len(words) - 100, 50):  # 50-word stride
        window = " ".join(words[start:start + 100])
        if CONCRETE_NOUN_CUES.search(window):
            hits += 1
        windows += 1
    return hits / max(windows, 1)


def compute_personal_voice(text: str) -> float:
    personal = len(PERSONAL_VOICE_TOKENS.findall(text))
    corporate = len(CORPORATE_VOICE_TOKENS.findall(text))
    total = personal + corporate
    if total == 0:
        return 0.5  # neutral if neither pattern fires
    return personal / total


def check_rule_1(text: str) -> bool:
    """First 80 words contain at least 2 concrete-noun cues."""
    first_words = " ".join(text.split()[:80])
    matches = CONCRETE_NOUN_CUES.findall(first_words)
    return len(matches) >= 2


def check_rule_8(text: str) -> bool:
    """No AI-template scaffolding."""
    scaffolding = [
        "in conclusion",
        "to summarize",
        "without further ado",
        "let's dive in",
        "let's dive into",
        "in today's fast-paced world",
        "it is worth noting that",
        "it is important to note",
    ]
    lower = text.lower()
    return not any(s in lower for s in scaffolding)


def composite_score(
    tier1_count: int,
    tier2_count: int,
    tier3_count: int,
    rhythm: float,
    concrete_density: float,
    personal_ratio: float,
    rule_failures: int,
) -> float:
    # 0-100 scale, lower is better. <8 is the pass threshold.
    score = 0.0
    score += tier1_count * 4.0  # each banned phrase = 4 points
    score += tier2_count * 1.5
    score += tier3_count * 3.0
    score += rhythm * 0.25  # uniformity penalty
    score += max(0, (0.8 - concrete_density)) * 30.0  # below 80% density = penalty
    score += max(0, (0.6 - personal_ratio)) * 20.0  # below 60% personal voice = penalty
    score += rule_failures * 5.0
    return min(score, 100.0)


def analyze(text: str) -> Report:
    lines = text.splitlines()

    tier1_word_hits = find_word_hits(TIER1_WORDS, lines)
    tier1_phrase_hits = find_phrase_hits(TIER1_PHRASES, lines)
    tier1 = tier1_word_hits + tier1_phrase_hits

    tier2 = find_word_hits(TIER2_WORDS, lines)

    tier3 = find_pattern_hits(TIER3_PATTERNS, lines)

    rhythm, dist = compute_rhythm_score(text)
    concrete = compute_concrete_density(text)
    personal = compute_personal_voice(text)

    rules = {
        "rule_1_lead_specificity": check_rule_1(text),
        "rule_2_rhythm": rhythm < 60.0,
        "rule_3_paragraph_variation": True,  # full check requires paragraph splitter; deferred
        "rule_4_concrete_density": concrete >= 0.8,
        "rule_5_personal_voice": personal >= 0.6,
        "rule_6_no_hedge_stack": all("hedge" not in h.phrase for h in tier3),
        "rule_7_no_generic_cta": True,  # heuristic check below
        "rule_8_no_ai_scaffolding": check_rule_8(text),
    }

    # Generic CTA closing detection
    last_para = text.strip().split("\n\n")[-1].lower() if "\n\n" in text else text.lower()
    if any(p in last_para for p in ["contact us today", "reach out today", "learn more about our"]):
        rules["rule_7_no_generic_cta"] = False

    rule_failures = sum(1 for v in rules.values() if not v)

    composite = composite_score(
        len(tier1), len(tier2), len(tier3),
        rhythm, concrete, personal, rule_failures,
    )

    return Report(
        composite_score=round(composite, 2),
        tier1_hits=tier1,
        tier2_hits=tier2,
        tier3_hits=tier3,
        rhythm_score=round(rhythm, 2),
        concrete_noun_density=round(concrete, 3),
        personal_voice_ratio=round(personal, 3),
        sentence_length_distribution=dist,
        rule_checks=rules,
    )


def load_niche_blocklist(path: Path) -> list[str]:
    """Load an additional, niche-specific phrase blocklist from a text file.

    The file should be plain-text, one phrase per line. Lines starting with #
    are comments. Empty lines are ignored.
    """
    if not path.exists():
        return []
    phrases = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        phrases.append(line.lower())
    return phrases


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument(
        "--niche-blocklist",
        type=Path,
        default=None,
        help="Optional path to a niche-specific phrase blocklist (txt, one phrase per line). "
             "Typical: knowledge/niche/<niche>/vocabulary_additions.txt",
    )
    args = p.parse_args()

    if not args.input.exists():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 2

    # Load niche-specific phrases on top of the generic tier-1 list
    if args.niche_blocklist:
        global TIER1_PHRASES
        niche_phrases = load_niche_blocklist(args.niche_blocklist)
        TIER1_PHRASES = TIER1_PHRASES + niche_phrases

    text = args.input.read_text(encoding="utf-8")
    report = analyze(text)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report.to_dict(), indent=2), encoding="utf-8")

    # Console summary
    pass_threshold = 8.0
    verdict = "PASS" if report.composite_score < pass_threshold else "FAIL"
    print(f"AI heuristic verdict: {verdict}  (composite={report.composite_score})")
    print(f"  tier1 hits: {len(report.tier1_hits)}")
    print(f"  tier2 hits: {len(report.tier2_hits)}")
    print(f"  tier3 hits: {len(report.tier3_hits)}")
    print(f"  rhythm:    {report.rhythm_score}")
    print(f"  concrete:  {report.concrete_noun_density}")
    print(f"  personal:  {report.personal_voice_ratio}")
    failed_rules = [k for k, v in report.rule_checks.items() if not v]
    if failed_rules:
        print(f"  failed rules: {failed_rules}")

    return 0 if report.composite_score < pass_threshold else 1


if __name__ == "__main__":
    sys.exit(main())
