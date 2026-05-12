# Self-Storage SERP Intelligence

The patterns that actually win in self-storage SERPs. Reverse-engineered from REIT pages (Public Storage, Extra Space, CubeSmart, U-Haul Storage), aggregator dominance (StorageCafe, SpareFoot, Neighbor), and the top 3 organic + local-pack positions across representative US markets.

This file is the **single most load-bearing reference** for the outline-drafter. Read it before drafting an outline. The patterns below are not aspirational; they are what the algorithm currently rewards.

---

## What Google actually shows on self-storage queries

Self-storage queries cluster into 5 SERP archetypes. Each one has a different layout, a different content shape, and a different place to win.

### Archetype 1: `[size] storage units near me` / `storage units in [city]`

**Always present:**
- Local Pack (3 listings, map). Triggered by GBP signals + proximity + reviews.
- Below the pack: 2-3 organic from REIT (Extra Space, Public Storage, CubeSmart) or aggregator (StorageCafe, SpareFoot, Neighbor).
- Below that: independent operator pages mixed with city-specific aggregator pages.

**Often present:**
- Pricing comparison tables (Google sometimes pulls this directly into an OneBox).
- "People also ask" with 4 questions, almost always: "How much does a 10x10 unit cost?", "What's the cheapest storage near me?", "How big is a 10x10 storage unit?", "Does climate-controlled storage cost more?"

**Rarely present:**
- Featured snippet (because the query is transactional, not informational).
- Knowledge panel (unless searching a brand name).

**Winning page shape:**
- H1: `[Size] Storage Units in [City], [State]` or `Storage Units Near [Neighborhood]`.
- Above the fold: price grid with 3-5 unit sizes, availability indicator, "Reserve" CTA.
- Body: short paragraphs. Unit comparison table. Climate-controlled vs drive-up explainer (3-4 sentences each). Facility features (security, hours, gate access). Neighborhood-specific paragraph (employers, residential density, why people store here).
- Schema: `SelfStorage` LocalBusiness + `Product` per unit + `FAQPage` with 4-6 Q&As + `BreadcrumbList`.
- Word count: 600-1200. Anything above 1500 underperforms (transactional intent does not reward depth).

### Archetype 2: `[neighborhood/city] [storage type]` long-tail

Examples: `climate-controlled storage Athens GA`, `5x5 storage units Dallas`, `RV storage Plano TX`.

**Always present:**
- Local Pack (often 3-pack, sometimes 2-pack on tight markets).
- 4-6 organic results below the pack.
- Aggregators usually own positions 1-3 organic (StorageCafe, SpareFoot dominate).

**Often present:**
- "People also ask" focused on the qualifier (e.g., for "climate-controlled": "What does climate-controlled mean?", "Is climate-controlled worth it?").
- Image pack (especially for unit-size queries; users want visual scale).

**Winning page shape:**
- H1 contains the long-tail exactly.
- Hero: facility photo + price for the qualifier.
- Body: explain the qualifier first (why climate-controlled, why this size, why this neighborhood), then prove the operator owns it (units count, features, photos, certifications).
- Schema: `SelfStorage` + `Product` for the specific unit type + `FAQPage` answering the PAA questions.
- Word count: 800-1500. Longer than the head term because the qualifier needs explanation.

### Archetype 3: `how to [storage task]` / `what size storage unit do I need` / informational

Examples: `how to pack a storage unit`, `how to choose a storage facility`, `what size storage unit for 1 bedroom apartment`.

**Always present:**
- Featured snippet (paragraph or list type).
- 8-10 organic results, no local pack.
- "People also ask" with 6-8 questions.
- Aggregators (Move.org, Apartment Therapy, Bob Vila, Neighbor blog) dominate top 5.

**Often present:**
- Video carousel (especially for "how to pack").
- Infographic image pack.
- AI Overview / Generative answer block at the top (becoming standard 2026).

**Winning page shape:**
- H1: matches the query intent exactly. "How to pack a storage unit (the 9 rules pros follow)".
- First 60-80 words: direct answer (snippet bait). Numbered or short paragraph. Specific.
- Body: walks through the steps with photos. Includes a "What goes wrong if you skip this step" callout. Real failure modes from review corpus.
- Schema: `Article` + `HowTo` (if step-based) + `FAQPage` for the PAA questions.
- Word count: 1500-2500. Depth wins on informational. Compete with Bob Vila and Move.org by being more specific (not longer).
- Internal link target: send the reader from the article to the operator's "Reserve a unit" or "Find a unit" tool by the third H2.

### Archetype 4: `[brand] storage [city]` / branded

Examples: `Public Storage Dallas`, `Extra Space Storage near me`, `CubeSmart Phoenix`.

**Always present:**
- The brand's GBP knowledge panel (if branded query is searched by the user).
- Local Pack pulling that brand's facilities.
- Brand's homepage / city page in position 1.
- Critic reviews, AggregateRating sometimes pulled directly.

**Why this matters for a non-REIT operator:**
- Independent operators do NOT compete here directly.
- Independent operators compete on the "alternatives" angle: `Public Storage alternatives [city]`, `cheaper than Public Storage [city]`, `Public Storage vs [local brand]`.
- These long-tails are low-volume but high-intent (the searcher is shopping comparison).

**Winning page shape for the alternative angle:**
- H1: `Alternatives to [Brand] in [City]` or `Why [Local Brand] vs [REIT Brand]`.
- Body: honest comparison table (price, unit sizes, features, location count). Don't trash the REIT; demonstrate concrete differentiation.
- Schema: `Article` + `ComparisonTable` (custom).
- Word count: 1000-1500.

### Archetype 5: regulatory / legal / lien-related

Examples: `storage unit auction laws`, `storage unit lien sale process`, `what happens if I don't pay my storage unit`.

**Always present:**
- Featured snippet (often pulled from SecureSpace, SpareFoot, or a legal aggregator).
- Government / state code links in top 5.
- 5-8 organic, no local pack.
- AI Overview increasingly common.

**Why this matters:**
- These queries have low commercial volume but enormous E-E-A-T signal value.
- An operator that ranks for the regulatory query in their state demonstrates Authority and Trust.
- Internal links from these articles to facility pages funnel high-trust readers down the funnel.

**Winning page shape:**
- H1: contains the state name and the legal query exactly. "Self-Storage Lien Sale Laws in [State]: What Operators and Tenants Need to Know."
- First 80 words: direct legal answer with state code citation.
- Body: process timeline (default day, notice day, ad day, sale day), tenant rights, operator obligations, FAQs.
- Schema: `Article` + `FAQPage` + `LegalCode` reference (custom Person/Organization with `knowsAbout`).
- Word count: 1500-3000. Long because legal precision matters.
- Disclaimer at bottom: "Not legal advice. Consult a self-storage attorney."

---

## REIT page patterns to model on (and to differentiate from)

### Public Storage facility page pattern
- Top: location name, address, hours, "Rent or Reserve" CTA.
- Mid: unit availability grid with live pricing (PMS-fed).
- Bottom: short feature list (security, climate-controlled, drive-up, etc.).
- Almost no editorial content. The page is a transactional UI, not an article.
- Schema: full `SelfStorage` + `MakesOffer` for each unit type with `priceRange`.
- Length: under 600 words on the facility page.

**Differentiation angle for an independent:**
- More editorial depth (founder story, neighborhood context, real review quotes).
- Specific local proof (named streets, employers, why this location).
- A blog cluster connected to the facility page that REITs don't bother to write.

### Extra Space Storage facility page pattern
- More polished than Public Storage. Includes a "Why choose Extra Space?" block.
- "Storage near me" widget with map.
- Facility photos: 8-15 high-quality images.
- Reviews block pulling from Trustpilot or Google.
- Schema: full `SelfStorage` + `Review` + `AggregateRating`.
- Length: 800-1200 words.

**Differentiation angle:**
- Extra Space's national tone is corporate. Independents win with specific local voice.
- Their photos are stock-quality; an independent with real, on-site, well-lit photos wins on visual proof.

### CubeSmart facility page pattern
- Heavy emphasis on size guide and "Find your size" tool.
- Strong internal link mesh between size pages and facility pages.
- "Storage tips" blog cluster present, average quality (350-600 word posts).

**Differentiation angle:**
- CubeSmart's blog cluster is thin. An operator producing 1500-2500 word vertical-specific posts (with real operator experience markers) outranks them on informational queries.

### U-Haul Storage page pattern
- Tied to the U-Haul rental ecosystem (truck + storage cross-sell).
- Pages are oriented around "moving + storage" combined.
- Heavy on "free month" promotions in copy.
- Local reviews are sparse compared to REITs.

**Differentiation angle:**
- U-Haul's strength is national truck distribution; if an operator is local-only, they cannot compete on convenience but can compete on local trust, reviews, and operator-presence.

---

## Aggregator dominance and what to do about it

StorageCafe (Yardi-owned), SpareFoot, and Neighbor consistently take 2-4 organic positions on most US self-storage queries. They feed Google fresh inventory data, ratings, and pricing across thousands of facilities.

**Cannot beat them on:**
- Inventory breadth.
- Cross-city aggregation.
- Domain authority.

**Can beat them on:**
- Specific neighborhood depth (their pages are templated and shallow on local context).
- Real operator voice (their pages are corporate-templated).
- Real customer language (their reviews are aggregated; an operator's site has the unfiltered version).
- Topical clusters around legal / how-to / qualifier-specific queries.

**Tactic:** the operator's facility page should be the deepest, most specific page on that exact neighborhood + facility. Aggregators win on breadth; operators win on depth.

**Tactic:** the operator should be listed on these aggregators (citation play) but treat them as feeders, not competitors.

---

## SERP features to engineer for

### Local Pack (highest priority)
**What triggers it:** GBP completeness, proximity, primary category accuracy (Self-Storage Facility), recent reviews, photos uploaded in last 30 days.

**Content engineering for the page that backs it:** title tag matches the query, NAP exact-match, embedded map, schema with `geo` and `address` precise, hours specified per day.

### Featured snippet (informational queries)
**What triggers it:** direct, scannable answer in the first 60-80 words. Often a list or short paragraph.

**Content engineering:** lead with the answer, not setup. If the query is a "what is" question, define it cleanly in one sentence. If a "how to" question, give the steps in a numbered list before any prose.

### People Also Ask (PAA)
**What triggers entries:** the answer to the PAA question is on the page in a clean Q-A format with the question as an H2 or H3.

**Content engineering:** include a `FAQPage` schema covering 4-8 PAAs that surface for the target query. Match the question wording exactly.

### AI Overview / Generative answer (becoming dominant 2026)
**What triggers citation:** the page is the cleanest, most factually precise answer, with date markers, source citations, and entity-rich language. Google's generative model favors pages that look like trustworthy primary sources.

**Content engineering:** date the article (publication + last-updated). Cite primary sources inline (SSA, IBISWorld, Yardi Matrix, state codes). Use entity-rich language (named brands, named places, named regulations). Avoid generic prose; favor specific facts.

### Image pack (size queries, climate-controlled queries)
**What triggers inclusion:** images with descriptive alt text, file names matching the query, dimensions and EXIF intact, image schema.

**Content engineering:** every image must have alt text containing the unit size or facility feature. File names: `10x10-climate-controlled-storage-unit-[city].jpg`, not `IMG_1234.jpg`.

### Video carousel (how-to queries)
**What triggers inclusion:** YouTube videos hosted by the operator's brand, embedded on the page, with `VideoObject` schema.

**Content engineering:** for top how-to articles (how to pack, how to choose, how to move), produce a 2-3 minute companion video and embed.

---

## Word count benchmarks by intent (real, not aspirational)

| Intent | Average top-3 word count | Practical target |
|--------|--------------------------|------------------|
| Transactional (rent / reserve) | 600-1000 | 800 |
| Comparison (X vs Y, alternatives to X) | 1000-1500 | 1200 |
| Informational head-term (how to pack) | 1500-2500 | 2000 |
| Informational long-tail (how to pack a storage unit for a year) | 1200-1800 | 1500 |
| Legal / regulatory | 1500-3000 | 2200 |
| Local + qualifier (climate-controlled storage Athens GA) | 800-1500 | 1200 |
| Persona-specific (storage for college students Athens GA) | 1200-2000 | 1500 |

Going longer than these benchmarks is a tax, not an advantage. Google's 2024-2026 helpful-content updates explicitly penalize bloat.

---

## SERP refresh cadence

These patterns shift. The serp-researcher agent in the engine pulls live SERP data per brief, but as a writer reading this file, refresh your mental model on the following cadence:

| Cadence | What to recheck |
|---------|-----------------|
| Per article | What's currently in the top 5? What SERP features fire for this exact query? |
| Quarterly | Have the dominant aggregators changed? (StorageCafe, SpareFoot are stable; new entrants appear yearly.) |
| Annually | Have REIT page templates changed? They redesign every 18-24 months. |
| Annually | Are there new SERP feature types? (AI Overview was nascent in 2023; dominant by 2026.) |

---

## Anti-patterns the algorithm punishes

1. **Generic city pages.** "Welcome to our [City] facility. We offer storage units, climate control, and security." If the page could be templated across 100 facilities, it doesn't rank.

2. **Keyword-stuffed unit pages.** "Storage unit, storage units, self storage, self storage units, near me, [city]." Penalized.

3. **Thin blog content.** 400-word generic posts about "tips for storing electronics" lose to 1800-word posts that quote a real renter and walk through a specific failure mode.

4. **Outdated content.** Posts from 2019 still on the site, undated, unupdated. Refresh quarterly or remove.

5. **Schema mismatch.** `LocalBusiness` instead of `SelfStorage`. `priceRange: "$$"` instead of actual prices. Schema bots flag inconsistency, and Google trusts mismatched schema less.

6. **Review faking.** Astroturfed Trustpilot or Google reviews. Detection has become aggressive in 2025-2026; one flagged batch can suppress the entire profile for weeks.

7. **AI-generated copy with no operator markers.** The exact failure mode this engine exists to prevent.

---

## How this file feeds the engine

When a brief arrives, the outline-drafter:
1. Identifies the intent archetype (1-5 above).
2. Pulls the matching outline template from `05_topic_engineering/outline_templates_per_intent.md`.
3. Cross-references the SERP feature targets above.
4. Confirms the word count target against the table above.
5. Calls the serp-researcher agent for live top-10 audit before drafting.
6. Hands the outline + intent + word count + SERP-feature targets to the voice-writer.

A brief that does not name an intent archetype is incomplete. Reject it back to the briefer.
