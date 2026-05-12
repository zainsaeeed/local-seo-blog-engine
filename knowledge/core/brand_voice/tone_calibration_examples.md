# Tone Calibration: Bad vs Good (Annotated)

These are real before/after rewrites of typical self-storage blog passages. Each "bad" version is what AI defaults to. Each "good" version meets the bar this Project demands. Read the annotations to see what shifts.

---

## Example 1: Article opening

**BAD (default AI):**
> When it comes to choosing the right self-storage unit in Plano, there are several important factors that you'll want to consider in order to ensure you're making the best decision for your storage needs. From climate control and security features to unit sizes and convenient locations, the world of self-storage offers a comprehensive range of solutions designed to provide peace of mind for renters of all kinds.

**Why this fails:**
- "When it comes to" - banned phrase.
- "There are several important factors" - empty filler, no information.
- "Ensure" - reads stiff.
- "Storage needs" - empty cliche.
- "From X and Y to Z and W" - AI list-template phrasing.
- "The world of self-storage" - banned ("realm of", "world of").
- "Comprehensive range of solutions" - both banned ("comprehensive", "solutions").
- "Peace of mind" - banned cliche.
- "Renters of all kinds" - generic, addresses no one.
- Sentence rhythm: two long sentences, identical structure, zero variance.

**GOOD:**
> Most Plano renters pick the wrong unit size. They overshoot by one size and pay an extra $40 a month for 18 months. The math is fixable in 5 minutes if you know what to measure.

**Why this works:**
- First sentence is 6 words, hooks with a counterintuitive claim.
- Specific number: $40 a month, 18 months.
- Specific location: Plano.
- Promises a specific takeaway: 5 minutes.
- Three-sentence rhythm: 6 / 17 / 11 - good variance.
- Reader knows by sentence three what they'll get and why it matters.

---

## Example 2: Feature description (climate control)

**BAD:**
> Our state-of-the-art climate-controlled storage units provide the perfect blend of temperature regulation and humidity control to ensure your valuable belongings remain in pristine condition. With cutting-edge HVAC technology and meticulous attention to detail, we offer a comprehensive solution that gives you peace of mind, knowing that your most cherished items are protected from the elements.

**Why this fails:**
- "State-of-the-art" - banned.
- "Perfect blend" - banned.
- "Ensure" - stiff.
- "Pristine condition" - vague, untestable.
- "Cutting-edge" - banned.
- "Meticulous attention" - banned.
- "Comprehensive solution" - both banned.
- "Peace of mind" - banned.
- "Most cherished items" - cliche.
- "Protected from the elements" - cliche.
- Two sentences, both ~28 words. No variance. Reads like a brochure from 2007.

**GOOD:**
> Our climate-controlled units run between 55 and 80 degrees Fahrenheit, with humidity held under 55 percent. That range matters for vinyl records, leather furniture, photographs, electronics, and wood instruments. It does not matter for clothes, sealed plastic totes, or metal furniture. Most household belongings do not need climate control. The ones that do, do.

**Why this works:**
- Specific temperature range and humidity number (testable, defensible).
- Specific list of items where the feature matters.
- Specific contrast list of items where the feature does not matter.
- Honest about when the upsell is unnecessary - builds trust.
- Closing single-sentence paragraph: punchy, lands the argument.
- Sentence variance: 19 / 13 / 12 / 7 / 8 - jab cross pattern.

---

## Example 3: Section closer / transition

**BAD:**
> In conclusion, choosing the right self-storage facility is an important decision that can have a significant impact on your overall experience. By taking the time to consider the factors discussed above and exploring the options available in your area, you can find a storage solution that meets your unique needs and provides the peace of mind you deserve.

**Why this fails:**
- "In conclusion" - banned opener.
- "Significant impact" - banned ("significant" without quantification).
- "Considering the factors discussed above" - empty backreference.
- "Exploring the options" - filler.
- "Storage solution" - banned cliche.
- "Unique needs" - generic.
- "Peace of mind you deserve" - emotional manipulation, AI-template.
- Two long sentences. No variance. Reads as filler.

**GOOD:**
> Pick the smallest size you can fit, the closest location you'll actually visit, and the access hours that match when you'll need the unit. The rest is marketing.

**Why this works:**
- Direct list of three concrete decision criteria.
- "Marketing" callout - dry, honest, breaks the fourth wall, builds trust.
- Two sentences: 25 / 4. Big variance.
- No "in conclusion" scaffolding. No padding.

---

## Example 4: Customer-experience claim (E-E-A-T marker)

**BAD:**
> At our facility, we pride ourselves on offering exceptional customer service that goes above and beyond to meet the diverse needs of our valued customers. Our friendly and knowledgeable team is always available to assist you with any questions or concerns, ensuring a seamless and stress-free storage experience from start to finish.

**Why this fails:**
- "Pride ourselves" - cliche.
- "Above and beyond" - cliche.
- "Diverse needs" - generic.
- "Valued customers" - cliche.
- "Friendly and knowledgeable" - tricolon-adjacent, untestable.
- "Always available" - probably untrue.
- "Seamless and stress-free" - both banned.
- Has zero specific information.

**GOOD:**
> Last August a renter walked in 10 minutes before closing. Her father had died that morning, the family was clearing out his apartment by Sunday, and she did not know what size unit to ask for. We stayed open an extra hour, walked her through the apartment over FaceTime, and reserved a 10x15 climate-controlled before she got back in her car. She kept it for 14 months. We get versions of that walk-in twice a month.

**Why this works:**
- Specific real situation. The kind of detail an LLM cannot fabricate without source material from `04_client_profile/existing_review_corpus.md`.
- Specific time: "August", "10 minutes before closing", "an extra hour", "14 months", "twice a month".
- Specific actions: stayed open, FaceTime walkthrough, reserved a specific size.
- Emotional truth without emotional manipulation.
- E-E-A-T Experience marker (the operator literally lived this) is structural, not decorative.
- Sentence variance: 12 / 26 / 17 / 7 / 10. Strong rhythm.

---

## Example 5: List-driven section

**BAD (default bullet reflex):**
> Self-storage offers many benefits, including:
> - Convenient access to your belongings
> - Climate-controlled units for sensitive items
> - 24/7 security monitoring for peace of mind
> - Flexible month-to-month rental terms
> - Various unit sizes to fit your needs
> - Affordable pricing options for any budget

**Why this fails:**
- "Convenient access" - vague.
- "Sensitive items" - vague.
- "Peace of mind" - banned cliche.
- "Various unit sizes" - banned ("various").
- "Any budget" - empty.
- Bulleted because the writer defaulted, not because the items are genuinely parallel.
- Every bullet ends with a generic noun phrase. Zero specifics.

**GOOD (rewritten as paragraph because items have a story):**
> Most renters end up using three of the features we offer; the rest are noise for their situation. The three are: a unit size that fits without overshooting (most pick one too big), access hours that match when they actually visit (most pay for 24/7 and visit twice on Saturdays), and month-to-month terms (almost no one wants to commit beyond 90 days the first time). We list 14 amenities on our facility page. Most renters use 3 of them.

**Why this works:**
- No bullets. The information has narrative shape, so it gets a paragraph.
- "Most renters end up using three" - specific, testable, contrarian.
- Three concrete decision factors, each with a parenthetical that names the common mistake.
- Last two sentences: a specific number (14), a specific number (3), a punchline.
- Voice: experienced operator who is honest about which features matter.

---

## Example 6: Localization done right vs wrong

**BAD (generic local insertion):**
> If you live in Plano, you'll love our convenient self-storage facility. Plano is a great city with a thriving community, and our facility is the perfect choice for all your Plano storage needs. Whether you're moving in Plano or just need extra space in Plano, we've got you covered.

**Why this fails:**
- The word "Plano" appears five times in three sentences. Reads as keyword stuffing.
- "Great city", "thriving community" - cliches.
- "Perfect choice" - banned.
- "All your Plano storage needs" - banned cliche.
- "We've got you covered" - banned cliche.

**GOOD:**
> Our facility sits at the intersection of Independence Parkway and 15th Street, two blocks from the Heritage Yards townhomes and a five-minute drive from the new Toyota North America campus. We see a steady mix of three groups: corporate-relocation renters from the Toyota expansion, downsizing empty-nesters from the Bonnie Wenk Park neighborhoods, and small-business owners from the West Plano office parks who need overflow inventory storage.

**Why this works:**
- Names two real streets.
- Names a real residential development (Heritage Yards townhomes).
- Names a real major employer (Toyota North America campus).
- Names a real park-adjacent neighborhood (Bonnie Wenk Park).
- Identifies three real renter segments.
- Reads like the operator actually works there.
- The word "Plano" does not need to appear because the geographic specifics make the location obvious.

---

## How to use these examples

When writing or reviewing a draft:
1. Find any passage that pattern-matches one of the BAD examples above.
2. Apply the GOOD rewrite logic: more specifics, varied rhythm, banned-word check, honesty over salesmanship.
3. If you cannot rewrite to GOOD because the underlying claim is empty, the topic is wrong - go back to the brief and find a more specific angle.
