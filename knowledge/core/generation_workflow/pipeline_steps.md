# Generation Pipeline: 8 Steps From Brief to Delivery

This is the step-by-step protocol the writer follows for every brief. Each step has a clear input, a clear output, and a clear handoff to the next step. Skipping steps or running them out of order is the most common cause of quality failure.

The pipeline takes a complete brief as input and produces a delivery bundle as output.

---

## Step 1: Brief intake and validation

**Input:** content brief from `05_topic_engineering/content_brief_template.md`.

**Action:**
1. Read the brief end to end.
2. Check that all mandatory fields are filled (target keyword, intent profile, primary persona, outline template, pillar relationship).
3. Identify any gaps or contradictions.
4. If gaps exist: either fill from cluster map and client profile, or send back to strategist with a specific question.
5. If contradictions exist (e.g., intent profile is INFO but the keyword is clearly transactional): send back. Do not improvise.

**Output:** validated brief, ready for execution.

**Quality gate at this step:** the brief must be complete. Incomplete briefs do not enter the pipeline.

---

## Step 2: Knowledge stitching

**Input:** validated brief.

**Action:** load the relevant knowledge base files into working memory.

Always load:
- `00_master_system_prompt.md`
- `01_brand_voice/vocabulary_blocklist.md`
- `01_brand_voice/sentence_rhythm_rules.md`
- `01_brand_voice/client_voice_fingerprint.md`

Load by intent profile:
- The matching outline template from `05_topic_engineering/outline_templates_per_intent.md`.
- The matching narrative structure from `05_topic_engineering/narrative_structures.md`.

Load by topic:
- 1-3 niche knowledge files from `02_niche_self_storage/` based on what the article covers.
- The relevant cluster section from `05_topic_engineering/topic_cluster_map_self_storage.md`.

Load by client:
- `04_client_profile/client_business_dossier.md`
- `04_client_profile/per_location_local_context.md` (only the location relevant to the article)
- `04_client_profile/existing_review_corpus.md` (for authentic customer language)
- `04_client_profile/competitor_dossier.md` (if comparison or local article)

Load reference:
- `99_world_class_self_storage_local_seo_playbook.md` (always available; consulted for technical accuracy)

**Output:** the working knowledge bundle for this brief.

---

## Step 3: SERP intent confirmation and competitor reverse-engineering

**Input:** validated brief plus knowledge bundle.

**Action:**
1. Search the target keyword in Google. Capture the SERP layout.
2. Confirm the intent profile classification matches what the SERP shows.
3. Identify the top 3 ranking pages. Read each. Extract:
   - What they cover well.
   - What they miss.
   - Their structural pattern.
   - Their angle or thesis.
4. Identify the differentiation opportunity: what angle is missing in the SERP that the operator has the credibility to take?
5. If People Also Ask box is present, capture all questions for the FAQ block.
6. Check for AI Overview presence; if present, note the answer pattern.

**Output:** a 200-400 word "SERP intelligence" note feeding into the outline.

**Quality gate:** if the SERP shows no obvious differentiation opportunity (top 3 already cover the topic comprehensively from credible sources), reconsider the brief. Sometimes the right call is to skip the article and pick a different topic from the cluster.

---

## Step 4: Outline construction

**Input:** validated brief, knowledge bundle, SERP intelligence.

**Action:**
1. Copy the matching outline template from `outline_templates_per_intent.md`.
2. Fill in the article-specific H1 (using `meta_formula_library.md` patterns for headlines) and H2 list (using `heading_hierarchy_templates.md`).
3. For each H2, write a 30-50 word note describing what the section will cover, including:
   - Which Experience or Expertise marker (if any) lives in this section.
   - Which client profile reference feeds this section.
   - Which internal links land in this section.
4. Check the outline against the brief's word count target by allocating word counts to each section.
5. Validate the outline:
   - Linear heading hierarchy.
   - Headers vary by family and length.
   - At least 1-2 question-style H2s.
   - No generic placeholders.

**Output:** the working outline.

**Quality gate at this step:** the outline must hit all heading-hierarchy rules from `heading_hierarchy_templates.md` before drafting begins. A weak outline produces weak content.

---

## Step 5: Draft generation

**Input:** working outline plus knowledge bundle.

**Action:** write the article section by section.

Rules during drafting:
- Active vocabulary blocklist enforcement: do not write any Tier-1 banned word.
- Active rhythm awareness: vary sentence lengths within and across paragraphs.
- Active concrete-noun injection: every 100 words has at least one anchor.
- Active client voice match: each paragraph reads like the operator wrote it (or could have).
- Active citation discipline: every number has a source noted in the side-margin (the writer keeps a sources sheet).

Drafting order:
1. Write the first H2 section first (NOT the opening, NOT the closing).
2. Continue through H2s in order.
3. Write the FAQ block.
4. Write the opening last (when you know what the article actually became).
5. Write the closing.
6. Draft the meta title, meta description, URL slug.
7. Draft image briefs.

This sequence prevents the "write the intro, get attached to it, then force the article to match the intro" failure mode.

**Output:** complete draft article body, meta block, image briefs.

---

## Step 6: Quality gate sequence

**Input:** complete draft.

**Action:** run the five quality gates in sequence. Each gate either passes the article on to the next, or returns it for rewriting.

**Gate 6.1:** AI Detection Self-Test (`06_quality_gates/ai_detection_self_test.md`).
- Pass: proceed to 6.2.
- Fail: identify failing layer, rewrite failing passages, rerun gate 6.1.

**Gate 6.2:** E-E-A-T Self-Assessment (`06_quality_gates/eeat_self_assessment.md`).
- Pass: proceed to 6.3.
- Fail: identify failing pillar, inject the missing markers, rerun.

**Gate 6.3:** Fact-Check Protocol (`06_quality_gates/fact_check_protocol.md`).
- Pass: proceed to 6.4.
- Fail: correct the facts, rerun.

**Gate 6.4:** SEO Scoring Self-Audit (`06_quality_gates/seo_scoring_self_audit.md`).
- Pass: proceed to 6.5.
- Fail: identify failing categories, rewrite, rerun.

**Gate 6.5:** Pre-Publication Checklist (`06_quality_gates/pre_publication_checklist.md`).
- Pass: ready for delivery.
- Fail: address remaining items, rerun.

**Output:** quality-gated draft.

**Critical:** failures at any gate result in a rewrite of the failing section. Do not patch with cosmetic fixes. Do not "average out" a failed gate by improving another.

---

## Step 7: External validation

**Input:** quality-gated draft.

**Action:** run external tools as a final check.

1. **Originality.ai or Copyleaks AI detection.** Threshold: under 5 percent AI. If above, return to gate 6.1.
2. **Google Rich Results Test on the schema bundle.** All schemas must validate. If any fail, fix.
3. **SERP simulator on meta title and description.** Verify visual length on desktop and mobile.
4. **Surfer SEO or Clearscope content scoring (if client subscription exists).** Aim for 80+ or A grade.
5. **Schema.org validator on the schema bundle.** All schemas must validate.

**Output:** externally validated draft.

**If any external check fails:** return the article to the appropriate gate. Do not deliver until all external checks pass.

---

## Step 8: Delivery bundle assembly

**Input:** externally validated draft.

**Action:** assemble the complete delivery bundle in the format specified by `output_format_spec.md`.

The bundle contains:
1. The article body in markdown.
2. A `meta.json` with meta title, description, URL slug, OG and Twitter Card data.
3. A `schema.json` with all applicable schemas.
4. An `images.json` (or images directory) with all image briefs and alt text.
5. A `links.csv` with all internal and external links.
6. A `quality_log.md` with each gate's pass/fail report.
7. A `sources.md` with all cited sources.

**Output:** the complete delivery bundle, in a single folder named `[CLIENT]-[CLUSTER]-[ARTICLE-SLUG]/`.

The bundle goes to the client (or to the implementation team) as a single zip or folder.

---

## Pipeline timing

For a 1500-word article, a senior writer working in this Project should complete the pipeline in:

| Step | Time |
|------|------|
| 1: Brief intake | 5-10 minutes |
| 2: Knowledge stitching | 10-15 minutes |
| 3: SERP intelligence | 20-30 minutes |
| 4: Outline construction | 30-45 minutes |
| 5: Draft generation | 90-150 minutes |
| 6: Quality gates | 30-60 minutes |
| 7: External validation | 15-30 minutes |
| 8: Delivery assembly | 15-30 minutes |
| **Total** | **3.5 to 6 hours** |

This is faster than a senior human writer doing equivalent work without the engine (typical 8-15 hours per article at this quality bar). The speed comes from the engine doing the structural and quality work that humans normally do by hand.

The engine does not write faster than a human; the engine writes correctly the first time.

---

## When the pipeline produces a fail

If after multiple gate runs the article still fails:

1. Check whether the brief was complete. Most pipeline failures trace back to incomplete or misframed briefs.
2. Check whether the topic matches the operator's actual experience and authority. Articles outside the operator's lane fail E-E-A-T.
3. Check whether the SERP differentiation opportunity is real. If the top 3 results cover the topic comprehensively, the article cannot win.
4. Reconsider the article's existence. Some briefs are wrong. The right answer is sometimes to abandon the brief and pick a different topic from the cluster.

---

## Pipeline maintenance

Each completed pipeline run logs to a quarterly review:
- Which steps took longest?
- Which gates most often failed?
- Which knowledge files were most consulted?
- Which knowledge files were least consulted?

That data feeds back into:
- Knowledge file updates.
- Template improvements.
- Brief template improvements.
- Gate threshold tuning.

The pipeline is the system. The knowledge base feeds the system. The gates protect the system. Maintenance keeps all three honest.
