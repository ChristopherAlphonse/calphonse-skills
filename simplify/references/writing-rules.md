# Writing rules

Scan a draft for these patterns, then rewrite. Keep the meaning and match the intended tone. Other skills point here when they say to check wording against `simplify`.

## Content

- **Superficial -ing phrases** ("highlighting...", "ensuring...", "showcasing..."): delete or replace with real detail.
- **Vague attributions** ("Experts believe", "Industry reports suggest"): name the source or delete.

## Language

- **AI vocabulary:** additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant. Use plain words.
- **Fancy "is":** "serves as", "stands as", "boasts", "features". Say "is" or "has".
- **"Not just X, but Y."** State the point directly.
- **Rule of three, synonym cycling, false ranges.** Use the natural number of items, one name per thing, and list topics instead of "from X to Y" off a real scale.

## Style

- **Em dashes:** avoid. Use periods or commas, not parentheses, en dashes or hyphens as substitutes.
- Colons are fine before a list or example, not as a mid-sentence connector. Don't bold every proper noun or acronym.
- A bold label that restates its line ("**Performance:** Performance improved...") becomes prose.
- Headings in sentence case. No emojis in headings or bullets. Straight quotes.

## Communication artifacts and filler

- **Chatbot phrases and sycophancy** ("I hope this helps!", "Certainly!", "Great question!"): remove and answer directly.
- **Filler:** "In order to" becomes "To". "Due to the fact that" becomes "Because". Delete "It is important to note that".
- **Stacked hedges:** "could potentially possibly be argued that it might" becomes "may".
- **Generic conclusions** ("The future looks bright."): state a plan or a fact, or stop.

## Jargon

**Abstract metaphor nouns:** substrate, wedge, vector, locus, vantage, nexus, primitive (noun), harness (metaphor), "API surface", bedrock, scaffolding (metaphor), modality, paradigm, gold-plating, ratchet (metaphor), evacuate (for moving code), endgame, north star, flywheel. Use the concrete word: base, add, way, limit, last phase.

## Plain speech

- **Say what it does, not how it feels.** "SQL you can read" names a feeling. "`.toSQL()` returns the exact string sent to the database" names the mechanism. Cut a sentence you can't restate as an instruction, fact or number, or that could appear unchanged in another project's docs.
- **Split dense sentences.** One idea each.
- **Active voice:** "Queries are validated" becomes "the compiler validates queries", unless the actor is unknown or doesn't matter.
- **Adverbs:** cut them or use a stronger verb. "significantly improves" becomes the measured change.
- **Plain words:** "utilize" and "leverage" become "use", "facilitate" becomes "help", "numerous" becomes "many".
- **Mannered prose:** aphorisms, rhetorical fragments, personified code ("the plan holds it"), figurative verbs ("rides along"), stock framing. Say the literal thing.
- **Over-compression:** dropped articles, verbless fragments, arrows and abbreviations make the reader decode. "Parser rejects bad date → exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing."
