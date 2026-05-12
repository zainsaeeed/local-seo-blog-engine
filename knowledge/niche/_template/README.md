# Niche Pack Template

Copy this folder to `knowledge/niche/<your-vertical-slug>/` and fill in each file. The engine reads these files alongside `knowledge/core/*` when a client's `clients/<slug>.yaml` specifies `niche: <your-vertical-slug>`.

## Required files

- `system_prompt_addendum.md` - identity statement loaded after core master prompt
- `customer_personas.md` - 8-15 named personas
- `industry_glossary.md` - terminology, brands, systems
- `seasonality_triggers.md` - annual demand patterns
- `serp_intelligence.md` - what wins in this vertical's SERPs
- `regulatory_landscape.md` - state-by-state / federal legal facts
- `authority_signals_catalog.md` - trade bodies, certifications, publications, data sources
- `competitor_archetype_playbook.md` - dominant competitor types and how to beat each
- `topic_cluster_map.md` - 60-100 topics across content pillars

## Optional

- `world_class_playbook.md` - the complete operator playbook (long reference material)

## Quality bar

A good niche pack lets the engine produce articles that score below 5% on Originality.ai and 80+ on the local SEO rubric on the first try, without per-article tuning. If your pack underperforms repeatedly, the issue is almost always one of: thin `serp_intelligence`, sparse `regulatory_landscape`, or missing `authority_signals_catalog`.

## Reference

See `knowledge/niche/self-storage/` for a complete example pack. See `docs/BUILD_A_NICHE_PACK.md` for the full walkthrough.
