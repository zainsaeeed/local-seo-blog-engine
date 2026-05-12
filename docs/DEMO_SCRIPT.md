# Demo Script

How to demonstrate this engine to a local-business operator (in any vertical) on a sales / discovery call. The goal is to convert a 30-45 minute conversation into either (a) a paid pilot or (b) an immediate engagement.

This script assumes the audience is a non-technical operator (single-site or small portfolio) in the vertical your niche pack covers. For larger operators or marketing-team audiences, adapt the technical depth.

---

## Pre-call setup (15 minutes before)

1. **Pull the operator's facility info.** Their website, GBP listing, recent reviews, top 3 organic competitors. Have these tabs open.

2. **Build a quick mock client.yaml.** Use the operator's actual data: brand name, founding year, unit sizes, rough pricing. Save to `clients/<operator-slug>.yaml`. This will make the demo article feel real to them.

3. **Pre-pick 2 candidate keywords** for the demo. One transactional ("[size] storage units in [their city]") and one informational ("how much storage do I need for a 1-bedroom apartment"). They should be queries the operator's customers actually search.

4. **Pre-run `/topic-research`** on both keywords. Have the SERP intelligence reports ready. Saves you 90 seconds of awkward silence on the call.

5. **Open Claude Code in a terminal** with the engine loaded. Test that `/blog` is callable.

---

## The 8-section call structure

### Section 1: Opening problem framing (5 minutes)

**Goal:** the operator agrees they have an SEO content problem worth solving.

Talking points:
- "How are you generating leads from search today?"
- "When you publish blog content, what's the typical process - in-house writer, freelancer, agency?"
- "What's the cost per article and the cost per lead from that channel?"
- "What does that piece of content look like 6 months later in search rankings?"

If the operator doesn't have a content strategy, the value frame is "let's give you one." If they have one, the value frame is "let's show you what 'good' actually looks like." Both work.

### Section 2: Show the SERP reality (5 minutes)

**Goal:** the operator understands what they're competing against.

Open the operator's existing top-ranking page (or the page they wish ranked) and pull up the SERP for that keyword in their browser side-by-side.

Walk through:
- "Look at positions 1-3. These are [REIT brand], [aggregator brand], [aggregator brand]. They have national domain authority."
- "Now look at the People Also Ask section. These are 4 questions Google considers core to this query. Does your current page answer all 4?"
- "Look at the AI Overview at the top - if there is one. Whoever Google cites here gets disproportionate clicks. Are you cited?"

This sets up the "you cannot win this with generic content" frame.

### Section 3: Show the engine's intelligence layer (5 minutes)

**Goal:** the operator sees the engine knows their industry deeper than they expected.

Open one of these files in Claude Code and walk through the table of contents:
- `knowledge/niche/<niche>/serp_intelligence.md`
- `knowledge/niche/<niche>/regulatory_landscape.md`
- `knowledge/niche/<niche>/authority_signals_catalog.md`
- `knowledge/niche/<niche>/competitor_archetype_playbook.md`

Talking points:
- "This is the knowledge base every article writes against. It's not training data; it's a continuously refreshed reference layer."
- "The regulatory file has the 2026 California law changes [SB 709, AB 498]. If your facility had one tenant in California, your blog would need this to not get fact-checked into the ground."
- "The competitor archetype playbook tells the engine how to position against Public Storage vs Extra Space vs U-Haul vs aggregators - all of whom you compete with on different queries."

The point is: this is industry-specific work no general content tool does. The operator should leave thinking "they actually understand my industry."

### Section 4: Live SERP research demo (5 minutes)

**Goal:** the operator sees the engine pull live data from their market.

Run live in the terminal:

```bash
> /topic-research "climate-controlled storage [their city] [their state]"
```

Wait 30-60 seconds. Talk through what's happening:
- "It's pulling the live top 10 organic results."
- "It's classifying the intent archetype."
- "It's identifying the dominant competitor archetype - REIT or aggregator or peer."
- "It's recommending the differentiation angle that beats whoever's currently ranking."

Show the output. Highlight:
- The competitor archetype identified
- The PAA list (these become the FAQ section automatically)
- The recommended word count and angle

This builds credibility. The engine isn't writing yet; it's strategizing.

### Section 5: Show the multi-agent pipeline (8 minutes)

**Goal:** the operator sees the difference between "AI writes a blog" and a real production system.

Have a brief pre-staged at `briefs/<demo-slug>.md` for the same keyword. Run:

```bash
> /blog briefs/<demo-slug>.md
```

Talk through what's happening as the agents fire (the Claude Code UI shows agent activity):

| As you see... | Say... |
|---------------|--------|
| serp-researcher running | "First, live SERP research. Same as we just saw with /topic-research, but feeding the rest of the pipeline." |
| outline-drafter running | "Now it's building the outline. Picks the right template for the intent, the right narrative structure, and maps E-E-A-T anchors to your specific facility data." |
| voice-writer running | "Now it's writing in your voice. Not generic. Your founding story, your manager's name, your actual prices, your real review quotes." |
| eeat-amplifier running | "This pass replaces generic prose with concrete claims sourced from your data. Every paragraph gets specific." |
| ai-detector running | "Now it's scrubbing AI tells - the 'in conclusion,' 'in today's fast-paced world' patterns that AI detectors flag. Local heuristic, not just trust me." |
| schema-generator + meta-smith parallel | "While that's happening, two other agents are generating your structured data and meta tags in parallel." |
| quality-auditor running | "Final gate. Five quality checks. Refuses to deliver if any fail." |

Total runtime: 6-12 minutes. While it runs, talk through the pricing structure (Section 7) so you don't have dead air.

### Section 6: Walk the output (5 minutes)

**Goal:** the operator reads a section of THEIR article in THEIR voice and reacts.

Open `output/<slug>/DELIVERY.md`. Show:

1. **The lead paragraph.** Read it aloud. Operator should react: "That sounds like me." If they don't, you've under-cooked the voice fingerprint; flag for follow-up.

2. **An E-E-A-T marker.** Find a line like "After 14 years of running storage in [their neighborhood]..." Show how this is sourced from `client.yaml.operator.experience_years`.

3. **A customer quote.** Find an embedded review excerpt from `client.yaml.reviews`. Show how it's verbatim, not paraphrased.

4. **The schema block.** Open the JSON-LD. "This is the structured data Google needs to show your article in rich results, AI Overviews, and FAQ snippets. Most operators don't have this; you'll have it on every article."

5. **The audit report.** Show the SEO score (~85/100), AI-detection composite (~3-5/100), citation validity (100%).

### Section 7: Show the benchmark (5 minutes - the closer)

**Goal:** the operator decides paying you is cheaper than not.

Run:

```bash
> /benchmark briefs/<demo-slug>.md
```

(If you already have a benchmark from before the call, open the existing comparison report.)

Walk the comparison table:

| Metric | Engine | Vanilla |
|--------|--------|---------|
| AI-detection | 4/100 | ~50/100 |
| SEO score | ~87/100 | ~62/100 |
| E-E-A-T markers | 7 | 0-1 |
| Citations | 8 valid | 0 |
| Schema blocks | 4 | 0 |

Then read the verdict aloud:
> "The engine produced an article that scored 87/100 on the SEO rubric and 4% on AI detection. The vanilla control scored 62/100 and 47% on AI detection. The engine version is publish-ready; the vanilla version is not."

Pause. Let the implication land. Vanilla = what their freelancer or an off-the-shelf AI tool produces.

### Section 8: Pricing and close (5 minutes)

**Goal:** the operator agrees to a pilot or signs.

Reference [PRICING_GUIDE.md](PRICING_GUIDE.md) for the recommended tiers. Adapt to the operator's portfolio size and budget.

Suggested close lines:

- For single-site: "I'm proposing a 4-article pilot at [pilot price]. We do the onboarding interview, build your client.yaml, and ship 4 articles in 30 days. If the SEO numbers don't hit 80+ on every one, you don't pay for that article."

- For 5-15 site portfolio: "I'm proposing a monthly retainer of [retainer]. 12 articles per month across the portfolio. Quarterly content calendar review. You get the engine outputs; my team handles the brief writing, client.yaml maintenance, and CMS publishing."

- For larger portfolio or franchise: "Let's structure a 90-day build. I deploy the engine on your infrastructure, train your in-house team, and produce the first 50 articles to seed it. After that, you can run it internally or keep me on retainer to refresh the knowledge base quarterly."

---

## Common objections and responses

**"We already have a content writer."**
Response: "Do they produce articles that score below 5% on Originality.ai with full schema markup? If yes, keep them. If not, this engine produces articles your writer can publish with a 5-minute review instead of 4 hours of writing."

**"This is just AI; Google penalizes AI content."**
Response: "Google's helpful-content guidance penalizes generic AI content. Specific, expert-voice content with verified facts and structured data ranks regardless of who or what produced the first draft. The benchmark you just saw is the proof: 4% AI detection, 87 SEO score. The engine isn't trying to hide that it used AI; it's making the AI's output indistinguishable from a 15-year operator."

**"How do you keep the knowledge base current?"**
Response: "Quarterly refresh on industry data, regulatory changes, and SERP patterns. The competitor archetype file gets refreshed when REITs redesign their templates. The regulatory file gets refreshed each January when state laws take effect. You get the updates included for the term of your engagement."

**"Can I run this myself?"**
Response: "Yes. I can deploy the engine to your infrastructure and hand it over. Most operators choose to keep me on retainer because the brief writing and client.yaml maintenance is the bottleneck, not the article generation. But the option is yours."

**"What's the API cost?"**
Response: "$2-5 per article. SerpAPI: $50/month for unlimited research. So at 30 articles/month, you're looking at $110-200/month in operational cost. The retainer covers the human work; the API costs are pass-through."

**"How long until I see ranking improvements?"**
Response: "Realistic timeline: 30 days for indexing, 60-90 days for initial ranking lift on long-tail, 6 months to compound. The articles also work as immediate sales-conversion assets - even before they rank, your existing GBP traffic and direct visitors land on a higher-quality page."

---

## Demo failure modes (and how to recover)

**Live SERP fetch fails on the call.**
Recovery: have a pre-saved SERP report ready as fallback. "I pulled this an hour ago, fresh enough."

**Pipeline run takes longer than 12 minutes.**
Recovery: "While this finishes, let me show you the previous run for the same keyword." Pull up an existing `output/<other-slug>/DELIVERY.md` and walk that.

**Quality auditor returns CONDITIONAL_PASS or FAIL on the demo.**
Recovery: this rarely happens with a pre-tested keyword + good client.yaml, but if it does, treat it as a feature: "See, the engine refused to deliver because [reason]. That's the quality gate working. If we'd shipped this article without it, your reader would notice."

**Operator gets confused by the technical layer.**
Recovery: switch from terminal to the DELIVERY.md output. Read the article aloud. Skip schema and SEO scores; focus on the prose quality and the operator-voice fidelity.

---

## Post-call follow-up

Within 4 hours of the call, send:

1. The full DELIVERY.md from the demo run (so they can re-read in their own time).
2. The benchmark comparison report.
3. A 1-page proposal with the 3 pricing tiers, scope, and a recommended start date.
4. A brief confirming the operator's onboarding interview slot if they verbally agreed.

Within 48 hours, follow up with:
- A second pre-built article on a different keyword. Costs you ~$5 and 10 minutes; demonstrates consistency. Shifts the conversation from "can they do this" to "should we start now."

Within 7 days:
- If no decision yet, send a competitor case-study (anonymized version of someone in their archetype). The case study should focus on a specific problem the engine solved.

---

## Conversion benchmarks

Sales-call to pilot conversion: 25-40% expected on warm leads (operators who came in via referral or content). Lower on cold outreach.

Pilot-to-retainer conversion: 60-75% if the 4 articles ship on time and hit the SEO 80+ benchmark. Pilot is essentially a $1,000-2,500 trial that proves out the engagement.

Average deal size on retainer: $1,500-4,000/month for a single-site operator; $3,500-12,000/month for a 5-15 site portfolio.
