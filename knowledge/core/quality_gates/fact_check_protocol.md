# Fact-Check Protocol

This gate verifies the factual accuracy of every claim in the article before it ships. Runs between the E-E-A-T gate and the SEO scoring gate.

Self-storage blog content rarely has high-stakes factual exposure (vs. medical or financial content), but accuracy still matters: a wrong climate-control temperature spec or a wrong unit dimension destroys credibility instantly.

---

## What gets checked

### 1. Numerical claims

Every number in the article gets verified.

For each number:
- What does it claim?
- Where did it come from?
- Is the source authoritative?
- Is the source still accurate as of today?

Examples in self-storage content:
- Unit dimensions ("5x10 is 50 square feet"): verify from manufacturer or industry standards.
- Temperature ranges ("climate control holds 55-80F"): verify against the operator's actual climate control specs (in `04_client_profile/`).
- Industry stats ("the US self-storage market is $40 billion"): verify against SSA, Yardi Matrix, or IBISWorld.
- Pricing claims ("starting at $X/month"): verify against the operator's current rate sheet.
- Distance claims ("3 miles from downtown"): verify against actual mapping.

### 2. Named entity claims

Every name (person, place, brand, product) gets verified.

For each named entity:
- Is the spelling correct?
- Is the entity correctly associated with what is claimed?
- Is the entity still active or active at the time the claim is dated?

Examples:
- Storage management platform names (Storable, storEDGE, SiteLink, Tenant Inc., Easy Storage Solutions).
- Industry organizations (Self Storage Association).
- Specific local landmarks (street names, neighborhood names).
- Specific employers, schools, military bases referenced in local content.

### 3. Regulatory and legal claims

Every claim about laws, regulations, or compliance gets verified.

For each:
- Is the regulation real and current?
- Is the citation accurate (statute number, agency, etc.)?
- Has the regulation changed recently?

Examples in self-storage:
- State lien laws (vary by state; cite the specific statute).
- ADA requirements.
- FTC rules (Consumer Reviews Rule, etc.).
- Insurance requirements.

### 4. Operator-specific claims

Claims about the operator's facility, services, or operations.

For each:
- Is the claim accurate as of today?
- Is it consistent with the operator's website, GBP, and other public information?
- Has the operator approved the specific phrasing?

Examples:
- Hours of operation.
- Unit availability and pricing.
- Specific amenities.
- Specific staff names or quotes.

---

## Source authority hierarchy

When citing a fact, prefer sources in this order:

1. **Primary government source.** Census, BLS, state statute, court decision.
2. **Industry trade organization.** Self Storage Association.
3. **Peer-reviewed academic.** Rare in self-storage; relevant for downsizing or military relocation literature.
4. **Industry data provider.** Yardi Matrix, IBISWorld, Storable industry reports.
5. **Trade publication with editorial standards.** Inside Self-Storage, Modern Storage Media.
6. **Established peer publication.** Sterling Sky, Whitespark, Local Falcon, BrightLocal (cite their original studies, not their summaries of others).
7. **Operator first-party data.** Internal logs, customer composition, pricing.

Do NOT cite:
- SEO content farms.
- AI-generated articles on other sites.
- Wikipedia (cite Wikipedia's source, not Wikipedia).
- Pinterest, Reddit, Quora as primary sources (use only as signal of question existence).
- Press releases without independent verification.

---

## Source recency

For different types of claims, accept different recency thresholds:

| Claim type | Maximum age |
|------------|-------------|
| Industry size / market data | 24 months |
| Pricing benchmarks | 12 months |
| Regulatory references | 24 months (verify still in force) |
| SEO ranking factors | 12 months |
| Technology platforms | 24 months |
| Local data (demographics, employer presence) | 36 months |
| Climate norms | 60 months |
| Foundational definitions | No expiry |

If a claim relies on a source older than the threshold, find a fresher source or rewrite the claim to not require the number.

---

## Verification process

For each fact in the article:

1. Identify the claim and the cited source.
2. Open the source. Confirm the claim is accurately stated.
3. Verify the source's recency.
4. Verify the source's authority.
5. Note the verification in `sources.md`.

If the verification fails:
- If a better source exists, swap.
- If no better source exists, weaken the claim or remove it.
- Never deliver an article with a known-uncited or known-inaccurate claim.

---

## Specific traps in self-storage content

### Trap 1: Confusing climate-controlled with humidity-controlled

"Climate control" in industry usage typically means temperature regulation only, often without strict humidity control. "Humidity-controlled" is a stricter spec. Many operator sites and marketing materials conflate them.

Verify what the operator's actual systems do. Some operators offer one, some both. Misrepresenting this is a common factual error.

### Trap 2: Assuming SSA stats apply uniformly

The Self Storage Association reports national statistics. Local markets vary widely. A claim like "demand for self-storage has grown 20 percent" is accurate at national level but may be misleading if applied to a specific local market without context.

When citing SSA stats, qualify with "nationally" or "across the US" to avoid implying local applicability.

### Trap 3: Outdated unit-size standards

Industry-standard unit sizes (5x5, 5x10, 10x10, 10x15, 10x20, 10x30) have not changed. But ceiling heights, drive aisle widths, and "deluxe" variants have evolved. Old size guides may be inaccurate for modern facilities.

Verify against the operator's actual unit specs, not against an old industry guide.

### Trap 4: Lien law generalization

Self-storage lien laws are state-specific. A claim like "operators can sell your stuff after 60 days" may be true in one state and false in another. Always cite the specific state and the specific statute.

For multi-state portfolios, write state-specific blog content rather than generalized.

### Trap 5: Pricing claims without effective dates

"Starts at $99/month" with no date qualifier is risky. Pricing changes. A blog from 12 months ago citing a price that has since changed misleads the reader.

Either:
- Quote the price with an effective date ("As of May 2026, units start at...").
- Use a price range ("Most 10x10s in the area run $130 to $190 per month").
- Avoid specific prices in evergreen content; link to a live pricing page.

### Trap 6: AI-hallucinated stats

The most common factual error in AI-generated content is a confidently stated number that does not exist in any source. "Studies show 73 percent of renters..." with no actual study behind it.

Every number in the article must trace to a real source. If you cannot find one, the claim is hallucinated. Remove it.

---

## Audit log

For each article, the fact-check log includes:

```
| Claim | Source | Verified? | Recency OK? | Authority OK? |
|-------|--------|-----------|-------------|---------------|
| 5x10 = 50 sq ft | Industry standard | YES | n/a | YES |
| Climate range 55-80F | Client facility logs Jan-Dec 2024 | YES | YES | YES |
| US self-storage market $40B | SSA 2024 industry report | YES | YES | YES |
| ... | ... | ... | ... | ... |
```

Every numerical and named-entity claim gets a row.

---

## When fact-check finds a real error

If verification surfaces a genuinely false claim:

1. Stop the pipeline.
2. Correct the claim or remove it.
3. Note the correction in the quality log.
4. If similar errors are recurring across articles, surface to the team for upstream improvement.

A false claim shipped is a Trust violation. Better to ship later than to ship inaccurate.

---

## What happens if verification cannot be completed in time

Sometimes a brief specifies a deadline that does not allow time for full verification on every claim.

The default is: do not ship the article. Push the deadline.

If push is impossible:
- Remove all unverifiable claims from the article.
- Replace them with claims you can verify in the time available.
- Note in the quality log which claims were removed.

Never ship an article with known-unverifiable claims hoping no one notices. The risk is permanent: a wrong stat survives in Google's index, gets cited by AI Overviews, and propagates the error.
