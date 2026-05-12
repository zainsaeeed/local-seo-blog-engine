# Search Intent Taxonomy for Self-Storage

Every blog post serves exactly one primary search intent. Mismatched intent is the single most common reason a well-written piece fails to rank. This taxonomy covers the intent layers we encounter in self-storage SERPs and the structural template that wins each one.

---

## The four-layer intent classification

For each target keyword, classify across all four layers:

### Layer 1: Goal type

| Code | Type | Example query | Default content type |
|------|------|---------------|----------------------|
| INFO | Informational | "what size storage unit for a 1 bedroom apartment" | Long-form blog or guide |
| COMM | Commercial investigation | "best self storage in plano" | Comparison or local roundup |
| TRAN | Transactional | "rent storage unit plano" | Service or location page |
| NAV | Navigational | "extra space storage login" | Brand or product page |

### Layer 2: Local-pack triggering

| Code | Triggers local pack? | Implication for blog |
|------|---------------------|----------------------|
| LP-Y | Yes (queries with "near me", "[city]", or local proximity signals) | Blog must include local relevance signals; will rarely outrank facility pages directly |
| LP-N | No (broad informational queries) | Blog can rank organically without competing with map pack |

### Layer 3: AI Overview triggering

Per Local Falcon's 2025 whitepaper, AI Overviews trigger on 58% of informational queries vs only 10% of navigational. For self-storage:

| Code | Triggers AI Overview? | Implication |
|------|----------------------|-------------|
| AIO-Y | High likelihood (informational, comparative, "how to" queries) | Blog must include schema, FAQ, list-of-Xs structure to be cited |
| AIO-M | Medium likelihood (commercial investigation queries) | Blog should include comparable structures but rank for traditional results too |
| AIO-N | Low likelihood (transactional, navigational, hyperlocal) | Optimize traditional only |

### Layer 4: Reader stage

Where in the decision journey is the reader?

| Code | Stage | Reader state |
|------|-------|--------------|
| AWARE | Aware of problem, not solution | Just realized they might need storage |
| EVAL | Evaluating options | Comparing facilities, sizes, prices |
| DECIDE | Ready to decide | Sizing, contract details, last questions |
| USE | Already a customer | Operational questions while renting |

---

## Combined intent profiles and the templates that match

### Profile A: INFO / LP-N / AIO-Y / AWARE
"Pure educational content for someone learning about self-storage."

**Examples:**
- "do i need climate controlled storage"
- "how does self storage work"
- "is self storage worth it"

**Template:**
- 1500-2500 words.
- Definition or framing in first 200 words.
- A clear "do you need this" decision block (with honest "no" cases).
- A list of subscenarios with specific guidance.
- An FAQ section with 5-8 People-Also-Ask-style questions.
- Internal links: 2-3 to related INFO pieces, 1 to a relevant TRAN page (rental flow) at end of article only.
- Schema: Article + FAQPage.

**Voice posture:** teacher, not seller. The reader is learning. The article earns credibility for later transactional decisions.

### Profile B: INFO / LP-N / AIO-Y / EVAL
"Educational with comparative angle, reader is shopping."

**Examples:**
- "climate controlled vs drive up storage"
- "what size storage unit do i need for a 2 bedroom apartment"
- "self storage vs portable storage container"

**Template:**
- 1200-2000 words.
- Direct comparison structure (table early in article).
- Detailed criteria-by-criteria comparison.
- "Pick X if Y; pick Z if W" decision logic block.
- 4-6 question FAQ.
- Internal links: 2 to alternative-comparison INFO pieces, 1-2 to TRAN pages.
- Schema: Article + FAQPage + (if comparison) ComparisonChart-equivalent table.

**Voice posture:** experienced advisor. The reader is comparing options. The article should not push one option blindly; it should help the reader pick correctly.

### Profile C: INFO / LP-Y / AIO-Y / EVAL
"Educational with local angle, reader is shopping in a specific city."

**Examples:**
- "best self storage in [city] for college students"
- "rv storage near [city]"
- "cheap storage near [neighborhood]"

**Template:**
- 1500-2200 words.
- Local context block in first 300 words (real local reference: streets, neighborhoods, market dynamics).
- Specific local sizing or pricing data if available.
- Comparison or roundup structure (3-7 options including the operator's facility).
- Specific operator differentiator block.
- Schema: Article + FAQPage + LocalBusiness reference.

**Voice posture:** local expert who happens to operate in this market. The article cannot read as a self-promotion; the operator's facility appears as one option in a fair landscape.

### Profile D: INFO / LP-N / AIO-Y / USE
"Operational content for current customers."

**Examples:**
- "how to organize a 10x10 storage unit"
- "how to pack a moving truck for storage"
- "how to winterize an rv at a storage unit"

**Template:**
- 1200-1800 words.
- Step-by-step or checklist structure.
- Practical specifics (tools needed, time required, common mistakes).
- Photos or diagrams in image briefs.
- Schema: Article + HowTo + FAQPage.

**Voice posture:** competent operator giving practical advice. Reader is in the work, not shopping.

### Profile E: COMM / LP-Y / AIO-M / EVAL
"Local commercial investigation."

**Examples:**
- "best self storage in [city]"
- "[city] self storage with rv"
- "top rated storage facilities [city]"

**Template:**
- This is roundup territory. Blogs ranking here usually do not win against directory sites (SpareFoot, Storage.com).
- 1800-2500 words if attempted.
- 5-10 facilities listed (including operator's).
- Specific data per facility (rates, amenities, hours).
- Operator's facility positioned with a fair angle, not a sales pitch.
- Schema: Article + ItemList.

**Voice posture:** independent local guide. If the operator's facility looks like a paid placement, the article fails.

**Practical note:** for most operators, this profile is a low-priority blog target. The location page and SpareFoot listing are doing the work. Blog content here is supplementary.

### Profile F: TRAN / LP-Y / AIO-N / DECIDE
"Local transactional intent. Customer ready to rent."

**Examples:**
- "rent storage unit [city]"
- "storage units [city] [neighborhood]"
- "self storage [city] near [landmark]"

**This is NOT a blog target.** This is a location/facility page or a service-area page. Blog content does not serve this intent. If the keyword targeting puts a blog here, the brief is wrong.

### Profile G: TRAN / LP-N / AIO-Y / EVAL
"Tool or calculator queries."

**Examples:**
- "storage unit size calculator"
- "moving cost calculator"
- "how long can i store [item]"

**Template:**
- This is **calculator content**, often a static tool with surrounding contextual blog wrapping it.
- 800-1200 words of context + a working calculator.
- Schema: Article + (custom).
- Often the highest passive-link earner in the entire content portfolio.

**Voice posture:** practical, tool-focused, minimal copy.

---

## How to classify a brief

When a brief comes in, run the intent classification checklist:

1. **Read the keyword aloud.** What is the reader actually trying to do?
2. **Search the keyword in Google.** What does the SERP look like?
   - Map pack present? → LP-Y
   - AI Overview present? → AIO-Y
   - SERP dominated by listicles? → COMM
   - SERP dominated by service pages? → TRAN
   - SERP dominated by long guides? → INFO
3. **Match the closest profile (A through G).**
4. **Apply the matching template from `05_topic_engineering/outline_templates_per_intent.md`.**
5. **If the profile is F (transactional local), the brief is misclassified. Send back for re-scoping.**

---

## Intent mismatches to watch for

These are the recurring errors in self-storage content:

- **Writing a long INFO blog when the keyword is TRAN.** Reader wants a rental flow, not a 2000-word essay. Outcome: high bounce, no conversion, poor rank.
- **Writing a generic INFO when the keyword is LP-Y.** Reader wants local relevance; the article is generic. Outcome: zero rank against location pages.
- **Writing a guide when the keyword is COMM.** Reader wants comparison; the article preaches. Outcome: scroll-out, listicles win.
- **Stuffing a transactional CTA into a USE article.** Reader is already a customer; the upsell at the bottom feels off-key.

The intent classification is gate one. Get this wrong and the rest of the system cannot rescue the article.

## Self-storage SERP feature watch list

For any target keyword, before writing, check the SERP for:

- Local pack (3-pack of facilities). Implies LP-Y.
- Knowledge panel for the operator. Implies the brand has authority.
- AI Overview. Implies AIO-Y; structure must accommodate citation.
- "People also ask" box. Pull these questions into the article's FAQ.
- Featured snippet. Identify the format (paragraph, list, table) and design the article to win it on a different angle if direct competition is impractical.
- Image carousel. Implies image briefs are critical.
- Video carousel. Implies a YouTube companion or schema-Video might be needed.
- News carousel. Rare for storage.

The SERP itself is the first knowledge file. The article is engineered for the SERP that exists, not the SERP we wish existed.
