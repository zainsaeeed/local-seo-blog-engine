# Output Format Specification

Every blog deliverable from this engine follows this exact format. Consistency makes implementation predictable and lets the implementation team paste content into the CMS without translation work.

---

## Folder structure

Each delivered article is one folder named:

```
[CLIENT-SLUG]-[CLUSTER]-[ARTICLE-SLUG]/
```

Example:

```
frisco-storage-cluster1-5x10-vs-10x10-storage/
```

Inside the folder:

```
frisco-storage-cluster1-5x10-vs-10x10-storage/
├── article.md             [the article body in markdown]
├── meta.json              [meta title, description, slug, OG, Twitter Card]
├── schema.json            [all JSON-LD schemas]
├── images.json            [image briefs and alt text]
├── links.csv              [all internal and external links]
├── sources.md             [cited sources with URLs]
├── quality_log.md         [gate pass/fail report]
└── delivery_notes.md      [implementation notes for the dev team]
```

---

## article.md format

Markdown, with this exact structure:

```markdown
---
title: [Article H1]
slug: [URL slug]
author: [Author Name]
date_published: [YYYY-MM-DD]
date_modified: [YYYY-MM-DD]
category: [Cluster name from topic map]
tags: [3-7 tag tokens]
word_count: [integer]
target_keyword: [primary keyword]
intent_profile: [A through G]
---

# [Article H1]

[OPENING - 100-180 words depending on template]

## [H2.1]

[body...]

## [H2.2]

[body...]

[continue for all H2s]

## Common questions

### [FAQ Question 1]

[FAQ Answer 1, 50-200 words]

### [FAQ Question 2]

[FAQ Answer 2]

[continue for all FAQ pairs]

[CLOSING - 60-100 words]

---

**About the author:** [Author byline block, 1-3 sentences]

**Last updated:** [YYYY-MM-DD]
```

Notes:
- Front matter is required.
- Headings are markdown native (`#`, `##`, `###`).
- Internal links are markdown native: `[anchor text](destination URL)`.
- External links are markdown native; the implementation team will add `target="_blank"` based on the `links.csv`.
- Images are NOT placed inline in `article.md`. Image briefs go in `images.json`. The implementation team places images according to the position notes.

---

## meta.json format

```json
{
  "meta_title": "[50-60 chars]",
  "meta_description": "[140-160 chars]",
  "url_slug": "[3-6 hyphenated words]",
  "canonical_url": "https://[client-domain]/blog/[slug]/",
  "og_title": "[same as meta_title or social variant]",
  "og_description": "[same as meta_description or social variant]",
  "og_image": "https://[client-domain]/[hero-image-url]",
  "og_image_alt": "[hero alt text]",
  "og_type": "article",
  "og_site_name": "[Client Brand Name]",
  "twitter_card": "summary_large_image",
  "twitter_site": "@[brand handle]",
  "twitter_title": "[same as og_title]",
  "twitter_description": "[same as og_description]",
  "twitter_image": "[same as og_image]"
}
```

---

## schema.json format

A single JSON-LD `@graph` containing all applicable schemas:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      ...
    },
    {
      "@type": "Person",
      ...
    },
    {
      "@type": "Organization",
      ...
    },
    {
      "@type": "BreadcrumbList",
      ...
    },
    {
      "@type": "FAQPage",
      ...
    }
  ]
}
```

Schemas referenced via `@id`. See `03_local_seo_foundations/schema_markup_library.md` for templates.

The implementation team places this entire block in a single `<script type="application/ld+json">` tag in the page head.

---

## images.json format

```json
{
  "hero": {
    "position": "above_h1",
    "subject": "[concrete description]",
    "style": "[real photo or illustration]",
    "mood": "[mood descriptor]",
    "must_include": "[required element]",
    "must_not_include": "[forbidden element]",
    "alt_text": "[8-15 words]",
    "caption": "[optional]",
    "file_name_suggestion": "[location-or-topic]-[descriptor]-1200x630.webp",
    "dimensions": "1200x630",
    "status": "[needed-create | in-library:asset-id | client-provides]"
  },
  "body_1": {
    "position": "after_h2_1",
    "subject": "...",
    ...
  },
  "body_2": {
    "position": "before_h2_4",
    ...
  },
  "author_photo": {
    "position": "byline_block",
    "subject": "[Author Name]",
    "alt_text": "[Author Name], [Role]",
    "file_name_suggestion": "[author-slug]-headshot-400x400.jpg",
    "dimensions": "400x400",
    "status": "[client-provides | in-library]"
  }
}
```

---

## links.csv format

```
anchor_text,destination_url,link_type,position,open_in_new_tab,nofollow
"unit-size calculator",https://[client-domain]/tools/unit-size-calculator/,resource,paragraph_3,no,no
"climate-controlled units in Frisco",https://[client-domain]/units/climate-controlled-frisco/,service,paragraph_8,no,no
"Self Storage Association industry data",https://www.selfstorage.org/research,external,paragraph_5,yes,no
"how to pack vertical for storage",https://[client-domain]/blog/pack-vertical-storage/,sibling,paragraph_11,no,no
"complete Plano storage guide",https://[client-domain]/blog/plano-storage-guide/,pillar,paragraph_2,no,no
```

Columns:
- `anchor_text`: the visible text of the link.
- `destination_url`: the absolute URL.
- `link_type`: pillar / sibling / service / facility / resource / external.
- `position`: where in the article (paragraph number, section name, or other identifier).
- `open_in_new_tab`: yes for external, no for internal.
- `nofollow`: rare; default no.

---

## sources.md format

```markdown
# Sources Cited

## Industry data
- Self Storage Association 2024 industry report. https://www.selfstorage.org/research/2024-report. Cited in: section "What is unique about storage in [City]" for the 90 percent occupancy stat.
- Yardi Matrix self-storage outlook Q4 2024. https://www.yardimatrix.com/.... Cited in: section "Real prices in [City]" for the price-per-square-foot benchmark.

## Government and regulatory
- Texas Property Code 59.041 (self-storage liens). https://statutes.capitol.texas.gov/.... Cited in: FAQ "What happens if I miss a payment".

## Peer publications
- Sterling Sky review-velocity study, 2025. https://www.sterlingsky.ca/.... Cited in: section "How [operator] does reviews".

## Internal data
- [Operator] facility climate logs, January 2024 to December 2024. Internal source. Cited in: section "Climate control case study".
- [Operator] customer interview with Sarah Chen (anonymized), August 2024. Internal source. Cited in: section "What climate control actually delivers".

## Notes
- All publicly cited sources verified accessible as of [delivery date].
- Internal sources kept on file; available to the operator on request.
- No source older than 2 years for industry data unless explicitly noted.
```

---

## quality_log.md format

```markdown
# Quality Gate Log

**Article:** [title]
**Article ID:** [unique ID]
**Delivery date:** [YYYY-MM-DD]

## Gate 1: AI Detection Self-Test

| Layer | Status | Notes |
|-------|--------|-------|
| 1.1 Vocabulary blocklist | PASS | Zero Tier-1 hits. |
| 1.2 Em dash check | PASS | Zero hits. |
| 1.3 Sentence rhythm | PASS | Distribution: 22% short, 48% mid, 22% long, 8% very long. Adjacent variance OK. |
| 1.4 Tier-3 anti-patterns | PASS | No symmetric paragraph runs. No bullet overuse. |
| 1.5 Concrete-noun density | PASS | 92% of 100-word chunks contain anchor. |
| 1.6 Read-aloud | PASS | Flowed cleanly on three reads. |
| 1.7 External AI detection | PASS | Originality.ai score: 3.1% AI. |

## Gate 2: E-E-A-T Self-Assessment

| Pillar | Status | Notes |
|--------|--------|-------|
| Experience marker present | PASS | Sarah Chen case in section 4. |
| Experience load-bearing | PASS | Section's argument depends on the case. |
| Two Expertise markers | PASS | Climate range spec (58-78F), monthly logging operational detail. |
| All numbers sourced | PASS | All 7 numbers traced to sources.md. |
| Author byline real | PASS | [Author Name], [Role], 12 years. |
| Schema chain valid | PASS | All 5 schemas validate; @id linking correct. |
| Trust limitation marker | PASS | "For a tenant storing winter clothes, climate control would not be worth it." |
| Last-updated date set | PASS | 2026-05-03. |

## Gate 3: Fact-Check

| Check | Status | Notes |
|-------|--------|-------|
| All numerical claims verified | PASS | 7 claims, all sourced and accurate as of delivery. |
| All cited sources accessible | PASS | All 5 external URLs returned 200. |
| All proper names spelled correctly | PASS | Cross-referenced against client profile. |

## Gate 4: SEO Scoring Self-Audit

| Category | Score |
|----------|-------|
| Keyword targeting | 10/10 |
| Keyword density | 9/10 |
| Heading structure | 10/10 |
| Internal linking | 9/10 |
| External linking | 5/5 |
| Word count and depth | 10/10 |
| Schema markup | 10/10 |
| Meta and URL | 10/10 |
| Image and alt | 10/10 |
| Readability | 14/15 |
| **Total** | **97/100** |

## Gate 5: Pre-Publication Checklist

| Item | Status |
|------|--------|
| Final read-through complete | PASS |
| Sources file complete | PASS |
| Schema validated externally | PASS |
| Meta tested in SERP simulator | PASS |
| Delivery bundle complete | PASS |

## Final verdict

DELIVER.
```

---

## delivery_notes.md format

```markdown
# Implementation Notes

**Article:** [title]
**Target publish date:** [YYYY-MM-DD]
**Implementation team:** [team or contact]

## Critical implementation steps

1. Place the schema.json contents in a single `<script type="application/ld+json">` tag in the page head.
2. Use the `meta.json` for all meta tags and Open Graph tags.
3. Place hero image at the position specified in `images.json`.
4. Place body images at the positions specified in `images.json`. Lazy-load all body images. Eager-load hero only.
5. Apply internal links per `links.csv`. Verify all destination URLs resolve before publishing.
6. External links open in new tab (per `links.csv`).
7. Set the canonical URL to `https://[domain]/blog/[slug]/`.

## Pre-publish verification

Before clicking publish:
- [ ] Schema validates on Google Rich Results Test.
- [ ] All internal links resolve (no 404s).
- [ ] Images render at correct sizes.
- [ ] Page passes Mobile-Friendly Test.
- [ ] Page passes Core Web Vitals: LCP under 2.5s, INP under 200ms, CLS under 0.1.
- [ ] Article appears in XML sitemap within 24 hours.
- [ ] IndexNow ping sent (if CMS supports it).

## Post-publish

- Submit URL to Google Search Console for indexing.
- Add to Looker Studio dashboard tracking.
- Schedule first organic-rank check at day 7, 14, 30.
- Schedule first AI Overview citation check at day 14 (using Otterly.ai if available).

## Updates

If the article is updated after publish:
- Update `dateModified` in schema.
- Update visible "Last updated" date.
- If the update is material (more than 10 percent of the article changed), re-submit to Search Console.
```

---

## Why this format

This output format exists for three reasons:

1. **Predictability for the implementation team.** They never have to translate or guess. Every delivery looks the same.
2. **Auditability for the operator.** The quality log and sources file give the operator full visibility into what was checked and what was cited.
3. **Reusability for future content.** The structured outputs (meta.json, schema.json, links.csv) can be programmatically reused for category pages, sitemaps, and analytics.

If a delivery does not follow this format exactly, it goes back to the writer for reformatting before it goes to the client.
