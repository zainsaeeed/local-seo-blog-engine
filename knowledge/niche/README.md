# Niche Packs

A niche pack is the swappable layer that makes the engine vertical-specific. The engine's `core/` knowledge handles brand voice, schema, search intent, quality gates, and the generation workflow - all vertical-agnostic. The niche pack handles the rest.

This folder contains:

- `self-storage/` - the reference niche pack. Full coverage across all 9 niche-specific knowledge files. Use as a model when building your own.
- `_template/` - a blank niche pack. Copy to `<vertical-slug>/` and fill in for your target vertical.
- `README.md` - this file.

---

## Why niche packs exist

Local SEO is industry-specific. A self-storage operator and a roofing contractor compete in different SERP archetypes, have different customer personas, face different regulatory pressures, and use different authority signals. A generic LLM does not know these differences. The engine encodes them in a niche pack.

A good niche pack means the engine writes content that an industry insider could not distinguish from human expert prose. A missing niche pack means the engine produces generic local-business content that competes with every other AI tool.

---

## Niche pack contents (target 8-9 files)

Each pack should contain:

| File | What it captures |
|------|------------------|
| `system_prompt_addendum.md` | A short identity statement loaded after `core/master_system_prompt.md`. Names the vertical, the operator archetype, the publication audience. |
| `customer_personas.md` | 8-15 named renter / buyer / patient / client personas with demographics, jobs-to-be-done, search behaviors, and quotable concerns. |
| `industry_glossary.md` | Technical terminology, product taxonomies, named brands, named systems. The vocabulary an industry insider uses without thinking. |
| `seasonality_triggers.md` | Annual demand patterns, weekly cadences, regulatory deadlines, calendar-driven content opportunities. |
| `serp_intelligence.md` | What wins in this vertical's SERPs. Intent archetypes, page shapes, word count benchmarks, dominant SERP features. |
| `regulatory_landscape.md` | State-by-state or federal legal facts the writer cannot misstate. Licensing, disclosure, certification, lien / liability rules. |
| `authority_signals_catalog.md` | The named trade associations, certifications, trade publications, industry data sources, and authority anchors a writer can cite. |
| `competitor_archetype_playbook.md` | The 3-6 dominant competitor archetypes (national chains, franchise networks, aggregators, local independents) and how to position against each. |
| `topic_cluster_map.md` | 60-100 topics across 5-8 content pillars, mapped to intent archetypes and personas. |
| `world_class_playbook.md` (optional) | The complete operator-side playbook. Long. Reference material, not direct guidance. |

The self-storage pack has all 10 files. Other packs can ship with fewer; the engine degrades gracefully but the article quality tracks the niche pack depth.

---

## How the engine selects a niche pack

Every brief specifies a client via `clients/<slug>.yaml`. The client.yaml has a `niche:` field pointing to a folder in this directory:

```yaml
slug: example-storage-co
niche: self-storage   # picks knowledge/niche/self-storage/
```

The agents read `knowledge/niche/<niche>/*` in addition to `knowledge/core/*`. If the niche folder does not exist, the engine halts and asks the user to either create the pack or change the value.

---

## Building a new niche pack

See [docs/BUILD_A_NICHE_PACK.md](../../docs/BUILD_A_NICHE_PACK.md) for the full walkthrough. Brief version:

1. Copy `niche/_template/` to `niche/<your-vertical-slug>/`.
2. Fill in each of the 9 template files with vertical-specific research.
3. Plan 15-30 hours of focused research for a quality pack. Most of the time is on `serp_intelligence`, `regulatory_landscape`, and `authority_signals_catalog`, where every claim must trace to a primary source.
4. Run `/topic-research "<vertical keyword>"` to validate that the SERP intelligence file matches reality.
5. Onboard your first client in that vertical via `/client-onboard <client-slug>`, set `niche: <your-vertical-slug>` in their yaml.
6. Run `/blog` on a brief; review the output for vertical-specific quality.

The self-storage pack took roughly 25 hours of structured research + writing. Yours can be faster if your team already has industry expertise.

---

## Niche packs that would be valuable to build

The engine works for any local-SEO vertical where content drives lead generation. High-leverage targets:

- HVAC contractors
- Plumbers
- Roofers
- Personal injury attorneys
- Family law attorneys
- Dentists / orthodontists / cosmetic dental
- Med spas / aesthetics
- Auto mechanics / body shops
- Pest control
- Landscaping
- Property management
- Cleaning services (residential / commercial)
- Solar installers
- Garage door services
- Tree services
- Moving companies
- Locksmiths
- Pool services

If you build a pack for any of these, consider contributing it back to the repo.

---

## Quality benchmarks for a niche pack

A good niche pack lets the engine hit these on the first article:

- Below 5% AI-detection on Originality.ai
- SEO score 80+ on the local rubric
- E-E-A-T markers: at least 1 Experience, 2 Expertise, 1 Authority, 1 Trust
- All cited URLs resolve
- Schema validates against Google Rich Results

If the engine produces articles below these thresholds repeatedly, the niche pack is the cause. Audit which file is thin (usually `serp_intelligence.md`, `regulatory_landscape.md`, or `authority_signals_catalog.md`).
