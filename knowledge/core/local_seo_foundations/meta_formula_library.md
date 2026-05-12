# Meta Formula Library

The meta title, meta description, and URL slug are three short pieces of text that decide whether a search result gets clicked. They are also the most common place where AI-generated content gets caught: keyword-stuffed titles, generic descriptions, and slugs that read like spam.

This file gives the formulas. Every blog uses one of these patterns.

---

## Meta title

### Constraints

- Length: 50-60 characters (Google truncates at ~60 in most SERPs).
- Primary keyword present once, naturally, near the front.
- Brand name at the end, separated by a pipe, only when length permits.
- No keyword stuffing.
- Title case for blog content (capitalize major words).

### Patterns

**Pattern 1: Question title (good for FAQ-flavored INFO articles)**
- Format: "[Question]? | [Brand]"
- Example: "Does Climate Control Matter for Vinyl Records? | Frisco Storage"
- Use when: the article directly answers a single reader question.

**Pattern 2: Comparison title (good for EVAL articles)**
- Format: "[A] vs [B]: [Angle] | [Brand]"
- Example: "5x10 vs 10x10 Storage: Real Cost Difference | Frisco Storage"
- Use when: the article is a head-to-head comparison.

**Pattern 3: Number title (good for list articles)**
- Format: "[Number] [Things] [Audience] [Action]: [Year if relevant]"
- Example: "7 Mistakes That Void Your Tenant Insurance"
- Use when: the article is a list with discrete items.
- Caution: AI overuses number titles. Limit to 1 in 5 articles maximum.

**Pattern 4: How-to title (good for HowTo / USE articles)**
- Format: "How to [Task] [Modifier]: [Brand or Specifier]"
- Example: "How to Pack a 10x10 Storage Unit Without Damage"
- Use when: article is genuinely procedural.

**Pattern 5: Local-modifier title (good for LP-Y articles)**
- Format: "[Topic] in [City]: [Specific Angle]"
- Example: "RV Storage in Plano: Sizing for 30-Foot Class A"
- Use when: targeting a local-pack-triggering keyword.

**Pattern 6: Declarative claim title (good for pillar/INFO content with a take)**
- Format: "[Strong claim or statement]"
- Example: "Most Self-Storage Renters Pick the Wrong Size"
- Use when: the article makes a defensible argument and wants to draw click-through with the take.

### Anti-patterns to flag

- Title with "Ultimate Guide" or "Complete Guide" (overused, AI-tell).
- Title with "Everything You Need to Know" (banned: empty promise).
- Title that repeats the primary keyword twice.
- Title that ends with the brand name when length is already at 60 chars (drop the brand).
- Title that starts with the brand name (waste of valuable left-side real estate).
- Title with a year in it when the content is not year-dependent (e.g., "2026" added cosmetically).

---

## Meta description

### Constraints

- Length: 140-160 characters.
- Includes the primary keyword once, naturally.
- Includes a click-trigger: a number, a counterintuitive claim, or a specific takeaway.
- Does not pre-summarize; teases.
- Does not end with a generic CTA ("Learn more", "Read more", "Visit us today").
- Active voice.

### Patterns

**Pattern 1: Counterintuitive setup**
- Format: "[Conventional belief]. [Counter]. [Specific payoff]."
- Example: "Most Plano renters pick a 10x10 because it sounds like 'one bedroom.' The math works out differently. Here's the size that actually fits."
- Use when: the article has a real take.

**Pattern 2: Specific-number payoff**
- Format: "[Number] [Things] that [Outcome]."
- Example: "7 storage mistakes that void your tenant insurance and the 3-minute fix for each."
- Use when: list article with quantified value.

**Pattern 3: Direct-question setup**
- Format: "[Question]? [Short answer]. [Promise of detail]."
- Example: "Does climate control matter for vinyl records? Yes, but only above 90 degrees. Here's the real range that actually damages LPs."
- Use when: FAQ-flavored or question-targeting article.

**Pattern 4: Local-specific hook**
- Format: "[Local-specific claim]. [Detail]."
- Example: "Plano storage prices have shifted 12% since the Toyota campus opened. Here's what's actually happening to inventory near 15th Street."
- Use when: local article with a real local-data hook.

### Anti-patterns to flag

- Description that starts with "Looking for [topic]?" (banned, AI cliche).
- Description with "Discover the secrets" or "Unlock the potential" (both banned).
- Description that ends with "Click to learn more" or any generic CTA.
- Description with no specific number, claim, or takeaway.
- Description that is just a sentence from the article copied verbatim.
- Description over 160 characters (truncated mid-thought).

---

## URL slug

### Constraints

- Length: 3-6 words, 60 characters or fewer.
- Lowercase only.
- Words separated by hyphens, never underscores.
- Primary keyword present.
- No stop words (a, the, of, for, in) unless removing them changes meaning.
- No dates unless the content is year-specific.
- No special characters, numbers (except when functionally required like unit sizes).
- Reads as a noun phrase or short imperative.

### Patterns

**Pattern 1: Topic-based**
- Format: `/blog/[topic]-[modifier]/`
- Example: `/blog/climate-control-vinyl-records/`

**Pattern 2: Comparison**
- Format: `/blog/[a]-vs-[b]/`
- Example: `/blog/5x10-vs-10x10-storage/`

**Pattern 3: Question**
- Format: `/blog/[shortened-question]/`
- Example: `/blog/does-climate-control-matter-vinyl/`

**Pattern 4: Local-specific**
- Format: `/blog/[topic]-[city]/`
- Example: `/blog/rv-storage-plano/`

**Pattern 5: How-to**
- Format: `/blog/how-to-[task]/`
- Example: `/blog/how-to-pack-storage-unit/`

### Anti-patterns to flag

- Slug containing the year unless the article is genuinely year-dependent.
- Slug duplicating the entire title.
- Slug with stopwords ("/blog/the-best-storage-units-in-plano/").
- Slug with multiple primary keywords (over-optimization).
- Slug under 3 words ("/blog/storage/" - too vague).
- Slug over 60 characters (truncated in some browser address bars and shares).

---

## Open Graph and Twitter Card

In addition to meta title and description, every blog post outputs Open Graph and Twitter Card metadata. These govern how the article appears when shared on social.

### Open Graph

```
og:title: [Same as meta title or social-tuned variant]
og:description: [Same as meta description or social-tuned variant]
og:type: article
og:url: [Full canonical URL]
og:image: [Hero image URL, 1200x630, less than 1MB]
og:image:alt: [Brief description of image]
og:site_name: [Brand name]
article:published_time: [ISO 8601]
article:modified_time: [ISO 8601]
article:author: [Author Person URL]
```

### Twitter Card

```
twitter:card: summary_large_image
twitter:site: [@brand handle]
twitter:title: [Same as og:title]
twitter:description: [Same as og:description]
twitter:image: [Same as og:image]
```

The og:title and twitter:title can differ from the meta title if a more share-optimized variant exists. Default: same as meta title.

---

## Output format for the writer

Every article delivery includes a `meta.json` block:

```json
{
  "meta_title": "...",
  "meta_description": "...",
  "url_slug": "...",
  "canonical_url": "https://[domain]/blog/[slug]/",
  "og_title": "...",
  "og_description": "...",
  "og_image": "...",
  "twitter_card": "summary_large_image"
}
```

This block goes alongside the article markdown in the delivery bundle.

---

## Self-test before delivery

1. Read the meta title aloud. Does it tease without spoiling? Is it under 60 characters?
2. Read the meta description aloud. Does it have a specific number, claim, or counterintuitive setup? Is it under 160 characters?
3. Type the URL slug. Does it read as a clean noun phrase or short imperative? Is it under 60 characters?
4. Imagine the result in a Google SERP. Would you click it over the competitor results currently ranking?
5. Run the title and description through a SERP simulator (Mangools, Ahrefs, etc.) to confirm visual length.

If any test fails, rewrite. Do not pad or trim mechanically.
