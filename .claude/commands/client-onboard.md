---
description: Run the operator-interview protocol to build a client.yaml file. Guides the user through the 5 critical data domains (voice fingerprint, business dossier, location context, review corpus, competitor dossier). Outputs clients/<slug>.yaml.
argument-hint: <client-slug>
allowed-tools: Bash, Read, Write, WebSearch, WebFetch
---

# /client-onboard - Operator interview protocol

You guide the user through the 4-6 hour data collection that produces a usable `clients/<slug>.yaml` file. The blog engine cannot generate quality output without this data; this command is the structured way to capture it.

## Input

`/client-onboard $ARGUMENTS`

The argument is a slug for the new client (e.g., `austin-storage-co`). The slug becomes the filename: `clients/austin-storage-co.yaml`.

## What you do

1. **Check whether `clients/<slug>.yaml` already exists.** If yes, ask the user whether they want to extend it or overwrite. If no, proceed.

2. **Walk the user through 5 domains** in order. For each domain, ask a structured set of questions, capture the answers, and update the yaml file incrementally.

   Save the yaml with each completed domain so the user can resume mid-session.

3. **Build the yaml progressively.** The schema is below.

## Yaml schema

```yaml
# clients/<slug>.yaml

slug: <slug>
last_updated: <YYYY-MM-DD>

# DOMAIN 1: OPERATOR VOICE FINGERPRINT
voice:
  speaking_pattern: <2-3 sentences describing how they actually talk>
  signature_phrases: [list of phrases they use repeatedly]
  vocabulary_preferences: [words they default to: "unit" vs "space", "tenant" vs "renter", etc.]
  tone: <professional / warm-direct / no-nonsense / etc>
  hot_takes: [list of opinions they hold strongly about the industry]
  taboos: [topics or phrasings they refuse to use]
  example_speech: |
    A 2-3 sentence verbatim quote from a real conversation, voicemail, GBP response, or interview.
    Captures their actual cadence.

# DOMAIN 2: BUSINESS DOSSIER
operator:
  name: <owner / primary author name; this becomes Article schema author>
  job_title: <Manager / Owner / etc>
  experience_years: <integer>
  founding_story: <2-3 sentences on why they started>
  cssm_certified: <true | false>
  ssa_member: <true | false>
  industry_role: <SSA member / state SSA officer / industry contributor / etc>
  notable_credentials: [list]

facility:
  legal_name: <DBA or LLC name>
  brand_name: <consumer-facing name>
  founded: <year>
  primary_location:
    street: <>
    city: <>
    state: <>
    postal_code: <>
    latitude: <>
    longitude: <>
  additional_locations: [list of locations]
  unit_sizes: [5x5, 5x10, 10x10, 10x15, 10x20, 10x30, etc]
  unit_count: <integer>
  square_footage: <integer>
  climate_spec: <e.g., 55-85F, humidity not controlled>
  security_stack:
    gate_access: <keypad / app / biometric>
    camera_count: <integer>
    recording_retention_days: <integer>
    individual_unit_alarms: <true | false>
    on_site_management: <true | false>
    perimeter_fencing: <true | false>
  hours:
    office: <e.g., Mon-Sat 9-6>
    gate: <e.g., 6am-10pm daily>
  pms_software: <Storable Edge / SiteLink / Hummingbird / storEDGE / etc>
  payment_methods: [list]
  insurance_offering: <SBOA / Bader / MiniCo / in-house / required tenant insurance>
  pricing:
    standard_5x5: <monthly $>
    standard_5x10: <monthly $>
    standard_10x10: <monthly $>
    climate_5x5: <monthly $>
    climate_5x10: <monthly $>
    climate_10x10: <monthly $>
    [extend as needed]
  policies:
    late_fees: <amount, when applied, capped by state law if applicable>
    minimum_rental: <e.g., 1 month>
    notice_to_vacate: <days>
    auto_pay_required: <true | false>

# DOMAIN 3: PER-LOCATION LOCAL CONTEXT (one entry per location)
locations:
  - city: <>
    state: <>
    neighborhoods_served: [list of named neighborhoods]
    streets_within_radius: [list of named streets renters orient by]
    major_employers_within_radius: [list of named employers]
    universities_within_radius: [list of named schools with enrollment counts]
    demographic_notes: <e.g., "65% homeowners, median age 38, 3-bedroom dominant">
    climate: <Sun Belt / Northeast / Coastal / Mountain / Desert>
    seasonal_demand_pattern: <which months peak, why>
    local_competitors:
      - name: <competitor name>
        archetype: <REIT Goliath / REIT Service-Forward / Truck-Tied / Aggregator / Local Independent>
        distance_miles: <>
        unit_pricing_baseline: <>
        positioning_angle: <what they emphasize in marketing>
        weakness: <what they do not do well>

# DOMAIN 4: REVIEW CORPUS (verbatim, no paraphrasing)
reviews:
  - source: <Google / Yelp / Facebook>
    author: <first name + last initial; sanitize PII>
    date: <YYYY-MM-DD>
    rating: <1-5>
    sentiment: <positive / neutral / negative>
    text: |
      Verbatim review text.
      Multiple paragraphs allowed.
    operator_response: |
      Verbatim operator response if any.
    # Tagging for the writer
    themes: [security, cleanliness, manager-quality, pricing, etc.]
    quotable: <true | false; whether the review can be quoted in articles>

# DOMAIN 5: CONTENT GUARDRAILS AND GOALS
content_guardrails:
  topics_off_limits: [list]
  competitors_not_to_mention_by_name: [list]
  legal_review_required_for: [list of topics like "lien process", "tenant rights"]
  must_include_disclaimer_for: [list]

content_goals:
  primary_target_personas: [list from customer_personas.md]
  primary_business_goals: [drive reservations / drive calls / build authority / etc]
  monthly_publication_cadence: <integer>
  preferred_word_count_band: <e.g., 1200-2000 unless legal>
```

## Interview script per domain

### Domain 1: Voice fingerprint (45 minutes)

Ask the user (the operator):
- "Tell me about how you started this business in your own words."
- "If a renter calls and says their unit was damaged, walk me through what you would say."
- "What is one industry myth or assumption you push back on?"
- "Read me a recent review response you wrote."
- "What is one phrase you find yourself using a lot?"

Record verbatim. Extract patterns. Update yaml.

### Domain 2: Business dossier (60 minutes)

Walk through every field of the `operator`, `facility`, and `pricing` sections. Pull live data from:
- The operator's website (especially the "About" page)
- Google Business Profile
- Their PMS dashboard if accessible
- The rental agreement template

### Domain 3: Per-location local context (60 minutes per location)

For each location, conduct local market research using web search:
- Pull the operator's GBP listing for the address.
- Search for "[address] neighborhood" to identify nearby areas.
- Search for major employers within 5 miles.
- Search for the closest competitors and pull their facility pages.
- Ask the operator: "Why do people in [neighborhood] store with you specifically?"

### Domain 4: Review corpus (45 minutes)

Pull 50+ reviews from Google, Yelp, and Facebook. Use the `tools/review_pull.py` script:

```bash
python tools/review_pull.py --place-id <gbp-place-id> --output clients/<slug>-reviews-raw.json
```

Then process the raw output into structured yaml entries. Sanitize all PII (last names, phone numbers, addresses).

### Domain 5: Content guardrails and goals (30 minutes)

Ask:
- "Are there any topics we should not write about?"
- "Are there any competitors you specifically do not want named?"
- "Do you have an attorney who reviews legal content?"
- "How many articles per month do you want to publish?"
- "What is the primary goal: drive new reservations, drive calls, build authority, all three?"

## Operating rules

- **Save incrementally.** After each domain, save the yaml. Never lose the user's input.
- **Verify everything.** Cross-check operator claims against their website, GBP, and other public sources.
- **Sanitize PII.** Reviewer last names abbreviated; phone numbers, email addresses, and street-level addresses removed from quotable reviews.
- **Flag gaps.** If the operator cannot answer a critical field, mark it `<MISSING>` in the yaml. The blog engine will refuse to use that field, but the rest of the engine will still function.
- **Plan refresh.** Add `last_updated` and remind the user that this yaml needs quarterly refresh on pricing, competitors, and reviews.

## Output

Write `clients/<slug>.yaml`. Print a summary:

```
Onboarding complete: clients/<slug>.yaml
Domains captured: 5/5
Reviews captured: <N>
Locations captured: <N>
Critical gaps: <list of missing fields if any>

Next steps:
1. Review the yaml file for accuracy.
2. Have the operator approve the voice fingerprint section.
3. Run /topic-research on a candidate keyword to test the engine.
4. Draft the first brief and run /blog.
```

## What this command does NOT do

- It does not generate articles.
- It does not run SERP research.
- It does not pull data from sources the user has not authorized.
- It does not deploy the yaml to any external system.
