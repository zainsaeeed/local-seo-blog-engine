---
description: Run the engine and a vanilla-LLM control on the same brief. Score both against AI detection, SEO, E-E-A-T, and readability. Output a side-by-side comparison report. The sales-call demo weapon.
argument-hint: <path-to-brief.md>
allowed-tools: Bash, Read, Write, WebSearch, WebFetch, Agent
---

# /benchmark - Engine vs vanilla side-by-side

You run the same brief through (a) the full multi-agent engine and (b) a single-prompt vanilla-LLM control, then score both with the same rubric. The output is a side-by-side comparison report designed for the sales call.

## Input

`/benchmark $ARGUMENTS`

The argument is a brief file path, same format as `/blog`.

## What you do

1. **Validate the brief** (same as `/blog`).
2. **Create the workspace** at `benchmarks/<slug>-<YYYYMMDD-HHMM>/` with two subfolders: `engine/` and `vanilla/`.
3. **Run the engine pipeline** (same as `/blog`) writing to `benchmarks/<slug>/engine/`.
4. **Run the vanilla control.** Use a single prompt to a fresh Claude (no agent context, no knowledge base) asking it to write the same article. The vanilla prompt is below. Save to `benchmarks/<slug>/vanilla/draft.md`.
5. **Score both articles** with the same rubric:
   - AI-detection composite (run `tools/ai_heuristic.py` on both)
   - SEO score (apply `06_quality_gates/seo_scoring_self_audit.md` rubric to both)
   - E-E-A-T marker count (count Experience, Expertise, Authority, Trust markers in both)
   - Flesch reading ease (run `tools/flesch_score.py` on both)
   - Word count
   - Concrete-noun anchor density (per 100-word window)
   - Citation count and validity
   - Schema completeness (engine has it; vanilla likely does not)
6. **Generate the comparison report** at `benchmarks/<slug>/COMPARISON.md`.

## Vanilla control prompt

The control prompt represents what a competent freelance writer or basic LLM workflow would produce. Save it to `benchmarks/<slug>/vanilla/prompt.md` and execute it.

```
You are a content writer for a local business in [vertical]. Write a blog post on the following topic. Target around [word count] words. Make it informative and SEO-friendly.

Topic: [target_keyword]
Audience: people looking for [vertical] information
Brand: a local independent [vertical] operator (assume typical features)

Write the article.
```

This prompt has no knowledge base, no quality gates, no client.yaml, no SERP research, no voice fingerprint. It represents the "naive LLM workflow" that the engine outperforms.

## Comparison report structure

Save to `benchmarks/<slug>/COMPARISON.md`:

```markdown
# Engine vs Vanilla Benchmark: [target keyword]

**Brief:** [brief filename]
**Run date:** [YYYY-MM-DD HH:MM PKT]
**Engine version:** 1.0
**Vanilla model:** [model name + version]

---

## Headline scores

| Metric | Engine | Vanilla | Delta |
|--------|--------|---------|-------|
| AI-detection composite (lower = better) | N | N | -N |
| SEO score (higher = better) | N/100 | N/100 | +N |
| E-E-A-T markers (Exp/Expt/Auth/Trust) | N/N/N/N | N/N/N/N | +N |
| Flesch reading ease | N | N | +/-N |
| Word count | N | N | N |
| Concrete-noun anchors per 100w | N | N | +N |
| Citation count (valid) | N | N | +N |
| Schema blocks (validated) | N | 0 | +N |

## Verdict

[One paragraph plain-language verdict for non-technical readers. Example: "The engine produced an article that scored 87/100 on the SEO rubric and 4% on AI detection. The vanilla control scored 62/100 and 47% on AI detection. The engine version is publish-ready; the vanilla version is not."]

---

## Side-by-side excerpts

### Lead paragraph

**Engine:**
> [first 80 words of engine article]

**Vanilla:**
> [first 80 words of vanilla article]

### How they handle the same H2

[Pick the same H2 in both. Show both versions.]

**Engine:**
> [excerpt]

**Vanilla:**
> [excerpt]

### Citations

**Engine:** [N citations to primary sources, all linked]
**Vanilla:** [N citations or "no citations"]

### E-E-A-T marker comparison

**Engine - Experience marker example:**
> "After 14 years of running storage in Athens, the lien process is the single most misunderstood part..."

**Vanilla - Experience marker example:**
> [Likely none, or generic "we have years of experience"]

---

## Why the engine wins

1. **Knowledge-base depth.** Engine reads 28 specialized files; vanilla has no domain knowledge.
2. **Multi-pass quality.** Engine drafts, amplifies, scrubs, and audits in 6 specialist passes; vanilla writes once.
3. **Live SERP research.** Engine runs a live SERP audit; vanilla guesses what to say.
4. **Real client data.** Engine pulls operator-specific facts from client.yaml; vanilla invents generic placeholders.
5. **Quality gates.** Engine refuses to deliver below the SEO 80 threshold; vanilla has no threshold.
6. **Pre-validated schema.** Engine produces JSON-LD that passes Google Rich Results; vanilla typically produces no schema.

## Cost comparison

| Metric | Engine | Vanilla |
|--------|--------|---------|
| API cost | ~$2-5 | ~$0.30 |
| Time | ~6-12 min | ~1 min |
| Output value | publish-ready | requires 2-4 hr human edit to be publishable |
| Effective cost | ~$5 + 5 min review | ~$0.30 + $200 in editor labor |

The engine is more expensive per generation but cheaper per published article.

---

## Files in this benchmark run

- Brief: `benchmarks/<slug>/brief.md`
- Engine pipeline outputs: `benchmarks/<slug>/engine/`
- Vanilla output: `benchmarks/<slug>/vanilla/`
- Scoring data: `benchmarks/<slug>/scores.json`
```

## Operating rules

- **Use the same brief for both.** No fairness shortcut; the comparison must be apples-to-apples.
- **Run the vanilla control with no system prompt advantages.** The control is the naive baseline.
- **Score both with the same script.** Manual scoring biases the result; use the same `tools/benchmark.py` runner against both.
- **Save the data.** The benchmark folder is the demo asset; preserve it for the sales call.

## When to use

- Before a high-value sales call with a prospective client.
- To produce marketing case studies.
- To demonstrate the engine's value to a partner who wants to white-label it.
- To track engine improvements over time (run a benchmark monthly on a fixed brief; chart the score progression).

## What this command does NOT do

- It does not run multiple engine variations against each other.
- It does not auto-generate the demo presentation; it produces the data, you produce the slides.
- It does not modify the engine; it audits it.
