# AI Detection Self-Test

This is the most important quality gate in the engine. The brand promise of this Project is content that does not look AI-generated. If a draft fails this test, the brand promise fails.

The self-test runs after draft generation and before any other quality gate. It uses 6 detection layers. Each layer flags issues; the writer regenerates failing sections, never patches them.

External validation: every output is also run through Originality.ai or Copyleaks before delivery. The self-test exists to catch failures before that external check, not in addition to it.

---

## Layer 1: Vocabulary blocklist enforcement

**What this checks:** zero Tier-1 banned words from `01_brand_voice/vocabulary_blocklist.md`.

**How:** scan the full draft for each word in the Tier-1 list (delve, navigate, robust, leverage, foster, embark, elevate, empower, unlock, harness, streamline, transform, revolutionize, comprehensive, holistic, paramount, intricate, myriad, ever-evolving, multifaceted, pivotal, seamless, cutting-edge, state-of-the-art, bespoke, curated, nuanced, meticulous, tapestry, realm, landscape, ecosystem, journey, synergy, paradigm, blueprint, plus all banned phrases).

**Pass criteria:** zero hits.

**Fail action:** identify each hit, rewrite the containing sentence with the replacement vocabulary in `01_brand_voice/vocabulary_preference_list.md`.

---

## Layer 2: Em dash check

**What this checks:** zero em dash characters (U+2014) anywhere in the draft, including meta title, meta description, alt text, captions, and schema text fields.

**How:** literal character search.

**Pass criteria:** zero hits.

**Fail action:** replace with hyphen, parentheses, comma, semicolon, or rewrite. The workspace hook also enforces this on file write, so failures here block delivery anyway.

---

## Layer 3: Sentence rhythm distribution check

**What this checks:** sentence length distribution matches the target in `01_brand_voice/sentence_rhythm_rules.md`.

**How:** tokenize the draft into sentences. Count words per sentence. Compute distribution.

**Pass criteria:**
- At least 20 percent of sentences are 3-8 words.
- 40-55 percent of sentences are 9-18 words.
- 15-25 percent of sentences are 19-30 words.
- At most 5 percent of sentences are 31+ words.
- For articles 800+ words, at least one single-sentence paragraph per 500 words.
- No two consecutive sentences within 3 words of each other (adjacent variance rule).

**Fail action:**
- If too many mid-length sentences, break some into short jabs and merge others into long sweeps.
- If too few short sentences, identify mid-length sentences that contain a single bold claim and split them.
- If too few long sentences, find places where two short sentences could be joined to add cadence.
- If adjacent variance fails, rewrite the offending pair.

---

## Layer 4: Tier-3 structural anti-pattern detection

**What this checks:** the draft does not contain the recurring AI structural patterns from `01_brand_voice/vocabulary_blocklist.md`.

Specific checks:
- **The "X is more than just Y" formula.** Search for the literal pattern.
- **Tricolons of synonyms.** Search for three comma-separated adjectives or nouns where the items mean approximately the same thing. Specifically flag "[adj], [adj], and [adj]" where all three are positive descriptors.
- **Symmetric paragraphs.** Identify sections where every paragraph is 3-4 sentences with similar lengths.
- **Setup-payoff filler.** Search for "But here's the thing", "Here's the kicker", "Here's where it gets interesting".
- **Empty transition openers.** Count paragraphs starting with "Furthermore", "Moreover", "Additionally", "However" (the last is allowed when load-bearing). If more than 2 such openers, flag.
- **Hedge stacking.** Search for "may potentially", "could possibly", "might possibly", "can sometimes", "in some cases". If more than 1 in 500 words, flag.
- **Bullet reflex.** If more than 30 percent of the article body is in bullet form, flag for re-prosing.
- **Empty intro sentences.** First sentence of any H2 should not be "When considering [topic]..." or "There are several [things] to keep in mind." Flag and rewrite.

**Pass criteria:** zero confirmed hits across all checks.

**Fail action:** rewrite the failing passage with the principles in `vocabulary_blocklist.md` Tier-3 section.

---

## Layer 5: Concrete-noun density check

**What this checks:** the article hits at least one concrete-noun anchor per 100 words.

A concrete-noun anchor is one of:
- A specific street, neighborhood, or named landmark.
- A specific number (size, price, distance, hour, percentage, year).
- A named brand, person, or organization.
- A specific piece of technology, equipment, or operational detail.
- A direct quote from a customer review or operator interview.

**How:** scan each 100-word chunk of the body. For each chunk, identify whether at least one concrete-noun anchor is present.

**Pass criteria:** at least 80 percent of 100-word chunks contain at least one anchor.

**Fail action:** identify the anchor-less chunks and inject specific detail from `04_client_profile/` or `02_niche_self_storage/`. If no specific detail is available for the topic at hand, the topic itself is too abstract; reconsider the article's premise.

---

## Layer 6: Read-aloud and "AI vibes" review

**What this checks:** the article passes a subjective experienced-human review.

**How:** read the first 200 words and the last 200 words aloud at conversational pace. Then read 1-2 random paragraphs from the body.

Ask:
- Does it flow?
- Does it sound like a person speaking, or an essay being recited?
- Are there places where the rhythm goes flat?
- Are there places where the writer's "voice" disappears into generic prose?
- Would a 15-year self-storage operator believe this was written by another operator?

**Pass criteria:** all four read-alouds feel like human writing.

**Fail action:** identify the specific passage where the voice dropped. Rewrite that passage with stronger rhythm variation, more concrete specifics, and an Experience marker if available.

---

## Layer 7: External AI detection (optional, run before delivery)

**What this checks:** the article scores below 5 percent AI on Originality.ai or below the equivalent threshold on Copyleaks.

**How:** paste the full article into Originality.ai (or whichever detector is the client's standard).

**Pass criteria:** below 5 percent AI classification, or below the threshold the client requires.

**Fail action:**
- If 5-15 percent: the issue is usually rhythm or vocabulary. Re-run Layers 3 and 4. The most common Layer 7 failure is concentrated in 1-2 paragraphs that read AI-flat. Find and rewrite those.
- If 15-30 percent: the article has structural AI patterns. Re-run Layer 4 and pay close attention to symmetric paragraphs and bullet overuse. Rewrite multiple sections.
- If above 30 percent: the article was generated without enough specific source material. Return to the brief and inject Experience markers and concrete data before regenerating.

---

## How the gate runs in the pipeline

Per `07_generation_workflow/pipeline_steps.md`:

1. Draft generated.
2. Layer 1 (vocabulary blocklist) runs first. If any hits, fix before proceeding.
3. Layer 2 (em dash) runs. If hits, fix.
4. Layer 3 (rhythm distribution) runs. If hits, rewrite failing passages.
5. Layer 4 (structural anti-patterns) runs. If hits, rewrite.
6. Layer 5 (concrete-noun density) runs. If hits, inject specifics.
7. Layer 6 (read-aloud) runs. If issues, rewrite the failing passage.
8. After all internal layers pass, Layer 7 (external detection) runs.

If Layer 7 fails after all internal layers pass, the issue is either:
- A new AI tell that has not been added to the blocklist (add it).
- An overly templatized passage that does not match the templates in this engine (rewrite).
- A genuine miss in the rhythm distribution that the tokenizer missed (manual rewrite).

---

## Logging

Every quality gate run logs:
- Article ID.
- Date.
- Pass/fail per layer.
- For failures: the specific passages that failed and the rewrites applied.

This log feeds the quarterly maintenance: new tells get added to the blocklist, recurring failures inform the templates, and the engine improves over time.

---

## What this gate does not catch

The AI detection self-test does not catch:
- Factual errors (handled by `fact_check_protocol.md`).
- Missing E-E-A-T markers (handled by `eeat_self_assessment.md`).
- SEO scoring issues (handled by `seo_scoring_self_audit.md`).
- Voice mismatch with the operator (handled by `client_voice_fingerprint.md` review).

Each gate has a single job. This gate's job is detecting AI fingerprints. It does it ruthlessly and gives no benefit of the doubt.
