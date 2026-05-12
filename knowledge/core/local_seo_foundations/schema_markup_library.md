# Schema Markup Library for Self-Storage Blog Content

Every blog ships with structured data. This is the entry ticket for AI Overview citation (Local Falcon's 2025 whitepaper found pages with comprehensive schema cited 2.5-2.7x more often by AI than peers without). It is also the rich-result eligibility lever for traditional SERPs.

This file gives the JSON-LD templates the writer outputs alongside the article body. The CMS or developer pastes these into the page head.

---

## Always-required schema for blog content

Every blog article carries at minimum:

1. `Article` (or `BlogPosting`) - core article schema.
2. `Person` - the author byline.
3. `Organization` - the publisher.
4. `BreadcrumbList` - navigation hierarchy.

The first three reference each other through `@id` linking.

---

## Article schema template

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "@id": "https://[CLIENT-DOMAIN]/blog/[ARTICLE-SLUG]/#article",
  "headline": "[ARTICLE H1, max 110 chars]",
  "description": "[META DESCRIPTION, 150-160 chars]",
  "image": [
    "https://[CLIENT-DOMAIN]/[HERO-IMAGE].webp",
    "https://[CLIENT-DOMAIN]/[SECONDARY-IMAGE].webp"
  ],
  "datePublished": "[YYYY-MM-DD]T[HH:MM:SS][TZ]",
  "dateModified": "[YYYY-MM-DD]T[HH:MM:SS][TZ]",
  "author": {
    "@id": "https://[CLIENT-DOMAIN]/team/[AUTHOR-SLUG]/#person"
  },
  "publisher": {
    "@id": "https://[CLIENT-DOMAIN]/#organization"
  },
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://[CLIENT-DOMAIN]/blog/[ARTICLE-SLUG]/"
  },
  "articleSection": "[CATEGORY: e.g., Self-Storage Tips]",
  "keywords": "[3-7 comma-separated focus keywords]",
  "wordCount": [INTEGER],
  "inLanguage": "en-US"
}
```

**Notes:**
- `headline` should match the H1 exactly.
- `image` URL must be the actual hero image, not a placeholder.
- `datePublished` and `dateModified` are required for E-E-A-T signal. `dateModified` updates on any meaningful edit.
- `wordCount` is informational but increases AI Overview eligibility scoring.

---

## Person schema (author byline)

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://[CLIENT-DOMAIN]/team/[AUTHOR-SLUG]/#person",
  "name": "[FULL NAME]",
  "jobTitle": "[ROLE, e.g., General Manager]",
  "worksFor": {
    "@id": "https://[CLIENT-DOMAIN]/#organization"
  },
  "image": "https://[CLIENT-DOMAIN]/[AUTHOR-PHOTO].jpg",
  "url": "https://[CLIENT-DOMAIN]/team/[AUTHOR-SLUG]/",
  "description": "[1-2 sentence bio with specific credential]",
  "knowsAbout": [
    "Self-Storage Operations",
    "Climate-Controlled Storage",
    "[OTHER SPECIFIC EXPERTISE]"
  ],
  "alumniOf": "[OPTIONAL: school or org]",
  "memberOf": {
    "@type": "Organization",
    "name": "Self Storage Association"
  }
}
```

The Person schema lives at the author's team page (`/team/[author-slug]/`) and is referenced by every article they write. The `knowsAbout` array signals topical authority to AI systems.

---

## Organization (publisher) schema

This lives at the homepage and is referenced by every article. Built once per client, stored in `04_client_profile/` and reused.

```json
{
  "@context": "https://schema.org",
  "@type": "SelfStorage",
  "@id": "https://[CLIENT-DOMAIN]/#organization",
  "name": "[BRAND NAME]",
  "alternateName": "[DBA OR SHORT NAME]",
  "url": "https://[CLIENT-DOMAIN]/",
  "logo": "https://[CLIENT-DOMAIN]/[LOGO].png",
  "image": "https://[CLIENT-DOMAIN]/[STOREFRONT].jpg",
  "telephone": "[+1-XXX-XXX-XXXX]",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[STREET]",
    "addressLocality": "[CITY]",
    "addressRegion": "[STATE]",
    "postalCode": "[ZIP]",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "[LAT]",
    "longitude": "[LON]"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "18:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Saturday",
      "opens": "09:00",
      "closes": "17:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Sunday",
      "opens": "10:00",
      "closes": "16:00"
    }
  ],
  "amenityFeature": [
    {"@type": "LocationFeatureSpecification", "name": "Climate Controlled", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "24-Hour Access", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Drive-Up Access", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Security Cameras", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Gated Facility", "value": true}
  ],
  "sameAs": [
    "https://www.facebook.com/[BRAND]",
    "https://www.instagram.com/[BRAND]",
    "https://www.linkedin.com/company/[BRAND]",
    "https://www.yelp.com/biz/[BRAND]",
    "https://[GBP-LINK]"
  ]
}
```

`SelfStorage` is the schema.org subtype recognized at https://schema.org/SelfStorage and inherits ~116 properties from `LocalBusiness`. The 99 percent of operators use generic `LocalBusiness`. We use the specific subtype.

---

## BreadcrumbList schema

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://[CLIENT-DOMAIN]/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Blog",
      "item": "https://[CLIENT-DOMAIN]/blog/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "[ARTICLE TITLE]",
      "item": "https://[CLIENT-DOMAIN]/blog/[ARTICLE-SLUG]/"
    }
  ]
}
```

---

## Conditional schemas (use when applicable)

### FAQPage (use when article includes FAQ block)

Required when the article has 3+ Q&A pairs in a dedicated FAQ section. Triggers FAQ rich result and increases AI Overview citation eligibility.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[QUESTION]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[ANSWER, 50-200 words, plain text or limited HTML]"
      }
    },
    {
      "@type": "Question",
      "name": "[QUESTION 2]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[ANSWER 2]"
      }
    }
  ]
}
```

**Important:** as of 2024, FAQ rich results are limited to authoritative health and government sites in many SERPs. The schema still helps with AI Overview citation. Implement it; do not promise the rich result.

### HowTo (use when article is genuinely procedural)

Required when the article walks through a step-by-step process with discrete steps and an end state. NOT to be applied to opinion or general guide content.

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "[HEADLINE OF THE PROCESS]",
  "description": "[1 SENTENCE]",
  "totalTime": "PT[X]M",
  "supply": [
    {"@type": "HowToSupply", "name": "[ITEM]"},
    {"@type": "HowToSupply", "name": "[ITEM 2]"}
  ],
  "tool": [
    {"@type": "HowToTool", "name": "[TOOL]"}
  ],
  "step": [
    {
      "@type": "HowToStep",
      "name": "[STEP 1 NAME]",
      "text": "[STEP 1 INSTRUCTION]",
      "url": "https://[CLIENT-DOMAIN]/blog/[ARTICLE-SLUG]/#step1",
      "image": "https://[CLIENT-DOMAIN]/[STEP1-IMG].jpg"
    },
    {
      "@type": "HowToStep",
      "name": "[STEP 2 NAME]",
      "text": "[STEP 2 INSTRUCTION]",
      "url": "https://[CLIENT-DOMAIN]/blog/[ARTICLE-SLUG]/#step2",
      "image": "https://[CLIENT-DOMAIN]/[STEP2-IMG].jpg"
    }
  ]
}
```

**Critical:** Google deprecated the HowTo rich result for non-mobile in 2023; mobile still gets it for some queries. Schema still supports AI Overview citation. Implement when content is genuinely procedural.

### ItemList (use for list-format articles like "5 best storage options for X")

```json
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "[OPTION 1 NAME]",
      "url": "[OPTION 1 LINK]"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "[OPTION 2 NAME]",
      "url": "[OPTION 2 LINK]"
    }
  ]
}
```

### Service (use when article links to or features a specific service)

When an article naturally promotes a service line (climate-controlled, RV storage), include a `Service` reference with `provider` linked to the Organization @id.

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "[SERVICE: e.g., RV Storage]",
  "description": "[1-2 SENTENCES]",
  "provider": {
    "@id": "https://[CLIENT-DOMAIN]/#organization"
  },
  "areaServed": {
    "@type": "City",
    "name": "[CITY]"
  },
  "offers": {
    "@type": "Offer",
    "priceSpecification": {
      "@type": "PriceSpecification",
      "price": "[STARTING PRICE]",
      "priceCurrency": "USD"
    }
  }
}
```

---

## Critical implementation rules

1. **All schemas reference each other via @id.** Never inline duplicate Person or Organization data.
2. **All URLs are absolute.** Never relative paths.
3. **All dates are ISO 8601 with timezone.** "2026-05-03T14:30:00-05:00".
4. **Test every output against Google's Rich Results Test before publish.** https://search.google.com/test/rich-results
5. **Test every output against the Schema.org validator.** https://validator.schema.org
6. **No fake reviews.** Embedded `Review` data must be real reviews from real customers. Fabrication is a hard policy violation.
7. **Match what is actually on the page.** Schema.org guidelines require the data to reflect what users see. A FAQ schema with answers that are not visible on the page is a violation.

---

## What to send the developer

The article delivery bundle includes a `schema.json` file with all applicable schemas concatenated as a single `@graph`:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {Article object},
    {Person object},
    {Organization object},
    {BreadcrumbList object},
    {FAQPage object - if applicable},
    {HowTo object - if applicable}
  ]
}
```

This single block goes in the page head as one `<script type="application/ld+json">` tag. Easier to maintain than multiple separate blocks.

---

## Cross-reference

For the `99_world_class_self_storage_local_seo_playbook.md` file's facility-page schema (which uses `makesOffer` per unit + `aggregateRating` + `Review` array), see Phase 3.3 of the playbook. Blog content uses different schema than facility pages; do not confuse the two. Blog uses `Article` family. Facility uses `SelfStorage` family with offers.
