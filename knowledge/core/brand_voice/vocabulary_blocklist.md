# Vocabulary Blocklist - Anti-AI Wording

These are words and phrases that mark text as AI-generated to any reader who reads more than five LLM outputs per week. Every one of these is banned in published output. The list is enforced at the sentence level during draft generation and again during the AI-tells self-test pass.

If a phrase below "fits perfectly" in the sentence, the sentence is wrong. Rewrite the sentence to not require it.

## Tier 1 - hard ban (zero tolerance)

These are the unmistakable LLM tells. Any single one ends the trustworthiness of the article.

**Verbs:**
- delve, delves, delving, delve into
- navigate (when used metaphorically: "navigate the complexities", "navigate the challenges")
- leverage (as a verb)
- embark
- foster (when used metaphorically)
- elevate (when used metaphorically)
- empower (when used metaphorically)
- unlock (when used metaphorically: "unlock the potential")
- harness (when used metaphorically)
- streamline (when used as filler)
- unleash
- revolutionize
- transform (overused as filler)

**Adjectives:**
- robust
- comprehensive
- holistic
- paramount
- intricate
- myriad
- ever-evolving
- ever-changing
- multifaceted
- pivotal
- seamless (when used as filler)
- cutting-edge
- state-of-the-art (use only when literally true and supportable)
- bespoke
- curated
- nuanced (when used as filler)
- meticulous (when used as filler)

**Nouns and metaphors:**
- tapestry
- realm ("in the realm of")
- landscape (metaphorical)
- ecosystem (metaphorical, when not technical)
- journey (metaphorical, when not literal travel)
- synergy
- paradigm
- blueprint (metaphorical)

**Phrases:**
- in today's fast-paced world
- in today's digital age
- in today's competitive market
- in the realm of
- at the forefront of
- on the cutting edge
- the world of [X]
- when it comes to [X]
- in conclusion
- to summarize
- it's important to note that
- it is worth noting that
- it should be noted that
- without further ado
- let's dive in
- let's dive into
- let's explore
- the importance of [X] cannot be overstated
- in this day and age
- the rise of
- the world is changing
- whether you're [A] or [B]
- not only [X] but also [Y]
- a game-changer
- game-changing
- the perfect blend of
- perfectly balanced

## Tier 2 - context-banned

Allowed in technical sources or when literally accurate, but flagged for review.

- ensure (use "make sure" most of the time; "ensure" reads stiff)
- utilize (use "use")
- comprise (use "make up" or "include")
- subsequently (use "then" or "after")
- numerous (use a number)
- various (use a list)
- a variety of (be specific)
- significant (quantify it)
- substantial (quantify it)
- a wide range of (be specific)
- a plethora of
- an array of
- copious

## Tier 3 - structural anti-patterns

These are not single words but recurring AI structures.

**The "X is more than just Y" formula.** AI loves to write "Self-storage is more than just a place to put your stuff. It's a [adjective] [noun] for [emotional concept]." Banned outright.

**Tricolons of near-synonyms.** "Reliable, trustworthy, and dependable." "Expert, knowledgeable, and experienced." "Affordable, budget-friendly, and cost-effective." If three words mean the same thing, use one.

**Symmetric paragraphs.** Every paragraph 3-4 sentences, every sentence 14-18 words. See `sentence_rhythm_rules.md` for what to do instead.

**The setup-payoff filler.** "But here's the thing." "Here's the kicker." "Here's where it gets interesting." Cut.

**The empty transition.** "Furthermore," "Moreover," "Additionally." Use only when the transition is logically load-bearing. Most are deletable.

**The hedge stack.** "May potentially help to provide" - cut to "helps." "Could possibly be considered" - cut to "is."

**The bullet-point reflex.** Bullets work when the items are genuinely parallel and discrete. AI bullets every list reflexively. If items have meaningful connection, write a paragraph.

**The empty intro.** "When considering [topic], there are several factors to keep in mind." Cut. Start with the actual point.

**The closing CTA boilerplate.** "Contact us today to learn more about our [services]." Replaced by something specific to the article's argument.

## Em dash

Banned outright across the entire workspace. Use a hyphen, parentheses, comma, semicolon, or rewrite. There is no case where an em dash is required.

## Self-storage-specific tells

These are storage-vertical phrases that have become AI-generated overuse markers in self-storage content.

- "Whether you're moving, downsizing, or simply need extra space"
- "From small businesses to growing families"
- "Peace of mind storage solutions"
- "Your one-stop storage solution"
- "Storage solutions tailored to your needs"
- "We've got you covered" (when used as boilerplate close)
- "Stress-free storage experience"
- "Premium storage facilities"
- "Top-of-the-line security features"
- "Climate-controlled comfort"
- "Storage made easy"
- "Storage made simple"
- "Where convenience meets security"

If any of these would have appeared, rewrite the sentence with concrete specifics: actual unit sizes, actual security tech, actual access hours, actual facility detail.

## Enforcement protocol

During draft generation, no sentence containing a Tier 1 word is allowed to be written. If a Tier 2 word is written, it is flagged in the self-review pass. Tier 3 anti-patterns are detected by the structural review rules in `06_quality_gates/ai_detection_self_test.md`.

If a sentence cannot be written without one of these, the topic is wrong, the angle is wrong, or the writer (you) is reaching for filler instead of substance. Rewrite from a more specific premise.

## Maintenance

This list is updated quarterly. New AI-tell words are added as detection corpora flag them. Words can leave Tier 1 only when public usage shifts; default is to keep banned terms banned.
