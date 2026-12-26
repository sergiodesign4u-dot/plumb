# Voice

Stage 05. The rules this product speaks by, so that two people who never met write the same line. **On this stage only text changes, never markup.** The strings themselves live in `microcopy.md`; this file holds the rules they are written and rejected by.

**Where the voice comes from.** Three sources: the personas, the language of the market (`research/docs/research.md`, section 11, collected 2026-12-24) and the product context in `CLAUDE.md`. **The fourth source, an existing brand voice, does not exist:** there is no brand platform, no tone guide and no editorial policy, confirmed by the owner on 2026-12-24. This is the first voice, so there is nothing to reconcile it with.

**What this voice does not rest on, and the limit is real.** No reader has ever been interviewed. There is not one line of a business reader speaking about a number in this research (`personas.md`, P1, mood quote `[?]`). The rules below come from the reader's situation and from the market, not from how readers talk.

## The orientation

**A colleague who hands over a number together with its papers.** They say what it counts, where it came from, when, and who stands behind it. Then they stop. They do not sell the number, do not vouch for it and do not apologise for it.

Why this and not warmer or wittier: the reader is about to repeat this number in front of other people (`personas.md`, P1, context, `[?]` from the brief). Anything they cannot repeat out loud in that room is in the way.

---

## Principles

### Principle 1. A witness, not a judge

**Rule:** we state what happened and when, and never say whether the number is good.

**Example:** "Data as of 2:05 PM, 20 minutes ago. Expected hourly. Queried at 2:25 PM."

**Counter-example:** "This metric is healthy and trusted."

**Why:** the reader is expected to be repelled by a trust score that cannot be interrogated (`personas.md`, P1, choice triggers, `[?]`), and a verdict in words is the same score without the digits. It is also where the market is uniform: six of ten competitor homepages promise trust in the headline or the line under it, and dbt grades data Healthy, Caution, Degraded or Unknown (`research.md`, section 11). **They all say "trust this". We say what they would need to know to decide.**

### Principle 2. A person did it, on a day

**Rule:** every claim and every change names who and when, with the person as the one acting.

**Example:** "Dana Reyes changed this definition on August 3."

**Counter-example:** "This definition was recently updated by the data team."

**Why:** R1, "so that I can ask a specific person rather than guess who to ask" (`personas.md`, P1, jobs). A name appears in this market only when something is taken away: PowerMetrics shows who **removed** a certification (`research.md`, finding 2). Principle 5 in `CLAUDE.md` forbids "updated recently".

**Two limits.** We never guess a person's gender from a name: repeat the name or write "they". And we name a person, we do not promise they will answer: a contact appears only when the owner gave one, as "Questions: analytics@northwind.com" (owner's decision, 2026-12-24).

### Principle 3. The first words carry the answer, and nobody needs the stack to read it

**Rule:** say the answer first, in words that make sense to a person who has never seen the pipeline, and put the technical name after it, only where that person can act on it.

**Example:** on the card, "Source is down. Last successful run: 2:05 PM yesterday." In the definition editor, "The query did not run. Table FACT_SESSION was not found in ANALYTICS.PROD."

**Counter-example:** "Query execution failed: upstream dependency unreachable."

**Why:** the reader is non-technical, so depth "must be legible without knowledge of the stack" (`personas.md`, P1, demographic facts). A practitioner describes such readers as people who "have a lot on their plate already" (`discourse.getdbt.com/t/712`, 2019). The analyst's screen is the opposite case: there the exact table name is the fix, so hiding it would be the failure.

### Principle 4. "No" is a promise or it is cut

**Rule:** we say what we do not do only when the reader would otherwise assume we do and it changes their decision; everywhere else we say what is there.

**Example:** "We keep no copy of your rows. The number is queried when somebody opens the card."

**Counter-example:** "There is no queue number and nothing to track."

**Why:** for the data lead, whether we demand access to rows decides whether we are considered at all (`personas.md`, P2, choice triggers), so that "no" is the argument itself. The other kind is reflex: 110 of the 467 unique strings on our pages are built on a negation (`microcopy.md`, numbers). A page that keeps denying things nobody asked about sounds like it has something to hide.

**The same rule removes our own reasoning from the screen.** The user reads what a thing is, never why we decided it that way. "One axis, and it is the only one that matters here" is us talking to ourselves.

---

## Tone by phase

**There is no floor on this map, and none is named here.** The stage normally marks the phase where it hurts most. Our As-Is map measured no emotion at any phase and withdrew the only point it had (`cjm-as-is.md`, "The emotional curve"). Naming a floor would be inventing one. **What can be ranked is evidence:** phase C carries the strongest barrier, so the text there has the most to do.

**Every target emotion below is design intent, not a finding.** It is carried over from `cjm-to-be.md` word for word. None of it may turn into copy that tells the reader how they feel.

| Phase | Target emotion, from `cjm-to-be.md` | Barrier the text removes, from `cjm-as-is.md` | How it sounds | Screens |
| --- | --- | --- | --- | --- |
| **A. The audience approaches** | None. The phase happens outside the product | `[?]` | Nothing is said here | None |
| **B. The number is taken** (T1, T3) | "Nothing to feel. The provenance is simply present, at no cost in attention." and "The question has a bottom, and reaching it does not require knowing the stack." | The number arrives with no route back to its source, and the definition is often unknown even to those who built the surface | "From Snowflake." The rest opens on "Where this number came from" | 2.1, 2.7, 2.8 |
| **C. The private moment of doubt** (T2). **One practitioner's account, and it points against us** | "The doubt resolves without the reader going anywhere." | Checking is a place that has to be chosen, and even a frictionless one was entered one to two times a year | "Data as of 2:05 PM, 20 minutes ago. Expected hourly. Queried at 2:25 PM." | 2.1 and states 2.2 to 2.6 |
| **D. Trying to resolve the doubt** (T4) | "The question has an addressee." | The answer is made by somebody else and arrives on their schedule | "Owner: Dana Reyes, Analytics. Defined on August 3." | 2.1 and 7.1 when the metric is gone |
| **E, F. Presented, and challenged or not** (T6) | "The reader is not the only evidence for their own number." | `[?]`, searched for and not found | The definition itself, short enough to read aloud: "Distinct accounts with at least one session in the last 7 days." | 2.1 on a phone |
| **G. The number travels on** (T5) | "A stale number stops being able to pass for a fresh one." | A figure that stopped being computed looks exactly as it did before | "The definition changed after this link was made. Dana Reyes changed it on August 3.", then "Definition before August 3" with the old text in full | 2.5 and its combinations |

**The analyst's screens have no phase, and that is a gap rather than a choice.** The data lead's journey was never mapped, so there is no target emotion to carry over. Their tone comes from their jobs instead:

| Job | Where | How it sounds |
| --- | --- | --- |
| **R5.** State once what it means and who owns it | 3.2, 4.4 and the empty registry | "Write it for somebody who did not build it." |
| **R2.** Answer once and have the answer keep answering | 2.8, 4.1 | "Anyone with the link can read the definition. They do not need an account." |
| **R3.** People who used it find out it changed | 4.7 | "If you save, cards already sent will show that this definition changed." |

### What microcopy was ordered to carry

From "Emotional and social jobs" in `ia/docs/sitemap.md`. These are orders for the text, not moods.

| Job | The order for the text |
| --- | --- |
| **P1, emotional.** Stop feeling exposed | A name and a date beside the value. Trouble is worded as a property of the number: "Source is down", never "You cannot view this" |
| **P2, emotional.** Stop being the bottleneck | The definition has to answer without its author in the room, so the editor asks for a sentence a stranger can check |
| **P2, social.** Be the person whose numbers are trusted | The name stands on the claim every day, not only when something breaks |
| **P1, social.** Be seen as somebody who checks | **Thin and marked `[?]` in the map.** No copy claims it. We do not praise the reader for checking |

---

## Conflicts, named and settled

1. **The reader wants a verdict and principle 1 refuses to give one.** The main job asks "how far it can be trusted". We answer with facts and leave the conclusion to the reader. The proposal: keep the refusal, and pay for it by always saying **what is different**, not only that something is. "The definition changed" leaves the reader stuck; "It used to count users. Now it counts accounts" lets them decide. **Accepted by the owner on 2026-12-24.** **Corrected at step 6:** the product cannot write that sentence. A definition is free text, nothing compares two of them in words, and the edit form has no field for it. So the card shows both definitions, the current one and the one before, and the reader sees the difference in the owner's own words.
2. **"The question has an addressee" against open question 7.** The target of phase D wants a person to ask. The answer: name the person and the date, and show a contact only when the owner gave one. We do not promise that anybody will answer. **Decided by the owner on 2026-12-24.** Question 7 stays open for cards a reader cannot open.

---

## Vocabulary

One thing, one word. Each row settles a divergence marked in `microcopy.md` at step 1, and the code points at it. All pages follow it since step 7, 69 of them after the repair round of 2026-12-24.

### What things are called

| Code | We write | We do not write | Why this one |
| --- | --- | --- | --- |
| D1 | **source** | warehouse, connection (as the name of the thing) | It is the word the personas use, and "warehouse" is not in them once. It is also the accurate one: Postgres is not a warehouse. "Connection" stays for the act of reaching a source: "Test the connection". On a public page the first mention names examples: "your source, such as Snowflake, BigQuery or Postgres" |
| D2 | **owner** for the person, **defined** for the act | declared, "puts their name on" | R5 says "what it means and who owns it", and R1 asks who is answerable. "Declared" also says something false: the owner can be somebody other than the person who wrote the definition. So the card reads "Owner: Dana Reyes, Analytics. Defined on August 3." |
| D3 | **Where this number came from** | Where this came from | The button and the section it opens carry one name |
| D4 | **card**, and **number card** where it is mentioned for the first time | metric card, real card, live example card | "Number" is the reader's word, "metric" is the analyst's. The public button is "Open an example card" |
| D5 | **link**, and **permanent link** where permanence is the promise | address | People send links. "Address" is kept for email |
| D16 | **definitions, owners and connection settings** | lineage, ownership, "holds", "stores" | One list in one order, and one verb: **keeps**. "Lineage" needs knowledge of the stack. The full list lives on the privacy and security pages only |
| D17 | **Metrics** | registry | "Registry" is our working word. The menu says "Metrics", so the way back does too: "Back to metrics" |
| new | **Expected update** | expected cadence | Nobody outside a data team says "cadence". On the card it stays "Expected hourly" |
| new | **reader**, only when speaking to the analyst | viewer, user, consumer | To the reader we say "you" and never tell them which role they are |

### What states are called

| Code | We write | We do not write | Why this one |
| --- | --- | --- | --- |
| D6 | **Data as of** on the card and in its source section, **As of** in a row: the time the number belongs to, returned by the query. **Last successful run**: only when there is no number now, and for a source, which has no number of its own. **Queried**: when we asked the source, and the only time shown when the query returns none | last run, ran at, read at, computed | Three facts, so three words, each with one meaning. "Last run" is dropped because it does not say whether that run worked |
| D10 | **The query ran and returned nothing** | The query returned nothing; Not a zero | It says the attempt happened and what came of it. "Not a zero" argues with a mistake the reader has not made |
| new | **Last known state**, the column in both lists | State at last run | The lists do not query the source when they open, so the word has to say that the state is the last one we know |
| new | **The query did not run** | The definition did not run | The definition is a sentence. What runs is the query |
| D12 | **No value can be shown**, always followed by the reason | No value shown | The reason is what the reader takes away |
| D14 | **The definition changed after this link was made**, then what was different. In a list: **Definition changed August 3** | since this number was sent, since it was saved | The link is the only moment we actually know |

### What actions are called

| Code | We write | We do not write | Why this one |
| --- | --- | --- | --- |
| D7 | **Define a metric**, on the button and on the page | New metric | It names the work: saying what a number means |
| D8 | **Edit metric**, on the button and on the page | Edit definition | The page changes the name, the owner and the source too |
| D9 | **Connect a source**, on the button, the page and the breadcrumb | New connection | Follows D1 |
| D11 | **Try again** after a failure. **Run** and **Run again** only for a query | Try this link again, Run it | Two different acts: repeating what failed, and running what was written |
| D13 | **Delete** a metric. **Remove** a person | Removed (about a metric) | A deleted metric is gone and its links stop working. A removed person still exists. So the 404 says "Deleted by" |
| D15 | **Send this number** opens the window, **Copy link** copies it, **Share** opens the phone's own menu | pass on, Copy | Three steps rather than three names. "Copy" alone does not say whether the number or the link is copied |

### How we address people

- **"You"** is whoever is reading the screen. **"We"** is Plumb when it promises something: "We keep no copy of your rows." The name **Plumb** is used at the first mention on a page.
- **A person is named, or is "they".** Never "he" or "she" from a name.
- **No contractions:** "do not", "it is". The text has none today, and a promise reads harder to bend when it is spelled out. This one is a choice, no data stands behind it.

### Technical words

| Where | Allowed | Not allowed |
| --- | --- | --- |
| The reader's screens | source, query, table or view, and the names of products such as Snowflake | lineage, upstream, pipeline, schema, warehouse, cadence, sync |
| The analyst's screens | all of the above plus exact names: tables, databases, roles, SSO, error text from the source | lineage, registry |
| Security and privacy | OIDC, SAML, SOC 2 Type II, NDA, subprocessor | words that promise more than the fact: "bank-grade", "fully secure" |

### Spelling and format (D18)

The market is the United States, so the text is American.

| What | We write | We do not write |
| --- | --- | --- |
| Spelling | color, license, visualize | colour, licence, visualise |
| Date | August 3, and August 3, 2025 when the year is not the current one | 3 August |
| Time | 2:05 PM, in the reader's own time zone. The zone itself is written where the number came from | 14:05 |
| Headings and buttons | Sentence case: "Terms of service", "Privacy policy" | Terms of Service |
| Breadcrumb | Settings › People | Metrics > New metric |
| A question | Ends with a question mark: "Where do I find this?" | Where do I find this |
| Full stop | In sentences. Not on buttons, labels and headings | |

---

## Banned

What we never write. The first table is what stands on our own screens today. The second is written ahead, because it is what a language model reaches for by default.

### Found on our screens

| What | As it was | As it should be |
| --- | --- | --- |
| **Our own process on the screen** (X1) | "The seat model is an open question in the research, and nothing is shown here until it is answered." | "Seat pricing is not set yet." |
| **Explaining why we did it this way** (X1) | "Each step is named so that a failure points at the place its fix is." | Cut. The steps are visible |
| **"No" that nobody asked about** (principle 4) | "There is no queue number and nothing to track." | "A person replies on working days." |
| **A slogan instead of a fact** | "Not a zero" | "The query ran at 2:05 PM and returned nothing." |
| **A guess presented as help** (X2) | "The link may have expired, or the metric may have been removed. We cannot tell which from here." | "Dana Reyes deleted this metric on August 11." When we do not know: "No metric was found at this link." |
| **A gender guessed from a name** (X3) | "She can tell you the number." | "Dana Reyes owns this metric." Repeat the name or write "they", and do not promise an answer |
| **A direction on the screen** (X2) | "Change somebody else's role in the row above" | "Make another person an admin first." |

### Written ahead

| What | Not this | This |
| --- | --- | --- |
| **A verdict about the number** (principle 1) | "Trusted", "verified", "healthy", "certified", "accurate" | "As of 2:05 PM, 20 minutes ago" |
| **An alarm** | "Warning! This data may be unreliable" | "Source is down. Last successful run: 2:05 PM yesterday." |
| **Clumsy apology** | "Oops, something went wrong" | "Plumb failed to load this page. Your source is not the cause." |
| **Welcome and praise** | "Welcome to Plumb!", "Great job!" | Start with what can be done here |
| **"Successfully"** | "Link copied successfully" | "Link copied" |
| **Motivation** | "Start your journey to trusted data" | "Connect a source" |
| **A cute empty screen** | "Nothing here yet", "It is quiet in here" | "No metrics yet. Define the first one: you need a name, a sentence and a query." |
| **A loader with charm** | "Working our magic", "Hang tight", "Thinking..." | "Querying Snowflake" |
| **Advertising words** | "seamless", "powerful", "effortless", "single source of truth", "AI-powered" | Say what it does |
| **A vague time or author** | "Updated recently", "by the data team" | "Dana Reyes changed this on August 3." |
| **How the reader feels** | "Feel confident in your next meeting" | Cut. Nobody measured it |
| **Exclamation marks and emoji** | "Saved!" | "Saved" |

---

## Microcopy

Rules by type of element. They apply the principles, they do not add new ones. The strings themselves are in `microcopy.md`.

### Elements

| Element | Rule | Example | Not this |
| --- | --- | --- | --- |
| **Button** | A verb and its object, so the result is visible before pressing. Up to four words, no full stop. "Save", "Close", "Cancel" and "Try again" stand alone because the screen already names the object | "Copy link", "Connect a source", "Send invitation" | "OK", "Next", "Submit", "Invite" with no word on what happens |
| **Button to more detail** | Names what will open, not the act of opening | "Where this number came from" | "Learn more", "Details" |
| **Screen heading** | What this place is, in vocabulary words, the same words as on the button that led here | "Define a metric" | "New metric" |
| **Metric name as a heading** | Shown exactly as the owner typed it. We add nothing to it | "Weekly active accounts" | "Metric: Weekly active accounts" |
| **Field label** | A noun: what goes in here | "Work email", "Expected update" | "Enter your email" |
| **Hint under a field** | How to fill it in, or who will see it. One sentence. If the label is enough, there is no hint | "The reader sees this. Write it for somebody who did not build it." | "Ours rather than theirs. The only field here that is about us." |
| **Field error** | Names what to fix, beside the field, using the exact name that failed | "Table FACT_SESSION was not found in ANALYTICS.PROD. Check the table name." | "Invalid query" |
| **Disabled button** | The reason stands beside it, before anybody presses | "Run the query once to save this metric." | A grey button with no words |
| **Toast** | A past fact in up to three words, or a full sentence when something failed. One exception: a saved metric is named and links to its card. Only about what the person just did, never about a number (node 0.3) | "Link copied", "Metric saved" | "Source is down" in a toast |
| **Link inside text** | The words say where it goes | "Read the privacy policy" | "Click here" |
| **Screen reader label** | Says what a sighted person sees there | "Querying Snowflake, no value yet" | "Loading" |

### States

| State | Rule | Example | Not this |
| --- | --- | --- | --- |
| **Ordinary, a number is there** | Its age and when to expect the next one. No praise, no badge | "Data as of 2:05 PM, 20 minutes ago. Expected hourly. Queried at 2:25 PM." | "Up to date" |
| **A number, and no time from the query** | When it was queried, and nothing else. No age and no expected cadence | "Queried at 2:25 PM." | "Data as of 2:25 PM" |
| **A number older than expected** | The age first, then that it is late, then since when. Never that it is wrong | "Data as of 9:05 AM, 5 hours ago. Later than expected." | "Stale", "Outdated" |
| **Source is down** | What happened, the last time it worked, and what is still true | "Source is down. Last successful run: 2:05 PM yesterday." | "Unable to load data" |
| **Definition changed** | That it changed, who and when, and **what was different** | "The definition changed after this link was made. Dana Reyes changed it on August 3.", then both definitions in full | "This metric was updated" |
| **Definition changed more than once** | That it changed more than once, and who changed it last and when. Then the current definition only, because we do not keep the one the link was made with | "The definition changed more than once since this link was made. Dana Reyes changed it last on August 3." | "The text is the same." |
| **The query returned nothing** | That it ran, when, and that nothing came back. Never a zero, never a dash | "The query ran and returned nothing. Queried at 2:25 PM. Expected hourly." | "0", "No data" |
| **Empty list** | What is missing, then the one next step | "No metrics yet. Define the first one: you need a name, a sentence and a query." | "Nothing here yet" |
| **Nothing found** | What was searched, then two ways out | "No metric matches "pipeline coverage". Try a shorter phrase, or define it." | "No results" |
| **Loading** | What is being asked, by name. Silent if it takes less than a second | "Querying Snowflake" | "Hang tight" |
| **Error the person can fix** | What happened, then the fix | "Snowflake refused the sign-in. Check the user name and the key." | "Authentication error" |
| **Error only we can fix** | That it is on our side, whether their source was touched, and "Try again" | "Plumb failed to load this page. Your source is not the cause." | "Oops, something went wrong" |
| **Success** | The fact. A next step only when there is one | "Weekly active accounts is saved. Open the card" | "Successfully saved!" |
| **Dangerous action** | Before pressing: what disappears, for whom, and that it cannot be undone. The button repeats the act | "Every link to this metric will stop working. Readers will see its name, its owner, your name and the date you deleted it. This cannot be undone." Button: "Delete metric" | "Are you sure?" with "Yes" and "No" |

### Order inside one message

1. What happened, or what this is.
2. What is still true, or what was different.
3. What to do, **only if this person can do it.**

If the first line is enough, stop there.

### Where a general rule gives way to the phase

The usual rules for errors and empty screens assume the person can act. **The reader usually cannot:** they do not own the source, the definition or the account. Four places where the phase wins:

| State | The usual rule | What the phase needs | What we do |
| --- | --- | --- | --- |
| Source is down, for the reader (phases C and D) | Say what to do | "The doubt resolves without the reader going anywhere." | No instruction. In its place, what is still true: the definition, the owner, the last successful run |
| The query returned nothing, on the card (phase C) | Lead to an action | The same | No action. The time it ran is the answer |
| Definition changed (phase G) | Name the fact | "A stale number stops being able to pass for a fresh one." | The fact alone is not enough, so what was different always follows |
| Link copied (phase B) | Name the next step | "Nothing to feel ... at no cost in attention." | The fact only, two words |

**The analyst gets the general rules in full.** On their screens the fix is in their hands.

### One main action per screen

`wireframes/docs/conventions.md` allows at most one main action, and wording can quietly create a second. All 53 pages were read for buttons drawn as main. **Text rule:** the main action keeps the verb and its object, everything beside it is named neutrally.

| Screen | Two buttons drawn as main | Verdict |
| --- | --- | --- |
| Define a metric, all four pages | "Run it" and "Save" | **A drawing error, not a wording one.** Node 4.4 says "Primary: save. Secondary: run", and Connect a source draws its test button correctly. Wording: "Run" stays short, "Save metric" carries the object. **Repaired at step 5:** "Run it" is drawn as secondary in the wireframes and in the node render |
| Cookie notice | "Open a live example card" and "Accept" | The banner is a layer over the page, so the page keeps its own action. **But "Accept" is drawn louder than "Decline",** which pushes the person toward one answer. Wording: "Accept cookies" and "Decline cookies", equal in form. **Repaired at step 5:** node 7.4 now asks for equal weight and the wireframe draws it |
| Search results | "Define "pipeline coverage"" and "Define a metric" | Not a pair. One page draws two states, found and not found, and each has one action |

The card has no main action at all, by the decision at node 2.1. "Where this number came from" and "Send this number" stay equal and quiet.

### Strings that are needed and have no screen

The nodes ask for them, and no wireframe showed them when this list was made. They are written into `microcopy.md` at step 7, and none of them invents a screen.

| String | Who asks for it |
| --- | --- |
| The confirmation before deleting a metric | Node 4.4, which says stage 05 writes it. **Drawn 2026-12-24**, `define-metric-delete` |
| Toast after a metric is saved | Nodes 0.3 and 4.4. **Drawn 2026-12-24**, `metric-registry-saved` |
| Toast after signing out | Node 0.3 |

---

## What the vocabulary turned up

Three things no wording can fix. They are recorded here and repaired in their own place at step 7.

1. **The full list of what we keep is incomplete.** The privacy page lists definitions, owners, connection settings and sent links. It leaves out the query behind each metric and the email of everybody who signs in, and the product has both. A page that promises honesty cannot be short by two items.
2. **"May have expired" came from the IA.** Nodes 7.1 and 4.4 fix it as one of two causes, while the link is promised as permanent. The nodes are corrected first, then the screen.
3. **The time has no zone.** Neither the IA nor the wireframes say whose 14:05 it is. The age beside it, "20 minutes ago", is true in every zone, so the reader is not misled today, but the zone has to appear where the number came from.
