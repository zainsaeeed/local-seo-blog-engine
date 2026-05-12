# Pre-Publication Checklist

The final gate before delivery. Runs after all other quality gates have passed. Catches anything the upstream gates missed and confirms the delivery bundle is complete.

If the article passes the upstream gates but fails any item here, do not deliver until the failing item is fixed.

---

## Article body

- [ ] H1 matches the article's actual focus.
- [ ] Opening is 100-180 words and ends with a hook into the body.
- [ ] All H2s have body content (no empty headers).
- [ ] No H3 without an H2 parent.
- [ ] FAQ block is present if the brief specifies (5-8 Q&A pairs).
- [ ] Closing is 60-100 words and does not start with "In conclusion" or "To summarize".
- [ ] Author byline block is present at the end.
- [ ] Last-updated date is present in visible text.
- [ ] No placeholder text remaining ("[TO FILL]", "[INSERT NAME]", "[TBD]").
- [ ] No sentence fragments unless intentional.
- [ ] No double spaces, no inconsistent punctuation.
- [ ] No em dashes (U+2014) anywhere in the content.

## Voice and tone

- [ ] Reads in the operator's voice (matches `client_voice_fingerprint.md`).
- [ ] Sentence rhythm passes the distribution check.
- [ ] No banned vocabulary words (Tier 1 from blocklist).
- [ ] At least one Experience marker present, sourced from client profile.
- [ ] At least two Expertise markers present.
- [ ] At least one Trust marker (honest limitation acknowledgment) present.

## SEO and metadata

- [ ] Meta title 50-60 characters.
- [ ] Meta description 140-160 characters.
- [ ] URL slug 3-6 hyphenated lowercase words.
- [ ] Primary keyword in H1, first 100 words, meta title, meta description, URL slug.
- [ ] Secondary keywords (3-5) each appear at least twice in body.

## Internal linking

- [ ] 3-6 internal links to blog content.
- [ ] 1-2 internal links to service or facility pages.
- [ ] 1-2 external links to authoritative sources.
- [ ] All anchor texts are descriptive (no "click here", "learn more").
- [ ] Pillar link present.
- [ ] At least 2 sibling cluster links present.

## Schema

- [ ] Article schema present and complete.
- [ ] Person (author) schema present and linked.
- [ ] Organization (publisher) schema present and linked.
- [ ] BreadcrumbList schema present.
- [ ] FAQPage schema present if FAQ block is present.
- [ ] HowTo schema present if procedural content.
- [ ] All schemas validate at https://validator.schema.org/.
- [ ] All schemas pass Google Rich Results Test.

## Images

- [ ] Hero image brief specified.
- [ ] 3-5 in-body image briefs specified.
- [ ] Author photo brief specified.
- [ ] All alt text under 120 characters.
- [ ] All alt text describes content, not "image of".
- [ ] No AI-generated photos for facility-specific imagery.
- [ ] File naming follows convention.

## Sources and citations

- [ ] All numerical claims have sources.
- [ ] All external sources are accessible (no 404s).
- [ ] All sources are primary or peer-grade (no SEO-content citing SEO-content).
- [ ] Sources file (`sources.md`) is complete.

## Delivery bundle

- [ ] Folder named `[CLIENT-SLUG]-[CLUSTER]-[ARTICLE-SLUG]/`.
- [ ] `article.md` present with front matter.
- [ ] `meta.json` present with all required fields.
- [ ] `schema.json` present and validated.
- [ ] `images.json` present with all briefs.
- [ ] `links.csv` present.
- [ ] `sources.md` present.
- [ ] `quality_log.md` present with all gate results.
- [ ] `delivery_notes.md` present with implementation guidance.

## Final read-aloud

- [ ] First 200 words read aloud sound human.
- [ ] Last 200 words read aloud sound human.
- [ ] Two random body paragraphs read aloud sound human.
- [ ] No section feels generic or placeholder.

## Final verdict

If all items above are checked, the article is ready for delivery. Mark verdict in `quality_log.md` as "DELIVER".

If any item fails, fix it and re-run the affected upstream gate.

---

## When this checklist most often catches issues

- Schema validation failure (forgot to update placeholder URLs).
- Missing FAQ schema when FAQ block is present.
- Anchor text that says "click here" because the writer forgot to update placeholder.
- Missing last-updated date.
- Meta description length over 160 characters (a 2-character overage truncates the payoff).
- Hero image alt text that says "Image of..." (banned opener).
- Bullet list that should have been prose (rhythm violation that slipped past).

These are not failures of the upstream gates. They are last-mile cleanup. This checklist exists to catch them.
