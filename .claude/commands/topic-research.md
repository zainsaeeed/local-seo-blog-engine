---
description: Research a target keyword without writing the article. Returns SERP intelligence, intent classification, competitor archetype analysis, recommended angle, and word count target. Useful for content planning before committing to a brief.
argument-hint: "<keyword>" [city]
allowed-tools: Bash, Read, Write, WebSearch, WebFetch, Agent
---

# /topic-research - Pre-brief topic intelligence

You research a target keyword and return the intelligence pack without writing the article. Use this command to plan the editorial calendar, sense-check a content idea, or decide whether a topic is worth pursuing.

## Input

`/topic-research $ARGUMENTS`

The argument is the target keyword in quotes, optionally followed by a city. Examples:
- `/topic-research "climate-controlled storage units"`
- `/topic-research "5x10 storage cost" "Athens, GA"`
- `/topic-research "self storage lien laws texas"`

## What you do

1. **Parse the arguments.** Extract the keyword and optional city.
2. **Invoke the `serp-researcher` agent** with the keyword (and city if provided).
3. **Wait for the SERP intelligence report.**
4. **Return a concise summary to the user** with these fields:

```markdown
# Topic Research: [keyword]

## Quick verdict
**Worth pursuing?** YES / MAYBE / NO
**Reasoning:** [one sentence]

## Intent
**Archetype:** [1-5]
**Type:** [transactional / local+qualifier / informational / comparison / regulatory]

## SERP landscape
- **Dominant archetype:** [REIT / Aggregator / Independent / Publisher]
- **Local Pack:** [present / absent]
- **Featured Snippet:** [present and held by [domain] / open]
- **AI Overview:** [present / absent]
- **PAAs:** [count]
- **Average top-3 word count:** [N]

## Recommended approach
**Differentiation angle:** [one paragraph]
**Word count target:** [N]
**Outline template to use:** [A-G from outline_templates_per_intent.md]
**Persona to lead with:** [persona name]

## Pre-brief checklist (what client.yaml must support)
- [ ] [Field 1 the brief / draft will need]
- [ ] [Field 2]
- [ ] [...]

## Estimated effort
- Brief writing: [N] hours
- Pipeline execution: [N] minutes
- Implementation: [N] hours
- Total: [N] hours / [N] dollars at agency rate

## Full SERP report
[Path to the saved report at `output/_research/<slug>/01_serp_intelligence.md`]
```

5. **Save the full SERP report** to `output/_research/<slug>/01_serp_intelligence.md` for later reference.

## Operating rules

- **No writing.** This command never invokes the voice-writer, eeat-amplifier, or downstream agents.
- **Save the research.** The user may use this report to draft a real brief later. Save under `output/_research/` to distinguish from real article runs.
- **Concise verdict first.** The "Quick verdict" line should answer whether to pursue. The user should be able to make the decision from the first 3 lines.

## When to use

- Before writing a brief, to confirm the topic is winnable.
- When planning a content calendar across 10-50 topics, to triage.
- When the user wants to know what an article will look like before committing.
- When debating between two competing topics for the same publication slot.

## What this command does NOT do

- It does not generate the article.
- It does not write the brief.
- It does not invoke the full pipeline.
- It does not validate the operator's data fitness for the topic (only the SERP-side fitness).
