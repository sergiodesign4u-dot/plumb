# Plumb

**Slug:** `plumb`

**Project boundary:** languages 1 (English); brand or design system: none; screens approximately 15 to 30. All three answers sit inside what this pipeline is built for, so no fork is taken. Read by stage 03a step 2 (languages), stage 06 step 2 (brand), stage 07 entry gate (volume). Answered once at stage 01, never asked again.

## How this file works

This is the rules file. It loads in full in every session, so it has a budget: 200 lines. What must hold next time goes here, nothing else.

Statuses do not go here, they already have two owners: the table in `README.md` and `done:true` in `_nav.js`. History does not go here either, it lives in `docs/decisions.md`. That path stays in backticks on purpose: an @ path means import, an imported file loads every session, and a decision log that loads every session is no longer a separate log.

## Product overview

Plumb is a metric trust tool for B2B teams. It keeps the canonical definition of every metric in one place and shows, right next to the number, where that number came from, how fresh it is and what changed since it was last read.

The difference from BI and analytics tools: Plumb is not built to visualise data, it is built to make a number defensible. It stores definitions, owners and connection settings, never the customer's data rows.

**Goal.** Remove the daily friction of reconciliation, when two people arrive at a meeting with different numbers for the same thing and spend half an hour working out whose number is right. The side effect matters more in money: decisions stop being made on a number nobody owns.

## Platform

**Responsive web, mobile-first.** Mobile priority, desktop is full and carries the analyst's dense work (metric registry, definition text and owner). Mobile is the read and verify path, and it leads in layout order. The lineage tree is no longer named here: CJM cut it as an orphan, and this line still listed it.

## People

Two behavioural groups, and the data does not give a third. Full detail with sources and markers in `research/docs/personas.md` and `research/docs/jtbd.md`, both with pages under `research/`.

**Primary: the reader who is about to be quoted.** PM, marketer or finance, 25 to 45, non-technical, unpaid. Arrives from exposure rather than curiosity: a deck, a meeting, a decision with their name on it. That trigger is a hypothesis taken from the brief, not an observation, and it stays one until somebody is interviewed.

**What the primary mark does, and it is operative rather than descriptive.** A conflict of decisions is resolved in the reader's favour: they carry the higher risk and have fewer levers, since they cannot change the definition, cannot see the pipeline and often cannot log in. The analyst's registry has to be good; it does not get to decide the shape of the card. The price is named: the interface is built around the person who never pays.

**Secondary: the data lead who is asked.** 28 to 40, data team of 1 to 5 in a company of 50 to 300, arrives on an inbound "why is this number different". Their scenarios must work; the interface is not built around them.

**Not a persona: the head of data or COO.** Buyer, deliberately without a product surface, otherwise three personas compete for 15 to 30 screens. Still imposes SOC 2, SSO and the trust surface in the IA.

**Main job.** When I have to put a number in front of other people, I want to know how far it can be trusted, so that I am not defending something I cannot back up. The market evidences the **gap**, not the hiring: that a reader will actually do this is the riskiest assumption.

**MVP core: two jobs, not three, and padding was refused.** (1) the main job above; (2) when a number does not match what I expected, I want to find out who is answerable for it, so that I can ask a specific person rather than guess who to ask. A conditional third, whether a saved number is ever revisited, is a hypothesis: if it falls, the retention mechanic falls with it.

## MVP scope

Narrowed at stage 02 from the rough scope of stage 01 to the two core jobs above, using the matrix in `research/docs/jtbd.md`. One list, not two.

**The core, what we have to win on:** the number card carrying provenance; three named states ("as of", "source is down", "definition changed after this was saved"); attribution on the claim, who declared the definition and when; the card readable with no account at one permanent URL per metric.

**Necessary, but not the core:** one data source connection; metric registry with definition and owner; search and jump to a metric by name. These are here because the core cannot run without them, not because we win on them. The registry in particular is the one thing the market already closes.

**Refined at CJM, and this is the current version.** The full table with parents and success signals is the backlog in `research/docs/cjm-to-be.md`; three results come back here because they change what gets built. **The definition is visible on the card, the source opens on request**, since principle 3 makes the definition the main object and the first CJM draft had it collapsed. **Two capabilities were missing and are now in:** a definition snapshot, the version carried in a sent link, stamped when Send is pressed, without which the "definition changed" state has nothing to compare against, and sending a metric as a link in one action, without which the card never reaches anybody. **One was cut as an orphan:** the full lineage tree, which had a priority label and no parent.

**Build order, and 07 reads this.** The first test of the riskiest assumption needs six capabilities only: the card at a permanent URL, the value with its age and expected cadence, the named states, the visible definition with name and date, the source on request, and the link that sends it. No connection, registry, search or snapshot: the cards are made by hand. Everything else is the product that follows if the risk clears.

**Out:** building dashboards; SQL editor; row-level permissions; notification routing; comments and discussion; version history deeper than the previous definition. Cut logic: everything outside the line is either a separate large product (dashboards, SQL) or only makes sense once trust already works (discussion, permissions).

**Two growth mechanics carry no job underneath them** and are named so they cannot claim screens on equal footing with work people do: a reader inviting another reader, **withdrawn 2026-12-24** because node 2.8 refuses invitations, and the public page rendering the real card component.

## Business model hypothesis

Seat-based, paid analysts, no cap on metric count. **Readers never pay, decided by the owner on 2026-12-24**, and the pricing and plan pages say so. *Forbids:* a reader fee, a view limit or a reader seat at any later stage.

Reason: the value of Plumb grows the more people see a number with its provenance. Charging per reader kills the product's own growth mechanism, and charging per connected metric penalises filling the registry, which activation depends on.

What analysts pay is still a hypothesis, and the research says why it has to stay one: this market has no reader-pricing norm to inherit. Secoda gives unlimited viewers on every tier, Cube charges $20 per viewer per month, Looker makes Viewer a separate license type, PowerMetrics caps metrics at 50 and 200. So free readers are our decision to defend, and charging by seat rather than by metric stays open until question 2 in `research/docs/research.md` is answered.

## Geo and compliance

**Market:** United States, B2B companies of 50 to 300 people. Product in English.

**Metadata only.** No copy of customer data rows. The number is pulled from the source at read time. This keeps the compliance surface on our own infrastructure rather than on someone else's rows, and it becomes a sales argument rather than an excuse. Honest cost: without a copy we cannot show what a value was a month ago unless the source itself provides it, which is consistent with deep version history already being out of MVP.

**SOC 2 Type II** is the real purchasing gate in US B2B at this company size. Named as a later goal, not MVP, but it needs a trust surface in the IA. GDPR becomes a separate decision when the first EU customer appears. CCPA barely applies to B2B metadata. HIPAA out of scope.

## Design principles

A principle is useful only when it forbids something. Each of these carries what it forbids.

1. **A number is never shown bare.** Freshness and source state sit beside the value where it is read, not one click away. *Forbids:* a large figure with no timestamp, freshness pushed into a footer or a tooltip.
2. **Doubt is a state, not an error, and not an incident.** "Source is down", "definition changed", "data is stale" get full informational treatment with their own look. Ours is an annotation on a number: no assignee, no severity, nothing to close. *Forbids:* hiding a broken number, replacing it with a dash and no explanation, one red style for every kind of doubt, an incident workflow around a number, any aggregate trust score or health percentage.
3. **The definition outweighs the visualisation.** The definition text is the main object on the screen, the chart illustrates it. *Forbids:* a screen that opens on a chart with the definition collapsed, any drift towards being another dashboard.
4. **Explanation in place, depth on request.** One line of provenance is visible immediately, the source of the number opens on action, one hop and no further. *Forbids:* a dependency tree as the opening state, a modal as the only route to the source.
5. **Every claim carries a name and a time.** Who declared the definition and when it last changed is always visible. *Forbids:* anonymous changes, "updated recently" instead of a date.

Principles 1 and 4 work as a pair and are what makes mobile-first survivable: the first demands the state be shown, the fourth stops it eating the screen.

## What the research fixed

Six decisions from the research stages that later stages read rather than re-derive. Single source of truth for the research is `research/docs/research.md`, with the level files beside it.

1. **Strategic dimension: trust without leaving the place of reading.** Can a person tell how far a number can be trusted, right where they read it, without going anywhere to find out. Grounds and scoring in `research/docs/benchmark.md`. Read by 04 step 4, 06 step 1, 07 step 6.
2. **Riskiest assumption: a business consumer will read the number in Plumb, before using it, instead of the figure they already have.** Value risk, not feasibility. Everything downstream pays off only if the reader arrives at the moment of acting. Test and kill condition in `research/docs/lean-ux-canvas.md`, block 8. Read by 02, CJM step 9, 07 step 6.
3. **Chosen UX pattern: evidence on the claim.** Trust information lives on the object being read and travels with it, one line immediately, depth on request. Rejected: catalog and search, lineage graph, dedicated doubt surface, conversational answer, each with grounds in `research/docs/ux-patterns.md`. Read by 03a step 2.
4. **Activation is the first time a metric card is opened outside the signed-in session of its author.** Opens are counted, people are not, and an open does not prove that the number was trusted. Connecting a source and writing a definition are setup, not activation. Funnel in `research/docs/aarrr.md`. Read by 03a step 4.
5. **The one account we have of a frictionless destination points against arrival, and we act on it as a bet.** One practitioner wrote that a dashboard with no login, embedded in the tool people already worked in, was entered one to two times per year (`research/docs/cjm-as-is.md`, S1; one comment, no method or sample, clinicians). It is not a measurement and nothing may cite it as one. *Forbids:* designing trust information as a place the reader is expected to travel to. What we build has to arrive with the number. Read by 03a, 04 and 07.
6. **Nobody knows what the reader feels, and no stage may assert it.** After two mining rounds the As-Is map carries barriers at four phases and **no measured emotion at any of them**; the one plotted point was withdrawn under critique. *Forbids:* an emotional claim about the reader anywhere downstream without an interview behind it, including in copy at 05 and in state design at 04. Designed target states are allowed and must say they are designed.

## Information architecture

Rules from stage 03a, not a retelling of the map. The map itself is `ia/docs/sitemap.md` and the routes are `ia/docs/flows.md`.

**Top level: five clusters by intent, thirteen screens, and the detail layer resolved them into 42 nodes, 32 of them MVP.** Read a number and judge it (card, source layer); hand it on (send); bring a metric under control (connect a source, define a metric, registry); sign in and be accountable (sign-in, workspace, plan); and a public surface of four pages that carry no job by construction.

**Main flow.** A link arrives, the card opens with no account, the value is queried at read time, and the definition, the states, the age and the attribution are all present on arrival. Depth opens on one action.

**Global navigation belongs to the analyst, and the reader has none.** Two items, Metrics and Sources, plus a jobless account corner. *Forbids:* giving the reader a header, a menu or a home. Their navigation is the card and the two actions on it.

**The reader reaches the main job at zero taps: arrival is the answer.** Depth costs one; the analyst is at two on a returning run and three on the first. *Forbids:* moving the definition, the states, the age or the attribution off the first screen at any later stage.

**The registry never appears in the reader's navigation.** A list with search is the rejected "catalog and search" pattern, and the moment it becomes the reader's entry point we have changed the chosen pattern without saying so.

**A changed query or source is a changed definition**, even when the text is the same, so sent cards say so. *Forbids:* a number that moves without a mark.

**A state gets no entity.** "As of", "source is down" and "definition changed" are computed and store nothing. **An overdue number says "Later than expected" beside its age**, and that is a variant of "as of", not a fourth state. *Forbids:* a state acquiring a list, a status, a queue or an assignee, which is exactly how this product would turn into an incident tool.

**The source section and the send dialog inherit the state of the card they open from**, and closing returns to that card. *Forbids:* showing a value beside a card that has none. One exception: the loading card, whose query may have finished by the time of the tap.

### The rules the detail layer runs on

**Stance: 360px is the base, and block priority is reasoned from the phone.** The platform line above already says mobile-first; this adds the number and the direction of reasoning. Desktop and mobile are one fully responsive layout, not two designs. *Forbids:* ordering blocks on a wide canvas and then hiding the surplus on a phone.

**Two layers of IA, and the second one is per page.** The global layer is stage 03a and is done. Every screen now gets its own specification: blocks, states, components, SEO. *Forbids:* a wireframe inventing structure that no node describes. A hole found later is repaired **upwards**, in the IA, not patched in the stage that found it.

**SEO is decided here, ahead of any drawing.** The structural layer, URL and slug, H1 and H2, breadcrumbs, schema, indexing and internal linking, belongs to the IA. The wireframe validates the layout only, and production supplies final copy and real query volumes. Every indexed page carries a complete block; private and transactional zones carry noindex and no schema.

**A navigational element renders only the targets that exist in the current scope**, and is designed to take the rest without changing shape. Found at the 03b audit, where the MVP footer pointed at three pages that were not in the MVP. *Forbids:* shipping a menu, a footer column or a rail whose links 404, and equally forbids dragging pages into the MVP to satisfy a menu.

**Canonical components are defined once and the node that defines them is named.** The number card is node 2.1, the listing is 4.1, the dialog is 2.8, the error page is 7.1, the document shell is 6.4, the settings shell is 5.1, and the state wording is 0.4. *Forbids:* a later stage restating any of them. Changing one means walking the list of copies recorded in its node.

**A repair is finished when the render agrees with its source, not when the source is right.** Every artefact in this repository is an md source plus an html render. The 03b closing step corrected the sources, announced the correction on a page that still carried the pre-audit counts and scope labels, and handed the next stage a map five nodes out of date. *Forbids:* closing a stage by reading the sources. The closing check reads what a person opens.

**Four things about the reader are architecture, not preference.** The card is readable at a permanent URL with no account; nothing that identifies a reader is stored, and the one anonymous counter is never rendered; the reader has no home, header or menu; and the definition, the states, the age and the attribution are all on the first screen.

## Wireframes

**`wireframes/` is grey and stays grey.** Structure and copy live there; colour arrives at stage 06 on COPIES of those screens in `design/`, never on the originals. *Forbids:* painting a wireframe, and editing a screen's structure in a colour copy instead of at its source.

**The reference screen, the contrast screen and the first flow are recorded at the top of `wireframes/docs/screens.md`**, and that path is what later stages read. *Forbids:* a second edition of any of the names anywhere else, including here.

## Voice

Rules in `voice/docs/voice.md`, every string in `voice/docs/microcopy.md`. Say what is known about a number and never give a verdict on it; put a name and a date on every claim; answer first, in words that need no knowledge of the stack; keep a "no" only where it is a promise. *Forbids:* "trusted", "verified" and their kind, and any new interface string written outside `microcopy.md`.

**`wireframes/` is frozen since stage 05 closed.** The owner opened it twice, on 2026-12-24 for the repair round after the audit and on 2026-12-26 for its notes only, and it is frozen again; opening it is their decision only. Later stages work on copies in `design/` and take the words from `microcopy.md`, including the states that have words and no screen yet.

## Concept

**The language is the tape: measuring tools, from the product name.** Attributes and the owner's taste are in `design/concept/docs/concept.md`, roles and origins in `DESIGN.md`, values and component classes only in `design/system/`. A new visual decision comes from an attribute or the owner's taste, never from a reference alone. *Forbids:* a value outside `tokens.css`, a component that reads a colour past a role, an inline style on a product copy, a page held by type alone.

**The tape measures age and never grades.** Under the card, yellow ground means the value is on the page and concrete means there is none, or none yet while the query runs. On every other page yellow is the brand band of the header and says nothing about a number. The string orange marks a changed definition only, with one exception the owner accepted: two drawings of the product page. The words always say the same. **Red deletes and does nothing else.** *Forbids:* using orange for errors or buttons, red for an error or a state, and a tape without its times in words.

**Colour copies are generated.** `python3 design/_build.py` rebuilds them from `wireframes/` with the classes of the system and must report no structural differences and no class without a rule. `python3 design/_system.py` rebuilds the showcase and stops when a pair of colours fails its contrast. `python3 design/_hub.py` rebuilds `design/overview.html` and the registry of the panel, after a new screen. *Forbids:* editing `design/*.html` or `design/kit/*.html` by hand, and a rule that restyles any component through its container: a variant is a named modifier.

**A new screen follows the steps in `design/kit/docs/architecture.md`, "A new screen in colour",** and is then checked against the eleven rules of use there, one by one.

**The system has two levels of tokens, not three,** a raw value and a role of colour, and a role lives in both themes or does not exist. The dark theme stays in the system and is not in the product for the MVP, the owner's decision of 2026-12-25. Rules: `design/kit/docs/architecture.md`.

## Adding to the system

**A new thing appears in `design/system/` first and on the screen second.** A component is five things: css, page, registry entry, row of the inventory with its level, `@import` in the group of its level. A composition on three grey screens becomes a pattern in `design/system/patterns/`; on two it stays markup. A rule of use needs a source. Steps for each: `design/kit/docs/architecture.md`, "Adding to the system". *Forbids:* a style that lives on a screen only, and a gap patched on the screen instead of written into `design/kit/docs/backlog.md`.

**A guide is tested by somebody who follows it on a copy, not by reading.** *Forbids:* calling a written procedure done because it agrees with the code.

**"Залишаємо" (we keep it), said about a visual edit, puts it into the system.** A value: `tokens.css` at its level with an origin comment, a role in both themes. A component: its file in `components/` and the words of its page. A composition: its file in `patterns/` and its page. Then sync `DESIGN.md`, sign the attribute in `concept.md` or change it and say so, run `_build.py`, `_system.py` and `_stand.py`, and check in the browser that the coloured screens followed.

## Tech stack hypothesis

**Front:** React and TypeScript, Next.js App Router. Reason: Plumb has a public part that needs SEO and server rendering (product page, docs, pricing) and an app behind login. One repo covers both.

**Styling: vanilla CSS, tokens plus cascade layers, no utility framework.** This line binds the design work, unlike the rest of this section. `design/system/` holds two token levels and one file per component. A utility framework in the hypothesis would mean either rewriting the system at stage 08 or carrying two parallel styling languages.

**Data:** Postgres for our own objects only (definitions with their queries, owners, connection settings, the previous definition). Customer rows are not stored. Queries go to the customer's source (Snowflake, BigQuery, Postgres) at read time through a query service. This follows from metadata only, so it is a requirement rather than a preference.

**Auth:** OIDC / SAML SSO through a provider (WorkOS or Auth0). US B2B asks about SSO in the first call, and hand-rolled auth costs more here than it looks.

**Hosting:** GitHub and GitHub Pages hold the repository and every HTML page this pipeline produces. Note the limit: GitHub Pages is static hosting, so it cannot run the product as described above (server rendering plus Postgres). Product runtime hosting stays open and gets decided when it is actually needed, not now.

**Not in the hypothesis:** a cache layer mirroring values (contradicts metadata only), microservices (premature at this customer size), GraphQL (one team, one surface, REST plus server actions are cheaper).
