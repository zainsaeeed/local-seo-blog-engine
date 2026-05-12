# Pricing Guide

How to price engagements built around this engine. The numbers below are recommendations, not gospel; adjust to your market, your value capture story, and the operator's portfolio size.

---

## The pricing logic

The engine's value is not the article. It is:

1. **Quality at scale.** Each article is publish-ready; the operator avoids 4-8 hours of editor / writer time per piece.
2. **Industry depth.** The knowledge base is split into a vertical-agnostic core and a niche pack per vertical (self-storage shipped; others buildable). Generic content tools cannot reproduce this depth.
3. **Compound SEO returns.** A consistent 12 articles/month over 12 months = 144 articles, none of which fail their quality gates. Compounding ranking and lead-volume returns over 6-24 months.
4. **Defensibility.** The articles include real facility data, real operator voice, real review excerpts. Competitors cannot template-copy them.

You are not selling "AI articles." You are selling a system that generates indistinguishable-from-human-expert content at industrial pace.

Price the system, not the artifact.

---

## Three-tier model

### Tier 1: DIY Project ($1,500-3,500 one-time)

What it is: handoff of a Claude Project + the knowledge base for the operator to use themselves on claude.ai.

What's included:
- The 28-file knowledge base zipped and ready to upload to a Claude Project.
- The system prompt for the Project's custom instructions.
- A 2-hour onboarding session (you walk them through Project setup and how to use it).
- 5 article generations during the onboarding (you write the briefs, they watch).
- 30-day email support for follow-up questions.

What it does NOT include:
- The Claude Code engine (Tier 2).
- Live SERP research, multi-agent pipeline, or quality gates.
- Ongoing client.yaml maintenance.
- New articles after the 5 onboarding ones.

Best for:
- Single-site operators with limited budget.
- Operators who want to do their own marketing in-house.
- Operators who plan to publish 1-2 articles per month occasionally.

Pricing variations:
- $1,500: bare handoff, 30-min walkthrough.
- $2,500: 2-hour onboarding, 5 articles, 30-day email.
- $3,500: above + 90-day quarterly check-in retainer for the first quarter.

### Tier 2: Pilot ($1,500-3,500 for 4 articles in 30 days)

What it is: a paid trial of the full engine for a single operator.

What's included:
- Full /client-onboard interview (4-6 hours of operator's time).
- client.yaml built and reviewed by the operator.
- 4 articles produced via the full multi-agent pipeline within 30 days.
- Benchmark report comparing engine vs vanilla on each article.
- CMS-ready delivery bundles.
- Final review meeting at end of pilot to discuss continuation.

What it does NOT include:
- CMS publishing (operator or their team handles publishing).
- Image production (operator supplies; engine provides briefs).
- External AI-detection or Surfer/Clearscope subscription costs (pass-through).

Pricing variations:
- $1,500 (single-site, basic): 4 articles, 1 location, 1 persona focus.
- $2,500 (single-site, full): 4 articles, all 5 onboarding domains complete, 1-month follow-up.
- $3,500 (multi-location pilot): 4 articles spanning 2-3 locations to validate cross-location generalization.

Pilot conversion: ~60-75% of operators who complete a pilot continue to retainer. The pilot is the trust-builder.

### Tier 3: Retainer ($1,500-12,000/month)

What it is: ongoing managed service. You run the engine; operator pays per month.

What's included:
- Article volume per month (negotiable; typical 4-30 articles).
- Brief writing for each article based on a quarterly content calendar.
- client.yaml maintenance (quarterly refresh on pricing, competitors, reviews).
- Knowledge base updates (you keep the engine current; operator gets the benefit).
- Monthly performance report (rankings, traffic, leads attributable to articles).
- Quarterly strategy review.

Pricing variations by portfolio size:

| Portfolio | Articles/month | Recommended monthly | API costs (pass-through) |
|-----------|----------------|---------------------|--------------------------|
| Single-site, basic | 4 | $1,500-2,500 | ~$60-150 |
| Single-site, aggressive | 12 | $2,500-4,000 | ~$120-250 |
| 2-5 sites | 8-15 | $3,500-6,500 | ~$150-300 |
| 6-15 sites | 16-30 | $6,500-12,000 | ~$300-600 |
| Enterprise / franchise | 30+ | Custom; tied to article volume + integration scope | Custom |

What's NOT included by default (offered as add-ons):
- CMS publishing automation: +$500/month.
- Image production: +$50-150/article.
- Surfer SEO or Clearscope subscription: pass-through.
- Originality.ai post-publication scans: pass-through (~$0.01 per scan).
- Custom CMS integration (WordPress plugin, headless API): +$2,500-7,500 build fee.

---

## What to charge for the underlying engine code

If a partner / agency wants to license the engine itself (not articles produced via it):

### License model A: One-time per-vertical license
- $15,000-50,000 one-time fee per vertical (e.g., self-storage, then HVAC, then dental).
- Includes: full source code (engine + tools + knowledge base), 90-day support, onboarding for the partner's team.
- Excludes: source-code modifications by the partner (they can extend, but you keep the IP).

### License model B: Revenue share
- 0% upfront fee.
- 20-30% of the partner's recurring monthly revenue from clients using the engine.
- Term: 24-36 months minimum.
- Best for partners who have client distribution but no engineering depth.

### License model C: Built-for-you vertical adaptation
- $25,000-75,000 to adapt the engine to a new vertical (copy `knowledge/niche/_template/` to `knowledge/niche/<new_vertical>/`; rebuild competitor archetype playbook; rebuild authority signals).
- Plus ongoing $2,000-5,000/month for knowledge base refresh.
- Best for partners targeting a single new vertical aggressively.

---

## Operational cost ranges (what you will actually spend)

The engine runs entirely inside VS Code with Claude Code. The only required cost is Claude usage, which is covered by your Claude Code subscription. Everything else is optional.

For a single-site operator on a 12-articles/month retainer:

| Line item | Monthly cost | Required? |
|-----------|--------------|-----------|
| Claude (via Claude Code Pro / Max subscription) | $20-200 | Required |
| SerpAPI subscription | $0-50 | Optional (built-in WebSearch is free) |
| Originality.ai pay-as-you-go | $0-20 | Optional (local heuristic is free) |
| Surfer or Clearscope | $0-200 | Optional (local SEO scorer is free) |
| Total operational | $20-470 | (low end is the realistic minimum) |

For a 5-site portfolio at 24 articles/month:

| Line item | Monthly cost | Required? |
|-----------|--------------|-----------|
| Claude (Pro/Max with higher quota or API pay-as-you-go) | $100-400 | Required |
| SerpAPI | $0-100 | Optional |
| Originality.ai | $0-40 | Optional |
| Surfer or Clearscope | $0-400 | Optional |
| Total operational | $100-940 | (low end is the realistic minimum) |

Most operators run with just the Claude Code subscription and skip the optional integrations. Your gross margin on a retainer engagement is typically 70-85% before your own labor costs.

---

## Common pricing objections and responses

**"$2,500 per month for 12 articles is more than I pay my freelance writer."**
Response: "What's your freelancer's per-article SEO score? Their AI-detection score? The schema markup completeness? Most freelance writers produce articles that need 2-4 hours of human editing before publication. The engine's articles need 5-10 minutes of operator review. The math works out to a lower true cost despite the higher line item."

**"I can use ChatGPT for free."**
Response: "Show me a ChatGPT article you've published. Run it through Originality.ai. Then run one of these articles through Originality.ai. The gap is the value."

**"Why pay you when I could license the engine and run it myself?"**
Response: "You can. License is $25,000-50,000 plus the operational costs. Most operators find that $2,500/month is cheaper than the engineering team they would need to maintain the engine, refresh the knowledge base quarterly, and keep up with regulatory and SERP changes. Both options are real."

**"What if I cancel after 3 months?"**
Response: "No problem. We deliver each month's articles before the next month's invoice. You walk away with everything published. No long-term lock-in. The retainer renews monthly until you tell us otherwise."

---

## Pricing for white-label / agency-reseller partnerships

If your client is itself an agency reselling to operators:

- Per-article wholesale: $150-350 per article (volume-tiered).
- Monthly retainer wholesale: 50-65% of the retail retainer price.
- One-time setup fee: $1,500-3,500 per new operator they bring on.
- Knowledge base updates: included.
- White-label rights: included; the agency rebrands the deliverables.

The agency captures the relationship and the upsell margin; you capture the per-unit margin.

---

## Reference: where the value comes from

The engine reduces 4-8 hours of editor time per article to ~5-10 minutes of operator review.
- Writer time saved: ~6 hours per article at $30-60/hour = $180-360 saved per article.
- Cost to produce via engine: $5-15 per article.
- Net value capture: $165-345 per article.

A 12-article-per-month engagement saves the operator:
- ~$2,160-4,320 per month in labor cost.
- Avoid the cost of a freelance content team: $1,500-3,500/month + management overhead.
- Compounding SEO returns: 144 articles per year, all hitting the quality bar.

If your retainer is $2,500-4,000/month, you are charging for ~50-70% of the value you produce. That is the right capture ratio.
