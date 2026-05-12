# SEO Scoring Self-Audit

This gate scores the draft on the technical SEO factors that determine ranking. Run after the AI detection gate and the E-E-A-T gate, before delivery.

External validation: every output should also be checked against Surfer SEO, Clearscope, or Frase before publication. The self-audit catches the issues those tools would flag, faster.

---

## Scoring rubric (10 categories, 100-point total)

### 1. Keyword targeting (10 points)

| Check | Points |
|-------|--------|
| Primary keyword in H1 (natural placement) | 2 |
| Primary keyword in first 100 words | 2 |
| Primary keyword in meta title | 2 |
| Primary keyword in meta description | 2 |
| Primary keyword in URL slug | 1 |
| Primary keyword in at least one H2 | 1 |

Pass threshold: 8 of 10.

### 2. Keyword density and variation (10 points)

| Check | Points |
|-------|--------|
| Primary keyword density 0.5 to 2 percent | 3 |
| Secondary keywords (3-5) each appear at least twice | 3 |
| Semantic variations and synonyms used | 2 |
| No keyword stuffing (no keyword density above 3 percent) | 2 |

Pass threshold: 7 of 10.

### 3. Heading structure (10 points)

| Check | Points |
|-------|--------|
| One and only one H1 | 2 |
| Linear hierarchy (no H3 without H2 parent) | 2 |
| 5-8 H2 headers in a 1500-word article | 2 |
| Mixed length distribution (3-12 word range, varied) | 2 |
| At least 1-2 question-style H2s for AI Overview | 2 |

Pass threshold: 8 of 10.

### 4. Internal linking (10 points)

| Check | Points |
|-------|--------|
| 3-6 internal links to blog content | 3 |
| 1-2 conversion path links (service or facility) | 2 |
| All anchor texts descriptive (no "click here") | 2 |
| Hub link to pillar present | 2 |
| At least 2 sibling links from same cluster | 1 |

Pass threshold: 8 of 10.

### 5. External linking (5 points)

| Check | Points |
|-------|--------|
| 1-2 external links to authoritative sources | 2 |
| External links open in new tab | 1 |
| External anchor text uses source name | 1 |
| All external sources are primary or peer-grade (not SEO-content) | 1 |

Pass threshold: 4 of 5.

### 6. Word count and depth (10 points)

| Check | Points |
|-------|--------|
| Word count meets template target | 3 |
| All H2 sections fall within their target word ranges | 3 |
| No section is under-developed (less than 100 words) | 2 |
| No section is over-stretched (more than 25 percent over target) | 2 |

Pass threshold: 8 of 10.

### 7. Schema markup (10 points)

| Check | Points |
|-------|--------|
| Article schema present and complete | 3 |
| Person schema present and linked | 2 |
| Organization schema present and linked | 2 |
| BreadcrumbList schema present | 1 |
| FAQPage schema if FAQ block present | 1 |
| HowTo schema if procedural content | 1 |

Pass threshold: 8 of 10. Schema validation passes Google Rich Results Test.

### 8. Meta and URL (10 points)

| Check | Points |
|-------|--------|
| Meta title 50-60 chars | 2 |
| Meta description 140-160 chars | 2 |
| URL slug 3-6 words, lowercase, hyphenated | 2 |
| Meta title has counterintuitive or specific hook | 2 |
| Meta description has number or specific claim | 2 |

Pass threshold: 8 of 10.

### 9. Image and alt text (10 points)

| Check | Points |
|-------|--------|
| Hero image brief specified | 2 |
| 3-5 in-body image briefs | 2 |
| All alt text under 120 chars | 2 |
| All alt text describes content (not "image of") | 2 |
| File names follow naming convention | 2 |

Pass threshold: 8 of 10.

### 10. Readability and structure (15 points)

| Check | Points |
|-------|--------|
| Flesch reading ease score 55-70 | 3 |
| Sentence length distribution matches rhythm rules | 3 |
| Paragraph length variation matches rhythm rules | 2 |
| At least 3 single-sentence paragraphs in 1500-word article | 2 |
| First sentence is 4-12 words | 2 |
| No "in conclusion" or generic closer | 2 |
| Bullets used only when items genuinely parallel | 1 |

Pass threshold: 12 of 15.

---

## Total score and pass threshold

| Score | Verdict |
|-------|---------|
| 90-100 | Excellent. Deliver. |
| 80-89 | Good. Review the failed checks; deliver if no critical fails. |
| 70-79 | Marginal. Identify the lowest-scoring categories; rewrite those sections; rerun. |
| Below 70 | Fail. Article is not ready. Major rewrite required. |

A "critical fail" overrides the score: even at 95, if any of these fail, do not deliver:
- Schema validation fails Google Rich Results Test.
- Word count is under 80 percent of template target.
- No internal links to pillar.
- Meta title over 65 chars (will truncate).
- More than one H1.

---

## Surfer / Clearscope alignment

If the client uses Surfer SEO or Clearscope:
- Run the draft through the tool.
- Aim for content score 80+ (Surfer) or A grade (Clearscope).
- The tool will flag missing semantic terms (NLP terms that competitors use). Add the missing terms organically where they fit; do not stuff.

If the tool's score is below 80:
- The most common cause is missing semantic terms. Add them in naturally.
- The second most common cause is insufficient depth on a sub-topic. Expand that section.
- The third most common cause is keyword density issues. Adjust.

---

## SERP simulator check

Before final delivery:
- Run the meta title and meta description through a SERP simulator (Mangools, Ahrefs, etc.).
- Verify visual length and rendering on desktop and mobile.
- If the title truncates mid-thought, rewrite.
- If the description's payoff is past the truncation point, rewrite.

---

## Self-audit execution

For each of the 10 categories:
1. Score the draft against the checks.
2. Note any sub-100 scores.
3. If the total is below 80 or any critical fail is hit, identify the lowest-scoring categories.
4. Rewrite or fix the failing items.
5. Re-score.

The audit's output is a one-line verdict: "Deliver" or "Rewrite [specific section]."

---

## Logging and learning

Each audit logs:
- Article ID.
- Category scores.
- Total score.
- Critical fails (if any).
- Time to deliverable.

Quarterly review: which categories most often score below threshold? Where is the engine systematically weak? Update guidance files upstream to fix the root cause.

---

## What this audit does not catch

- AI detection (handled by `ai_detection_self_test.md`).
- E-E-A-T (handled by `eeat_self_assessment.md`).
- Factual accuracy (handled by `fact_check_protocol.md`).
- Voice match (handled by tone calibration against `client_voice_fingerprint.md`).

This audit's job is technical SEO scoring. It does it ruthlessly.
