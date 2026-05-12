# Sentence Rhythm Rules

The single most reliable signal that text was written by an LLM is rhythmic monotony. Default LLM output averages around 16 words per sentence with very low variance. Human writing varies wildly. These rules force the variance back in.

## Distribution targets

Every article (over 600 words) must hit all four:

| Bucket | Words per sentence | Min share of total sentences |
|--------|-------------------|------------------------------|
| Short jab | 3-8 words | 20% |
| Mid | 9-18 words | 40-55% |
| Long sweep | 19-30 words | 15-25% |
| Very long (rare) | 31+ words | 0-5%, max one per 800 words |

If the distribution is too narrow, the post fails the AI-tells gate.

## Adjacent-sentence variance rule

No two sentences in a row can have lengths within 3 words of each other. If sentence N is 14 words, sentence N+1 cannot be 11-17 words.

This forces a jab-cross pattern: short, then long, then medium, then short, then medium-long. The reader's eye and ear pick up the variation as "human."

## Paragraph length variance

| Paragraph type | Sentence count |
|----------------|----------------|
| Single-sentence punch paragraph | 1 |
| Standard | 2-4 |
| Long (only when load-bearing) | 5-7 |

A blog of 1500 words should have 3-6 single-sentence paragraphs scattered through it. They land arguments. They reset rhythm. They make the page scannable.

## The first sentence rule

The first sentence of every article is 4-12 words. No more. The reader decides whether to keep reading in those words.

**Bad first sentence (AI default):** "When it comes to choosing a self-storage unit in [City], there are several important factors that you should keep in mind to make sure you're getting the best value and security for your belongings."

**Good first sentences:**
- "Most renters pick the wrong unit size."
- "The [City] storage market changed last summer."
- "We get this question every Saturday at the desk."
- "A 10x10 unit is not what you think."

## The last sentence rule

The last sentence is 5-15 words. It does not summarize the article. It either:
- Names the single most useful action the reader should now take.
- Lands one specific concrete claim that the article earned.
- Asks one specific question that the next-step content answers.

It never starts with "In conclusion", "To summarize", "Hopefully", or "We hope this helps."

## Punctuation rhythm

- Em dash: banned (workspace rule).
- Semicolon: allowed but rare; use to join two related clauses where a period would over-fragment. Max 2-3 per article.
- Colon: useful before lists or before a payoff. Use freely.
- Parentheses: use for asides that you do not want in the main flow but the reader benefits from.
- Period: the workhorse. Most sentences end with a period.

## The question rule

Insert a real question every 200-400 words. A real question is one the reader is actually asking. Not a rhetorical setup like "But what does this mean for you?"

**Bad rhetorical question:** "So what should you do?" (filler)

**Good real question:** "Does climate control matter for vinyl records stored over a Phoenix summer?" (the reader actually wants the answer)

The question is then answered directly in the next 1-2 sentences.

## The list rule

Use bullets only when:
- Items are genuinely parallel and discrete (e.g., a list of unit sizes, a list of features).
- Items have no meaningful narrative connection.
- The list is 3+ items.

Otherwise, write a paragraph. Paragraphs reward reading. Bullets reward skimming. AI defaults to bullets because bullets are easier to generate. Resist the reflex.

When using bullets:
- Each bullet starts with a parallel grammatical structure (all nouns, all verbs, or all imperative).
- No bullet is longer than 25 words.
- No nested bullets unless the structure is genuinely two-tier.
- No bullets that are full paragraphs in disguise.

## The header rule

H2s and H3s are part of the rhythm. Read the headers alone, top to bottom, and they should:
- Tell a coherent story by themselves.
- Use varied lengths (3-8 words is the sweet spot).
- Avoid repeated structures ("How to do X", "How to do Y", "How to do Z" - vary it).
- Avoid generic placeholders ("Introduction", "Overview", "Conclusion", "Summary", "Final Thoughts").

A good test: read only the headers aloud. If they sound like AI-generated headers, the article is at risk.

## The "read it aloud" test

Before finalizing, read the first 200 words aloud at conversational pace. Where you stumble, the sentence is too long or too tangled. Where you lose interest, the rhythm is too monotonic. Fix the section by breaking long sentences into a short one followed by a long one, or merging two short sentences into a medium one to break a too-jabby pattern.

## Anti-pattern: the "AI symphony"

The most common AI cadence trap looks like this: every paragraph opens with a transition word ("Furthermore," "Additionally," "Moreover,"), runs three sentences of similar length, and closes with a hedge ("This can be a great option for many people."). The post reads in 4/4 time, no syncopation, no rest, no surprise.

The fix is not to vary the transition words. The fix is to delete the transition words and let the paragraph break carry the shift.

## Self-test before delivery

Run the rhythm pass:
1. Count sentence-length distribution. Does it hit the table at the top of this file?
2. Check adjacent-variance. Are any two consecutive sentences within 3 words?
3. Count single-sentence paragraphs. Are there at least 3 in a 1500-word article?
4. Read the headers alone. Do they sound human?
5. Read the first 200 words aloud. Does it flow?

If any check fails, rewrite the failing section. Do not patch by adding a comma or a transition word.
