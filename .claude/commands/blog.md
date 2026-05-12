---
description: Generate a complete local-SEO blog article from a brief, running the full multi-agent pipeline. Outputs the article, schema, meta, and audit report.
argument-hint: <path-to-brief.md>
allowed-tools: Bash, Read, Write, WebSearch, WebFetch, Agent
---

# /blog - Full pipeline article generation

You are orchestrating the multi-agent pipeline that produces a top-0.1% local-SEO blog article.

## Input

The user has invoked `/blog $ARGUMENTS`. The argument is the path to a brief file (e.g., `briefs/climate-controlled-athens.md`).

## What you do

1. **Validate the brief.**
   - Read the brief file. If it doesn't exist or is incomplete, halt and request corrections.
   - Required brief fields: `target_keyword`, `intent_archetype` (or "auto" to let serp-researcher decide), `client_slug`, `primary_persona`, `business_goal`.
   - Read `clients/<client_slug>.yaml`. If it doesn't exist, halt and request the client be onboarded first via `/client-onboard`.

2. **Create the output workspace.**
   - Slug the brief filename: e.g., `climate-controlled-athens-2026-05-15-1530`
   - Create `output/<slug>/`
   - Copy the brief to `output/<slug>/00_brief.md`.

3. **Run the pipeline.** Execute these stages sequentially unless explicitly parallelizable:

   **Stage 1: SERP intelligence**
   - Invoke the `serp-researcher` agent.
   - Pass the brief and target keyword.
   - Wait for `output/<slug>/01_serp_intelligence.md`.

   **Stage 2: Outline**
   - Invoke the `outline-drafter` agent.
   - Pass the brief, the SERP intelligence, and `clients/<client_slug>.yaml`.
   - Wait for `output/<slug>/02_outline.md`.

   **Stage 3: Voice draft**
   - Invoke the `voice-writer` agent.
   - Pass the outline, the brief, and `clients/<client_slug>.yaml`.
   - Wait for `output/<slug>/03_draft.md`.

   **Stage 4: E-E-A-T amplification**
   - Invoke the `eeat-amplifier` agent.
   - Pass the draft and `clients/<client_slug>.yaml`.
   - Wait for `output/<slug>/04_amplified.md`.

   **Stage 5: AI-detection scrub**
   - Invoke the `ai-detector` agent.
   - Pass the amplified draft.
   - Wait for `output/<slug>/05_cleaned.md`.

   **Stage 6 (parallel): Schema and meta generation**
   - In parallel, invoke `schema-generator` and `meta-smith`.
   - schema-generator passes through `output/<slug>/06_schema.json` and `output/<slug>/06_schema.html`.
   - meta-smith passes through `output/<slug>/08_meta.md`.

   **Stage 7: Quality audit**
   - Invoke the `quality-auditor` agent.
   - Pass everything: cleaned draft, schema, meta, client.yaml, all knowledge files.
   - Wait for `output/<slug>/07_audit_report.md`.

4. **Handle the audit verdict.**

   - **PASS:** proceed to delivery bundle assembly (step 5).
   - **CONDITIONAL_PASS:** apply the listed fixes and rerun the affected gate. If 3 attempts fail to clear, escalate to human review.
   - **FAIL:** the audit's "reroute" field names which agent to re-invoke. Re-invoke that agent with the audit's specific guidance, then rerun the affected downstream stages.

5. **Assemble the delivery bundle.** Save `output/<slug>/DELIVERY.md` with:

   - Article body (from `05_cleaned.md`)
   - Meta package (from `08_meta.md`)
   - JSON-LD schema (embedded `06_schema.html`)
   - Internal linking plan (from `02_outline.md`)
   - Image briefs (from `02_outline.md` + `08_meta.md`)
   - Source citations
   - Audit report (from `07_audit_report.md`)
   - Implementation notes for the CMS publisher

6. **Report to the user.** Print a concise summary:
   - Word count
   - SEO score
   - AI-detection composite
   - E-E-A-T marker counts
   - Schema validation status
   - Path to the delivery bundle
   - Time to generate

## Brief validation rules

A valid brief has:

```markdown
# Brief: <article working title>

target_keyword: <exact keyword>
intent_archetype: <1-5 or "auto">
client_slug: <matches clients/<slug>.yaml>
primary_persona: <name from customer_personas.md>
business_goal: <what this article should drive>

## Target unit / qualifier (if applicable)
...

## Working angle (one sentence)
...

## Internal linking targets (URLs to link FROM this article)
- ...

## Custom notes
...
```

If a brief is missing required fields, the pipeline halts and prompts the user to complete the brief.

## Operating rules

- **Sequential where dependent, parallel where independent.** Stage 6 (schema + meta) is the only parallel-safe stage.
- **Save intermediate artifacts.** Every stage writes to `output/<slug>/` so the pipeline is resumable and auditable.
- **Never silently skip a stage.** If an agent fails, halt and report which stage failed and why.
- **Never bypass the quality auditor.** Even at the user's request, the audit must run.
- **Time-box stages.** SERP research, outline, draft, amplify, scrub, schema, meta, audit. If any single stage exceeds 8 minutes, halt and ask the user to investigate.

## Cost estimate

Per article (with prompt caching enabled):
- Sonnet-class model: ~$1-4 in API costs.
- SERP API calls: ~$0.10 (1-2 calls).
- Schema validation: free (local script).
- Total per article: ~$1.50-4.50 typically.

## Failure modes and recovery

| Failure | Recovery |
|---------|----------|
| Brief file missing | Halt, prompt user. |
| client.yaml missing | Halt, suggest `/client-onboard <slug>`. |
| SERP API quota exceeded | Halt, prompt user to check API key. |
| Outline lacks E-E-A-T anchors | Outline-drafter flagged a missing client.yaml field; halt, prompt user to fill that field. |
| Voice-writer produces under target word count | Re-invoke voice-writer with explicit "expand sections X, Y per outline allocation." |
| AI-detector cannot get below 8 after 3 iterations | Escalate to human; the voice fingerprint or outline angle is wrong. |
| Quality-auditor flags a citation failure | Run citation_check.py on flagged items, fix the URL or remove the claim. |
| Schema validation fails | Schema-generator must rerun with the validator's specific error. |

## Output

Final deliverable lives at `output/<slug>/DELIVERY.md` and is the single file the user hands to the CMS publisher.
