# Building a Niche Pack

A complete walkthrough for adapting the Local SEO Blog Engine to a new vertical (HVAC, dental, plumbing, personal injury law, etc.).

A good niche pack takes 15-30 hours of focused research to build. The work falls into 9 file deliverables. This document walks you through each file: what to research, where to research it, what good looks like, and how to validate the result.

The bundled `knowledge/niche/self-storage/` is the reference example. Read it before building your own pack; the structure, depth, and citation density are the bar you are aiming for.

---

## When to build a niche pack

Build a new pack when:

- You serve clients in a vertical the bundled `self-storage` pack does not cover.
- You're the first agency adopting the engine for a vertical, and you'll reuse the pack across multiple clients in that vertical.
- You want to validate that the engine is genuinely vertical-agnostic before committing to a long-term content engagement.

Don't build a pack when:

- You only have one prospective client in that vertical and the engagement is small. The pack ROI requires multiple articles.
- You don't have access to industry insiders to validate vocabulary and authority signals. A pack built from web research alone tends to be too generic.

---

## Time budget

Realistic budgets per file:

| File | Hours |
|------|-------|
| `system_prompt_addendum.md` | 0.5-1 |
| `customer_personas.md` | 3-5 |
| `industry_glossary.md` | 2-4 |
| `seasonality_triggers.md` | 1-2 |
| `serp_intelligence.md` | 4-8 (highest leverage) |
| `regulatory_landscape.md` | 3-6 (factual depth required) |
| `authority_signals_catalog.md` | 2-4 |
| `competitor_archetype_playbook.md` | 2-4 |
| `topic_cluster_map.md` | 2-3 |
| `world_class_playbook.md` (optional) | 4-8 |
| **Total (without playbook)** | **20-37 hours** |
| **Total (with playbook)** | **24-45 hours** |

A senior researcher with industry exposure ships closer to 15-20 hours. A generalist with no industry contacts ships closer to 30-40 hours.

---

## Setup

```bash
# Copy the template
cp -r knowledge/niche/_template knowledge/niche/<your-vertical-slug>

# Common slugs:
# hvac, dental, plumbing, roofing, electrical, landscaping
# personal-injury, family-law, criminal-defense, estate-planning
# medspa, dermatology, optometry, orthodontics
# auto-repair, pest-control, moving, locksmith, garage-door
```

Open `knowledge/niche/<your-vertical-slug>/` in VS Code. You'll work through the 9 files in roughly this order: identity first, then research-heavy files (SERP, regulatory, authority), then synthesis files (personas, competitor archetypes), then planning files (topics, seasonality).

---

## File 1: system_prompt_addendum.md

**Purpose:** the identity statement loaded after the master system prompt. Tells the engine which vertical it's writing for and the dominant style notes.

**Time:** 30-60 minutes.

**What to fill:**

1. The vertical name in 1 sentence.
2. The 3-5 dominant competitors the operator faces (national chains, franchise networks, aggregators).
3. 5-10 vocabulary terms that must be used correctly (and 5-10 industry clichés to avoid).
4. The default tone for the vertical (warm-professional for medical, no-nonsense for trades, authoritative-direct for legal).
5. Regulatory caution flags (any topics that need disclaimers or legal review).

**How to validate:** ask 2-3 industry insiders to read it. If they say "this sounds like our industry," you're done. If they say "this is generic local-business stuff," rewrite.

---

## File 2: customer_personas.md

**Purpose:** 8-15 named customer / patient / client / renter personas that anchor the voice-writer's lead paragraph and persona-specific articles.

**Time:** 3-5 hours.

**Research methods:**
- Pull demographic data from US Census, Yardi Matrix, Esri Tapestry segments, or your vertical's trade association.
- Pull search behavior data from Google Trends, AnswerThePublic, or Ahrefs / SEMrush "Questions" reports.
- Pull verbatim concerns from Reddit, Yelp reviews, vertical-specific forums, BBB complaint texts.
- Interview 2-3 operators in the vertical to validate persona accuracy.

**Per-persona schema (capture all of these):**
- Name (single word; e.g., "Snowbird", "First-Time Renter", "Estate Manager")
- One-line summary
- Demographics
- Jobs-to-be-done
- Trigger events (what makes them search)
- Search behaviors (verbatim queries, devices, times of day)
- Concerns / objections
- Information sources they trust
- Quotable concerns (2-3 verbatim phrases)
- Decision criteria
- Price sensitivity band
- Lifetime value indicator

**What good looks like:** the self-storage pack has 12 personas, each one named, each one with verbatim search phrases and quotable concerns. The voice-writer can grab any persona and lead an article from their real problem.

**Common failure mode:** personas that are demographic summaries without verbatim language. The voice-writer cannot use these; they produce generic content. Always include at least 2-3 verbatim phrases per persona.

---

## File 3: industry_glossary.md

**Purpose:** the operator-correct vocabulary. Misusing a technical term is an instant Trust loss with any insider reader.

**Time:** 2-4 hours.

**Research methods:**
- Walk the operator's workflow end-to-end with one industry insider. Capture every term they use.
- Pull the SOPs from a major trade association in the vertical.
- Read 2-3 industry-specific trade publications and capture recurring vocabulary.
- Pull product catalog terminology from 2-3 major brands in the vertical.

**Structure by operational category, not alphabetical:**
- Product / service taxonomy
- Process terminology (steps in the workflow)
- Regulatory / legal terms
- Tool / equipment / software names (with brand attribution)
- Customer-facing vs operator-facing variants
- Acronyms and abbreviations

**For each term include:**
- Definition (one or two sentences)
- Industry-correct usage (one example)
- Common misuse to avoid (if applicable)

**Common failure mode:** glossaries copied from generic dictionaries. These read as outsider definitions. Real industry glossaries have operator-specific nuance (e.g., "lien sale" not "auction" when describing the legal process in self-storage).

---

## File 4: seasonality_triggers.md

**Purpose:** the annual demand calendar. Drives content planning and seasonal article timing.

**Time:** 1-2 hours.

**Research methods:**
- Pull Google Trends for the top 10 keywords in the vertical, see the 12-month cycle.
- Ask 1-2 operators for their annual peak/trough months.
- Pull regulatory deadlines from federal and state agencies.
- Pull industry-event calendars (trade shows, conferences, annual report release dates).

**Structure:**
- Monthly breakdown (Jan-Dec)
- Per month: demand drivers, content opportunities, operational notes
- Weekly cadence (if applicable, e.g., emergency-service verticals have weekly patterns)
- Industry-calendar events

**Common failure mode:** monthly summaries that don't differentiate between climate-driven, life-event-driven, and regulatory-driven seasonality. Articles should be planned against the right driver.

---

## File 5: serp_intelligence.md

**Purpose:** what wins in this vertical's Google SERPs. The single most load-bearing file in the niche pack. Drives outline structure, word count, SERP feature targeting.

**Time:** 4-8 hours. Plan for this; it's the highest-leverage research investment.

**Research methods:**

1. List 15-25 representative keywords. Cover:
   - 4-6 transactional (e.g., "[service] near me", "[service] in [city]")
   - 3-5 local + qualifier (e.g., "emergency [service] [city]", "24-hour [service]")
   - 3-5 informational (e.g., "how to choose [service]", "what does [service] cost")
   - 2-3 comparison (e.g., "[brand A] vs [brand B]")
   - 2-3 regulatory / educational (e.g., "[topic] laws by state")

2. For each keyword:
   - Run `/topic-research "<keyword>"` in the engine.
   - Capture the SERP screenshot or save the report.
   - Note: dominant domain types (REIT, aggregator, independent, publisher), word count of top 3, SERP features fired.

3. Aggregate patterns by intent archetype.

**File structure (5 sections):**
- Intent archetype 1: Transactional
- Intent archetype 2: Local + qualifier
- Intent archetype 3: Informational
- Intent archetype 4: Branded / comparison
- Intent archetype 5: Regulatory / educational

Each section captures:
- Always-present SERP features
- Often-present SERP features
- Rarely-present SERP features
- Winning page shape (H1, ATF, body sequence, word count, schema)
- Word count benchmarks (top-3 average + practical target)

Plus a competitor archetype matrix (which competitor types dominate which intent archetypes).

**Common failure mode:** generic SERP advice ("optimize for featured snippets"). The file should be specific to this vertical: which queries fire AI Overviews, which fire PAAs, which have local pack vs national pack dominance.

---

## File 6: regulatory_landscape.md

**Purpose:** state-by-state legal and regulatory facts. Misstating these creates liability and instant Trust loss.

**Time:** 3-6 hours.

**Research methods:**

1. Identify the vertical's federal regulatory framework (if any).
2. Identify the 5-10 highest-population states for in-depth state summaries.
3. For each state:
   - Find the controlling statute (state code section).
   - Capture process timelines, disclosure requirements, licensing/certification rules.
   - Cite the actual statute URL on the state legislature's official site.
4. Build a matrix for other states (rougher, but referenced).
5. Cover topic-specific subsections (licensing, insurance, consumer disclosure, contracting, privacy laws).

**Critical rules:**
- Every legal claim must trace to a primary source.
- Date every time-sensitive fact ("as of [year]" or "effective [date]").
- Note recent changes (last 2 years).
- Include a "this is informational, not legal advice" disclaimer in any article that uses these facts.

**Common failure mode:** citing secondary sources (industry blogs, SpareFoot, vertical-specific aggregators) for legal claims. Always cite the primary statute, even if the secondary source is easier to find.

---

## File 7: authority_signals_catalog.md

**Purpose:** the directory of credible authorities the writer can cite. Trade associations, certifications, publications, data sources, software platforms, insurance bodies, conferences, regulators.

**Time:** 2-4 hours.

**Research methods:**

1. List the national trade association for the vertical (every local-business vertical has one).
2. List state-level trade associations.
3. List the major certifications operators can earn (the credentials you'd see on a business card).
4. List the trade publications (magazines, blogs, podcasts).
5. List the dominant industry data sources (IBISWorld, Yardi Matrix, vertical-specific equivalents).
6. List the operator-side software platforms (PMS, CRM, scheduling, accounting).
7. List the insurance bodies (insurers, tenant-protection providers, risk-management associations).
8. List the major conferences operators attend.

**For each authority capture:**
- Canonical URL
- What it is
- What you can cite it for
- What you cannot cite it for
- Notable products / reports / events

**Common failure mode:** missing the operator-side software platforms. These are the "I'm a real insider" signals that destroy AI detection. Knowing the operator uses Storable Edge or Hummingbird PMS in self-storage is the same as knowing the operator uses ServiceTitan or Housecall Pro in HVAC.

---

## File 8: competitor_archetype_playbook.md

**Purpose:** the 3-6 dominant competitor archetypes in the vertical and how an independent operator positions content against each.

**Time:** 2-4 hours.

**Research methods:**

1. From the SERP intelligence work, identify the top 5-10 brands that dominate SERPs.
2. Group them into archetypes:
   - National chain / franchise (e.g., 1-800-PLUMBER in plumbing)
   - Service-forward national (e.g., Mr. Rooter for plumbing service positioning)
   - Aggregator / marketplace (e.g., Angi, Thumbtack)
   - Adjacent service bundler (e.g., insurance companies offering home services)
   - Local independent peers
3. For each archetype:
   - What they do well (durable advantages)
   - What they do poorly (exploitable gaps)
   - Content angles that beat them (specific article angles + why)
   - What NOT to do

**Common failure mode:** the playbook reads as "we're better than them" rhetoric. Real playbooks acknowledge competitor advantages and find specific positioning angles, not generic claims.

---

## File 9: topic_cluster_map.md

**Purpose:** 60-100 topics organized into 5-8 content pillars. The editorial calendar's source of truth.

**Time:** 2-3 hours.

**Pillar structure (most local-SEO verticals):**

1. Service / product pages (transactional)
2. Pricing / cost (informational + transactional bridge)
3. How-to / DIY guidance (informational)
4. Comparison / alternatives (high-conversion long-tail)
5. Local context (hyperlocal)
6. Regulatory / legal (E-E-A-T amplifier)
7. Persona-specific (one cluster per major persona)
8. Seasonal (calendar-driven)

For each topic:
- Working title
- Target keyword
- Intent archetype (1-5 from serp_intelligence)
- Primary persona (from customer_personas)
- Word count target (from serp_intelligence)
- Seasonality
- Internal-link cluster (parent pillar; sibling topics)
- Conversion path (where this funnels the reader)

**Common failure mode:** topic lists that are just "blog post ideas." A topic cluster map ties each topic to a specific intent, persona, keyword, and word count - so the editorial calendar can be planned with confidence.

---

## File 10 (optional): world_class_playbook.md

**Purpose:** the complete operator-side playbook for the vertical. Long reference document the engine consults for cross-cluster topical authority.

**Time:** 4-8 hours.

This is the optional "deep reference." If you have it, the engine uses it as a tiebreaker on operational claims. If you don't, the engine still works but loses some authority depth on detailed operations articles.

For shape, see `knowledge/niche/self-storage/world_class_playbook.md`. It is 75KB+, structured across 10 parts (big picture, phased operator playbook, ranking factors, tactical checklist, tools, cadence, top-tier moves, sources).

You don't need this on day one. Many high-quality niche packs ship without it.

---

## Validation: does the pack work?

After filling in all 9 files, run this validation flow:

1. **Onboard a test client** in the vertical via `/client-onboard`.
2. **Pick 3 representative keywords** spanning intent archetypes 1, 3, and 5.
3. **Write briefs** for each.
4. **Run `/blog`** on each.
5. **Score the output:**
   - SEO score: should be 80+.
   - AI-detection composite: should be under 8.
   - E-E-A-T markers: should hit 1/2/1/1 minimum.
   - Operator-readable: have an industry insider read the article and rate "did this sound like an industry insider wrote it?"

If 2 out of 3 articles pass all 4 checks, the pack is production-ready.

If most articles fail on E-E-A-T markers: your `authority_signals_catalog` is too thin.
If most articles fail on operator-readable: your `industry_glossary` or `system_prompt_addendum` voice notes are too thin.
If most articles fail on SEO score: your `serp_intelligence` doesn't match reality. Re-research.
If most articles fail on AI detection: your `vocabulary_additions.txt` is missing this vertical's specific clichés. Add 10-15 more.

---

## Optional: vocabulary_additions.txt

The engine's `tools/ai_heuristic.py` accepts a `--niche-blocklist` flag pointing to a phrase blocklist. Add a `vocabulary_additions.txt` to your niche pack with this vertical's specific clichés:

```
# Niche-specific phrase blocklist for <vertical>.
# Format: one phrase per line. Comments start with #. Case-insensitive matching.

your one-stop solution
peace of mind <vertical>
trusted partner
<vertical> made easy
```

Wire it into your pipeline by adding `--niche-blocklist knowledge/niche/<your-vertical>/vocabulary_additions.txt` to the ai-detector agent's tool call.

---

## Contributing your pack back

If your pack is high quality and you're willing to share, contribute it back to the repo. The community benefits, and your name (or your agency's) goes on the contributor list. Submit via pull request.

Quality bar for accepted packs:
- All 9 required files filled
- Reference at least 5 primary sources in regulatory and authority files
- Pass the 3-keyword validation flow at 2/3 or better
- One screenshot of a successful article output included in the PR description
