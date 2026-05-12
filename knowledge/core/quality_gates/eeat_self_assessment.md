# E-E-A-T Self-Assessment Gate

This gate runs after the AI detection self-test. It scores the draft against the four E-E-A-T pillars and flags structural deficiencies.

A draft can be perfectly written and still fail this gate if it lacks the structural Experience, Expertise, Authority, and Trust signals that real-quality content carries. This gate is the quality bar that separates "well-written AI content" from "content a search auditor would call authoritative."

---

## Scoring framework

Each pillar gets a binary pass/fail per check. The article must pass all mandatory checks. Optional checks earn bonus credit but are not required.

---

## Pillar 1: Experience

### Mandatory checks

**Check 1.1:** at least one first-hand Experience marker is present.

A first-hand Experience marker is one of:
- A specific real customer scenario (anonymized name acceptable; sourced from `04_client_profile/existing_review_corpus.md` or `04_client_profile/client_business_dossier.md`).
- A specific operator-witnessed pattern across customers ("we see this 3-4 times a month").
- A specific operational decision the operator made and the outcome ("in 2023 we shifted to phone-app gates and lockout calls dropped 70 percent").
- A specific local-event reference ("after the September 2024 ice storm we had 12 emergency rentals in 48 hours").

**Pass:** at least one such marker is in the article body, sourced from the client profile, not invented.

**Fail action:** the article cannot be delivered without an Experience marker. Either pull one from `04_client_profile/` or send the brief back asking for one.

**Check 1.2:** the Experience marker is structurally load-bearing, not decorative.

A structurally load-bearing marker is one that, if removed, the surrounding paragraph would lose its argument. A decorative marker is one that could be deleted without affecting the article's substance.

**Pass:** the marker carries a piece of the argument.

**Fail action:** rewrite the surrounding paragraph so the Experience marker drives a specific point.

### Optional checks (bonus)

**Check 1.3 (optional):** a second Experience marker is present, in a different section.

**Check 1.4 (optional):** the Experience marker references a specific year or month, increasing authenticity.

---

## Pillar 2: Expertise

### Mandatory checks

**Check 2.1:** at least two Expertise markers are present.

An Expertise marker is one of:
- A specific number that is defensibly accurate (unit dimensions, temperature ranges, humidity percentages, prices, distances, percentages).
- A correctly used industry term (defined inline if non-obvious).
- A technical contrast or comparison (climate matters for X, not for Y).
- An operational mechanism explanation (how a process actually works).
- A regulatory or compliance citation (with source).
- A named technology or platform (Storable, storEDGE, named gate system).

**Pass:** at least two such markers in the article.

**Fail action:** identify which sections lack Expertise markers. Inject specifics from `02_niche_self_storage/operational_deep_dive.md` or `02_niche_self_storage/industry_glossary.md` (when those files exist) or directly from the playbook reference.

**Check 2.2:** all numerical claims are defensibly accurate.

For each number in the article, the writer can point to a source. The source can be:
- The client's own data (occupancy stats, prices).
- An industry data source (SSA, Yardi Matrix, IBISWorld).
- A peer publication (Inside Self-Storage, Storable, Sterling Sky).
- A government source (BLS, Census).

**Pass:** every number has an identified source.

**Fail action:** for each unsourced number, either find a source or rewrite the sentence to not require the number.

### Optional checks

**Check 2.3 (optional):** a regulatory or compliance citation is present (state lien law, ADA reference, FTC reference). Earns extra Authority credit.

**Check 2.4 (optional):** a named technology platform is referenced. Earns extra Expertise credit.

---

## Pillar 3: Authoritativeness

### Mandatory checks

**Check 3.1:** the author byline is a real person with a real role.

Not "Storage Team", not "Admin", not "Marketing". A specific human with a specific role.

**Pass:** byline includes name, role, years in industry (or other credential).

**Fail action:** the article cannot be published without a real author byline. Pull from `04_client_profile/`.

**Check 3.2:** Person schema and Organization schema reference each other and link from the Article schema.

**Pass:** the article's `schema.json` includes Article, Person, Organization, and BreadcrumbList, with proper @id linking.

**Fail action:** rebuild the schema bundle correctly.

### Optional checks

**Check 3.3 (optional):** an external authoritative source is cited (with link). Earns Authority credit beyond the byline.

**Check 3.4 (optional):** the operator's industry membership or certification is referenced (SSA member, etc.). Earns extra Authority credit.

**Check 3.5 (optional):** a press mention or external recognition is referenced.

---

## Pillar 4: Trustworthiness

### Mandatory checks

**Check 4.1:** the article includes at least one honest limitation acknowledgment.

A limitation acknowledgment is a passage where the article says: "this is not always true", "this does not apply if X", "we sometimes see the opposite", or directly recommends against an upsell when it is unnecessary.

This is the single most powerful Trust signal in self-storage content. Operators who refuse to recommend climate control to renters who do not need it are perceived as authoritative; operators who recommend everything are perceived as salespeople.

**Pass:** the article includes one such passage.

**Fail action:** find a place in the article where an honest limitation can be added. If the topic genuinely has no limitations to acknowledge, reconsider the article's substance: a topic with no nuance is usually not worth a long-form article.

**Check 4.2:** the last-updated date is set on the article and in the schema.

**Pass:** date present in both visible byline area and Article schema's `dateModified` field.

**Fail action:** add the date.

**Check 4.3:** all external claims have a source.

**Pass:** every "X percent of [thing]" or "studies show" claim is linked to a named source.

**Fail action:** find sources or rewrite the claims.

### Optional checks

**Check 4.4 (optional):** the article presents specific real prices honestly (with effective-date qualifier).

**Check 4.5 (optional):** the article references the operator's actual policies (lien process, late fee structure, insurance requirement) accurately.

**Check 4.6 (optional):** the article handles competitor comparisons fairly when it makes them.

---

## Composite score

The article passes the gate if all mandatory checks pass. Optional checks raise the article's quality but do not block delivery.

A draft that passes 8 of 9 mandatory checks does NOT pass the gate. All 9 mandatory checks must pass.

---

## Self-test execution

Per `07_generation_workflow/pipeline_steps.md`, this gate runs after the AI detection gate and before the SEO scoring gate.

For each mandatory check, the writer answers in writing:
- Pass/Fail.
- If Pass: cite the specific paragraph or sentence that earns the pass.
- If Fail: what was missing, what was added, where in the article it was added.

This forces the writer to consciously verify rather than assume.

---

## Examples of E-E-A-T pass and fail

### A passage that passes all four pillars (target standard):

> Last August a customer named Sarah Chen, who had been storing her late mother's belongings with us for 14 months, asked whether climate control had been worth the upcharge. She had paid an extra 480 dollars over the year. We pulled her unit's logged temperature and humidity, since we keep monthly readings on every climate-controlled unit. The unit had stayed between 58 and 78 degrees and under 50 percent humidity through three Houston heatwaves. The leather sofa and the photo albums she had stored were in the same condition as move-in day.
>
> Whether that is worth 480 dollars depends on what is inside.
>
> For Sarah it was. For a tenant storing winter clothes and a dining-room set, it would not be.
>
> Sources: NOAA Houston temperature records 2024-2025. Storable climate-controlled unit best practices 2025. Internal facility climate logs.

Annotations:
- Experience: real customer, real timeframe, real situation.
- Expertise: specific climate range (58-78F, under 50 percent humidity), monthly logged readings (operational detail), three Houston heatwaves (specific local event reference).
- Authority: written in the operator's voice, sourced.
- Trust: explicit acknowledgment that climate control is not always worth it.

### A passage that fails all four pillars (default AI):

> Climate-controlled storage is a great option for protecting your valuable belongings from the elements. With state-of-the-art HVAC technology and meticulous attention to detail, our climate-controlled units provide the peace of mind you deserve. Whether you are storing antiques, electronics, or sentimental items, climate control is the perfect choice for any storage need.

Annotations:
- Experience: zero. No specific situation, no specific customer.
- Expertise: zero. No specific temperature, no specific humidity, no specific technology.
- Authority: zero. No named source, no specific credential.
- Trust: negative. Recommends climate control for everything; reads as upsell.

The first passage is what we ship. The second passage gets rewritten.

---

## Quarterly maintenance

This file is reviewed quarterly against:
- Recent client engagements: which checks are most often failing? Strengthen the upstream guidance.
- Google's E-E-A-T guidance updates: are there new structural signals to add?
- Recent search auditor findings: are there new patterns scoring well or poorly?

The gate evolves. The bar rises.
