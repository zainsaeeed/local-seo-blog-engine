# Local SEO Blog Engine

A Claude Code engine that produces top-0.1% local-SEO blog content for any local-business vertical via a multi-agent pipeline with live SERP research, real-data E-E-A-T amplification, anti-AI scrubbing, schema generation, and quality gates.

**Vertical-agnostic.** The engine's orchestration and quality system are universal across local-SEO verticals. Vertical-specific knowledge (customer personas, regulatory landscape, authority signals, competitor archetypes, terminology, seasonality) is loaded from a swappable "niche pack" at `knowledge/niche/<vertical>/`. The engine ships with `self-storage` as a complete reference niche pack and an `_template/` for building your own.

**What you write:** a brief and a client.yaml.
**What you get:** a publish-ready article + meta package + JSON-LD schema + image briefs + internal linking plan + 5-gate audit report. End-to-end in 6-12 minutes per article.

**Runs entirely inside VS Code with the Claude Code extension.** No external API keys. No third-party signups. No separate cloud services. Uses Claude Code's built-in WebSearch and WebFetch for live SERP research.

---

## Quality benchmarks the engine targets

| Metric | Target |
|--------|--------|
| Originality.ai AI score | Under 5 percent |
| Local AI heuristic composite | Under 8 |
| SEO score (10-category rubric) | 80 or higher |
| Flesch reading ease | 55-70 (50-65 for legal content) |
| Schema validation | 100 percent on Google Rich Results Test |
| Word count match to outline | Within 10 percent of target |
| E-E-A-T markers | Experience >= 1, Expertise >= 2, Authority >= 1, Trust >= 1 |
| Concrete-noun anchor density | >= 1 in 80 percent of 100-word windows |
| Citation validity | 100 percent of cited URLs resolve |

---

## Quick start

1. **Install VS Code + the Claude Code extension** (free; both from Microsoft/Anthropic).
2. **Install Python 3.11+** (free; one-time).
3. **Clone or download this repo.**
4. **Open the folder in VS Code.**
5. **Run smoke tests:** `python tests/smoke_test.py` (expect `8/8 tests passed`).
6. **Pick a niche pack.** Either use the bundled `self-storage` pack, or copy `knowledge/niche/_template/` to `knowledge/niche/<your-vertical>/` and fill in (15-30 hours of focused research for a quality pack).
7. **Onboard a client** with `/client-onboard <slug>`. 4-6 hours of guided interview.
8. **Write a brief** at `briefs/<name>.md` (copy from `briefs/_template.md`).
9. **Run** `/blog briefs/<name>.md`. 8-12 minutes later, your delivery bundle is at `output/<slug>/DELIVERY.md`.

For the full non-technical walkthrough see [GETTING_STARTED.md](GETTING_STARTED.md).

---

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full system design.

In one paragraph: the engine is 8 specialist Claude agents that share a knowledge base split into `core/` (vertical-agnostic) and `niche/<vertical>/` (swappable per vertical). Agents run in a defined sequence (SERP research -> outline -> voice draft -> E-E-A-T amplify -> AI scrub -> schema + meta in parallel -> quality audit). Python tools handle deterministic work (schema validation, AI-tells detection, citation checking, readability scoring). Quality gates can block delivery if any threshold fails.

---

## Folder map

```
local-seo-blog-engine/
├── .claude/
│   ├── agents/           8 specialist agents (.md system prompts)
│   ├── commands/         5 slash commands (/blog, /topic-research, /client-onboard, /benchmark, /deliver)
│   └── settings.json     permission model
├── knowledge/
│   ├── core/             vertical-agnostic knowledge base
│   │   ├── master_system_prompt.md
│   │   ├── brand_voice/                anti-AI vocabulary, rhythm, tone
│   │   ├── local_seo_foundations/      E-E-A-T, intent, headings, schema, linking, meta, images
│   │   ├── topic_engineering/          brief template, outline templates, narrative structures
│   │   ├── quality_gates/              5-gate pre-publication system
│   │   └── generation_workflow/        pipeline steps, output format spec
│   └── niche/            swappable per vertical
│       ├── README.md     how niche packs work
│       ├── _template/    blank niche pack to fork
│       └── self-storage/ reference niche pack (full coverage)
├── tools/                8 Python utilities (CLI, JSON output, stdlib only)
├── clients/              per-client YAML files (one per operator)
├── briefs/               article briefs
├── output/               pipeline outputs (per-slug folders)
├── benchmarks/           engine-vs-vanilla comparison runs
├── docs/                 ARCHITECTURE, GETTING_STARTED, DEMO_SCRIPT, PRICING_GUIDE, TROUBLESHOOTING, BUILD_A_NICHE_PACK
├── tests/                smoke tests for tools
├── CLAUDE.md             the engine's brain (loads on every Claude Code session)
├── GETTING_STARTED.md    non-technical install + use guide
├── pyproject.toml
├── requirements.txt
├── env.example.txt
├── LICENSE
└── README.md             this file
```

---

## Slash commands

| Command | What it does |
|---------|--------------|
| `/blog <brief>` | Full pipeline: SERP research -> outline -> draft -> amplify -> scrub -> schema/meta -> audit -> delivery bundle |
| `/topic-research "<keyword>"` | SERP + intent intelligence without writing the article |
| `/client-onboard <slug>` | Guided operator interview; produces `clients/<slug>.yaml` |
| `/benchmark <brief>` | Engine vs vanilla side-by-side comparison; for sales calls |
| `/deliver <slug>` | Assemble the final delivery bundle from a completed pipeline run |

---

## Building a new niche pack (HVAC, dental, law, plumbing, etc.)

The bundled `self-storage` niche pack is the example. To add a new vertical:

1. Copy `knowledge/niche/_template/` to `knowledge/niche/<your-vertical-slug>/`.
2. Fill in each of the 9 niche-specific files. Plan 15-30 hours for a quality pack.
3. Set `niche: <your-vertical-slug>` in your client's yaml.
4. Run `/blog`. The engine picks up the new pack automatically.

See [docs/BUILD_A_NICHE_PACK.md](docs/BUILD_A_NICHE_PACK.md) for the full walkthrough.

High-value verticals to build: HVAC, plumbers, roofers, personal injury attorneys, family law, dentists / orthodontists, med spas, auto mechanics, pest control, landscaping, property management, cleaning services, solar installers, garage door services, tree services, moving companies, locksmiths, pool services.

---

## Costs

The engine runs entirely inside Claude Code. The only cost is Claude API usage through your Claude Code subscription. No third-party services required.

Approximate Claude API cost per article (Sonnet-class model, with prompt caching):
- $1.50-5.00 per article end-to-end through the full pipeline.

At 30 articles per month: ~$45-150 in Claude usage. If you have a Claude Code Pro / Max subscription that includes generous usage, this can be effectively zero marginal cost.

Optional add-ons (only if you turn them on):
- SerpAPI for structured SERP data: ~$50/month
- Originality.ai for post-publication AI scans: ~$0.01 per scan

---

## What this engine is NOT

- Not a single-shot prompt. The pipeline is 7 agents over 6-12 minutes. One-shot generation does not work.
- Not a vertical-agnostic content tool. It is vertical-aware via the niche pack. A missing or shallow niche pack produces shallow output.
- Not a replacement for the operator's voice. The voice fingerprint in client.yaml must reflect real operator interview data.
- Not a content factory at unbounded volume. Plan for 4-30 articles per week per writer.
- Not a publishing tool. The engine produces a delivery bundle; a human or CMS implementer publishes.

---

## See also

- **[GETTING_STARTED.md](GETTING_STARTED.md)** - non-technical install + first-article walkthrough (read this first)
- **[CLAUDE.md](CLAUDE.md)** - the engine's operating brain; loaded on every Claude Code session
- `docs/ARCHITECTURE.md` - full system design
- `docs/BUILD_A_NICHE_PACK.md` - how to adapt the engine to a new vertical
- `docs/DEMO_SCRIPT.md` - how to demo this engine on a sales call
- `docs/PRICING_GUIDE.md` - what to charge clients
- `docs/TROUBLESHOOTING.md` - common issues and fixes
- `knowledge/niche/README.md` - how niche packs work
- `tools/README.md` - tool list and CLI reference

---

## License

MIT. Fork, modify, sublicense, resell. Contributing niche packs back to the repo is welcome but not required.

---

## Engine version

Version: 1.0
Architecture: vertical-agnostic engine + swappable niche packs
Reference niche pack: self-storage (complete)
