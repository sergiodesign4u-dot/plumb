# Node 0.4: State vocabulary

**Type:** section &nbsp;&nbsp; **Group:** global &nbsp;&nbsp; **Scope:** MVP &nbsp;&nbsp; **Page:** `ia/state-vocabulary.html`

**Discovered at step 3 and given its scope label here**, because it has no parent screen to inherit from. It is a canonical list rather than a screen: three states, consumed by eight nodes, defined once.

---

## Why this is a node and not a paragraph

The three states are consumed by **the card (2.1 and its state nodes), the rows of the registry (4.1) and of search (4.3), the definition editor (4.7), the list of sources (3.1), the connection form (3.2), the live card on the product page (6.1) and the documentation (6.4)**. If the vocabulary is not canonical it drifts, and it drifts in the most damaging direction available to this product: the registry starts saying "stale", the card says "out of date" and the editor says "changed". **A product whose entire claim is that a number means one thing would then be ambiguous about its own states.**

One list, one wording, one set of rules for when each applies. Every screen references this node rather than restating it.

---

## Grounding, so this is not invented from nothing

| Source | What it gives us | What we take and what we refuse |
| --- | --- | --- |
| dbt catalog, `docs.getdbt.com/docs/explore/data-health-signals`, re-opened 2026-08-12 at step 4. "Data health signals offer a quick, at-a-glance view of data health when browsing your resources in Catalog. They keep you informed on the status of your resource's health using the indicators Healthy, Caution, Degraded, or Unknown", and "In the Health column on each resource's details page. Hover over or click the signal to view detailed information" | A working four-state vocabulary already exists in this market | **Take:** that named states beat a binary. **Refuse:** the delivery, an icon whose meaning arrives only on hover or click. A state that needs an interaction to be read does not exist on a phone, and our reader is on one |
| GitHub Status, `benchmark.md` mechanism 1: five named component states and four named incident stages instead of a binary up or down | The mechanism underneath, ambiguity aversion: a named trouble stays usable, an unnamed one gets discounted entirely | **Take:** the naming. **Refuse:** the incident stages, which are a workflow, and design principle 2 forbids one here |

**What we do differently, in one line:** the same idea, moved from a catalog that a non-analyst never opens onto the object the reader is already looking at, and written in words rather than an icon.

---

## The vocabulary

Three states, and **there is no fourth**. "Healthy" is not a state in this product: a number with nothing wrong carries its age, not a badge saying it is fine.

| State | Wording on the surface | When it applies | What is still shown | Node |
| --- | --- | --- | --- | --- |
| **As of** | "Data as of 2:05 PM, 20 minutes ago. Expected hourly. Queried at 2:25 PM" | The query ran and returned a value, and the time of its data beside it | Everything | 2.3 |
| **As of**, no time from the query | "Queried at 2:25 PM" | The query returned a value and no time of its data | The value and when it was queried. No age, no expected cadence, no "Later than expected" | 2.3 |
| **As of**, overdue | The same line, plus "Later than expected. The source answered, but its data has not been updated since 9:05 AM" | The query returned a value whose age is more than twice the expected interval | Everything, the value included | 2.3 |
| **Source is down** | "Source is down. Last successful run: 2:05 PM yesterday" | The source could not be reached at read time | Definition, owner, last successful run. **No value at all**, because we store no copy | 2.4 |
| **Source is down**, the source answered with an error | "Snowflake answered with an error. The query did not run. Last successful run: 2:05 PM yesterday" | The source was reached at read time and refused, for example because a table was renamed or it no longer accepts our sign-in. A refusal is an answer, so it is never "Source is down". Owner, 2026-12-31 | The same: definition, owner, last successful run, no value | 2.4 |
| **Definition changed** | "The definition changed after this link was made, Dana Reyes changed it on August 3" | The current definition, its text, its query or its source, differs from the one carried in the link | The current value, the current definition, and the previous definition. With a value the band adds "The number above uses the new definition.", unless another state stands on the card too or it names both sources, 2026-12-30 | 2.5 |
| **Empty** | "The query ran and returned nothing" | The query succeeded with no rows | Definition, owner, the time it ran. **Never a zero** | 2.6 |

**Seven rows and three states, and the difference is deliberate.** The error row is a missing value with another cause: it has the look of "Source is down" and its own words, so the source is not blamed for a query. Owner, 2026-12-30. The overdue row is "as of" with one more true sentence, so it gets no node, no list and no name in the registry beyond those three words. "As of" is the ordinary condition. "Source is down" and "definition changed" can be true on top of it, and both at once. "Empty" is not a fourth state: it is an answer of the query, with words of its own.

**When only the query changed, decided 2026-12-24.** A changed query makes a new version even when the text is the same, so "Definition changed" applies. Its second line reads "Dana Reyes changed the query on August 3. The text is the same." and no previous text is shown. It is a variant of the same state and not a new one.

**When only the source changed.** The second line reads "Dana Reyes changed the source on August 3. The text is the same.", and two more lines name both sources: "Now: Snowflake, ANALYTICS.PROD" and "Before: BigQuery, finance-prod". Owner, 2026-12-29. A variant of the same state too.

**When the link is older than the previous definition, decided 2026-12-26.** The link carries a version, and only the previous definition is kept. So the card says "The definition changed more than once since this link was made", names who changed it last and when, and shows the current definition. It never says "The text is the same", and never shows the previous text as the one the link was made with. It is a variant of the same state.

**Where the time of the data comes from, decided 2026-12-26.** "Data as of" is the time the data belongs to, and the query returns it: exactly one value, and optionally the time of its data beside it. A query that returns no time gives a card that says only "Queried at 2:25 PM". "Last successful run" is another fact, the last run that returned a value, and it is shown only when there is no value. **An empty answer is not a successful run**, decided 2026-12-27: the card says when it was queried and that nothing came back. Plumb keeps both times for each metric, each one overwritten, with no history.

**The cadence stays where there is no value, decided 2026-12-27.** A card with a value and no time of its data drops "Expected hourly", because there is no age to measure. An empty card and a loading card keep it: when to look again is the useful fact there.

**What the analyst sees after the registry, decided 2026-12-27.** A row says "Definition changed August 3" for 30 days, so the card of a signed-in analyst says the same beside the definition for the same 30 days. It is a date on the claim, not the state: without a link there is nothing to compare, and no previous text is shown.

### Combination rules, because they will happen

| Combination | What wins | Reason |
| --- | --- | --- |
| Source down and definition changed | **Both are shown**, source down first | They are different facts, and hiding one would mean choosing which truth the reader gets |
| Empty and definition changed | Both, empty first | The absent value is the more immediate answer to "can I use this" |
| Later than expected and definition changed | Both. The lateness first, nearer to the number, the change under it | The first is about the data, the second about the meaning. 2026-12-29 |
| Source down and empty | Impossible | An unreachable source cannot return an empty result |

**No state is ever collapsed into a single worst-case indicator**, and no aggregate score is ever computed from them. `CLAUDE.md` design principle 2 forbids both by name.

---

## What this vocabulary refuses

- **No severity.** A state is not high, medium or low. Severity implies triage, triage implies a queue, and a queue is the incident tool.
- **No assignee and nothing to close.** A state ends when the underlying fact ends.
- **No aggregate.** No health percentage, no trust score, no "99.4% reliable". A score cannot be interrogated, so it replaces one number nobody can defend with a second one. **Evidenced at step 4 rather than asserted:** dbt publishes the criteria behind its signal (`docs.getdbt.com/docs/explore/data-health-signals`, opened 2026-08-12), and Caution fires if any one of these is true, "Not built in the last 30 days", "Tests are not configured", "One or more upstream sources are stale", or "Missing a description". A stale source and an unwritten sentence of prose produce the same yellow, and the person reading it cannot tell which they have.
- **No colour-only encoding.** Every state is legible in words with the colour removed, which is both an accessibility requirement and the reason these can survive a black and white wireframe.
- **No "Healthy".** Saying a number is fine is a claim we would have to defend; showing its age is a fact.

---

## Where each state appears

| Surface | How it appears |
| --- | --- |
| The card (2.1) | In full, in words, beside the value. The primary place. **"Data as of" is the time the data belongs to, "Queried at" is when Plumb asked** |
| Registry rows (4.1) | Compact: the state name and the age, no explanation. **The age is there whenever the query returned a time:** "Definition changed" and "Later than expected" are added after it and never replace it. With no time, the row says only "Queried at 2:25 PM". **An empty answer has its own words, decided 2026-12-27:** "The query ran and returned nothing. Queried at 2:25 PM", or an empty metric would look healthy. **So does a source that answered with an error, decided 2026-12-31:** "Snowflake answered with an error. Last successful run: 2:05 PM yesterday", never "Source is down". **"Later than expected" is judged at the moment of the last query** and "Queried at" stands beside it, because the row asks the source nothing and the data may be fresh by now. **"Definition changed August 3" stays for 30 days after the change**, counted from the change itself, because a list has no link to compare with. The 30 days are ours and untested. The row links to the card, where the full form lives |
| Definition editor (4.7) | As a consequence: "If you save, cards already sent will show that this definition changed. Your name and the date will appear on them." |
| Search results (4.3) | Same compact form as the registry |
| Sources (3.1) | Compact: "Last successful run: 2:05 PM, 20 minutes ago", because a source has no time of data of its own, or "Source is down. Last successful run: 7:40 AM" |
| Connection form (3.2) | "Source is down" on a connection that exists and does not answer |
| Product page (6.1) | The live card, in full. When it cannot load, it shows its own "Source is down" |
| Documentation (6.4) | What each state means, in these words |

**The compact form is a shortening, never a different vocabulary.** Same words, fewer of them.

---

## SEO and accessibility

- **No H1**, no schema. This node is a list of rules, not a page a person visits.
- **Never colour alone**: text carries the state, and colour, when the visual stage adds it, is redundant reinforcement.
- **Live regions do not apply here.** A state is present on load rather than announced as an event, which is the same distinction node 0.3 draws between a state and a toast.
- **Screen readers follow the DOM order of node 2.1: name, value, state.** Corrected 2026-12-24: this line used to put the state before the value, against the block order of the card. The state line follows the value immediately, with nothing between them, so the value is never read bare.

---

## Open questions this node hands forward

1. **What "expected hourly" says when no cadence is known.** Not every source declares one, and "as of 2:05 PM" with no expectation is the failure benchmark criterion 3 was taken to prevent.

   **Answered at step 4 and then narrowed at node 3.2.** Freshness is not something a warehouse announces: PowerMetrics gets it from a webhook the customer calls or a cache TTL they pick, so **cadence is configured, not discovered**, and node 3.2 carries a required field for it. **The narrowing is that the field is a claim rather than a measurement.** Nothing checks a declared cadence against what the source actually does, because that would need a history of data times and we keep only the latest one. So a card can say "expected hourly" in good faith about a source that answers daily. **That is a hole in this state's promise and it stays open**, owned by node 3.2.
2. **How old is old. Decided by the owner on 2026-12-24: an overdue number says so in words beside its age.** Design principle 2 promised stale data its own treatment and nothing delivered it, so a five hour old number on an hourly source looked exactly like a fresh one. The words are "Later than expected". They describe the data against its own declared cadence and never call the number wrong.

   **The threshold is ours and untested:** the age is more than twice the expected interval, so one run in progress does not trip it. **When no cadence is declared, or the query returned no time, the words cannot appear**, because there is nothing to compare. The hole above has a second side here: a cadence declared too tight will mark a healthy source, which at least makes the wrong claim visible to the person who can fix it.
