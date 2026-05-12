# Troubleshooting

Common issues running the engine and how to fix them.

---

## Setup issues

### `python tools/<script>.py` returns "command not found"

**Cause:** Python not on PATH, or wrong Python version.

**Fix:**
```bash
python --version  # must be 3.11+
which python      # confirm location
```

If you have multiple Python installs, use the explicit interpreter:
```bash
python3 tools/ai_heuristic.py --input ... --output ...
```

### Tool imports fail

**Cause:** running scripts from outside the engine root.

**Fix:** run all tool commands from the engine root directory.

```bash
cd local-seo-blog-engine/
python tools/ai_heuristic.py --input ... --output ...
```

### `/blog` slash command not recognized

**Cause:** Claude Code is not loading the engine's `.claude/` directory.

**Fix:**
- Confirm you're running `claude` from the engine root.
- Confirm `.claude/commands/blog.md` exists.
- Restart Claude Code.

---

## Pipeline issues

### serp-researcher fails with "no SERP provider credentials"

**Cause:** no `SERPAPI_KEY` and no `DATAFORSEO_LOGIN`/`DATAFORSEO_PASSWORD` env vars.

**Fix:** either:
1. Set `SERPAPI_KEY` in your `.env` (recommended; copy from `env.example.txt`).
2. Or set `DATAFORSEO_LOGIN` and `DATAFORSEO_PASSWORD`.
3. Or accept the WebSearch fallback (slower, less structured).

### outline-drafter halts with "missing client.yaml field"

**Cause:** the outline depends on a client.yaml field that's missing or `<MISSING>`.

**Fix:** open the named field in `clients/<slug>.yaml`. Fill it. Re-run `/blog`.

If you genuinely don't have the data:
- Operator needs to provide it (call them).
- Or the article topic is wrong for this client (pick a different topic that doesn't depend on that field).

### voice-writer produces an article that doesn't sound like the operator

**Cause:** `client.yaml.voice` is too thin or generic.

**Fix:** rebuild the voice fingerprint with a real 30-min operator interview. Capture verbatim phrases, hot takes, and at least one example quote. The voice-writer needs source material; it cannot invent a voice.

### ai-detector cannot get composite score below 8

**Cause:** the underlying outline or voice fingerprint is wrong, not the rewrite layer.

**Fix:**
- Look at which rules keep failing (in the detection log).
- If rule 1 (lead-paragraph specificity) keeps failing: outline lead is too generic. Reroute to outline-drafter.
- If rule 4 (concrete-noun density) keeps failing: client.yaml is sparse on named places, named employers, named features. Rebuild the local-context section.
- If rule 5 (personal voice) keeps failing: voice fingerprint is too corporate. Rebuild the voice domain.

### quality-auditor returns FAIL on Gate 5 (SEO score)

**Cause:** the article structure or content is missing one of the 10 SEO categories.

**Fix:** open the audit report; each failing category lists the line-level finding. Common fixes:
- Missing FAQ section: add one matching the SERP PAAs.
- Missing internal links: outline didn't specify any; rerun outline-drafter with `--require-links 5`.
- Heading hierarchy off: too many H1s or no H3s; rerun voice-writer with explicit hierarchy guidance.

### quality-auditor returns FAIL on Gate 4 (citation check)

**Cause:** one or more cited URLs returned non-2xx.

**Fix:** open `output/<slug>/05c_citations.json`. For each failed URL:
- Verify in a browser. If the URL is genuinely dead, find a replacement source.
- If the URL is paywalled or rate-limited, mark in the article as "subscription required."
- If the failure was a transient network error, re-run `python tools/citation_check.py`.

### schema-generator validation fails

**Cause:** missing required field in client.yaml that the schema needs (publisher.url, publisher.logo, address fields).

**Fix:** the validator output names the missing field. Add it to client.yaml. Re-run schema-generator (or rerun /blog from Stage 6).

---

## Performance / cost issues

### Pipeline takes >15 minutes per article

**Cause:** likely SERP research is slow (large top-N) or voice-writer is iterating heavily.

**Fix:**
- Lower `--num` on the SERP fetch (default 10; 5 is usually enough).
- Reduce article word count target (don't target 3000+ unless intent requires it).
- Pre-validate brief: a brief that under-specifies the angle forces voice-writer to iterate.

### API costs are higher than expected

**Cause:** prompt caching not enabled, or large knowledge base reads are not cached.

**Fix:**
- Confirm prompt caching is enabled in Claude Code settings.
- The first run on a new client.yaml will be more expensive (cache miss). Subsequent runs hit cache.
- If costs persist: reduce knowledge base size by removing files not relevant to your most-published article types.

### SerpAPI quota exceeded

**Cause:** too many SERP fetches for the plan tier.

**Fix:**
- Upgrade to a higher SerpAPI tier (~$50-150/month is typical).
- Or cache SERP results for 24-48 hours: re-running the same brief shouldn't re-fetch the SERP.
- Or fall back to DataForSEO (cheaper at scale).

---

## Content quality issues

### Articles all start to feel similar across briefs

**Cause:** voice fingerprint is too rigid; outline templates A-G are getting stuck on one or two patterns.

**Fix:**
- Audit the briefs. Are they too similar in intent / topic? Diversify the content calendar.
- Audit the voice fingerprint. Is it specific enough? Look at `tone_calibration_examples.md` for what good fingerprints contain.
- Audit which outline templates are getting picked. If 8 out of 10 articles use template C, the topic mix is too narrow.

### Originality.ai scores fluctuate (sometimes 3%, sometimes 15%)

**Cause:** Originality.ai's classifier is non-deterministic; minor wording differences can flip results.

**Fix:**
- Run 2-3 Originality.ai scans per article and take the worst score.
- If scores consistently above 10%: the engine's local heuristic isn't catching enough; tune `tools/ai_heuristic.py` thresholds.
- If scores consistently 3-7%: that's fine; you're well within the safe band.

### Operator says "this doesn't sound like me"

**Cause:** voice fingerprint mismatch.

**Fix:**
- Re-do the operator interview with audio recording.
- Have the operator read 3 paragraphs of the article aloud and mark which sentences they would never say.
- Update the voice fingerprint with the patterns they reject and the patterns they prefer.
- Re-run /blog on the same brief.

If the operator continues to say "this doesn't sound like me" after 2 voice fingerprint rebuilds, the issue is likely that they cannot articulate their voice in writing. Workaround: have them mark up an existing competitor article with what they'd change. Use that as voice signal.

---

## Specific Claude Code issues

### Permissions prompts on every Bash call

**Cause:** `.claude/settings.json` doesn't allowlist the engine's standard tool calls.

**Fix:** confirm `.claude/settings.json` has the `Bash(python tools/*.py *)` allow rule. If yes, restart Claude Code. The settings file is read at startup.

### Subagent invocations time out

**Cause:** the subagent's task is too large for one session, or the tools the subagent needs are not allowlisted at subagent level.

**Fix:** subagents inherit the parent's permission model. If the parent has `Bash(python tools/*.py *)` allowed, the subagent can call tools too. If timing out: split the brief into smaller scope (e.g., shorter target word count).

### Output files not appearing where expected

**Cause:** the agent is writing to a relative path that resolves differently than expected.

**Fix:** all engine paths are relative to the engine root. Run Claude Code from the engine root. Do not cd into subfolders during a pipeline run.

---

## Where to get help

- The agent prompts in `.claude/agents/*.md` document each agent's expected behavior. Compare your pipeline run against the documented behavior.
- The architecture doc (`docs/ARCHITECTURE.md`) walks through the full pipeline including failure modes per stage.
- Smoke tests (`tests/smoke_test.py`) verify the tools work; if smoke tests fail, the tools are the issue, not the pipeline.

If you find a bug not documented here, file an issue with:
- The exact slash command run.
- The brief and client.yaml (sanitized).
- The output folder.
- Which stage failed and the error message.
