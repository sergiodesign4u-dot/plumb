# Decision log

What was done, why it was done this way, what was rejected and on what grounds. One entry per decision, dated, newest at the end.

This file is never loaded into a session automatically and it is not meant to be. It is opened on demand, when the grounds for an earlier decision need to be recalled. That is exactly why it exists separately: `CLAUDE.md` holds rules that must hold next time, this file holds the history that would otherwise creep into it and eat its budget.

---

## 2026-08-11. Critique of the research, two instruments, full log

Codex ran first and blind, read-only (`codex exec --sandbox read-only`, since the plugin default would have given it write access), over `research/docs` with `AGENTS.md` and `CLAUDE.md` as context. It never saw my table. My own pass ran in parallel on the one class it cannot do, conclusions without grounds, which needs the product rather than the text. Merged afterwards.

**Dedup criterion:** two rows counted as one finding when they point at the same sentence in the same file and name the same defect. That merged four Codex rows into two, since he filed the desktop-session claim and the behavioural-mechanism claim twice each, once as "fact without a source" and once as "contradiction between files". They are one repair each.

**Result: 16 confirmed, 1 withdrawn at verification.** Codex found 8 that I had missed, I found 5 that he could not see, 3 were found by both.

| # | Class | Where | Finding | Found by | Outcome |
| --- | --- | --- | --- | --- | --- |
| 1 | fact without source | `research.md:47`, `lean-ux-canvas.md:44` | Analyst interruption frequency stated as fact about our users | Codex | Fixed: one line saying all persona detail comes from the brief and is `[?]` until stage 02 |
| 2 | fact without source | `research.md:49`, `lean-ux-canvas.md:50` | Buyer behaviour stated as fact | Codex | Fixed by the same line |
| 3 | fact without source, contradiction | `competitors.md:159` against `:229`, plus `research.md:25`, `lean-ux-canvas.md:74`, `ux-patterns.md:27` | "Every product assumes a desktop working session" against our own "behaviour under a narrow viewport remains `[?]`" | both | Fixed in all four: the claim is now about positioning, which the pages can prove, and narrow-width behaviour stays `[?]` |
| 4 | fact without source, contradiction | `benchmark.md:64,66,68` against `research.md:169` | Three behavioural mechanisms stated bare in the level file while the synthesis marks them `[?]` | both | Fixed: the honest note now lives in `benchmark.md` too. Step 8 caught the class and repaired only the synthesis |
| 5 | fact without source | `aarrr.md:23` | Claim about what enterprise contact-sales keywords cost | Codex | Fixed: cost claim dropped, the decision kept and re-argued from what we do know |
| 6 | fact without source | `aarrr.md:121` | "US B2B asks about SSO in the first call" sourced to our own brief | Codex | Fixed: marked `[?]`, decision kept |
| 7 | contradiction | `lean-ux-canvas.md:170` against `research.md:78-80` | The canvas handed AARRR "outcome 1, registry gets filled, is activation" while AARRR defines activation on the reader and explicitly excludes registry filling | Codex | Fixed: the mapping is now stated as not one to one, activation sits on outcome 2 |
| 8 | contradiction | `lean-ux-canvas.md:31` against `research.md:89` | Retention target 40% against 35%, two different definitions under one name | Codex | Fixed: one instrument, the 4-week return at 35%, owned by `aarrr.md` |
| 9 | orphan | `competitors.md:227` | The Resend counter-reference had no reader | both | Fixed: named as an anti-reference for stage 06 step 1, recorded in `research.md` section 6 |
| 10 | orphan | `aarrr.md:107` | The requirement to record the share event next to the open event reached nobody | Codex | Fixed: named as an event-model requirement for stage 03a step 4, in `research.md` section 3 |
| 11 | orphan | `aarrr.md:31-35, 99-103, 158-162` | Nine stage unknowns with no addressee and no place in the open questions table | Codex | Fixed: the rule is now stated in `aarrr.md`, and the one with an addressee was promoted to open question 8 |
| 12 | conclusion without grounds | `research.md:19, 130, 207` | "Provenance is a destination in all fifteen" has product-surface evidence for five | Claude | Fixed: shown for five, inferred for ten, said in both places |
| 13 | conclusion without grounds | `research.md:181` | The entry-point behaviour carries `[?]` in `ux-patterns.md` and lost it in the synthesis, while the whole pattern choice rests on it | Claude | Fixed: marker restored and named as the weakest link in the chain |
| 14 | conclusion without grounds | `research.md`, H4 | "the alternatives all reduce what a reader may see" rests on one data point | Claude | Fixed: scoped to Secoda, Cube and Looker marked `[?]` |
| 15 | conclusion without grounds | `research.md`, H6 | Yahoo Finance called "the one with the best freshness line" while three products score 5 | Claude | Fixed: "one of the three" |
| 16 | conclusion without grounds | `aarrr.md`, metric summary | Five targets labelled hypotheses, none naming where it came from | Claude | Fixed: four are named as placeholders, only the 30-day window has an external anchor |
| 17 | fact without source | `aarrr.md:29` | "The head of data appears at the seat purchase, not before" filed as an unsourced fact | Codex | **Withdrawn at verification:** the line is item 3 under a **Hypotheses** heading. Codex read the line without its heading |

**Two things fixed while verifying, outside both tables.** The PowerMetrics and Hex quotations carried em dashes from the source pages, which the project forbids in output files, and the synthesis had silently replaced one with a comma inside quotation marks, that is, misquoted it. Both are now quoted up to the dash instead of through it. Second, Codex counted 25 screenshots where there are 26; it changes no finding and is recorded so the number is not trusted later.

**What the second instrument bought, stated so it can be judged next time.** Eight findings my own pass missed, six of them in the class step 8 had already audited. The common cause in all six: I treated `CLAUDE.md` as a source. The brief is not a source, it is our own assumption, and every claim about people or the market that leans only on it walked through my filter as a fact. Codex has no such loyalty because he does not know what we decided in the chat. The reverse holds too: not one of my five class-4 findings appeared in his table, because each needs the chain from decision back to the fact that holds it, and that is not visible in the text.

---

## 2026-08-11. Doubt is an annotation, not an incident, and there is no trust score

Two product decisions that shape the IA more than their size suggests. Both are now folded into design principle 2 in `CLAUDE.md`, which is where the forbidding lives; the grounds are here.

**Doubt is not an incident.** Sifflet models it as one: an incident carries Status (Open, In Progress, Closed), Severity inherited from the triggering monitors, an Assignee, a timeline of first and last failure, and an AI-written Root Cause Analysis (`docs.siffletdata.com/docs/incidents`). That apparatus exists because somebody is on duty and the object has a lifecycle to manage. Our doubt has neither. It is a property of a number at the moment it is read: nobody is assigned to it, nothing gets closed, and it disappears when the underlying condition does. Carrying the incident model would mean building status transitions, assignment and resolution screens that nobody in our audience is on duty to use.

Rejected alternative: model doubt as an incident anyway, to leave room for an on-call workflow later. Rejected because notification routing is out of MVP, and an incident with nobody to route it to is a screen with no reader.

**No trust score.** An aggregate figure of the "99.42% over the past 90 days" shape works for GitHub Status because a service is either callable or not, so an average over time is a real property of it (`bench-github-status.png`). A metric is not like that. A single number of the same shape reads as "this number is 99.4% correct", a claim nobody can defend, and it invites the reader to skip the only question that matters at the moment of reading: is this particular figure, right now, something I can put in front of my boss.

Rejected alternative: a composite health badge as a shorthand for busy readers. Rejected because the shorthand is exactly the false calm the product exists to remove, and criterion 8 of the benchmark ("no false calm") is the one we scored competitors on.

---

## 2026-08-11. Five UX patterns considered, evidence on the claim chosen

Full comparison in `research/docs/ux-patterns.md`. Recorded here because the four rejections carry more information than the choice, and none of them is a permanent no.

The key task was stated first, since the pattern answers it: decide, in seconds and in the place where the number is being read, whether this number can be put in front of somebody else.

The taxonomy was by **where trust information lives**, not by what the screen looks like, because that is the axis the task turns on. Five loci: on the object, in a directory, in the structure behind it, in a dedicated surface of its own, in an answer you ask for. One merge was declared rather than hidden: the incident feed and the status board are one pattern here, because their locus is identical even though the screens differ.

**Chosen: evidence on the claim.** Three grounds. It is the only locus that survives the entry-point behaviour, that a number is read away from the system that produced it. It is the open gap, confirmed from two independent corpora, the fifteen competitors and the five benchmark products. And it is the only one of the five still legible at a measured 360 px, which four of the five AARRR product decisions already assume.

**Rejected, with what survives of each:**

- **Catalog and search.** A destination, and the reader does not travel to destinations before they suspect. For an unpaid reader it is also the emptiest version of itself, since permissions cut the directory down (`docs.secoda.co/features/data-lineage`). Survives as the analyst's own side: the registry list and jump-by-name are in MVP scope. Correct pattern, wrong audience for this task.
- **Lineage graph.** Requires a mental model of the stack, degrades as it grows, and its own vendors document the degradation (Select Star shows only columns that have lineage, and documents no depth control). Not a proposition at 360 px, and forbidden as an opening state by design principle 4. Survives as depth on request, behind the one-line provenance.
- **Dedicated doubt surface, feed or board.** A reader who is not on the channel cannot tell an incident that exists from one that does not. Survives through its best asset, the named state vocabulary from GitHub Status, which moves onto the card instead of into a separate surface.
- **Conversational answer.** Rejected on four grounds even though ten of the ten HARD and SOFT competitors stand there: it moves the trust question up a level instead of answering it, a chat reply cannot obey design principle 1 because it is bare by construction, it is the most crowded position in the category, and it fights our metadata-only architecture by inviting questions about rows we do not hold. The distinction kept explicitly: rejecting the agent as our interface says nothing about the agent as a reader of our surface, which is still open question 3.

**The alternative that is not a rejection.** The status board wins if the reader's need turns out to be portfolio-shaped rather than single-number shaped. The signal was named in advance so this stays a decision and not a mood: readers opening three or more distinct cards per session, repeatedly, on a schedule. Separately, if the riskiest assumption fails outright, the fallback is catalog and search with the analyst as the only user, which is a strategic downgrade onto Secoda's and Atlan's ground and should be accepted only after the kill condition has fired.

---

## 2026-08-11. Why this benchmark dimension, and why these five products

The dimension chosen was **trust without leaving the place of reading**, over two alternatives that were also on the table:

- *Speed from doubt to answer.* Rejected because competitors already serve it reasonably: Sifflet writes an AI root cause analysis, dbt surfaces health on hover. Improving a served dimension buys less than owning an unserved one.
- *Legibility of provenance for a non-specialist.* Rejected for the same reason and one more: it is a quality of an execution, not a place to stand. It survives as benchmark criterion 6 rather than as the dimension.

The five benchmark products are deliberately **not** the ASPIRATIONAL competitors from step 3. Those are leaders of our own category; a benchmark that stays inside the category can only find the category's own ceiling. Wikipedia, Yahoo Finance, GitHub Status, FlightAware and the National Weather Service were chosen because this exact dimension is the core of what each does, in five unrelated domains: an encyclopedia, a quote, a service status, a flight, a forecast.

The finding that justified the whole exercise: nobody scores above 3 of 5 on attribution on the claim, while several score 5 on freshness. The same hole the competitor round found, reached from a completely different direction.

One screen collected in this round was deleted rather than kept: `bench-stripe-status.png`. Stripe's status page is the same genre as GitHub's, the benchmark deliberately holds five products, and an unconsumed screenshot in `research/screens/` reads as evidence without being any.

---

## 2026-08-11. Why these fifteen competitors, in three groups

Full facts in `research/docs/competitors.md`. The grouping is the decision, the names follow from it.

**HARD** is the same product for the same audience: Atlan, Secoda, Select Star, PowerMetrics, dbt Semantic Layer. Chosen because each one owns the object we intend to own, the metric definition, and because between them they cover the three shapes that object takes: a governance layer, an asset catalog and a first-class metric.

**SOFT** is a different product solving the same job: Looker, Omni, Cube, Monte Carlo, Sifflet. The first three answer "we have different numbers" with a semantic model, the last two answer "is this number broken" with observability. Both routes reach our job from outside our category, which is what makes them soft rather than absent.

**ASPIRATIONAL** is a category benchmark for craft, not for positioning: Datadog, Grafana, Snowflake Horizon, Databricks Unity Catalog, Hex. Datadog and Grafana for dense state at any width, the two warehouse catalogs because governance moving into the platform is the pressure our landscape is under, Hex for explaining how a result was produced.

**What was checked and found closed.** Refero was searched on 2026-08-11 for lineage graphs, metric detail pages and warehouse consoles: it indexes consumer and developer SaaS and not one product from this set. The route that worked instead was public documentation, which carries real interface screenshots without an account. Recorded so nobody spends that search twice.

**The honest limit of the round.** None of the fifteen shows its product surface without an account. Documentation closed that gap for five of them and left it open for ten, and even for the five it describes an interface rather than letting anyone walk through it. Every claim about visual density and narrow-width behaviour in this set stays `[?]`.

## Stage 02+ CJM, 2026-08-11

**Focus: the reader times the main job, and the data lead's map was deliberately not built.** One persona times one job, because a map for everyone dissolves into an average. The data lead's path diverges fundamentally rather than in detail: different actions, a different entry channel, different barriers. That earns a separate map with its own repeat of steps 3 to 9, and it does not exist yet. Two consequences are already visible: the priority of "search and jump to a metric by name" cannot be settled without it, and the analyst-side success signal for attribution has nowhere to live.

**Mining mode: Deep.** Chosen because the repository held no voice-of-customer at all: all 26 screens from stage 01 are vendor pages, and `research.md` carried two lines of practitioner speech. A Lite pass would have re-projected vendor marketing plus our own brief onto a time axis and returned the three load-bearing unknowns undefined. Deep bought the attempt, not the finding, and where a route returned nothing the phase kept its gap.

**The emotional curve was abandoned rather than drawn.** The As-Is map ended with barriers at four phases and no measured emotion at any of them. The single plotted point, a negative of intensity 3, was withdrawn at the critique when its sources turned out to report waiting rather than how waiting feels. The page shows a phase strip with evidence strength instead of a curve, and says why. Recorded because a later stage will otherwise read the missing curve as an oversight and try to supply one.

**The lineage tree was cut as an orphan.** It stood in the backlog under a "later" label with its parent given as "analyst depth", which is neither a barrier nor a job. "Later" is a priority for work that has a parent, never a shelf for an orphan, and a label travelling into the IA stage reads as a decision. If it has a parent, that parent is on the data lead's unbuilt map.

**The MVP label was split into path and core.** Four rows carried an MVP label under a rule they failed, since the reader's To-Be path does not break without mobile legibility, relative age, attribution or the definition snapshot. Rather than move them quietly, the label now distinguishes **MVP-path**, the path breaks without it, from **MVP-core**, inherited and surviving while the path would still run. This is what keeps a scope from growing under one word.

**The first test needs four capabilities of eleven** (six since 2026-12-24, `research/docs/cjm-to-be.md`)**.** Hand-made static pages have no live source and no second definition, so the test of the riskiest assumption needs the card at a permanent URL, the named states, the visible definition with the source on request, and sending it as a link. Recorded as a build-order fact for 03a, not as a scope change.

## Stage 03a IA base, 2026-08-11

**Why the clusters came out this way, and what grouping was rejected.** Screens are grouped by the intent of the person, and the obvious alternative was rejected explicitly: grouping by object (metrics, sources, people, account) is how every competitor's menu is built and it puts the reader inside a tool they have no reason to enter. The clusters are therefore verbs, not nouns, and the reader's two clusters exist without the analyst's three ever being visible to them.

**The primary persona has no global navigation, and this is the largest single decision of the stage.** The reader arrives by a link, holds no account, and the strongest measurement in the research says a destination they are expected to travel to is entered once or twice a year. Global navigation belongs to the secondary persona. The consequence is written into `CLAUDE.md` as a rule because it is exactly what a later stage repairs by reflex, adding a header and a menu and turning the card into a page of a site.

**What was flattened for three taps, and the price.** The reader's path was flattened to zero taps by making the card the landing screen. The price is that **a reader can reach only the metric somebody sent them a link to**: no browsing, no second metric, no way back to a first. The fix would be to give them the registry, which cancels the chosen UX pattern, so the cost is accepted deliberately. Its consequence is the one true dead end in the flows.

**How the orphans were resolved.** Two screens have no job and both stay with empty rows in the matrix, marked: workspace administration serves tenancy, and plan and seats hangs off a business model hypothesis that is still open. A tick added to tidy the table would be the defect this stage exists to catch. One MVP screen, sign-in, carries no closing mark at all and is a precondition of three jobs; it is named because **sign-in is a gate, not a place**, and it is the screen most likely to grow surface later.

**Two verdict divergences with the second instrument, both resolved against it, and one of them cost us.** Codex declined to call either red node a defect, since both were recorded as deliberate. We disagreed: naming a price is not paying the smallest one, and a dead end drawn where none exists misleads exactly as much as one hidden. Repairing the first divergence then created the worst defect of the stage, a route that claimed the main job could close without the number ever being shown, which the second critique caught. Recorded because it is evidence for both halves of the practice: the second instrument is worth having, and so is disagreeing with it.

**One entity fork settled by drawing the route rather than by argument.** Whether a reading is a stored object or a moment encoded in the link was left open in the inventory. The flow showed there is no third option: if the link does not carry the moment, the state degrades to "the definition changed at some point", which asks the reader to remember when they took the number. The moment travels in the link and nothing about the reader is stored.

---

## Stage 03b IA detail, 2026-08-12

**Where page composition comes from, and why the bank was worth a step of its own.** Composition is data, not opinion: every block traces to a job, a barrier or an SEO requirement, and it comes from `ia/docs/blocks.md`, built by page type from two sources answering two different questions. Competitors give domain truth, a craft reference outside the category gives craft truth. **The uncomfortable result is recorded rather than smoothed:** none of the fifteen competitors shows a product surface without an account, so for the three types holding 21 of the MVP nodes the domain half is public documentation, and everything about density and behaviour in the hand stays unknown. Only T4, T8 and T6 had a live public page, and only there does the "where we are better" column mean what it says.

**The decisions that shaped the product rather than the documents.** The registry never queries the customer's warehouse, because a page whose cost scales with the registry punishes the exact behaviour activation is defined as, and it would fight a pricing hypothesis with no cap on metric count. Popularity ranking is refused outright, in a market where both domain sources rank by it, because popularity is a proxy for authority and proxies for authority are what this product exists to replace. A metric becomes executable through one pasted query rather than a builder or an editor, because the secondary persona already has the SQL and the problem is that the meaning lives in somebody's head. And a deleted metric leaves a tombstone of three fields, because the reader's first contact with us is a link that may be dead.

**Two open questions were closed and one hole was opened.** The cookie discrepancy the base layer carried turned out to be a product decision: the card sets nothing on the reader's device, so a consent dialog never appears on the page that promises we store nothing about them. That forced a correction rather than a refinement, since "we cannot count anything" was too broad: nothing that identifies a reader is stored, an anonymous counter on the metric is what makes activation observable at all, and no count is ever rendered. **The hole opened at node 3.2:** expected cadence is a claim rather than a measurement, nothing verifies it against what the source does, and a card can therefore say "expected hourly" in good faith about a source that answers daily.

**What the audit changed, and it is the argument for auditing before drawing.** The MVP footer could not render its own composition inside the MVP: its minimal variant is the only global surface the reader ever sees and all three of its targets were deferred. Repairing that moved the product page, the privacy policy and the terms of service into MVP, and moved "not readable without an account" out, because restriction is a workspace policy and in MVP every card is readable. **The MVP grew in the public surface rather than in the product.** The second pass then found what the first repair broke, and produced the rule that replaced nine separate annotations: a navigational element renders only the targets that exist in the current scope.

**The finding that says most about the practice.** Node 3.1 quoted node 0.4 as canonical while rewording it, saying "Last answered" and "Source is down since" where the canon says "As of" and "Source is down. Last run". **The drift node 0.4 exists to prevent was committed by the node that cites it**, and it was caught by the second instrument rather than by the author, on a stage where thirty specifications cannot be held in one head.

---

## Stage 03b, the third pass, 2026-08-18

**What the closing step actually closed.** Step 9 is a reconciliation of the map, the registry and the hub, and it was recorded as done in the log and in the commit. It ran on `sitemap.md` and stopped there. The three published pages and the bank table kept asserting the version of the product that existed before the step 8 audit: `sitemap.html` had no node 3.5, still called 2.9 an MVP state and still called the product page, the privacy policy and the terms of service deferred; `structure.html` carried "41 nodes, 30 MVP" in its masthead and, two screens below, an audit row announcing the corrected count; `concept-map.html` said the concept had expanded into 37 nodes on one screen and 42 on another.

**Why it matters more than a typo.** `ia/sitemap.html` is what stage 04 reads as its list of screens. Handing it over unrepaired would have given the wireframes a scope the audit had already corrected, and the correction it would have lost is the one that keeps the MVP footer from shipping three links that 404.

**The rule this produced, and it is now in `CLAUDE.md`.** A repair is finished when the render agrees with its source, not when the source is right. The closing check of every later stage reads what a person opens, not what the author edited.

**The third instrument was the thing that had been skipped, and it is the reason the rest stayed hidden.** The stage contract calls for the contract itself to be walked as a checklist, separately from the defect tables, because both audit instruments read what exists and a step that never happened leaves no trace in any file. It had not been run. Running it produced three of the six repairs above, including the missing start list for the deferred round: nine nodes carried a ПОТІМ label across eight tables and existed as a list nowhere, so the next round would have begun by re-deriving them.

**Two smaller findings, recorded because they are the same class.** The map's heading said "Five nodes with no parent" over a list of six, and the tree page listed five and omitted 0.4, the state vocabulary. Both are sentences that were true when written and were never re-read after the thing they counted changed.

**One defect that no reading would have found.** A tag-balance scan of every published page turned up an unclosed `div` on `concept-map.html`: the build-order note was rendering nested inside the note above it. The scan is now clean across all 22 IA and research pages, and it costs one command, which makes it worth running at the close of every stage that ships html.

**What is now visible on the page.** `structure.html` carries a third table in "Was to became" and a new section, "The stage contract, line by line", with three verdicts of not done in it. A checklist with no "not done" row was filled in formally rather than run, so those rows stay.


---

## Stage 04 Wireframes, 2026-08-19

**Why the number card is the reference screen, and why flow 1 was assembled first.** The card is the workhorse: nine of the sixteen pages of the first round come out of its template, its compact form is the row of the registry and of the search results, and it is rendered live inside the product page, which node 2.1 records as three copies to walk when the canon changes. The alternative was the registry, which would have established the analyst's header and the listing a step earlier. It was refused for a reason this project keeps having to defend: **building the planet-setting screen for the persona the interface is deliberately not built around inverts the priority the IA spent a stage arguing.** Flow 1 followed from the choice, and it is also the flow that closes the job the product exists for.

**What the fan-out cost and what it bought.** Nine agents wrote 36 pages against one contract, and the most useful thing they returned was not markup. Six of them hit the same wall independently: node 0.2 defines three footer variants and the component knew one, so some shipped the reader's trust line under an analyst's settings form and some refused to render a footer at all and said so. **A component that knows one variant lies on two thirds of the product**, and six independent reports are what made that obvious rather than arguable.

**The consolidation is where the real defect lived.** Folding nine private stylesheets into one turned up six selectors defined twice with different bodies: the listing, its cells, the label, the banner, the disabled button and the breadcrumb. Left alone that arrives at stage 07 as three versions of one component and becomes visible two stages later as a fork in the tokens. The merge was made neutral by construction and proved by reading computed styles before and after rather than by assertion.

**What the critique gave, and it is an argument for radii rather than opinions.** Five instruments: Codex on the source, three auditors in a browser, a grep, and a measurement of all 52 pages. **Codex found nothing at 360 because it cannot see a rendered page, and the auditors found four defects there**, including a placeholder that never rendered at all because height and width were set on an inline span. A grep saw that rule and was satisfied. In the other direction, Codex and the grep independently agreed that no rule survives on two screens, which is what proves the consolidation held.

**Three findings were IA holes and were not repaired in the wireframe.** Search is specified twice, in node 0.1 as a persistent affordance in the bar and in node 4.1 as a block on the page, and rendering both put two search fields on one screen. The workspace tells an administrator to change seats on a page with no seat control and to change a role that no screen can change. And node 0.2 has three footer variants, none of which fits a gate. **The prototype carries a provisional treatment for the first and nothing for the other two**, because a wireframe that repairs an IA hole hides it.

---

## Stage 05 Voice, 2026-12-24

**The voice is our own, because there was nothing to reconcile it with.** No brand voice, no style guide, no reader interview. It rests on the reader's situation, the competitor pages opened in this stage and the product itself. All ten competitor pages put AI or agents in the headline or the line under it, six promise trust there, and none of them names a person or a date. That gap is where the voice stands.

**Two conflicts settled by the owner.** The reader wants a verdict and we give none: the card shows both definitions in full instead. The reader wants a person to ask, and whether a contact may be shown is still open, so the card names the owner and the date and promises no answer.

**Readers never pay.** It was a hypothesis, and the pricing page was already promising it. The owner chose to keep the promise and make it a decision. The price of an analyst seat is still open.

**American dates and times, in the reader's own time zone.** The market is the United States.

**A rule we accepted and then withdrew.** "It used to count users. Now it counts accounts." reads well and cannot be produced: definitions are free text and no field records what changed.

**What the critique taught.** One broad Codex prompt over 53 files returned a single finding on text with known defects. Three narrow prompts over a flattened list of every visible line returned 18. **A clean result from a broad prompt is not evidence.** Thirteen of the 18 were prototype navigation that the list should have left out, so the input matters as much as the prompt. And a string can pass every table and still break a button: "Cancel invitation" wrapped, and so did its first repair.

**Left open.** No reader has read these words. Nine states have words and no screen. The privacy page says nothing about cookies while the public pages carry a cookie notice. The last administrator can still change their own role. Times in the source section name no time zone.

---

## The audit of stages 01 to 05 and its repair round, 2026-12-24

The owner asked for a full audit before stage 06. It ran in several instruments (a crawl of every page at three widths, click walks, three independent readers, Codex on the sources) and found 30 classes of defect. The report is `docs/audit-2026-12-24.html`.

**Five decisions, all the owner's, all "yes" to the recommendation.**

1. **`wireframes/` was opened for one repair round and is frozen again.** Otherwise the defects would have been copied into colour.
2. **Node 2.10, the owner named with no value, left the MVP and joined 2.9.** It told the event of 2.4 with less. One cause, one screen. MVP is 32 nodes of 42.
3. **An overdue number says "Later than expected" beside its age.** A variant of "as of": no state, list, severity or verdict. Rejected: a fourth state, which the vocabulary forbids, and leaving it open, which broke principle 2. The threshold, twice the expected interval, is ours and untested.
4. **The card shows a contact for questions when the owner entered one.** Rejected: showing the sign-in address by default, because the card is public to anyone with the link. This closes the half of open question 7 about a route to the owner. What a reader sees under restricted permissions stays open.
5. **The contrast screen for stage 06 is the metric registry, node 4.1.**

**Taken by the assistant inside the round, and the owner may reverse any of them.** The source section and the dialog inherit the state of the card. "Data as of" and "Queried at" became two named times. The link preview carries neither the value nor the state, because both freeze in a chat. The promise to pay by invoice was removed from pricing: nobody had decided it. The growth mechanic "a reader invites a reader" was withdrawn, because node 2.8 refuses invitations. The error "the link could not be created" was removed from flow 4.

**What the audit corrected in our own evidence.** S1 had been called a measured trial and the strongest measurement in the research. It is one Hacker News comment. The rule built on it stands as a bet. Two metrics, Retention and Referral, could not be computed without identifying readers, which we promise not to do, so both now count opens.

**What it teaches.** Every state had been checked as a page and none as a journey: each card was right, and one click later the wrong card was behind the dialog. A state has to be walked through its actions, not only opened.

---

## Stage 06 Concept: the tape, 2026-12-24

**The process changed, by the owner.** No generated brand plates. The stage starts from a saturated live page built on references from Refero and Mobbin, and values are read from its code.

**Three first directions were refused as boring.** All three dressed the card in type alone. The card holds too few elements to look for a language on, so the search moved to the product page.

**The tape was approved as an idea.** Measuring tools, from the product name: tape yellow, ink, concrete, one string colour. The tape draws the age of a number and never grades it. Yellow ground means a value is on the page, concrete means there is none.

**Taken by the assistant, and the owner may reverse any of them.** The string colour marks only a changed definition. The words that differ between two definitions are marked with `<mark>`, the one element the copies add to the wireframes. The copies are built by `design/_build.py`, which also compares their structure with the wireframes.

**Left open.** The product page sketch shows an invented second figure, 21,960. The product name world has not been tested with a reader. The string orange is close to red, and nobody has checked whether it reads as an error.

---

## Stage 07 UI + Visual, started 2026-12-24

**Three places where the coloured screens disagreed with the concept, all settled by the owner.** The pairs are in `design/concept/divergences.html`.

1. **Yellow in the registry stays and the rule is narrowed.** Only under the card does the ground say whether there is a value. Elsewhere yellow is the brand band of a header. Rejected: a concrete header, which would leave half of the product grey.
2. **Every owner's mark is ink.** One person had a grey mark, keyed in the code to their initials, and all four metrics with a source down were theirs, so grey could read as "owner unavailable".
3. **The source name on the card is body text.** At 360 it was 28px against 20px for the definition, which broke principle 3.

**The inventory holds 43 components, and none of them needs a photograph or an icon.** Read from all 69 wireframe pages: `design/kit/docs/inventory.md`.

**The sample of screens in colour, approved by the owner:** product page, connect a source, define a metric, privacy policy, 404, and the empty registry as a state of the registry that already exists. With the coloured screens they cover 41 of 43 components, all of the MVP. Sign-in was dropped because it adds no component. Not covered: the comparison table and the settings shell, which stand only on screens outside the MVP.

**Deleting is red, on trial.** Proposed was a black button with a clear sentence; the owner refused it because the main buttons are black and the two would be confused. The red is cold (`#b3002d`) to stay away from the string orange. To be judged on the showcase and then on the metric form.

**The kit replaced `design/_theme.css` by a move, and its values did not change.** The 27 coloured copies now carry the classes of the kit. Compared by pixels at 360 and 1280, two things differ. The Close button of the source section is 12px narrower, because small buttons had two paddings and now have one. "Copy link" looks disabled where the clipboard is unavailable: it was disabled before and looked active.

**The owner accepted the kit:** the red, seven more variables and the two differences above. Step 4, own visuals, is skipped because no component needs a picture.

**The door to the stage opened early.** The owner could not enter UI + Visual from the project page, and the page said "Next" where the sidebar said "WIP". Both now read the same flag, and `design/overview.html` exists. Concept opens on its own page and no longer on Directions, and its four side pages are in English with the project panel.

**Coloured screens carry the panel as a drawer, not as a column.** A column would take 288px from a screen whose layout answers to the width of the window. Rejected: no panel at all, which left a person with no way back. **Replaced the same day, see below.**

**The product page follows the approved tape direction**, built from the kit with the text of the wireframe. Its drawings repeat the text beside them and are hidden from assistive technology.

**The product page is accepted**, with its two variables, the number 21,960 and orange in two drawings of that page.

**The hub is a page of cards, and the panel is a column that folds.** The owner asked for the pattern of the Sift project. `design/overview.html` is a page of the project with the project menu: one card per screen, no pictures, yellow when ready and dashed when grey. A screen opens with the list of all screens beside it, ready and grey, the current one marked and in sight. The column folds to a strip and the choice is kept. This replaces the drawer. The price named above is real, so the product page now answers to its own width through a container query.

**A page form stands on concrete under a yellow band**, and the band carries a drawing: the line from the source to Plumb, dashed before the test, moving during it, whole when it passed, broken when it failed or the source is down. The words of the page say the same, the drawing is hidden from assistive technology. The tape was refused for this job: it measures age. The six pages of 3.2 needed no new variable. A disabled button got a dashed edge, because on concrete it had none and read as plain text.

**Connecting a source is accepted**, with the drawing of the connection and the dashed edge of a disabled button. "Where do I find this?" led nowhere, so the coloured copies leave it out until the documentation page (6.4) exists. The wireframe keeps it, and the structure check knows about this one difference.

**The form of a metric makes the definition its largest field**, in the size the reader sees on the card, and wider than the rest. The line of the connection ends here in a slot for the number: empty before the query runs, filled when it returned a value. A saved metric has no line, because nothing runs when it is opened. Orange marks the changed word of the previous definition, as on the card. The page of a deletion starts on Cancel. No new variable.

**Defining a metric is accepted, and red for deleting is no longer on trial.** Beside the string orange on the edit page the two do not conflict: orange marks a word, red is a button. On a phone Delete stays in the row with Save, because the dialog stands between a slip and the loss (replaced on 2026-12-28, stage 10).

**A text page holds a drawing where the text makes a claim.** The privacy policy (6.5) reuses the drawing of the product page, rows stay and words move, and shows its two lists as a full sheet and an empty outline: what Plumb does not keep is drawn as absent. On a phone the list of documents is one line that scrolls sideways, so the heading stays on the first screen; the wireframe stacks it. No new variable.

**The privacy policy is accepted**, with the list of documents as one line on a phone.

**The 404 stands on concrete, because there is no value**, and draws the link that leads to an empty outline. Dashed means absent here as in the privacy policy. The reader gets no header and no button, as node 7.1 asks; the signed-in rendering has both. **Two states of the registry were coloured, not one:** the empty list, which was in the sample, and the list after a save, so that saving a metric no longer drops a person into a grey screen. No new variable.

**The 404 and both states of the registry are accepted**, so the sample of stage 07 is complete: 9 of 21 screens, 48 pages with states.

**The critique of the sample, and what the owner took from it on 2026-12-24.** Four instruments: Codex, a reader with a clean context, a design review and measurements. The table with grounds is `design/concept/critique.html`. All thirteen repairs of list A were taken, and three decisions of list B:

- After a save the message names the metric and leads to its card, where Send is. The words differ from the frozen wireframe, and the structure check knows about this one difference.
- The owner and the date on the card are set at 17px instead of 14.
- The ground is concrete while the query runs, and yellow comes with the number.

**The riskiest assumption has no screen, and that is written down instead of hidden.** No element catches the deciding sign of the first test, a reader who did not use a number because of the card. The nearest is "Send this number". The sign is collected by hand, signal 4 in block 8 of `research/docs/lean-ux-canvas.md`.

**Waiting for stage 12:** the forms of BigQuery and Postgres, which show the fields of Snowflake today; the card of a changed definition as the analyst sees it, because a row of the registry promises it; a way to stop a running test or query. **Left as they are:** the previous definition below the owner on a phone, the scale of the tape, no help link in the footer of the analyst until 6.7 exists.

### The full audit of stages 01 to 07, 2026-12-24

The owner asked for one more audit of the whole project in several rounds and answered yes to the whole list ([report, in Russian](audit-2026-12-24-full.html)). Three auditors, Codex, a cold walk through the screens, an automatic accessibility check and Safari in the iPhone simulator. No defect of the look was found that blocks the stage. The product kept silent before several actions, and that is what changed.

**A changed query is a changed definition.** The definition version holds the query too, and a sent card shows the change even when the text is the same. Otherwise a number could move without a mark. *Rejected:* a separate state for the query, because the reader asks one question, whether this is still the same thing.

**An edited source goes on answering with its old connection** until the new details are tested and saved. *Rejected:* metrics going blank during a test, which the old text promised and Save never allowed.

**The 404 goes on naming who deleted the metric, and the privacy policy now says that we keep it.** *Rejected:* taking the name off the page: a claim carries a name and a time.

**Five sentences were added to the screens:** the number is queried again on opening; which definition counted the value; who can open the card, before Save; the change notice does not travel; what the expected update decides. They live in `microcopy.md` and in the colour copies through `edits()` of `design/_build.py`, because `wireframes/` stays frozen. The forwarding decision of node 2.8 stands.

**The first test gets a second arm.** The card arrives with the number, before anybody doubts it, because the riskiest assumption is about that person. The first arm reached only people who had already asked. **Activation counts an open outside the author's session:** a second person cannot be told apart, and an open does not prove trust.

**Taken off:** the declared cadence is a known open hole, not a contradiction; the preview image of the product page is not the one forbidden for a card; the loading card opens ordinary pages, because the query may have finished by then.

**After the repairs the owner settled four more points.** Retention counts opens outside the author's session, like activation. A changed source under the same query is a changed definition too, and its words come with its screen at stage 12. When only the query changed, the banner of the editor promises no previous text. The first test fails the assumption if nobody in the second arm opened the card before using the number, or if nobody there set a number aside because of the card.

### Stage 07 closed, 2026-12-24

**The sample is nine screens, and these because of what they cover.** The card, its source section, the send dialog and the registry came from stage 06. Added: the product page (the public shell and the drawings), connecting a source (the first form, five states), defining a metric (the densest form, and deletion), the privacy policy (long text) and the 404 (a system page). Together they carry 41 of 43 components on all three levels. The other two, the comparison table and the settings shell, stand only on screens outside the MVP. Sign-in was dropped from the sample because it added no component. *Price named:* the pipeline asks for five to seven screens. The card, its source section and the send dialog are counted as three here and share one card.

**No pictures were made.** No component of the kit needs a photo or an icon, and the drawings are CSS. `design/visuals/` does not exist on purpose.

**The kit stays flat.** Token levels and a file per component are the work of stage 08, which also takes D7 to D9 of the technical audit: landmarks, fonts served from the project, eleven sizes without a name.

## 2026-12-24, stage 08 Tokens + Components opened

**The four stages 08 to 11 stay separate in the project menu.** The pipeline wants them folded into one group, "Design System". The list on the hub and the table in the README count thirteen stages one by one, and the owner reads both, so the group was not made. Stage 08 carries WIP itself.

**There is no role for trust among the colours.** The pipeline names one by default. Plumb gives no verdict on a number, so a colour of trust has nothing to mark.

**The consolidation, accepted by the owner on 2026-12-24.** 50 components, seven small changes of the look, one dead class (`actions__apart`) deleted. The table is in `design/kit/docs/inventory.md`, the changes in `design/kit/docs/tokens-audit.md`.

**In the dark theme yellow stays a meaning and stops being a ground.** The ground under a value becomes a dark yellow, the tape itself stays bright, the main button turns white and black areas stay black. The owner accepted the pairs at step 4; whether the product gets a switch is decided at step 7.

**Fonts are served from the project.** The files are in `design/system/fonts/`; the coloured pages switch to them at step 8. Until then Google receives the address of every reader, which contradicts what the privacy policy promises.

**The hub of the system carries the project menu and cards without pictures,** as the hub of UI + Visual does, because the owner asked for that shape. The pipeline puts the panel of the showcase on the hub as well. A card opens a page with the panel, which can be hidden.

**The foundations, accepted by the owner on 2026-12-24.** The dark theme, an edge of 1px on every small tape, 11 spaces instead of 22 and 18 text sizes instead of 21. The table is in `design/kit/docs/tokens-audit.md`.

**States on the pages of components are drawn from the code, not photographed.** The pipeline asks for screenshots of hover, pressed and focus. `design/_system.py` copies the rules of these states out of the css of the component and lets a sample hold them, so a page cannot show a state that the code does not have, and there is nothing to retake.

**`kit.html` stays on `kit.css` until step 8.** The pipeline moves it to the system at the first component, which would leave 49 components without a look for the whole of step 5.

**The format of a component page and the pressed look are accepted by the owner, 2026-12-24.** The button is the model: anatomy, variants, when to use, rule and counter-rule, states in two themes, code. Pressed is a ring inside the edge.

**A control that holds an answer answers a pointer more quietly than a button.** Accepted by the owner with the other atoms, 2026-12-24. Field, select and radio take a grey ground, buttons turn over. A form where every field turned black under the pointer would flicker.

**A row of a list answers as a whole, and only its name shows it.** Accepted by the owner with the 23 molecules, 2026-12-24. The name is underlined wherever the pointer stands in the row. The ground stays, because the small tape stands on it.

**Seats used has no bar.** Accepted by the owner, 2026-12-24. A yellow bar would look like the tape, and the tape measures the age of a number and nothing else.

**The header answers a pointer like every other link: an underline.** Accepted by the owner with the 13 organisms, 2026-12-25. It covers the places, the search, the account and its menu.

**The look of the settings is accepted as a base.** 2026-12-25. Yellow band, white sheets on grey, two sections at the left. The members stand as plain rows for now; the choice of a role and "Remove" arrive when the screen is coloured at stage 12.

**The heading of the product page loses its tighter letter spacing.** Accepted by the owner, 2026-12-25. One look for every page heading; its lines break where they did.

**The system covers the coloured product, and five things of the grey one wait.** Accepted by the owner, 2026-12-25, after a trial of the system on all 48 coloured pages. A list inside a text is added now; the row of a member, the cookie bar, the sign-in page, the plans and the statements about security wait in `design/kit/docs/backlog.md`.

**New names arrive on the screens together with the new stylesheet, at step 8.** Accepted by the owner, 2026-12-25. The stage plan renames at step 6, but a new name has no look on the old stylesheet. The translation is written and checked.

**The dark theme stays in the system and is not in the product for the MVP.** Decided by the owner, 2026-12-25. The bright yellow ground says "a number is here" at first sight, and in dark that signal is much quieter; every screen would also be checked twice. The dark values, their contrast table and the switch of the showcase stay, so it can be switched on later. Only the switch on the product pages is left out.

**Two repairs of the dark theme.** Accepted by the owner, 2026-12-25. "Later than expected" turns light in dark, and sheets get a thin line where a shadow is not seen. Light does not change.

**The old kit is gone, and `kit.html` only leads to the system.** 2026-12-25, step 8. The pipeline keeps `kit.html` as a frozen page on the new stylesheet. Here the showcase of the system already shows all 50 components, and a frozen second one would go stale, so the address stays and forwards. `kit.css`, `shell.html`, `_kit.py` and the trial stylesheet are deleted; git keeps them.

**The screens stand on the system, with four small differences.** Accepted by the owner, 2026-12-25. The black part of the tape on a tile is at the right end, as in the registry; the breadcrumb of a document, the first line of a banner and the previous definition in a form look as they do everywhere else.

**Stage 08 is closed.** By the owner, 2026-12-25, with the audit accepted as recommended: ten rows to repair, two for later. One of the ten was wrong and was taken off. A page in colour now holds its header, `main` and footer side by side, and "Skip to content" is a new string of the interface.

## 2026-12-26, stage 09 Design System opened

**Three patterns, accepted by the owner:** the frame of a page, a heading with a way back, a page with a side list. Each already stood on three screens or more of the grey product. Their rules moved out of the components, so nothing is written twice. The third replaced two copies of one grid. *Waiting for a third screen:* the page of a list, the page of a form, a dialog over its page, a refusal beside its control, questions under a heading. *Rejected:* facts with a note under them, because there is no layout to take out.

**Eleven rules of use, accepted by the owner.** They say what never happens on a screen. The table in `design/kit/docs/architecture.md` is the only author, and the pages of the components repeat it by script.

**Sign-in while loading will show its message above the field,** by rule 8, when stage 12 colours it. The wireframe stays frozen.

**The People screen, 5.1, tests the system.** Chosen by the owner, 2026-12-26. Its four grey pages were dressed in what the system already has, with no new style. What was missing went into the backlog and was not drawn by hand. The screen stays after the MVP: only its colour came early.

**Six of its twelve gaps are closed before the audit.** Accepted by the owner, 2026-12-26. New: the Members table, the 51st component. The rest is words, states and one dialog, and waits for stage 12.

**Three rules of use are wider, after their first new screen.** Accepted by the owner, 2026-12-26. Rule 6 lets a section without a page stand in the path. Rule 7 asks for a reason beside every blocked control, not only a button. Rule 8 asks for room between a refusal and its control.

**"Remove" is an ordinary button on the page and red in the question that follows.** Decided by the owner, 2026-12-26. Red still deletes and does nothing else.

### The full audit of stages 01 to 09, 2026-12-26

Asked for by the owner before stage 10. Three rounds, the report is `docs/audit-2026-12-26-full.html`. The owner accepted every recommendation.

- **A number is never cut.** The size steps down by the count of characters. Every sample said 18,432, so nobody had seen that `$412,900` lost its last digit.
- **The reason of a waiting button stands in its row,** and on a phone sticks to the bottom with it. No new words.
- **A strip that says "saved" is white.** Black is for what needs attention.
- **"Data as of" in the source section while there is a number,** "Last successful run" only when there is none.
- **"If you save, cards already sent will show that this definition changed."** The old words read as already done. This banner is not counted by rule 9.
- **The zone of the sample is ET,** because the market is the United States.
- **The anonymous counter counts three things:** opens of a card, opens by the state shown, openings of the source section. Nothing about the reader. Node 7.
- **Every row of the registry still opens one card.** Postponed to stage 12, which writes the definitions.
- **`wireframes/` was opened for notes only:** the table of states in the overview, one note on the product page, one count of flow 4. No screen changed, and the folder is frozen again.

### Stage 09 closed, 2026-12-26

**Taken:** three patterns, page frame, heading with a way back, page with a side list. Each stood on three screens or more. **Not taken:** five compositions that stand on two screens or fewer; they stay markup until the third, listed on `design/kit/patterns.html`.

**No third level of tokens.** Two levels answered every question of the stage.

**A guide is tested by following it.** Codex compared the guide for a new screen with the code and called it true. A reader who followed it met two stops and three silent traps. This is now a rule in `CLAUDE.md`.

### The second full audit of stages 01 to 09, 2026-12-26

Asked for by the owner after the first one. Three rounds, the report is `docs/audit-2026-12-26-second.html`. The owner accepted every recommendation.

- **The time of the data comes from the query.** A query returns one value and may return the time of its data. Without it the card says only when it was queried and promises no age. *Why:* the documents described two origins, and by one of them the age was always near zero, so old data looked fresh.
- **A link older than the previous definition says so.** Only one previous definition is kept, so the card says that the definition changed more than once, shows the current one and never writes "The text is the same".
- **The privacy policy names the whole counter:** how often a metric is opened, the state it showed, how often its source was opened, without who opened it.
- **"Definition changed" stays in the registry for 30 days.** A list has no link to compare with, so it needs a term. The number is ours and untested.
- **In the MVP we create the first workspace on request.** Self-serve sign-up stays outside it. The words of the button change at stage 12.
- **Two messages are allowed while a source is edited,** as with a metric: the consequence of saving and the answer of the test. Rule 9.
- **The source section stands under the card at every width.** The place beside it is given up: the section belongs to the claim above it.
- **The width of the card is the ceiling of its number.** The size used to follow the window, so `$18,432` was cut on a desktop and 18,432 at browser text of 125%. *Price:* the ordinary number is 229px on a desktop instead of 240. A number of 13 characters or more has a class of its own and never breaks in two.
- **The scripts stop on what they used to pass over:** a file nobody imports, a token nobody defined, a raw colour in a component, a role with no limit, a component that is found on no page.
- **Shortened:** `CLAUDE.md`, the token audit, the inventory and the lists of settled matters in the documents of the architecture and the wireframes. Deleted: the draft `DESIGN-artifacts.md` and 66 pictures nothing linked to. Git keeps them at `0fd5667`. `wireframes/` was opened for the texts of its documents only and is frozen again.
- **A row of a source says "Last successful run".** "As of" now means the time of the data, and a source has none of its own. Drawn at stage 12.
- **An address whose company is not in Plumb is sent to support@plumb.app,** not to a colleague: in the MVP we add the domain. Drawn at stage 12.

### The third full audit of stages 01 to 09, 2026-12-27

Asked for by the owner. Three rounds, the report is `docs/audit-2026-12-27.html`. The owner accepted every recommendation.

- **An empty answer is not a successful run.** "Last successful run" is the last run that returned a value. *Why:* one page said "Last successful run 2:05 PM" beside an empty answer of 2:25 PM.
- **"Expected hourly" stays on a card with no value.** Only a value with no time of its data loses it: there is no age to measure.
- **A row of the registry says when a query returned nothing,** with "Queried at". Without it an empty metric looked healthy.
- **"Later than expected" in the registry is judged at the last query,** and "Queried at" stands beside it. *Why:* the registry asks the source nothing, so a card nobody opened would look late with fresh data.
- **The analyst reads "Definition changed August 3" on the card too,** for the same 30 days as in the registry. It is a date, not the state, and shows no previous text. Drawn at stage 12.
- **The banner of an edit makes one promise:** "If you save, cards already sent will show that this definition changed." The second sentence was not true of a link older than the previous definition. Three sentences of the documentation page changed for the same reason.
- **The hint of the definition stands under the new definition,** not under the previous one. The grey page keeps the old order: the move is in `edits()`.
- **The page sends one anonymous signal when the source section opens,** and the counts are kept by day, opens split by the author's session. Nothing about the reader is stored.
- **A form goes stale after a return too.** The browser puts the typed text back, so Save compares the fields with what was run. While Save waits, Run or Test is the main button.
- **The scripts stop at a line of `tokens.css` they cannot read,** a component or a pattern without a page, and a colour written as a word. The number of the rules of use is no longer written in the code.
- **Shortened:** the census, the inventory, `DESIGN.md` and `voice.md` lost lists that live elsewhere. Git keeps them at `2c84142`.

### Stage 10, Responsive, 2026-12-27

The owner asked for the stage to run without stops between its steps, so the decisions below were made by Claude. **The owner accepted them on 2026-12-28.** The whole reasoning is in `design/kit/docs/responsive.md`.

- **Two points, `--bp-row-sticks` 360px and `--bp-shell-wide` 700px, both in `rem`.** *Rejected:* 520 and 620px, which fluid values replaced, and one point only: at 320px the row of a form covered the field in focus.
- **The navigation keeps its form, branch C.** Two places fit one line everywhere, so a bar at the bottom and a menu behind a button were not needed. The header now stays when the page is scrolled, as node 0.1 asked.
- **No list with a card beside it.** The card is a page with an address, and numbers side by side are the first step to a dashboard.
- **A form with nothing beside it is one column of 928px,** in line with its heading, not a sheet of 1200px with empty room. *Why:* node 4.4 says "single column, capped".
- **The registry becomes a table at 760px, not at 700, and the product page gets two columns at 1000px, not at 900.** Between the two its words broke in two and three lines.
- **Both actions of a card are of full width at every width,** by rule 2 of the rules of use.
- **At 360px three things changed on purpose:** rows of the registry are 16px shorter, the yellow band of a form is 16px lower and its drawing shows the time again, and Delete is out of the row of Save.
- **Two width variants of a button are gone, three stay** without the name of a device.
- **A deletion stands under the sheet of its form, for a metric as for a source.** The owner, 2026-12-28. *Why:* it is not a step of the form, and beside Save it is pressed by mistake. This replaces "On a phone Delete stays in the row with Save" of stage 07. The refusal keeps its place in both cases: above the button under a form, below the row on People.

### After stage 10, 2026-12-28

**The list of a select is drawn by the system, on every form.** The owner, on seeing the blue list of macOS. It is css on a real `<select>` (`appearance:base-select`), so the words, the keyboard and the form stay those of the browser. *Rejected:* a list built in script, which has to rebuild the keyboard, the screen reader and the form by hand. *Price:* a browser without this css, Firefox today, shows its own list.

### The fourth full audit, 2026-12-28

Asked for by the owner after stage 10. The report, in Russian: `docs/audit-2026-12-28.html`. 28 findings, none harmful. The owner accepted every recommendation.

- **A select may hold two choices in a row of a table and in a form of one line.** *Why:* two radios double the height of a row. Everywhere else two or three choices are radios.
- **The drawing over a form is true or it is dashed.** Any change of what a test used takes the solid line away, on a saved source too, and the name on it follows the choice after a return.
- **A long number in that drawing gets smaller by its length,** with the same classes as on the card. *Rejected:* to cut it or break it, either reads as another number.
- **A heading grows less than the text around it on a phone at 200%.** *Why:* a word broken in the middle is worse than a smaller heading. It is the one exception to a size with a part in `rem`.
- **The scripts stop at more:** any `style` and any stylesheet past the system, any question to the window but the points, a label without a class, a deletion inside a form, a sample whose component has no container, a page of a component without its six sections.
- **The net under all movement in `base.css` stays until stage 11,** which lifts it for its audit and puts it back.

### Stage 11, Animation, 2026-12-28

The owner looked at every step. The reasoning is in `design/kit/docs/motion.md`.

- **Three speeds, 150, 200 and 300ms.** *Why:* an answer slower than about 150ms is not an answer; 200ms was the only number the product had; a large thing at 200ms reads as a blink. *Rejected:* 200ms for everything, and 1, 1.4 and 1.8s for three repeats, which now share 1.4s.
- **The colour of a control under the pointer still changes softly.** An exception to `transform` and `opacity` only.
- **The product page has a show with GSAP:** the plumb bob swings, headings come line by line, the tape is pulled out, the slips are put down. The owner asked for it. It is on that page only, from our own folder, and the page is whole without it. *Not taken:* a number that counts up, because for a moment it is a wrong number.
- **The tape of a number that loads is grey and empty, with a mark that looks for its place.** *Why:* yellow with a black part said an age nobody knew.
- **Good and bad news move alike.** *Why:* a different movement would be a verdict.
- **No movement between pages, and none when the layout changes at a point.** *Rejected:* `@view-transition`, which passes every page into the next one, also where nothing is linked.
- **The net in `base.css` that stopped all movement is gone.** *Why:* it hid components that do not obey by themselves. The tokens do the work and `design/_system.py` stops the build at a literal. This replaces "puts it back" of the fourth audit.
- **No references for the character.** The free limit of MotionSites was used up, and the leader of the benchmark has no movement in its menu. The character comes from `voice.md`.
- **Not done now:** a toast that goes away by itself. It needs a state first, stage 12.
- **For stage 12: the button on Pricing says "Ask for a workspace"** instead of "Sign in to start a workspace". *Why:* in the MVP Plumb creates the first workspace on request. `microcopy.md` changes when the screen is built.
- **Before stage 12 come five short interviews,** `research/docs/interview.md`. *Why:* the owner has no way to analysts, so the two-week test of the riskiest assumption waits, and the look is still cheap to change. The interviews show whether the card is understood and whether people check numbers at all. They do not close the assumption.
- **For stage 12: with no time from the query the source section has no rows "Data as of" and "Expected update".** "Queried at" stays, the rule the card already follows.
- **For stage 12: the names of the columns over an empty Sources list are kept as the registry keeps them,** in a quiet line that is seen on a narrow page. The frozen page stays as it is.

### Fifth full audit, stages 01 to 11, 2026-12-28

The report, in Russian: `docs/audit-2026-12-28-second.html`, 24 findings. The owner took every recommendation.

- **The two cards of the interview tell one story.** The first counts users since June 9, the second counts accounts since August 3 and shows another number. *Why:* the first card already had the new definition, so the honest answer "nothing changed" would have been counted as not understood. The story lives in the kit only, `research/_interview.py`; no screen of the product changed. The metric is called "Weekly active customers" there, because the real name says what is counted.
- **"Ask for a workspace" leads to Support and contact, 6.7.** *Rejected:* sign-in, a closed door for somebody new.
- **A toast in the flow of the page has no dismiss control.** It covers nothing and goes with the next page. Node 0.3 follows the screens. *Rejected:* a button on every toast.
- **In the prototype a run and a test go on to their good answer after 2 seconds,** when a person started them on the form. Opened from the side list they stand still. The error stays in the list. The code is in the panel, `design/_nav.js`, not in the product.
- **The show of the product page keeps its entrance.** Its price for LCP is written in node 6.1.
- **The script guards less motion for real.** Before this audit it was silent when the whole block was deleted, while two documents said that it would stop.
- **Postponed:** the description of the stack in `CLAUDE.md` moves into the handoff, stage 13.

### Sixth full audit, stages 01 to 11, 2026-12-29

The report, in Russian: `docs/audit-2026-12-29.html`, 31 findings. The owner took every recommendation.

- **The interview asks for two permissions: to record, the screen included, and to publish short quotes without a name or a company.** *Why:* this repository is public, and the person heard only "I will delete the recording". After a "no" there are notes by hand, or only counts.
- **Repeating the title does not count as understanding what is counted.** The answer has to name users or people who came in. *Why:* the title is on the page, so reading it aloud proves nothing.
- **"Checked" is an action with the last real number:** opened the source, compared, asked. *Rejected:* any story from any time, which almost everybody has.
- **The cards are frozen by a rule and not by a copy.** Nothing in `design/system/` and `design/_ctx.js` is pushed from the first talk to the fifth. *Rejected:* copying the styles into the kit, a second system to keep, while stage 12 waits for the interviews anyway.
- **Under "Ask for a workspace" only the link to the Privacy policy stays.** *Why:* nobody signs in there, so there is nothing to agree to.
- **"Request the document" answers that we will write; "Update seats" waits for the price.** Both are rows of the backlog for stage 12.
- **The guards got their two holes about less motion closed and stopped refusing correct code.** Rare ways around them stay open. *Why:* one person edits the system, and the project has no such mistake.
- **Stage 12 colours all eleven grey screens,** Cookie notice and Maintenance included, and closes or moves the rows of the backlog marked "Stage 12". Confirmed by the owner the same day.
- **The words of the request for a workspace and the answers after the two forms are accepted** as they stand in `voice/docs/microcopy.md`. They get their screens at stage 12.
- **A new toast takes the place of the old one.** *Why:* rule of use 9, one message at a time.
- **A number on a slip has the width of its slip as a ceiling,** as the number on the card has had since the second audit.

### Seventh full audit, stages 01 to 11, 2026-12-29

The report, in Russian: `docs/audit-2026-12-29-second.html`, 28 findings. The owner took every recommendation.

- **On the second card of the interview, reading the heading aloud does not count.** The person says what is counted now, or compares users with accounts. *Why:* the heading already holds the answer, as the title did on the first card.
- **The card names the person who saved the change, and the model keeps that name.** Privacy and Trust and security say so, and the form warns: "Your name and the date will appear on them." *Why:* the card promised who changed the definition, and only the owner was stored, who may be somebody else. *Rejected:* a card with the date and the owner only.
- **`wireframes/` opens at the start of stage 12 for new grey pages of the undrawn states and three outdated lines of `screens.md`.** The old screens stay as they are. *Rejected:* a second source in `design/`, because then the build has nothing to compare with.
- **The words for five states and two messages are accepted,** `voice/docs/microcopy.md`, ten rows. They get their screens at stage 12.
- **Scripts count what can be counted:** rules of use 1 to 5 and 9 to 11, a row without its tape, a look given through a container, sizes past the tokens, red outside a deletion, a lost `noindex`. Rules 6 to 8 stay with the eye.
- **In a window lower than 740px the number is smaller,** `--cap-value`, so the owner line stays on the first screen at 1366 by 650. *Rejected:* an accepted exception.
- **Assumptions of the audit, not checked:** a loading card becomes "Source is down" after 30 seconds; with fewer than five talks nothing is decided.

### Plan of stage 12, 2026-12-29

The plan, in Russian: `docs/plan-stage-12.html`. 17 grey pages, about 38 new ones, nine batches. The owner took every recommendation. The stage itself has not begun.

- **The stage begins after the fifth interview.** *Why:* new parts change `design/system/`, and the cards of the interviews read it live. Until then only words are written.
- **The new states of the card are the last batch,** because the interviews may change the card.
- **One session builds the screens, one batch after another; helpers only check.** *Why:* `design/_build.py` makes every coloured page, so two builders would write one file.
- **The missing words and the eleven definitions are accepted,** `voice/docs/microcopy.md`, the same day.
- **A person who owns metrics can be removed.** The question says how many metrics they own, and the cards keep their name until an Admin chooses another owner. *Why:* a card without a name breaks principle 5, and a blocked removal keeps somebody who left the company in the workspace.
- **One page of the card takes the metric from its address,** so every row of the registry opens its own card. *Rejected:* eleven more pages.
- **A running test and a running query can be stopped.** The person returns to the form with what they typed.
- **No toast goes away by itself in the MVP.** It stays until the next page, so everybody has time to read it.
- **Postgres gets its form only.** Its test and its errors follow Snowflake.
- **The look of sign-in is decided on a picture** at the start of batch 2.
- **The answer after "Update seats" leaves stage 12.** It waits for the price of a seat, question 9 in `research/docs/research.md`. A rough analysis, with nothing decided in it: `docs/analysis-update-seats.html`.

### Stage 12 opened without the interviews, 2026-12-29

- **The five interviews are not held and stage 12 begins now.** The owner cannot do research of this kind. This replaces "The stage begins after the fifth interview" above. *Price:* the look and the words of the card go on unread by anybody outside the project, and a later talk may ask for repairs on more pages. *Kept:* the interview kit, and the card as the last batch.
- **The case "nothing found" is a page of its own,** `metric-registry-search-none.html`, grey and in colour. *Why:* the frozen page held two renderings with two live main buttons, against rule of use 1, and in colour every state is a page.
- **Signing in is a yellow page with a plumb bob,** variant C of three. The three are kept in `docs/sign-in-2026-12-29.html`. *Rejected:* a band with a white sheet, quiet as the forms inside; the yellow page alone, a colour without an idea. *Price:* on a phone the heading takes three lines. The string is ink, because orange marks a changed definition only.
- **"Terms of service" on sign-in is a link.** *Why:* a person agrees to them there.
- **"Request a document" on Trust and security is an ordinary button,** not a filled one as on the grey page. *Why:* node 6.2 says that the page has no primary action, the act is reading. Accepted by the owner, 2026-12-29.
- **Pricing carries a drawing of seats and readers:** a few filled circles and many outlined ones. *Why:* the page stood on type alone, and the model is easier to see than to read. The circles are not a count. Accepted by the owner, 2026-12-29.
- **The addresses on Support are links that open an email.** *Why:* the page exists to reach a person. The email and the message are required. Accepted by the owner, 2026-12-29.
- **"Ask for a workspace" opens the ordinary form of Support until batch 8** draws the form with the field "Company".
- **Batch 5 has twelve pages, not nine.** Postgres has its form only, as decided above. *Why more:* BigQuery needs its own stop and its own good answer, and a deletion needs a source that no metric reads from. Accepted by the owner, 2026-12-29.
- **"Stop the test" takes the place of "Test the connection" while the test runs.** *Rejected:* a third button in the row, which on a phone holds two. Accepted by the owner, 2026-12-29.
- **No field is marked when the host was not reached or the database is not visible.** *Why:* the fix is in their network or in a grant, node 3.4, and a mark would send somebody to retype a correct key. Accepted by the owner, 2026-12-29.
- **The choice of a source changes its fields in place** and keeps the name and the cadence. **Tab reaches a blocked "Save"** on both forms, so its reason is heard.
- **Batch 6 has four pages, not five.** The two new states of a row stand on one page with all the others, "Every state of a row". Accepted by the owner.
- **A row with no time of its data has a yellow tape without marks.** *Why:* the value is there, so the ground is yellow; no age is known, so nothing is measured. *Rejected:* no tape, because a row without one looks like a mistake. Accepted by the owner.
- **When the metrics did not load there is no count and no list,** and the search is blocked with the reason. Accepted by the owner.
- **"Define the first one" in the empty registry is a link** and not a second button. *Why:* the sheet had no way forward, and rule of use 1 allows one main button. Accepted by the owner.
- **The prototype has twelve cards on the pages of one.** `design/_metrics.js` takes the metric from the address, through the card, its source section, its dialog, its form, saving and deletion. The search answers what is typed. The names of the tables are illustrative.
- **Batch 7 has five pages:** the query was stopped, more than one value, nothing returned, only the query changed, only the source changed. Accepted by the owner.
- **The banner of an edited metric names what changed while the person types.** Only the query, only the source, or "this definition" when the text or more than one of the three changed. *Why:* a changed query or source is a changed definition, so the last sentence is true of any mix and needs no new words. Accepted by the owner.
- **When the source answered and there is no value, the slot of the drawing is a dashed outline with the time of the query.** *Why:* the line is whole, because the source is not down. The same look for nothing and for more than one value; the words tell them apart. Accepted by the owner.
- **Both sources of the workspace stand in the field Source,** so the choice can be tried in the prototype.
- **Batch 8 has eleven pages:** three of signing in, five of people, two of support, one of trust and security. Accepted by the owner.
- **The four errors of an invitation stand on one page.** One place under the field, and the words follow what was typed. *Rejected:* four pages that differ in one line. Accepted by the owner.
- **A role changes at once, with no question,** and the answer stands over the table. *Why:* it can be changed back in the same place; a removal cannot, so it asks. Accepted by the owner.
- **"An invitation holds a seat" and the count stand under "Send invitation"** and left the block Seats. *Why:* node 5.1 wants the count at the moment of adding, and the sentence would stand twice. Accepted by the owner.
- **A person who removes themselves is signed out.** Accepted by the owner.
- **The people of the prototype travel in the address,** `design/_people.js`. It replaces the context `freed`. An address of a domain other than northwind.com leads to "no workspace for this address".
- **The messages "an action failed" and "you are offline" move to batch 9,** because the second one also concerns a reader with a card open.
- **Batch 9 has eleven pages:** eight cards, the source section with no time of the data, and two messages on the form of a metric. Accepted by the owner.
- **A card with no time of its data has a yellow tape with the time of the query and no marks,** as its row in the registry. *Why:* the value is there and no age is known. Accepted by the owner.
- **A changed source is named in the orange strip, now and before,** in two lines. *Rejected:* a grey sheet as for a previous definition, because the text of the definition did not change. Accepted by the owner.
- **"Definition changed August 3" stands under the definition of the analyst's card** with the orange mark of the registry. Accepted by the owner.
- **Trouble in a toast is black, news is white.** "You are offline" over a card is white, because the number on the page stays true, and it goes when the connection is back. Accepted by the owner.
- **The section and the dialog over the new cards take the card by its address,** `?card=`, `design/_metrics.js`. *Rejected:* twelve more pages that differ in their card only.

## Closing stage 12, 2026-12-29

The owner chose from a table before any repair: `docs/audit-stage-12.html`, in Russian. Seven findings, all repaired as advised.

- **The source section no longer repeats the definition and its owner.** *Why:* a number is always queried with the current definition, and the card says it right above; the row took 178 of 753px on a phone. *Exception:* on a bare address the row says that the link does not carry its date, which the card does not say, so it stays there.
- **The length of a number is counted by a script,** `design/system/scripts/value-length.js`. *Rejected:* a class written by a person, because no person stands between a query and a card.
- **The time printed on the tape stops growing at 9% of the card.** *Why:* at text of 200% it was cut, and the same time stands in words above it, which grow in full.
- **Three sizes of a heading inside a sheet stay, with a rule,** `architecture.md`, "Headings inside a sheet". *Rejected:* one size, because a dialog and a note are not of one rank.
- **`.bullets` is taken off.** Nobody wore it.
- **One session built the stage, not a helper for each screen.** *Why:* `design/_build.py` writes every coloured page, so twenty helpers would edit one file. A helper tested the guide after batch 1.
- **The grey folder is frozen again.** It got 44 new pages at this stage, and no old page was changed.

## Eighth full audit, before stage 13, 2026-12-30

The report, in Russian: `docs/audit-2026-12-30.html`, 43 findings. The owner accepted every recommendation before any repair.

- **A seat is taken by a person who has access or an invitation.** A name on a metric takes none. *Why:* the pricing page counted an owner of a metric, and the People page freed the seat of a removed owner. *Rejected:* a seat for a name, because somebody who has left would go on being paid for.
- **Two roles, two sets of rights.** An Analyst defines, edits and deletes metrics and chooses another owner. An Admin does all of that and also manages people and seats. The table is in node 5.1. **An Analyst manages sources too.** *Why:* nodes 3.1 and 3.2 and the pricing page already give it to the analyst. *Rejected:* the Admin only, accepted first and taken back the same day: an Analyst would need a page of Sources without the right to edit, which nobody has drawn.
- **Two more states get a page, and the grey folder was opened for them:** the source did not answer a run (4.4), and the field for a new key after "Replace" (3.2). It is frozen again.
- **"The number above uses the new definition." is left out where the card also says "Later than expected", and where it names both sources.** *Why:* the owner has to stand on the first screen. The second case is an addition: "Now" says the same there.
- **Exceptions to the owner on the first screen, measured in Chrome and WebKit.** At 360x740, 390x844 and 1280x800 every card fits. In a low window two cards on a phone of 390x664 (overdue and changed by 27px, source changed by 2px) and two at 1366x650 (overdue and changed by 35px, the analyst's changed card by 9px) need a short scroll. *Rejected:* a smaller number or a shorter tape for these cases only.
- **The trust page says "The counts name nobody and are never shown in the product."** *Why:* it promised one counter and there are three.
- **An invitation is always answered,** the fifth one too, and a canceled one says so.
- **"Where do I find this?" returns at stage 13,** after the answer is written on the documentation page.
- **The interviews come before the release,** not before stage 12. The thresholds stay.

## Ninth full audit, 2026-12-30

The report, in Russian: `docs/audit-2026-12-30-second.html`, 40 findings. The owner accepted every recommendation before any repair.

- **The pricing page says "You pay for each person in your workspace. Reading a number is free."** *Why:* it charged "each person who writes definitions", and a seat is a person with access or an invitation. The same unit now stands in `research/docs/aarrr.md`.
- **An Analyst has no way into People and Plan and seats.** The menu does not name them and a direct link opens the registry. *Rejected:* a page to read without the right to change, which nobody has drawn.
- **The privacy and trust pages name two more things we keep:** the email of people who are invited and what is sent in a form. A lawyer has not read the text.
- **A new owner is not a changed definition.** The number is the same, so sent links are not marked and "Defined on" keeps its date. Who changed the owner and when is stored.
- **A source that answers with an error has its own words and the look of "Source is down".** One new page, `number-card-query-error.html`. *Why:* "Source is down" would blame a source that answered. *Rejected:* a fourth state. The grey folder was opened for this page and three lines of `screens.md`, and is frozen again.
- **The handoff covers the whole product, and its first line is the test with cards made by hand.** *Why:* the riskiest assumption is still untested.
- **Several sources are allowed, one is enough to start.** The prototype always had two.
- **In the prototype one place says which source a metric reads from,** `design/_metrics.js`: `now=` is the saved one, `to=` the one a form asks, `edited=` a change of today. *Why:* four scenarios broke because each script decided it for itself.
- **A repair is tested on the paths beside it.** *Why:* most of the forty stood next to a repair of the eighth audit that worked on its own path only.

## Tenth full audit, 2026-12-31

The report, in Russian: `docs/audit-2026-12-31.html`, 33 findings. The owner accepted every recommendation before any repair.

- **The analyst of the company asks the question that decides the first test,** one sentence after the meeting. *Why:* the answer came from an interview, and the owner cannot hold one. *Price:* the reader answers a colleague, not us. Finding three companies is the first task.
- **The cards made by hand never stand in this repository.** *Why:* it is public and they carry numbers of customers.
- **A refused sign-in is "answered with an error", never "Source is down".** *Why:* the source answered. BigQuery, the source that is down in the example, now fails its test because it could not be reached.
- **A source that is repaired and saved stops being down.** The list answers, and the row says when it last ran. *Rejected:* "just now", because no metric has asked it yet.
- **The consequence banner appears when the definition, the query or the source changes.** A new owner, name or contact marks no sent link. *Why:* it promised a mark that never came.
- **An admin who gives up their own rights is asked first,** then goes to the registry. The button is not red: nothing is deleted.
- **Enter opens the card when one metric matches. The key `/` is dropped.** *Why:* a shortcut of one character gets in the way of control by voice.
- **The privacy and trust pages also name who changed an owner and when, and the role of a person.** A lawyer has not read the text.
- **"Owner" and "defined" replace "declared" in the rules,** as D2 of `voice.md` has said since stage 05. The metric holds its owner of now, a version holds the owner of its day.
- **Snowflake gets no fields for a warehouse, a role and a schema.** The user there has defaults, and the form says so. *Rejected:* nine fields.
- **"Table or view" is an optional field.** *Rejected:* reading it out of the query, which may name several.
- **The first release adds a second person by hand, after an email.** *Why:* People is not in the MVP.
- **The grey folder stayed frozen.** One name in the panel is changed in `design/_hub.py` instead.
