# Internal Linking Protocol

Internal links do four jobs at once: distribute authority, signal topical clusters to search engines, route the reader to the next useful resource, and surface conversion paths. Most AI-generated content links badly: too few links, generic anchor text, or a stuffing pattern that signals manipulation.

This protocol governs every blog post's internal link structure.

---

## Link count target

For a 1500-word article:
- **3-6 internal links to other content** on the operator's site.
- **1-2 internal links to a service or facility page** (the conversion path).
- **1-2 external links** to authoritative sources (industry data, government, peer publications).

Total: 5-10 links per article. Fewer signals neglect; more reads as stuffing.

---

## Internal link types and where each goes

### Type 1: Hub/pillar links

Links from a blog post UP to the topical pillar page.

**Example:** an article on "5x10 storage for a one-bedroom move" links up to the pillar "Self-Storage in [City]: complete guide".

**Placement:** in the first or second paragraph if natural; otherwise inline in body.

**Anchor text:** uses the pillar's title or a clear noun phrase. "self-storage in Plano" or "complete Plano storage guide". Not "click here" or "learn more".

### Type 2: Sibling links

Links from a blog post SIDEWAYS to a related blog post on a sibling topic.

**Example:** an article on "5x10 storage" links to "10x10 storage", "climate control vs drive-up", and "moving truck size for storage".

**Placement:** at decision-relevant moments in the body. When the reader might want to compare alternatives.

**Anchor text:** descriptive of the sibling's topic. "How a 10x10 unit compares" or "the climate-control decision".

### Type 3: Service/facility links (the conversion path)

Links from a blog post DOWN to a service page (e.g., RV storage page) or a facility page (e.g., Plano facility page) where the reader can rent.

**Placement:**
- Once mid-article when the connection is natural.
- Once near the end as the closing call to action.

**Anchor text:** matches the service or facility name. "our RV storage in Frisco" or "rent a 10x10 climate-controlled unit". Not "click here". Not "rent now".

**Critical rule:** the link must promise what it delivers. If the link text says "RV storage in Frisco" the destination must be the RV storage page for the Frisco location. Mismatched destinations destroy trust and bounce rates.

### Type 4: Resource/tool links

Links to first-party tools (calculators, FAQs, contact forms, virtual tour pages).

**Placement:** at the moment in the body when the tool is most useful. "Use our unit-size calculator" placed where the reader is sizing.

**Anchor text:** specific. "unit-size calculator" or "moving cost calculator".

### Type 5: External links

Links to authoritative external sources cited in the article.

**Placement:** inline when a stat, claim, or fact is cited.

**Anchor text:** the source's name or the specific claim. "the Self Storage Association's 2024 industry report" or "Yardi Matrix self-storage data".

**Rules:**
- Open in a new tab (`target="_blank" rel="noopener"`).
- Cite a primary source if available, never an SEO-content citation of a citation.
- Include the source's full name, not a generic "study" or "data shows".
- One external link per claim, not three.

---

## Anchor text rules

Anchor text is a ranking signal and a trust signal. Do these:

1. **Use descriptive noun phrases.** "Climate-controlled storage in Plano" is good. "this article" is bad.
2. **Use exact-match for the destination's primary keyword sparingly.** Once per article, not once per link. Over-optimization is a red flag.
3. **Use partial-match anchors most of the time.** Mix it up. "How climate control works", "the climate decision", "temperature-regulated units".
4. **Use brand anchors when linking to homepage or facility.** "[Brand Name]" or "[Brand Name]'s Frisco facility".
5. **Use natural language anchors when linking to blog content.** Quote a phrase the destination article actually answers.

Do not do:
- Generic anchors: "click here", "learn more", "this article", "read on", "this page".
- Anchor text that doesn't match the destination.
- Stuffed exact-match repetition: every link in the article carrying "Plano self storage" is a manipulation flag.
- Anchor text inside a heading. Anchors go in body, not in H1/H2/H3.

---

## Link placement rules

1. **First link by paragraph 3.** A reader should encounter the first link within the first 300 words. Otherwise the page reads as a dead end.
2. **No more than 1 link per 100 words on average.** A 1500-word article tops out at 15 links; aim for 5-10.
3. **No 2 links in the same sentence.** Confuses the click intent.
4. **No link in the article's last paragraph except the conversion link.** The closing should drive one action, not split attention.
5. **Links in lists are fine, one per item maximum.**

---

## Topical cluster integration

Self-storage blog content sits inside a topical cluster (see `05_topic_engineering/topic_cluster_map_self_storage.md`). Every article links:

- UP: to the pillar (1 link).
- ACROSS: to 2-3 sibling articles in the same cluster (2-3 links).
- DOWN (conversion): to 1-2 service or facility pages (1-2 links).

This cluster discipline reinforces topical authority. A blog post that does not link to its pillar or its siblings is a stranded page; Google reads stranded pages as low-value.

---

## Internal link self-test

Before delivery:

1. Count the links. Is it in the 5-10 range?
2. Read each anchor text. Are any generic ("click here", "this")?
3. Click each link. Does it go where the anchor promises?
4. Identify each link's type (1-5). Are all types represented? Is there a hub link, at least one sibling link, and at least one conversion path link?
5. Check link density. Are there any sentences with 2+ links? Any 200-word stretches with 0 links in the middle of the article?

If any check fails, fix the failing links. Do not patch by adding generic links.

---

## What to deliver to the developer

Each blog post's delivery bundle includes a `links.csv` (or equivalent table) with columns:
- Anchor text
- Destination URL (full, absolute)
- Link type (1-5)
- Approximate position (paragraph or section)
- Open in new tab? (yes/no, yes only for external)

The developer uses this when implementing the article in the CMS to ensure links are placed correctly and tracked.

---

## Examples

### Bad internal linking (default AI)

> Self-storage offers many benefits. **Click here** to learn more about our facility. We also have **various** unit sizes available. **Read this article** for tips on packing.

Why bad: 3 links in 26 words; generic anchors; one in the last paragraph (typical AI close); banned word "various".

### Good internal linking

> Most one-bedroom moves fit a [10x10 climate-controlled unit](/units/10x10-climate-controlled-frisco/) at our Frisco facility. If you have a king-sized bed and a leather sofa, the climate matters; we wrote about [why climate control matters for furniture](/blog/climate-control-leather-furniture/). For a quick estimate before you commit, the [unit-size calculator](/tools/unit-size-calculator/) takes about 90 seconds.

Why good: 3 links in 60 words (above density target, but informational density justifies); anchor texts are descriptive noun phrases; all destinations match the anchors; one is a service link (conversion path), one is a sibling blog (cluster reinforcement), one is a resource (tool).

---

## Maintenance

Quarterly: run a link audit on all blog content. Find:
- Broken internal links (404s).
- Orphaned pages (no incoming internal links).
- Outdated cluster references (article still linking to a deprecated pillar).

Fix broken links within 7 days. Add internal links to orphans within 30 days. Update outdated cluster references on the next content refresh cycle.
