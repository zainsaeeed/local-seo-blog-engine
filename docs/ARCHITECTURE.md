# Architecture

How the engine produces a publish-ready article. The engine is vertical-agnostic; the active niche (e.g., self-storage, HVAC, dental) is loaded from `knowledge/niche/<niche>/`.

---

## The big picture

The engine is built on four layers:

1. **CLAUDE.md (the brain).** The project-level instruction file that loads on every Claude Code session. Defines the engine's identity, operating rules, hard rules, and pipeline contract. Every agent and command answers to it.
2. **Knowledge base.** Split into `core/` (vertical-agnostic: brand voice, anti-AI vocabulary, local SEO foundations, quality gates, generation workflow) and `niche/<vertical>/` (swappable per-vertical pack with personas, glossary, seasonality, SERP intelligence, regulatory landscape, authority signals, competitor archetypes, topic clusters).
3. **Specialist agents.** 8 Claude subagents in `.claude/agents/`. Each has one job and one set of inputs. Together they implement the multi-pass writing process.
4. **Deterministic tools.** 8 Python CLI scripts in `tools/`. Handle the work that does not need a model: schema validation, AI-tells detection, readability scoring, citation checking, optional SERP fetch.

A slash command in `.claude/commands/` orchestrates the agents and tools in a defined sequence.

**Operating environment.** The engine runs entirely inside VS Code with the Claude Code extension. SERP research uses Claude Code's built-in `WebSearch` and `WebFetch` tools by default. No external API keys are required. SerpAPI / DataForSEO are supported as opt-in for users who want fully structured SERP responses.

---

## The 8 agents

| Agent | One-line | Reads | Writes |
|-------|----------|-------|--------|
| serp-researcher | Live SERP audit + intent classification + competitor archetype identification | brief, knowledge/niche/<niche>/serp_intelligence.md | output/<slug>/01_serp_intelligence.md |
| outline-drafter | Outline template + narrative structure + E-E-A-T anchor map | SERP report, knowledge/05_topic_engineering/*, client.yaml | output/<slug>/02_outline.md |
| voice-writer | Article body in operator voice | outline, knowledge/01_brand_voice/*, client.yaml | output/<slug>/03_draft.md |
| eeat-amplifier | Inject Experience/Expertise/Authority/Trust markers | draft, client.yaml, knowledge/niche/<niche>/authority_signals_catalog.md | output/<slug>/04_amplified.md |
| ai-detector | Heuristic AI-tells scrub + structural rewrite | amplified draft, knowledge/01_brand_voice/vocabulary_blocklist.md | output/<slug>/05_cleaned.md |
| schema-generator | JSON-LD with pre-validation | cleaned draft, knowledge/03_local_seo_foundations/schema_markup_library.md, client.yaml | output/<slug>/06_schema.json + .html |
| meta-smith | Title, description, slug, OG snippet, image briefs | cleaned draft, SERP report, knowledge/03_local_seo_foundations/meta_formula_library.md | output/<slug>/08_meta.md |
| quality-auditor | Run all 5 quality gates; pass / conditional / fail verdict | everything | output/<slug>/07_audit_report.md |

---

## The 5 slash commands

| Command | Stages run |
|---------|-----------|
| `/blog <brief>` | All 8 agents in sequence (schema-generator + meta-smith run in parallel after ai-detector) |
| `/topic-research <keyword>` | serp-researcher only |
| `/client-onboard <slug>` | Operator interview; no agents; produces clients/<slug>.yaml |
| `/benchmark <brief>` | Full pipeline + a vanilla-LLM control + scoring tools |
| `/deliver <slug>` | Assembles the final delivery bundle from existing artifacts |

---

## The pipeline (full detail)

When `/blog briefs/example.md` is run:

```
[Stage 0] Validate brief and client.yaml
  - Read briefs/example.md
  - Read clients/<client_slug>.yaml
  - Halt if either is missing required fields

[Stage 1] SERP Intelligence (serp-researcher)
  - Read brief.target_keyword
  - Run live Google SERP via Claude Code's built-in WebSearch (default; no API key)
    OR tools/serp_fetch.py (only if SERPAPI_KEY is set)
  - For top 3-5 results, run WebFetch (default) or tools/web_fetch_clean.py
    to extract H1/H2/word count/schema
  - Identify intent archetype (1-5 from knowledge/niche/<niche>/serp_intelligence.md)
  - Identify dominant competitor archetype (from knowledge/niche/<niche>/competitor_archetype_playbook.md)
  - Recommend differentiation angle and word count target
  - Save to output/<slug>/01_serp_intelligence.md

[Stage 2] Outline (outline-drafter)
  - Pick outline template (A-G) from knowledge/05_topic_engineering/outline_templates_per_intent.md
  - Pick narrative structure from knowledge/05_topic_engineering/narrative_structures.md
  - Pick primary persona from knowledge/niche/<niche>/customer_personas.md
  - Build H1/H2/H3 hierarchy with word allocations
  - Specify E-E-A-T anchors per knowledge/03_local_seo_foundations/eeat_framework_with_examples.md
  - Specify internal linking plan per knowledge/03_local_seo_foundations/internal_linking_protocol.md
  - Specify FAQ section matching SERP PAAs verbatim
  - Specify customer-quote insertion points
  - Save to output/<slug>/02_outline.md

[Stage 3] Voice Draft (voice-writer)
  - Read knowledge/01_brand_voice/* (vocabulary, rhythm, tone)
  - Read client.yaml.voice for the operator's actual fingerprint
  - Write each H2 hitting the outline's word allocation +/- 10%
  - Embed E-E-A-T anchors at specified locations
  - Embed customer quotes verbatim from client.yaml.reviews
  - Embed inline authority citations with hyperlinks
  - Save to output/<slug>/03_draft.md

[Stage 4] E-E-A-T Amplification (eeat-amplifier)
  - Audit draft for thin/generic passages
  - Replace with concrete claims sourced from client.yaml or authority_signals_catalog.md
  - Verify marker counts: Experience >= 1, Expertise >= 2, Authority >= 1, Trust >= 1
  - Save to output/<slug>/04_amplified.md with marker manifest appended

[Stage 5] AI-Detection Scrub (ai-detector)
  - Run python tools/ai_heuristic.py against the amplified draft
  - For each tier-1/2/3 hit, rewrite the offending sentence/structure
  - Re-run the heuristic until composite < 8
  - Save to output/<slug>/05_cleaned.md with detection log

[Stage 6 - parallel] Schema + Meta
  Stage 6a: Schema (schema-generator)
    - Generate Article + SelfStorage publisher + FAQPage + BreadcrumbList JSON-LD
    - Run python tools/schema_validate.py against the JSON-LD
    - Iterate until validation passes
    - Save to output/<slug>/06_schema.json and 06_schema.html
  Stage 6b: Meta (meta-smith)
    - Generate title (55-60 chars), description (150-160 chars), URL slug
    - Generate Open Graph and Twitter card metadata
    - Generate hero + in-body image briefs with alt text and filenames
    - Save to output/<slug>/08_meta.md

[Stage 7] Quality Audit (quality-auditor)
  - Gate 1: Pre-publication checklist (knowledge/06_quality_gates/pre_publication_checklist.md)
  - Gate 2: AI-detection self-test (verify ai-detector log present, composite < 8)
  - Gate 3: E-E-A-T self-assessment (verify marker manifest counts)
  - Gate 4: Fact-check protocol (run python tools/citation_check.py for URL resolution)
  - Gate 5: SEO scoring self-audit (apply 10-category 100-point rubric; require 80+)
  - Schema validation: run python tools/schema_validate.py final pass
  - Readability: run python tools/flesch_score.py; verify in target band
  - Verdict: PASS / CONDITIONAL_PASS / FAIL
  - Save to output/<slug>/07_audit_report.md

[Stage 8] Delivery Bundle Assembly
  - If audit PASS or CONDITIONAL_PASS, assemble output/<slug>/DELIVERY.md
  - Combine article body + meta + schema + image briefs + linking plan + audit + checklist
  - Single file, ready for CMS implementer

[Final] Console summary
  - Word count, SEO score, AI-detection composite, E-E-A-T counts, schema status
  - Path to DELIVERY.md
  - Total time and approximate API cost
```

---

## Failure modes and recovery

| Stage | Failure | Recovery |
|-------|---------|----------|
| 0 | Brief missing required field | Halt, prompt user |
| 0 | client.yaml missing | Halt, suggest /client-onboard |
| 1 | SERP API quota exceeded | Halt, prompt user; or fallback to WebSearch |
| 2 | Outline lacks E-E-A-T anchors due to missing client.yaml fields | Halt, list which fields are missing |
| 3 | Draft under target word count | Voice-writer expands flagged sections |
| 4 | E-E-A-T marker count below threshold | Amplifier injects more or flags blocked sections |
| 5 | AI heuristic cannot get below 8 after 3 iterations | Escalate; voice fingerprint or outline angle is the issue |
| 6a | Schema validation fails | Schema-generator regenerates with the validator's specific error |
| 6b | Meta title or description over char cap | Meta-smith regenerates with explicit cap |
| 7 | Quality auditor verdict FAIL | Reroute to upstream agent named in the audit; rerun affected stages |
| 8 | Audit conditional pass | Apply listed fixes if minor, escalate if major |

The pipeline never silently skips a stage. Every halt is reported with the specific cause and the stage where it occurred.

---

## Determinism vs. creativity

The engine is deterministic in structure (which agents run, in what order, with what inputs) and creative in content (each agent is a Claude model that produces variable text).

To re-run a brief and get a substantially identical article, the inputs must be identical: same brief, same client.yaml, same time window for SERP data. Articles will not be byte-identical across runs but will share structure, claims, citations, and quality scores.

---

## Knowledge base (32 files)

The knowledge base is the engine's "training data." Every agent reads the relevant subset for its task. The full file map is in [README.md](../README.md). Notable files:

- `00_master_system_prompt.md` - the operator's identity and standards
- `01_brand_voice/vocabulary_blocklist.md` - 100+ banned LLM tells
- `niche/<niche>/serp_intelligence.md` - what wins in the vertical's SERPs
- `niche/<niche>/regulatory_landscape.md` - state-by-state legal facts
- `niche/<niche>/authority_signals_catalog.md` - cite library (trade associations, certifications, data sources)
- `niche/<niche>/competitor_archetype_playbook.md` - how to win against the vertical's dominant competitor types
- `06_quality_gates/*` - the 5 audit gates the quality-auditor runs
- `99_world_class_local_seo_playbook.md` - the operator playbook the engine treats as ground truth

---

## Why this beats vanilla LLM workflows

A naive workflow ("write me a blog post about climate-controlled storage") produces:
- Generic prose with no operator voice
- No live SERP awareness
- No client-specific facts
- No schema
- No audit
- ~50% AI-detection score
- ~60/100 SEO score

The engine produces:
- Operator-voice prose with embedded experience markers
- Live SERP-aware structure and intent classification
- Client-specific quotes, prices, manager names, neighborhoods
- Full validated JSON-LD
- Multi-gate audit with line-level findings
- ~3-5% AI-detection score
- ~85-90/100 SEO score

The difference is structural, not stylistic. See `/benchmark` for the side-by-side proof.
