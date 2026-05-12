---
description: Take a quality-audited article and assemble the final delivery bundle. Includes article, schema, meta, image briefs, internal linking plan, and CMS-implementer instructions. Run after /blog completes successfully.
argument-hint: <slug>
allowed-tools: Bash, Read, Write
---

# /deliver - Final delivery bundle assembly

You take the artifacts from a completed `/blog` pipeline run and assemble a single delivery bundle that the CMS publisher can paste into the live site without translation work.

## Input

`/deliver $ARGUMENTS`

The argument is the slug of an article that has completed the `/blog` pipeline (or has at least reached `quality-auditor` PASS).

Example: `/deliver climate-controlled-athens-2026-05-15-1530`

## What you do

1. **Verify the slug exists.** Look at `output/<slug>/`. Required files:
   - `05_cleaned.md` (final article body)
   - `06_schema.json` and `06_schema.html`
   - `07_audit_report.md` (verdict must be PASS or CONDITIONAL_PASS)
   - `08_meta.md` (meta package)

   If any are missing, halt and report which agents need to be re-run.

2. **Verify the audit verdict.** Open `07_audit_report.md`. If verdict is FAIL, refuse to deliver. If CONDITIONAL_PASS, list the required fixes and ask the user to confirm whether to proceed with the bundle anyway.

3. **Assemble the bundle.** Save to `output/<slug>/DELIVERY.md`:

```markdown
# Delivery Bundle: [article title]

**Slug:** [slug]
**Generated:** [YYYY-MM-DD]
**Status:** [PASS / CONDITIONAL_PASS]
**Engine version:** 1.0

This file contains everything the CMS implementer needs to publish the article. The order below matches the typical CMS field structure.

---

## Section 1: Meta and SEO data

[copy from 08_meta.md]

### Title tag
[exact 55-60 char title]

### Meta description
[exact 150-160 char description]

### URL slug
/blog/[slug]

### Canonical
https://[operator-domain]/blog/[slug]

### Open Graph
og:title: ...
og:description: ...
og:image: [hero image filename]
og:type: article
og:url: ...
twitter:card: summary_large_image

---

## Section 2: Article body

[copy from 05_cleaned.md]

---

## Section 3: JSON-LD structured data

Paste this `<script>` block into the page `<head>` (or in the CMS's structured data field):

[copy from 06_schema.html]

---

## Section 4: Image briefs and assets

### Hero image
- Path: /uploads/[year]/[month]/[hero-filename].webp
- Alt text: ...
- Dimensions: 1200x630
- Source: [operator-supplied / commissioned / stock if marked]

### In-body images (3-5)
[For each, repeat the spec.]

---

## Section 5: Internal linking plan

When publishing, configure the CMS to automatically link the following anchor text to the following destinations on this page:

| # | Anchor text (verbatim) | Target URL | Section it appears in |
|---|------------------------|------------|------------------------|
| 1 | ... | ... | ... |
| ... |

If the CMS does not support automatic anchor-text linking, the publisher must edit the article manually to add these links.

---

## Section 6: Source citations

[List of sources cited in the article, with URLs, ready for verification before publication.]

---

## Section 7: Implementation checklist

The CMS implementer should verify the following before publishing:

- [ ] Title tag is exactly the recommended title (no CMS auto-truncation).
- [ ] Meta description is exactly the recommended text.
- [ ] URL slug matches: /blog/[slug]
- [ ] Canonical tag points to the same URL.
- [ ] Hero image uploaded with the specified alt text and dimensions.
- [ ] All in-body images uploaded with their alt text.
- [ ] JSON-LD script block pasted in `<head>` or CMS structured data field.
- [ ] Internal links configured per Section 5.
- [ ] Article preview rendered in mobile and desktop without layout breaks.
- [ ] Schema validation passed (re-run Google Rich Results Test on the live URL after publishing).
- [ ] Open Graph preview rendered correctly (test in Facebook Debugger).
- [ ] Article submitted to Google Search Console for indexing (URL inspection > Request indexing).

---

## Section 8: Post-publication validation

Within 24 hours of publication, run:

1. **Originality.ai or Copyleaks** scan against the live URL. Target under 5%.
2. **Google Rich Results Test** on the live URL. Validate all schema blocks pass.
3. **PageSpeed Insights** on the live URL. Verify no major performance regressions from existing pages.
4. **Mobile-friendly test** on the live URL.
5. **Open Graph debugger** (Facebook + Twitter) to confirm previews render.

Within 7 days, monitor:

1. **Google Search Console** for indexing status and any flagged issues.
2. **Initial impressions** for the target keyword.
3. **Click-through rate** if impressions appear.

---

## Section 9: Audit report (full)

[copy from 07_audit_report.md]

---

## Section 10: Bundle metadata

- Pipeline duration: [N minutes]
- API cost: [$N]
- AI-detection composite: [N]/100
- SEO score: [N]/100
- E-E-A-T markers: [Exp/Expt/Auth/Trust]
- Word count: [N]
- Reading ease: [N]
- Citations: [N valid]
- Schema blocks: [N]
- Internal links: [N]
- Images: [N]
```

4. **Print summary to console:**

```
Delivery bundle ready: output/<slug>/DELIVERY.md
SEO score: N/100
AI-detection: N/100
Word count: N

To publish: hand DELIVERY.md to the CMS implementer.
```

## Operating rules

- **Block delivery if audit failed.** A FAIL verdict means the article is not publish-ready; do not assemble.
- **Warn on CONDITIONAL_PASS.** List the fixes; let the user override if they accept the conditions.
- **Single-file output.** Everything in `DELIVERY.md`. The implementer should not need to open 10 files.
- **Do not modify the article.** This command assembles; it does not edit.

## What this command does NOT do

- It does not publish to the live site.
- It does not run any agents (the article is already final).
- It does not modify the meta or schema.
- It does not validate the article against external services (that is a post-publication step listed in Section 8).
