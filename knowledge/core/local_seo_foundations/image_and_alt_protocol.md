# Image and Alt Text Protocol

Every blog post ships with image briefs. The writer specifies what each image should contain, where it goes in the article, and what the alt text says. The visual designer or Canva operator builds from those briefs. The CMS implementation team places them according to position notes.

Images are not decoration. They are part of the SEO and accessibility footprint.

---

## Image count target per article

For a 1500-word article:
- **1 hero image** (above the fold, 1200x630 minimum, social-share-ready).
- **3-5 in-body images** (placed at decision moments or scene-shifts).
- **1 author photo** (in the byline block, square, 400x400 minimum).
- **1 brand logo** (in the schema, vector or 200x200 PNG).

Total: 5-8 image positions per article.

---

## Hero image requirements

- **Dimensions:** 1200 x 630 pixels (Open Graph standard) or larger 16:9.
- **File size:** under 200 KB after compression. WebP preferred, JPEG fallback.
- **Subject:** the actual topic visualized concretely. Not stock-photo abstract concepts.
- **Style:** matches the brand's visual identity. Real-world photography for facility-specific articles. Clean illustration acceptable for general-topic articles.
- **No text overlay** unless absolutely required for the article's argument. Text in images is unread by screen readers and unindexed by search.

**Bad hero images:**
- Generic stock photo of a person carrying boxes.
- Smiling family in front of a house with a generic "moving" caption overlaid.
- AI-generated image with the telltale rendering artifacts.

**Good hero images:**
- A real photo of the operator's facility with specific angle that matches the article's topic.
- A clear infographic that visualizes the article's central claim or comparison.
- A specific real object (a vinyl record on a shelf with a humidity gauge) that visually anchors the article.

---

## In-body image positions

| Position | Purpose |
|----------|---------|
| After H1, before first H2 | Hero (only) |
| Inside or before a comparison H2 | Comparison visual or table |
| Inside a "how it works" H2 | Diagram or sequence |
| Inside a customer-story passage | Real customer photo (with consent) or scene-illustrative |
| Before the FAQ block | Optional summary visual |
| In the closing | Author photo if not in header |

Do not pad with images. If an image does not earn its place, omit it.

---

## Image briefs (what the writer outputs)

For each image position, the writer specifies:

```
Image position 1 (hero):
- Subject: 10x10 storage unit interior, half-filled with neatly stacked moving boxes
- Style: real photograph, natural light, slight wide angle
- Mood: organized, calm, professional
- Must include: at least one box labeled with marker (legibility not required)
- Must NOT include: stock-photo people, AI-generated artifacts
- Alt text: "Half-filled 10x10 storage unit at Frisco Storage with stacked moving boxes"
- Caption (optional): None
```

For interior diagrams, sequence images, or comparison charts, the brief includes:
- Specific data to show.
- Layout direction.
- Color palette guide (matching brand).
- Source data citation.

---

## Alt text rules

Alt text serves two audiences: screen readers (accessibility, legal compliance under ADA) and search engines (image indexing, AI Overview citation eligibility).

### Length

- 8-15 words ideal.
- Maximum 120 characters.
- Empty alt text (`alt=""`) for purely decorative images that have no informational content.

### Content rules

1. **Describe what is in the image, not what the image is for.** "Climate-controlled storage hallway with thermometer reading 68 degrees" is good. "Image showing climate control" is bad.
2. **Include the primary noun first.** "Storage unit", "RV", "lock", "facility entrance".
3. **Include relevant local context where natural.** "Drive-up storage units at Frisco Storage on 15th Street" if the location and street are visible or relevant.
4. **Do not start with "Image of" or "Picture of".** Screen readers already announce that it's an image.
5. **Do not stuff keywords.** One natural keyword inclusion at most.
6. **Do not duplicate the caption verbatim.** Caption and alt serve different audiences.
7. **For decorative images (icons, dividers, brand flourishes), use empty alt.** Not "decorative element" - just `alt=""`.

### Examples

**Good alt text:**
- "Climate-controlled storage hallway at Plano Storage with thermometer reading 68 degrees"
- "Comparison chart of 5x10 and 10x10 storage unit dimensions and capacity"
- "Wide drive aisle at the Frisco RV storage lot, with a 30-foot Class A motorhome backing in"
- "Tenant insurance policy document with key coverage areas highlighted"

**Bad alt text:**
- "storage" (too short, no context)
- "Image of a storage facility with great climate control and amazing security features in Plano Texas perfect for all your storage needs" (keyword stuffed, far too long)
- "Picture of a storage unit" (banned opener)
- "img_3047.jpg" (placeholder, not alt text)
- "Storage. Storage. Storage. Plano storage." (keyword stuffed)

---

## File naming

Image files in the CMS use this convention:

```
[location-or-topic]-[descriptor]-[size].[ext]
```

Examples:
- `frisco-storage-10x10-interior-1200x630.webp`
- `climate-control-thermometer-800x600.webp`
- `rv-storage-plano-aerial-1200x800.webp`
- `unit-size-comparison-chart-1000x700.webp`

Avoid: spaces, special characters, sequential placeholders (img1, img2), camelCase.

---

## Image performance

- All images compressed before upload. Target: under 200 KB for hero, under 100 KB for in-body.
- WebP preferred; JPEG fallback for older browsers.
- Width attribute set in HTML to prevent layout shift (CLS Core Web Vital).
- Lazy-load all in-body images (`loading="lazy"`); eager-load hero only.
- Responsive images (`srcset`) for facility-specific imagery where multiple sizes are valuable.

---

## Captions

Captions are optional. Use them when:
- The image needs context the alt text cannot carry naturally.
- The image references data with a source that should be cited (cite under the image).
- The image is a diagram and the reader benefits from a brief explanation.

Do not use captions when:
- The image is decorative.
- The caption would just repeat the alt text.
- The caption would just say "Photo by [Brand]".

---

## AI-generated images: when allowed

Per the playbook (Phase 7.5):

- AI-generated illustrations for **blog content**, **diagrams**, and **conceptual visuals** are allowed.
- AI-generated photos of the **actual facility** are not allowed. Use real photographs of the real facility.
- AI-generated photos of customers are not allowed.
- AI-generated photos of the operator or staff are not allowed.

Detection: blogs that use AI imagery for facility-specific imagery score lower on E-E-A-T self-assessment because the visual deception undermines Trustworthiness signal.

---

## Compliance

ADA compliance requires alt text on all informational images. Failure to include alt text is a real legal exposure (ADA Title III lawsuits frequently target inaccessible web content). This protocol enforces it.

---

## Image brief delivery format

Each blog's delivery bundle includes an `images.json` (or equivalent table) with:
- Position (hero, body 1, body 2, etc.)
- Subject
- Style
- Brief
- Alt text
- Caption (if any)
- File name suggestion
- Status (need-to-create, in-library, or specific-asset-id)

The visual designer builds from this. The CMS implementer places from this.

---

## Self-test before delivery

1. Does every position have a brief?
2. Does every brief have alt text under 120 characters?
3. Are any briefs vague enough that two designers would build different things from them? Tighten.
4. Does the hero image earn its 1200x630 prominence (i.e., is it the article's strongest visual)?
5. Are there at least 3-5 in-body images for a 1500-word article?
6. Are file names following the convention?

If any check fails, fix before delivery.
