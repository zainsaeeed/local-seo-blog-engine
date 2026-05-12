# Heading Hierarchy Templates

Headings are part of the rhythm, the SEO signal, and the reader's navigation. They are also one of the easiest places for AI-generated content to leak its origin. These templates govern heading construction across all blog output.

---

## Universal rules

1. **One H1 per page.** Always. Matches the article title. Contains the primary keyword once, naturally.
2. **H2 hierarchy linear.** No H3 without a parent H2. No H4 without a parent H3. Skipping levels breaks accessibility and confuses search engines.
3. **Headers tell the story.** Read all the H2s top to bottom; they should form a coherent argument or sequence.
4. **No generic headers.** No "Introduction", "Overview", "Conclusion", "Summary", "Final Thoughts", "Wrapping Up", "In Closing".
5. **Vary lengths.** Mix 3-word and 7-word headers. Avoid monotony.
6. **Vary structures.** Avoid 5 consecutive "How to do X" headers. Mix question headers, declarative headers, and imperative headers.
7. **Concrete nouns over abstract.** "5x10 vs 10x10: which fits a one-bedroom" beats "Choosing the right unit size".
8. **Question headers earn their place.** Use them when the H2 directly addresses a real reader question (often pulled from People Also Ask). Do not use rhetorical question headers as filler.

---

## Length distribution target per article

For a 1500-word article with 6-8 H2s:

| Length | Count |
|--------|-------|
| 3-4 words | 1-2 |
| 5-7 words | 3-4 |
| 8-12 words | 1-2 |
| 13+ words | 0-1 (rare, only when load-bearing) |

A consistent 5-7 word header pattern reads as AI-generated. Mix it up.

---

## Header style families

### Family 1: Declarative

States a fact, claim, or argument. Strong for INFO and pillar content.

Examples:
- "Climate control matters for five things, not everything"
- "Most renters overshoot unit size by one tier"
- "The hidden cost of 24-hour access"
- "Why drive-up units cost more in Texas"

### Family 2: Imperative

Tells the reader to do something. Strong for HowTo and operational content.

Examples:
- "Measure your largest item first"
- "Pack vertical, not horizontal"
- "Test the gate code before you load"
- "Reserve before you finalize the move date"

### Family 3: Question

Mirrors a real reader question, often from People Also Ask. Strong for FAQ-flavored articles and AI Overview citation eligibility.

Examples:
- "How big is a 10x10 storage unit really?"
- "Does climate control matter for clothes?"
- "What happens if you miss a payment?"
- "Can you live in a storage unit?"

### Family 4: Comparative

Sets up a comparison directly. Strong for COMM and EVAL content.

Examples:
- "Drive-up vs climate-controlled: real cost over a year"
- "Self-storage vs PODS for a one-month move"
- "Outdoor RV parking vs covered: when each wins"

### Family 5: List-promising

Tells the reader exactly what they will get. Use sparingly; AI overuses these.

Examples:
- "Five mistakes that void your tenant insurance"
- "Three sizes that fit 90 percent of moves"
- "The four documents you need at move-in"

### Family 6: Narrative

Uses a customer story or scenario as a header. High Experience-marker payoff. Use sparingly (1-2 per article max).

Examples:
- "What happened in unit 117 last August"
- "The renter who paid for climate control she did not need"
- "How a lien sale gets triggered"

---

## Per-intent template starts

### Profile A: INFO / pure educational

Outline shape:

- H1: [Topic] [framing or angle]
- H2: What [topic] actually is (Family 1: declarative)
- H2: When you need [topic] (Family 1: declarative)
- H2: When you do not need [topic] (Family 1: declarative; trust signal)
- H2: How to decide if [topic] fits your situation (Family 5: list-promising)
- H2: [Question reader actually asks] (Family 3: question)
- H2: FAQ (literal header for the FAQ block)

### Profile B: INFO / comparison

Outline shape:

- H1: [Option A] vs [Option B]: [angle]
- H2: The short answer (Family 1: declarative)
- H2: How [Option A] works (Family 1)
- H2: How [Option B] works (Family 1)
- H2: When [Option A] wins (Family 1)
- H2: When [Option B] wins (Family 1)
- H2: Side-by-side cost over [timeframe] (Family 4: comparative)
- H2: FAQ

### Profile C: INFO / local

Outline shape:

- H1: [Topic] in [City]: [angle]
- H2: What is unique about storage in [City] (Family 1: local-specific)
- H2: [Specific local renter pattern] (Family 1: local Experience marker)
- H2: How to choose a facility in [City] (Family 5: imperative)
- H2: Real prices in [City] right now (Family 4: comparative)
- H2: FAQ

### Profile D: INFO / operational HowTo

Outline shape:

- H1: How to [task] [angle]
- H2: What you need before you start (Family 5: list)
- H2: Step 1 (Family 2: imperative)
- H2: Step 2 (Family 2: imperative)
- H2: Step 3 (Family 2: imperative)
- H2: [Common mistake to avoid] (Family 1: declarative)
- H2: FAQ

---

## H3 patterns

H3s break up long H2 sections. Use them when an H2 section runs over 250 words and contains genuinely separate sub-points. Otherwise use bold inline (`**text**`) for emphasis without adding heading hierarchy.

**Bad H3 use:** every paragraph in an H2 gets its own H3. Reader sees a fragmented page.

**Good H3 use:** an H2 titled "How climate control works at our facility" has H3s for "Temperature range", "Humidity target", and "What we monitor monthly" because each is genuinely separate.

---

## Question headers and AI Overview eligibility

If targeting AI Overview citation, the article should include 3-5 question-style H2s that match queries the AI Overview is likely to answer. Pull these from:

1. The "People Also Ask" box for the target keyword.
2. Reddit and Quora questions in self-storage subreddits.
3. The client's actual customer email or chat archives (if available).
4. The storage-vertical Q&A archives on SpareFoot and Storage.com.

Each question H2 is followed by a 50-150 word direct answer in the first paragraph beneath it. AI Overviews preferentially cite the first 1-3 sentences after a matching question header.

---

## Anti-patterns to flag

If a draft's headers include any of these, regenerate the headers:

- All headers same length (within 2 words of each other).
- All headers same family (e.g., 6 question headers in a row).
- Generic "Introduction" / "Conclusion" headers.
- Header that contains banned vocabulary words.
- Header that is a sentence fragment with no informational payload (e.g., "About Climate Control" - what about it?).
- Header that pre-summarizes what the section will say without committing to a claim.

---

## Header self-test

Before finalizing the article:
1. Read all H2s top to bottom in 30 seconds. Do they tell the article's argument?
2. Count the length distribution. Does it match the table at the top?
3. Identify each header's style family. Are 3+ families represented?
4. Are there at least 1-2 question-style H2s for AI Overview eligibility?
5. Are there zero generic placeholders?

If any check fails, rewrite the failing headers. Do not patch.
