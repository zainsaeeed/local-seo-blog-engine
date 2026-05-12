# E-E-A-T Framework With Self-Storage Examples

E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) became a top-tier signal after Google's December 2025 update extended its weight to all competitive queries, not just YMYL (Your Money or Your Life) verticals. Local self-storage searches are competitive enough that E-E-A-T signals now move the needle on both organic rank and AI Overview citation share.

This file translates each pillar into specific, structural moves the blog engine makes. These are not decorative additions; they are baked into outline templates and quality gates.

---

## Pillar 1: Experience

**What Google rewards:** First-hand, lived encounter with the topic.

**What it does NOT mean:** Generic claims like "we have years of experience" or "our team is experienced". Those signals are dead.

**What it DOES mean:** Specific events, names, dates, situations that the operator personally witnessed or handled.

### How we structurally inject Experience markers

Every blog includes at least one of these, sourced from `04_client_profile/client_business_dossier.md`:

1. **A first-person anecdote.** "Last August a renter walked in 10 minutes before closing..."
2. **A pattern observation across customers.** "We see this 3 to 4 times a month: a renter overshoots the unit size by one tier and pays for it for 18 months."
3. **A specific operational decision.** "In 2023 we shifted from gate-code-only access to a phone-app system, and lockout calls dropped 70%."
4. **A specific local event reference.** "After the September 2024 ice storm, we had 12 emergency rentals in 48 hours."
5. **A mined customer language pattern.** "Renters from the [neighborhood] area almost always ask about access from [specific street] before they ask about price."

The Experience marker is **not** decorative. It carries the article's authority. A 1500-word post with zero Experience markers fails the E-E-A-T self-assessment gate.

### Self-storage-specific Experience signals

- Years operating at the specific facility (cited).
- Number of customers handled annually (rough figure, defensible).
- Specific climate or local event experience (Houston flood, Phoenix heat dome, Buffalo blizzard, Maui wildfire).
- Specific operational events (lien sale conducted, suspension recovered, GBP verification handled).
- Specific equipment or technology in use (named platform, named gate system, named camera vendor).

### Anti-pattern

A passage that reads "With years of experience serving the [City] community, we understand the unique storage needs of our customers" carries zero Experience signal. It is decorative, not structural. Banned.

A passage that reads "Most of our renters in the West Plano office park area are small e-commerce sellers; we typically see them book a 10x10 climate-controlled around late October as Q4 inventory ramps" carries Experience signal. It is structural and defensible.

---

## Pillar 2: Expertise

**What Google rewards:** Demonstrable knowledge of how the topic actually works at a technical or operational level.

**What it does NOT mean:** Generic industry blurbs from Wikipedia or the SSA homepage.

**What it DOES mean:** Operational and technical depth that only someone in the work would know.

### How we structurally inject Expertise markers

Every blog includes at least two of these per 1500 words:

1. **A specific number that is defensibly accurate.** Unit dimensions, temperature ranges, humidity percentages, SKU prices, square footage, vehicle dimensions. Sourced from `02_niche_self_storage/unit_sizing_deep_guide.md` or `02_niche_self_storage/operational_deep_dive.md`.
2. **A technical contrast or comparison.** "Climate control matters for vinyl and leather; it does not matter for sealed plastic totes." Honest, specific, useful.
3. **A correctly used industry term.** "Lien process," "non-temporary storage (NTS)," "drive-up vs drive-aisle," "climate-controlled vs heated/cooled," "PMS-fed availability." Sourced from `02_niche_self_storage/industry_glossary.md`.
4. **An operational mechanism explanation.** How a specific process actually works. Lien sales, climate-control HVAC sizing, PMS rental flow, GBP verification.
5. **A regulatory or compliance citation.** State lien laws, ADA requirements, FTC review rules, where relevant.

### Self-storage-specific Expertise depth markers

- Naming the PMS systems by name (Storable, storEDGE, SiteLink, Tenant Inc., Easy Storage Solutions).
- Naming HVAC and access control systems by name where relevant.
- Citing actual square footage and cubic footage of unit sizes.
- Citing actual access protocols (gate code, app, biometric).
- Citing actual lien sale timelines (state-by-state).
- Citing actual climate control specifications (temperature range, humidity range).

### Anti-pattern

A passage that says "Our climate-controlled units are perfect for protecting your valuable items" has zero Expertise signal.

A passage that says "Our climate-controlled units hold between 55 and 80 degrees Fahrenheit, with humidity under 55 percent. That range protects vinyl records, vinyl LPs warp above 90 degrees; leather furniture, which dries and cracks in low humidity; and most musical instruments, which crack with humidity swings of more than 15 percent" carries Expertise signal.

---

## Pillar 3: Authoritativeness

**What Google rewards:** External recognition of the source as a legitimate voice in the space.

**What it does NOT mean:** Self-claims of authority ("we are the leading...").

**What it DOES mean:** Mentions, citations, and references from independent sources, plus structured author and publisher signals.

### How we structurally inject Authoritativeness markers

Every blog includes:

1. **A clear author byline with credentials.** Not "the [Brand Name] team." A real human, with a real role, with a real bio.
2. **An author schema (Person) and a publisher schema (Organization).** See `schema_markup_library.md`.
3. **References to independent industry sources.** Sourced from `02_niche_self_storage/industry_data_sources.md`. SSA, Yardi Matrix, IBISWorld, BLS, peer publications.
4. **External validation when available.** Industry awards, press mentions, partnership announcements.
5. **First-party data the brand has earned the right to publish.** Internal occupancy stats (anonymized), pricing trend data, customer composition.

### Author byline standard for this engine

Every blog ships with a byline block:

```
Author: [Operator Name], [Role], [Years in industry]
About: [1-2 sentence bio with specific credential]
[Author photo URL]
[Author schema link to /team/[author-slug]/]
```

The author bio sits structurally in the article and is also served as JSON-LD `Person` schema linked from the article's `Article` schema.

### Anti-pattern

A blog signed "Admin" or "Storage Team" carries zero Authoritativeness signal.

A blog signed "Maria Chen, GM of [Facility], 12 years in self-storage operations, certified by the Self Storage Association" carries Authoritativeness signal.

---

## Pillar 4: Trustworthiness

**What Google rewards:** The reader and the search engine both having reasons to trust the content is honest, accurate, and not deceptive.

**What it does NOT mean:** Trust badges, "trusted by thousands" claims, generic SSL-related signals.

**What it DOES mean:** Concrete, verifiable, falsifiable claims; fair dealing with comparisons; transparency about limitations.

### How we structurally inject Trustworthiness markers

Every blog includes:

1. **At least one honest limitation acknowledgment.** "Climate control matters for vinyl, but it does not matter for sealed plastic totes - do not pay for it if you do not need it." Recommends against the upsell when the upsell does not fit.
2. **Cited sources for any external claim.** Linked, dated, named.
3. **Last-updated date displayed prominently.** Article meta + visible "Last updated: [Date]" line.
4. **Fair handling of competitors.** When comparing, the comparison is accurate and fair, not strawman. Specific comparisons over generic disparagement.
5. **Pricing transparency.** When prices are quoted, they are real, current, and qualified ("starts at" with conditions named).
6. **Editorial disclosure where relevant.** If the operator has a partnership with a moving company recommended in the post, disclosed inline.

### Self-storage-specific Trust markers

- Honest sizing recommendations (do not push the next size up unless data supports).
- Transparency about insurance (what is covered, what is not).
- Transparency about lien risk (how late payment escalates, how to avoid).
- Honest discussion of climate control's value (when needed, when it is not).
- Real prices, not "starting at $X" bait.

### Anti-pattern

A blog that recommends climate control for everyone, regardless of contents, carries negative Trust signal because experienced readers and search auditors recognize the upsell pattern.

A blog that says "Climate control adds about $25 to $60 a month at most facilities; if your stored items are sealed clothing, plastic totes, or metal furniture, skip it. Pay for it on photos, vinyl, leather, electronics, and instruments" carries Trust signal because it is fair and unaccompanied by an upsell push.

---

## How E-E-A-T integrates into the generation pipeline

In `07_generation_workflow/pipeline_steps.md`, after the draft is produced and before the SEO self-audit, an E-E-A-T self-assessment runs (see `06_quality_gates/eeat_self_assessment.md`). It checks:

- At least one Experience marker present, sourced from client profile.
- At least two Expertise markers present.
- Author byline + schema present.
- At least one Trust marker (honest limitation or transparent comparison) present.
- Last-updated date set.
- All external claims have a source.

If any of those fail, the relevant section is regenerated, not patched.

## What world-class E-E-A-T looks like (sample passage)

> Last August a customer named Sarah Chen, who'd been storing her late mother's belongings with us for 14 months, asked whether climate control had been worth the upcharge. She'd paid an extra $480 over the year. We pulled her unit's logged temperature and humidity (we keep monthly readings on every climate-controlled unit). The unit had stayed between 58 and 78 degrees and under 50 percent humidity through three Houston heatwaves. The leather sofa and the photo albums she'd stored were in the same condition as move-in day.
>
> Whether that's worth $480 depends on what's inside.
>
> For Sarah it was. For a tenant storing winter clothes and a dining-room set, it would not be.

Annotations:
- Experience: real customer, real situation, real timeframe.
- Expertise: specific climate range (58-78F, under 50% humidity), specific operational practice (monthly logged readings).
- Authoritativeness: comes from an operator who has been there 14+ months with this customer.
- Trustworthiness: honest acknowledgment that climate control is not always worth it.

This passage hits all four pillars in 130 words, with strong rhythm, with concrete specifics, with no banned vocabulary. That is the bar.
