# Microcopy

**The source of every interface string in the product.** It began at stage 05 as a census of the text of the wireframes, so each row still shows what the text was and what it became.

**How to read it.** One row is one unique string, not one occurrence. A string described under Global is not repeated under By screen. The Marks column carries the codes of the divergence list below. Rows typed `SEO / owned by IA` belong to their node in `ia/docs/pages/`: voice aligns them and syncs them back, and they never get a second edition here. Rows typed `customer content, not ours` are written by the people who use the product and are never rewritten.

**What is outside the count, on purpose:** the notes under each screen, the dashed prototype routes, the side panel and the hub `overview.html`. That is furniture of the prototype and no user will ever read it.

## Numbers

| What | Count |
| --- | --- |
| Pages read | 53 |
| Screens they belong to | 21 |
| Occurrences found in the pages | 1324 |
| **Unique strings, total** | **479** |
| of them global | 47 |
| of the global ones, living in `wireframes/_nav.js` | 20 |
| of them on one or two screens | 432 |
| SEO strings, owned by the IA | 42 |
| customer content, not ours | 34 |

Every page in `wireframes/` was read, so nothing is left uncovered. Global means rendered by a shared component or present on three or more different screens.

## Where the screens disagree with themselves

Marked at step 2. The word for each was chosen at step 3: `voice/docs/voice.md`, "Vocabulary".

| Code | What it is about | How it diverges | Forms found | Strings marked |
| --- | --- | --- | --- | --- |
| D1 | The place the value comes from | "source", "warehouse", "connection" for one object | "Which warehouse"; "Sources > New connection"; "Connect a source" | 49 |
| D2 | The person behind a definition | a noun and three verbs: "owner", "declared", "defined", "puts their name on" | "Owner"; "Declared by Dana Reyes, Analytics, on 3 August"; "Every number carries its source, its age and the person who defined it" | 34 |
| D3 | The route to provenance | the button and the section it opens carry different names | "Where this came from"; "Where this number came from" | 5 |
| D4 | The card | "number card", "metric card", "real card", "live example card" | "A number card was expected at this address."; "No. A metric card opens at its permanent link with no account at all." | 8 |
| D5 | The address of a card | "link", "permanent link", "address" | "A number card was expected at this address."; "There is no number at this link" | 12 |
| D6 | The time of the last answer | "last run", "last successful run", "at last run", "ran at", "read", "queried at" | "At last run"; "Last successful run"; "Queried at" | 13 |
| D7 | Making a metric | the button says "Define", the page it opens says "New" | "Define a metric"; "New metric" | 8 |
| D8 | Changing a definition | "Edit definition" opens "Edit metric" | "Edit definition"; "Edit metric" | 4 |
| D9 | Adding a source | "Connect a source" in the title, "New connection" in the crumb | "Connect a source"; "Sources > New connection" | 7 |
| D10 | The empty answer | a state named two ways, and a slogan under it | "The query ran and returned nothing"; "The query returned nothing" | 5 |
| D11 | Trying once more | three buttons for one act | "Try again"; "Try this link again"; "Run it again" | 6 |
| D12 | No value on the card | a reason hidden in one word | "No value can be shown"; "No value shown" | 2 |
| D13 | Taking something away | "Delete metric" on the button, "Removed by" on the page that results | "Delete metric"; "Removed by Dana Reyes on 3 August." | 6 |
| D14 | A definition that changed | measured from three moments: the link was made, the number was sent, a date | "The definition changed after this link was made"; "Definition changed" | 7 |
| D15 | Passing a number on | "Send", "Copy", "Share", "pass on" for one job | "Send this number"; "Share"; "Copy" | 7 |
| D16 | What Plumb keeps | at least four different lists of the same facts. "Lineage" is in some and absent from others, connection settings likewise | "Plumb holds definitions, lineage and ownership. It does not hold copies..."; "Definitions, owners and links are unreachable while this window is open." | 16 |
| D17 | The list of metrics | the menu says "Metrics", the button on the 404 says "registry" | "Back to the registry"; "Metrics" | 14 |
| D18 | Spelling, case and punctuation | British spelling for a US market, "Terms of Service" against "Terms of service", two breadcrumb separators, one question with and without its mark | "Where do I find this?"; "Where do I find this"; "Terms of service" | 18 |

## Strings that are wrong on their own

| Code | What is wrong | Where | Strings marked |
| --- | --- | --- | --- |
| X1 | Our process speaks on the product screen | Stage names, "prototype", "the component" and the reasons behind our own decisions are printed as if a user needed them. Pages: terms, privacy, trust and security, plan and seats, product page, connect a source, pricing, cookie notice | 11 |
| X2 | The text contradicts the product or the screen | The 404 says a link "may have expired", while the product promises a permanent link, and it says "we cannot tell which" directly above a block naming who removed the metric and when. The last administrator is told to change a role "in the row above", and the row above is their own: the other people are below | 3 |
| X3 | A gender is guessed from a name | "She" is written for Dana Reyes on the owner-only card and on the 404. In the product the name is a stranger's and the pronoun is a guess | 2 |
| X4 | Placeholder, not copy | Not copy yet. The price waits for the business model, the legal bodies wait for counsel | 4 |

**Checked and not found:** exclamation marks, emoji, "Oops", "Welcome", "easy", "simply", "seamless", contractions. The cheerful default is absent. **The habit this text does have is negation: 110 of the 467 unique strings in the pages say what something is not, does not do or never will.** For a trust product part of that is the promise itself, and part is defensive reflex. Step 2 has to decide where the line runs.

## Coverage

Taken from the registry in `wireframes/_nav.js`, not from the folder, so a missing screen would show.

| Screen | Node | Pages | Rewritten |
| --- | --- | --- | --- |
| Sign in through SSO | 1.1 | 3 | step 7 |
| The number card | 2.1 | 9 | step 6 |
| Where this number came from | 2.7 | 3 | step 7 |
| Send this number | 2.8 | 4 | step 7 |
| Sources | 3.1 | 2 | step 7 |
| Connect a source | 3.2 | 3 | step 7 |
| Metric registry | 4.1 | 3 | step 7 |
| Define a metric | 4.4 | 4 | step 7 |
| Workspace and people | 5.1 | 4 | step 7 |
| Plan and seats | 5.2 | 1 | step 7 |
| Product page | 6.1 | 4 | step 7 |
| Privacy policy | 6.5 | 1 | step 7 |
| Terms of service | 6.6 | 1 | step 7 |
| Trust and security | 6.2 | 2 | step 7 |
| Pricing | 6.3 | 1 | step 7 |
| Documentation | 6.4 | 1 | step 7 |
| Support and contact | 6.7 | 2 | step 7 |
| 404 | 7.1 | 2 | step 7 |
| 500 | 7.2 | 1 | step 7 |
| Maintenance | 7.3 | 1 | step 7 |
| Cookie notice | 7.4 | 1 | step 7 |

**21 screens, 53 pages.** The table above is the census as it was taken. How many pages there are now: the end of `wireframes/docs/screens.md`.

## Global

| Zone | Was | Became | Type | Lives in | Pages | Marks |
| --- | --- | --- | --- | --- | --- | --- |
| Header | Plumb | unchanged | link, wordmark | `_nav.js` | 18 |  |
| Header | Metrics | unchanged | navigation | `_nav.js` | 18 | D17 |
| Header | Sources | unchanged | navigation | `_nav.js` | 18 | D1 |
| Header | Search | unchanged | navigation | `_nav.js` | 18 |  |
| Header | Dana R. | not ours | customer content, not ours | `_nav.js` | 18 |  |
| Header | Sign out | unchanged | link | `_nav.js` | 18 |  |
| Footer, app | Plumb | unchanged | text | `_nav.js` | 17 |  |
| Footer, app | 2026 | unchanged | text | `_nav.js` | 17 |  |
| Footer, trust line on a page with a number | Plumb stores definitions, owners and lineage. Never your data rows: this number was queried from your source when you opened the page. | Plumb keeps no copy of the data. Every number is queried from its source when the card is opened. | text | `_nav.js` | 16 | D1, D2, D16 |
| Footer, trust line elsewhere | Plumb stores definitions, owners and lineage. Never your data rows: a number is queried from your source at the moment it is read. | Plumb keeps no copy of the data. Every number is queried from its source when the card is opened. | text | `_nav.js` | 19 | D1, D2, D16 |
| Footer, minimal and full | What Plumb is | unchanged | link | `_nav.js` | 35 |  |
| Footer, minimal and full | Privacy | unchanged | link | `_nav.js` | 35 |  |
| Footer, minimal and full | Terms | unchanged | link | `_nav.js` | 35 |  |
| Footer, full | Product | unchanged | column title | `_nav.js` | 13 |  |
| Footer, full | Pricing | unchanged | link | `_nav.js` | 13 |  |
| Footer, full | Documentation | unchanged | link | `_nav.js` | 13 |  |
| Footer, full | Trust and legal | unchanged | column title | `_nav.js` | 13 |  |
| Footer, full | Trust and security | unchanged | link | `_nav.js` | 13 |  |
| Footer, full | Support | unchanged | column title | `_nav.js` | 13 |  |
| Footer, full | Support and contact | unchanged | link | `_nav.js` | 13 |  |
| Footer, full | Plumb, 2026 | unchanged | text | `_nav.js` | 13 |  |
| Sources, Connect a source, Product page | Connect a source | unchanged | heading (H1) | the pages | 6 | D1, D9 |
| The number card, Where this number came from, Send this number, Metric registry, Define a metric, Product page, 404, Cookie notice | Weekly active accounts | not ours | customer content, not ours | the pages | 29 |  |
| The number card, Where this number came from, Send this number, Product page, Cookie notice | 18,432 | not ours | customer content, not ours | the pages | 12 |  |
| The number card, Where this number came from, Send this number, Sources, Product page, Cookie notice | As of 14:05, 20 minutes ago | Data as of 2:05 PM, 20 minutes ago | state message | the pages | 13 |  |
| The number card, Where this number came from, Send this number, Product page, Cookie notice | Expected hourly | Expected hourly. Queried at 2:25 PM | state message | the pages | 13 |  |
| The number card, Where this number came from, Send this number, Product page, Cookie notice | Definition | unchanged | label | the pages | 20 |  |
| The number card, Where this number came from, Send this number, Define a metric, Product page, Cookie notice | Distinct accounts with at least one session in the last 7 days, counted on the account, not the user. | not ours | customer content, not ours | the pages | 24 |  |
| The number card, Where this number came from, Send this number, Product page, Cookie notice | Declared by Dana Reyes, Analytics, on 3 August | Owner: Dana Reyes, Analytics. Defined on August 3. | body text | the pages | 20 | D2 |
| The number card, Where this number came from, Send this number, Product page, Cookie notice | From Snowflake, ANALYTICS.PROD, last run 14:05 | From Snowflake | body text | the pages | 15 | D6 |
| The number card, Product page, Cookie notice | Where this came from | Where this number came from | button | the pages | 13 | D3 |
| Privacy policy, Terms of service, Documentation, Cookie notice | Cookie notice | unchanged | screen reader label | the pages | 4 |  |
| Define a metric, Workspace and people, Plan and seats | Breadcrumb | unchanged | screen reader label | the pages | 9 |  |
| Sources, Metric registry, Define a metric, Trust and security | Name | unchanged | field label | the pages | 7 |  |
| Metric registry, Define a metric, Workspace and people | Dana Reyes | not ours | customer content, not ours | the pages | 10 |  |
| Where this number came from, Sources, Define a metric | Snowflake, ANALYTICS.PROD | not ours | customer content, not ours | the pages | 8 |  |
| Privacy policy, Terms of service, Documentation | Documents | unchanged | screen reader label | the pages | 3 |  |
| Privacy policy, Terms of service, Documentation | Legal and content | unchanged | label | the pages | 3 |  |
| Privacy policy, Terms of service, Trust and security, Pricing, Documentation | Privacy policy | unchanged | SEO / owned by IA (H1) | the pages | 6 |  |
| Privacy policy, Terms of service, Trust and security, Pricing, Documentation | Terms of service | unchanged | SEO / owned by IA (H1) | the pages | 6 | D18 |
| Privacy policy, Terms of service, Documentation | Last updated 12 August 2026 | Last updated August 12, 2026 | body text | the pages | 3 |  |
| The number card, Where this number came from, Send this number, Product page, Documentation | Source is down | unchanged | table label | the pages | 6 | D1 |
| The number card, Where this number came from, Send this number | Weekly active accounts - Plumb | unchanged | SEO / owned by IA (title) | the pages | 16 |  |
| The number card, Where this number came from, Send this number | Distinct accounts with at least one session in the last 7 days. The current value and where it came from are one click away. | Distinct accounts with at least one session in the last 7 days. Open the link to see its current state and where it came from. | SEO / owned by IA (og:description) | the pages | 15 |  |
| The number card, Where this number came from, Send this number | Send this number | unchanged | button | the pages | 15 | D15 |
| The number card, Where this number came from, Send this number, Product page | No value can be shown | unchanged | state message | the pages | 5 | D12 |
| The number card, Where this number came from, Send this number, Product page | Last successful run 14:05 yesterday | Last successful run: 2:05 PM yesterday | state message | the pages | 5 | D6 |
| The number card, Where this number came from, Send this number, Product page | From Snowflake, ANALYTICS.PROD, last successful run 14:05 yesterday | From Snowflake | text | the pages | 5 | D6 |

## By screen

Every string that lives on one or two screens, as it was and as it is now. `unchanged` means it was read and kept. "not ours" is customer content.


### Sign in through SSO

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Sign in - Plumb | unchanged | title matches the button | `sign-in` |
| Sign in, waiting for the provider - Plumb | unchanged | says what the page is | `sign-in-loading` |
| Sign in, authentication failed - Plumb | Sign-in failed - Plumb | principle 3: answer first, no stack term | `sign-in-error` |
| Plumb | unchanged | product name | `sign-in`, `sign-in-loading`, `sign-in-error` |
| Sign in to your workspace | unchanged | heading uses button words | `sign-in`, `sign-in-loading`, `sign-in-error` |
| Work email | unchanged | field label is a noun | `sign-in`, `sign-in-loading`, `sign-in-error` |
| you@company.com | unchanged | placeholder shows the format | `sign-in` |
| Continue with SSO | unchanged | fixed wording | `sign-in`, `sign-in-loading`, `sign-in-error` |
| By signing in you agree to the Terms of Service, unless a prior agreement is in effect. | By signing in you agree to the Terms of service, unless a prior agreement is in effect. | D18 sentence case. "Terms of service" is a link, stage 12 | `sign-in`, `sign-in-loading`, `sign-in-error` |
| Waiting for Okta at northwind.com. | unchanged | loading names what is asked | `sign-in-loading` |
| This can take a few seconds. If nothing happens in thirty, come back here and try again. | This can take a few seconds. If nothing happens after 30 seconds, come back to this page and try again. | plain English: number with its unit; D11 | `sign-in-loading` |
| Okta declined this sign-in. | unchanged | error: what happened | `sign-in-error` |
| Nothing about the address was wrong. Try again, and if it keeps being declined, whoever set Plumb up at your company can check the connection to Okta. | Your email address was not the problem. Try again. If Okta keeps declining, ask the person who set up Plumb at your company to check the connection to Okta. | order in one message: what is still true, then what to do | `sign-in-error` |
| dana@northwind.com | not ours | customer content | `sign-in-error`, `sign-in-loading` |

### The number card

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| On 3 August by Dana Reyes | Dana Reyes changed it on August 3. | Principle 2: the person acts | `number-card-definition-changed`, `number-card-down-and-changed`, `number-card-empty-and-changed` |
| Previously | Definition before August 3 | D14: what was different is shown | `number-card-definition-changed`, `number-card-down-and-changed`, `number-card-empty-and-changed` |
| Not a zero | Queried at 2:25 PM | D10, D6. The old time contradicted the source section, which says 14:25 | `number-card-empty-and-changed`, `number-card-empty` |
| Ran at 14:05. A zero would be a different fact | Expected hourly | D10: no argument with a mistake nobody made. When to look again is the useful fact | `number-card-empty-and-changed`, `number-card-empty` |
| Asking the source now | Querying Snowflake | Loading names what is asked | `number-card-loading` |
| the value is being queried | Querying Snowflake, no value yet | Screen reader label says what is seen | `number-card-loading` |
| Edit definition | Edit metric | D8 | `number-card-analyst` |
| The definition changed after this link was made | unchanged | D14 | `number-card-definition-changed`, `number-card-down-and-changed`, `number-card-empty-and-changed` |
| The query ran and returned nothing | unchanged | D10 | `number-card-empty`, `number-card-empty-and-changed` |
| Distinct users with at least one session in the last 7 days. | not ours | customer content | `number-card-definition-changed`, `number-card-down-and-changed`, `number-card-empty-and-changed`, `define-metric-editing` |

### Where this number came from

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Where this number came from | unchanged | D3, same words as the button that leads here | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| Source | unchanged | D1 | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| Table or view | unchanged | fixed field name | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| Last successful run | Data as of | D6: "Last successful run" only when there is no number now. Changed by the owner on 2026-12-26 after the full audit; the frozen wireframe keeps the old words | `source-layer`, `source-layer-bare-url`, `source-layer-overdue`, `source-layer-definition-changed` |
| Last successful run | unchanged | D6: there is no number on these cards | `source-layer-source-down`, `source-layer-empty` and the two that also changed |
| 14:05 today | 2:05 PM today | D18 time format | `source-layer`, `source-layer-bare-url` |
| 14:05 yesterday | 2:05 PM yesterday | D18 time format | `source-layer-source-down` |
| (nothing) | 9:05 AM today | D18 time format. Missing here until the technical audit of 2026-12-24 | `source-layer-overdue` |
| Expected cadence | Expected update | vocabulary: nobody outside a data team says cadence | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| Hourly | unchanged | plain word | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| The definition it ran against | unchanged | on a bare address only: elsewhere the card above says the definition. Owner, 2026-12-29 | `source-layer-bare-url` |
| Distinct accounts with at least one session in the last 7 days. Declared by Dana Reyes, 3 August | Distinct accounts with at least one session in the last 7 days, counted on the account, not the user. Owner: Dana Reyes. Defined on August 3. | D2, D18 | `source-layer`, `source-layer-source-down` |
| The current definition. This address carries no earlier reading to compare with | The current definition. This link does not say when it was made, so there is nothing to compare it with | D5 link not address, D14, plain words | `source-layer-bare-url` |
| Queried at | unchanged | D6 | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| 14:25, when you opened this page | 2:25 PM ET, when you opened this page | D18 time format | `source-layer`, `source-layer-bare-url` |
| 14:25, when you opened this page. The source did not answer | 2:25 PM ET, when you opened this page. The source did not answer | D18 time format | `source-layer-source-down` |
| Close | unchanged | fixed button | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |
| FACT_SESSIONS | not ours | customer content | `source-layer`, `source-layer-bare-url`, `source-layer-source-down` |

### Send this number

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Send this number | unchanged | D15 | `send`, `send-copied`, `send-clipboard-unavailable`, `send-source-down` |
| plumb.app/m/8f2c41?v=7&t=2026-08-12T14:25 | unchanged | URL, machine format | `send`, `send-copied`, `send-clipboard-unavailable`, `send-source-down` |
| They will see the metric name, the current definition and its state. The value is not in the preview. | The link preview shows the metric name and its definition. It does not show the value. The number is queried again when the card is opened, so it can differ from this one. | "They" had no antecedent; principle 4, the value promise is kept. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `send`, `send-copied`, `send-clipboard-unavailable` |
| They will see the metric name, the current definition and its state. Right now that state is that the source is down, and it travels with the link. | The link preview shows the metric name and its definition. The source is down right now. The card shows its state at the moment it is opened. | plain words, D1, D5 | `send-source-down` |
| Select the link above to copy it. | The button cannot copy here. Select the link above and copy it. | Disabled button: the reason stands beside it | `send-clipboard-unavailable` |
| Copy | Copy link | D15, verb plus object | `send`, `send-copied`, `send-clipboard-unavailable`, `send-source-down` |
| Share | unchanged | D15 | `send`, `send-copied`, `send-clipboard-unavailable`, `send-source-down` |
| Close | unchanged | fixed button | `send`, `send-copied`, `send-clipboard-unavailable`, `send-source-down` |
| Link copied | unchanged | toast, past fact | `send-copied` |

### Sources

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Sources - Plumb | unchanged | vocabulary D1, noindex | `sources`, `sources-empty` |
| Sources | unchanged | fixed heading (count is data) | `sources`, `sources-empty` |
| Connect a source | unchanged | D9, fixed button | `sources`, `sources-empty` |
| Name, sorted A to Z | Name | the arrow shows the order, as in the registry; the words of the order stay for assistive technology. The wireframe keeps the old words | `sources` |
| Name | unchanged | fixed column name | `sources-empty` |
| State at last run | Last known state | D6: "last run" is dropped | `sources`, `sources-empty` |
| Metrics on it | unchanged | fits voice.md | `sources`, `sources-empty` |
| metrics on it | unchanged | phone label for the count | `sources` |
| Source is down. Last run 07:40 | Source is down. Last successful run: 7:40 AM | D6, D18 time format | `sources` |
| As of 2:05 PM, 20 minutes ago | Last successful run: 2:05 PM, 20 minutes ago | D6: a source has no time of data of its own. Owner, 2026-12-26; the wireframe keeps the old words | `sources` |
| 2 of 2 | unchanged | fits voice.md | `sources` |
| 0 of 0 | unchanged | fits voice.md | `sources-empty` |
| Nothing is connected, so no metric can answer. Connecting a warehouse is the one thing this page does. | No source is connected, so no metric can show a number. Connect a Snowflake, BigQuery or Postgres source. | D1, X1, empty list: what is missing, then the next step | `sources-empty` |
| BigQuery, finance-prod | not ours | customer content | `sources` |

### Connect a source

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Connect a source - Plumb | unchanged | D9, noindex | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Sources > New connection | Sources › Connect a source | D9, fixed breadcrumb separator | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Sources | unchanged | fixed heading | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Connect a source | unchanged | D9 | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Which warehouse | Source | D1, fixed field name | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Snowflake | unchanged | product name | `connect-source`, `connect-source-testing`, `connect-source-error` |
| BigQuery | unchanged | product name | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Postgres | unchanged | product name | `connect-source`, `connect-source-testing`, `connect-source-error` |
| What you will need | unchanged | fits voice.md | `connect-source`, `connect-source-testing`, `connect-source-error` |
| An account identifier, a user with read access, and a key or password. | unchanged | fits voice.md | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Your network may need to allow 52.9.0.0/24 before this can connect. | Your network may need to allow 52.9.0.0/24 before Plumb can connect. | principle 3: name who connects | `connect-source`, `connect-source-testing`, `connect-source-error` |
| User name | unchanged | fits voice.md | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Private key | unchanged | fits voice.md | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Written to us once. It is never shown back, here or anywhere else. | Nobody can read this key back. Plumb never shows it again. | hint says who will see it | `connect-source` |
| Set, not shown | unchanged | fits voice.md | `connect-source-testing`, `connect-source-error` |
| Replace | unchanged | neutral secondary button | `connect-source-testing`, `connect-source-error` |
| Check this first. The key is never shown back, so replacing it is one action. | Snowflake refused the sign-in. Check this first. Plumb never shows a saved key, so select Replace to enter it again. | error: what happened and what to fix, beside the field. The first sentence was added on 2026-12-29: on a phone the banner may stand above the screen. The frozen wireframe has no such sentence | `connect-source-error` |
| Account identifier | unchanged | exact name on analyst screen | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Where do I find this? | unchanged | D18, fixed | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Database | unchanged | fits voice.md | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Display name | Name | fixed field name | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Ours rather than theirs. The only field here that is about us. | Readers see this name in the source section. Choose one your team will recognize. | X1: hint says how to fill the field. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Expected cadence | Expected update | vocabulary: Expected update | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Hourly | unchanged | option | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Every 15 minutes | unchanged | option | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Daily | unchanged | option | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Weekly | unchanged | option | `connect-source`, `connect-source-testing`, `connect-source-error` |
| This is what the reader sees beside the number. Set it to how often this source actually updates. | Readers see this beside the number. Choose how often this source actually updates. Cards say "Later than expected" when data is more than twice this old. | hint; disabled Save has its reason nearby. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `connect-source` |
| This is what the reader sees beside the number. Set it to how often this source actually updates. | Readers see this beside the number. Choose how often this source actually updates. Cards say "Later than expected" when data is more than twice this old. | same hint on all three pages. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `connect-source-testing`, `connect-source-error` |
| Test the connection | unchanged | fixed button | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Save | Save source | fixed button, verb plus object | `connect-source`, `connect-source-testing`, `connect-source-error` |
| Testing this connection | Testing the connection | same words as the button | `connect-source-testing` |
| Reaching xy12345.us-east-1 | unchanged | loading names what is asked | `connect-source-testing` |
| Signing in as plumb_reader | unchanged | fits voice.md | `connect-source-testing` |
| Looking for ANALYTICS | unchanged | exact name | `connect-source-testing` |
| Each step is named so that a failure points at the place its fix is. | You can save the source after the test passes. | X1; disabled Save has its reason nearby | `connect-source-testing` |
| Snowflake answered and refused the sign-in. | Snowflake refused the sign-in. | error: what happened | `connect-source-error` |
| The host is reachable, so this is the identity rather than your network. | Plumb reached Snowflake, so your network is not the cause. Check the user name and the private key, then test the connection again. You can save the source after the test passes. | error: then the fix; disabled Save reason | `connect-source-error` |
| (nothing) | Test the connection once to save this source. | A disabled button says why. One line added | `connect-source` |
| plumb_reader | not ours | customer content | `connect-source`, `connect-source-error`, `connect-source-testing` |
| xy12345.us-east-1 | not ours | customer content | `connect-source`, `connect-source-error`, `connect-source-testing` |
| ANALYTICS | not ours | customer content | `connect-source`, `connect-source-error`, `connect-source-testing` |
| 0000000000000000 | not ours | customer content | `connect-source` |

### Metric registry

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Metrics - Plumb | unchanged | vocabulary D17 | `metric-registry` |
| Metrics, none defined yet - Plumb | unchanged | vocabulary D17 | `metric-registry-empty` |
| Metrics, search results - Plumb | unchanged | vocabulary D17 | `metric-registry-search` |
| (nothing) | Metrics, nothing found - Plumb | the title of the page says what happened, stage 12 | `metric-registry-search-none` |
| Metrics 12 | unchanged | D17 | `metric-registry`, `metric-registry-search` |
| Metrics 0 | unchanged | D17 | `metric-registry-empty` |
| Search names and definition text | unchanged | field label says what is searched | `metric-registry`, `metric-registry-empty`, `metric-registry-search` |
| Define a metric | unchanged | D7 | `metric-registry`, `metric-registry-empty`, `metric-registry-search` |
| Name ↓ | unchanged | fixed column name | `metric-registry`, `metric-registry-search` |
| Name | unchanged | fixed column name | `metric-registry-empty` |
| At last run | Last known state | D6: "last run" dropped; column still says the state is not live | `metric-registry`, `metric-registry-empty`, `metric-registry-search` |
| State at last run | Last known state | D6; same words as the column | `metric-registry-empty` |
| Owner | unchanged | fixed column name | `metric-registry`, `metric-registry-empty`, `metric-registry-search` |
| Metric name | Name | one name for the column; step 8 | `metric-registry-empty` |
| Source is down. Last run 07:40 | Source is down. Last successful run: 7:40 AM | D6, D18 | `metric-registry` |
| Definition changed 3 August | Definition changed August 3 | D14, D18 | `metric-registry`, `metric-registry-search` |
| Snowflake is connected and no metric is defined yet. The first one takes a name, a sentence saying what it means, and the query you already have. | No metrics yet. Snowflake is connected. Define the first one: you need a name, a sentence saying what it means, and the query you already have. | Empty list: what is missing, then the next step | `metric-registry-empty` |
| 12 of 12 | unchanged | count line | `metric-registry` |
| 0 of 0 | unchanged | count line | `metric-registry-empty` |
| Define “pipeline coverage” | unchanged | D7, verb plus object | `metric-registry-search`, `metric-registry-search-none` |
| No metric matches “pipeline coverage”. | unchanged | Nothing found: what was searched | `metric-registry-search`, `metric-registry-search-none` |
| Search looks at names and at what each definition says. Try a shorter phrase, or define it. | unchanged | Nothing found: two ways out | `metric-registry-search`, `metric-registry-search-none` |
| Clear the search | unchanged | neutral secondary action | `metric-registry-search`, `metric-registry-search-none` |
| 0 of 12 | unchanged | count line | `metric-registry-search`, `metric-registry-search-none` |
| 2 of 12 | unchanged | count line | `metric-registry-search` |
| pipeline coverage | not ours | customer content | `metric-registry-search`, `metric-registry-search-none` |
| seven day | not ours | customer content | `metric-registry-search` |
| Seven day retention | not ours | customer content | `metric-registry`, `metric-registry-search` |
| Priya Raman | not ours | customer content | `metric-registry`, `metric-registry-search`, `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Distinct accounts with at least one session in the last 7 days, counted on the account | not ours | customer content | `metric-registry-search` |
| Activation rate | not ours | customer content | `metric-registry` |
| Average contract value | not ours | customer content | `metric-registry` |
| Churned accounts | not ours | customer content | `metric-registry` |
| Expansion revenue | not ours | customer content | `metric-registry` |
| Gross margin | not ours | customer content | `metric-registry` |
| Monthly active accounts | not ours | customer content | `metric-registry` |
| Net revenue retention | not ours | customer content | `metric-registry` |
| New accounts | not ours | customer content | `metric-registry` |
| Paid seats | not ours | customer content | `metric-registry` |
| Qualified leads | not ours | customer content | `metric-registry` |

### Define a metric

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| New metric - Plumb | Define a metric - Plumb | D7 | `define-metric` |
| New metric, running - Plumb | Define a metric, running - Plumb | D7 | `define-metric-running` |
| New metric, the definition did not run - Plumb | Define a metric, the query did not run - Plumb | D7; the query runs, the definition is words | `define-metric-error` |
| Edit metric - Plumb | unchanged | D8 | `define-metric-editing` |
| Metrics > New metric | Metrics › Define a metric | D7, fixed breadcrumb | `define-metric`, `define-metric-running`, `define-metric-error` |
| New metric | Define a metric | D7 heading matches the button | `define-metric`, `define-metric-running`, `define-metric-error` |
| Metrics > Weekly active accounts > Edit | Metrics › Weekly active accounts › Edit metric | D8, fixed separator | `define-metric-editing` |
| Edit metric | unchanged | D8 | `define-metric-editing` |
| Name | unchanged | fixed field name | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| What this metric means | Definition | fixed field name | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| This is what the reader sees. Write it for somebody who did not build it. | unchanged | voice.md hint example | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Owner | unchanged | D2 | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Their name and the date appear on every card for this metric. It can be somebody other than you. | unchanged | hint: who will see it | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Source | unchanged | D1 | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Query | unchanged | fixed field name | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| returns one value | unchanged | the constraint, before the error | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Where do I find this | Where do I find this? | D18 | `define-metric`, `define-metric-editing` |
| Run the definition once before saving it. | Run the query once to save this metric. | Disabled button: reason beside it | `define-metric` |
| Run it | Run | fixed wording, secondary | `define-metric`, `define-metric-editing` |
| Run it again | Run again | D11 | `define-metric-error` |
| Running | Stop the query | a query that runs can be stopped | `define-metric-running` |
| Save | Save metric | main action keeps verb plus object | `define-metric`, `define-metric-running`, `define-metric-error`, `define-metric-editing` |
| Delete metric | unchanged | D13 | `define-metric-editing` |
| Asking Snowflake, ANALYTICS.PROD, now. | Querying Snowflake, ANALYTICS.PROD | Loading names what is asked | `define-metric-running` |
| Checking that the query comes back with one value. | Checking that the query returns one value. | plain verb | `define-metric-running` |
| The definition did not run. The source answered with an error. Your definition is unchanged and nothing has been saved. | The query did not run. Snowflake answered with an error. Your definition is unchanged and nothing was saved. | Error the person can fix: what happened, what is still true | `define-metric-error` |
| Table FACT_SESSION was not found in ANALYTICS.PROD. | Table FACT_SESSION was not found in ANALYTICS.PROD. Check the table name. | Field error names the fix | `define-metric-error` |
| Save stays closed until the definition runs. | You can save this metric after the query runs. | Say what is there. While it runs too, since 2026-12-27 | `define-metric-error`, `define-metric-running` |
| Cards already sent will show that this definition changed. | If you save, cards already sent will show that this definition changed. Your name and the date will appear on them. | R3: names the consequence, and says when it comes. Changed by the owner on 2026-12-26: beside a failed run the old words read as already done. The second sentence: the owner, 2026-12-29, because the card names who saved the change | `define-metric-editing`, and running, ran and error while editing |
| Anyone who opens a link made before today will see what it used to say, next to what it says now. | (removed) | Not true of a link older than the previous definition. Owner, 2026-12-27 | `define-metric-editing` |
| Previous, declared by Dana Reyes on 3 August | Definition before August 3 | D2, D14; same label as the card | `define-metric-editing` |
| select count(distinct account_id) from fact_sessions where ts > dateadd(day, -7, current_date) | not ours | customer content | `define-metric`, `define-metric-editing`, `define-metric-running` |
| select count(distinct account_id) from fact_session where ts > dateadd(day, -7, current_date) | not ours | customer content | `define-metric-error` |

### Workspace and people

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| People - Plumb | unchanged | title matches H1 | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Settings | unchanged | breadcrumb | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| Settings sections | unchanged | screen reader label | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| People | unchanged | H1 and rail share one word | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| Plan and seats | unchanged | H1 and rail share one word | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| Invite someone | unchanged | plain heading | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Email address | Work email | one field, one name, as on sign in | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| name@company.com | unchanged | placeholder shows the format | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Role | unchanged | field label | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Analyst | unchanged | role name | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Admin | unchanged | role name | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Invite | Send invitation | fixed wording; button is verb plus object | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Members | unchanged | heading | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Person | unchanged | column name | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Status | unchanged | column name | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Action | unchanged | column name | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Active | unchanged | status | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Remove | unchanged | D13 a person is removed | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| Invited 12 August | Invited August 12 | date format, D18 | `workspace-invitation-pending`, `workspace-no-seats` |
| Cancel invitation | Cancel | breaks the layout: two words wrap in the column on a wide screen. One verb, like "Remove" in the same column; the status beside it says "Invited"; step 8 | `workspace-invitation-pending`, `workspace-no-seats` |
| Seats | unchanged | heading | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| 3 of 5 seats used | unchanged | fact | `workspace`, `workspace-last-admin`, `plan-and-seats` |
| 4 of 5 seats used | unchanged | fact | `workspace-invitation-pending` |
| 5 of 5 seats used | unchanged | fact | `workspace-no-seats` |
| Readers are not seats and are never counted here. | Readers do not need an account or a seat. | principle 4: keep the promise, say it about people | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats`, `plan-and-seats` |
| An invitation holds a seat until it is accepted. | unchanged | fact the count depends on | `workspace-invitation-pending`, `workspace-no-seats` |
| Dana Reyes cannot be removed. | Dana Reyes has to stay an admin. | D13 | `workspace-last-admin` |
| A workspace needs one admin, and this is the only one. Change somebody else's role to Admin in the row above, then this becomes removable. | A workspace needs at least one admin, and Dana Reyes is the only one. Make another person an admin first. | X2: no direction on the screen; the fix by name | `workspace-last-admin` |
| No seats left. | unchanged | disabled button has its reason beside it | `workspace-no-seats` |
| All 5 seats are in use, and an invitation holds a seat until it is accepted. | unchanged | reason for the disabled button | `workspace-no-seats` |
| Remove somebody from the list below, or change the number of seats on Plan and seats. | Remove a person from Members, or change the number of seats on Plan and seats. | X2: name the list, no direction; D13 | `workspace-no-seats` |
| Marcus Hale | not ours | customer content | `workspace`, `workspace-invitation-pending`, `workspace-last-admin`, `workspace-no-seats` |
| sam@northwind.com | not ours | customer content | `workspace-invitation-pending`, `workspace-no-seats` |
| Ana Ferreira | not ours | customer content | `workspace-no-seats` |

### Plan and seats

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Plan and seats - Plumb | unchanged | title matches H1 | `plan-and-seats` |
| Seats on this plan | unchanged | field label | `plan-and-seats` |
| Update seats | unchanged | verb plus object, drawn quiet | `plan-and-seats` |
| What a seat costs | unchanged | heading | `plan-and-seats` |
| A seat | unchanged | row label | `plan-and-seats` |
| Price not set | Price not set yet | X4: say what is missing | `plan-and-seats` |
| Billing period | unchanged | row label | `plan-and-seats` |
| Not set | Not set yet | X4: say what is missing | `plan-and-seats` |
| Nothing is shown here until the price of a seat is decided. | The price of a seat appears here once it is set. | X1: say what is there, no inner decision | `plan-and-seats` |
| What is not charged for | unchanged | principle 4: a promise about money | `plan-and-seats` |
| Readers | unchanged | row label | `plan-and-seats` |
| Never charged for, and never counted as seats. A reader opens a card at its link and has no account. | Never charged for, and never counted as seats. Anyone with the link can open the card. They do not need an account. | fixed wording for readers | `plan-and-seats` |
| Metrics | unchanged | D17 row label | `plan-and-seats` |
| Not capped. Filling the registry is not billed for. | No limit on the number of metrics, and no charge per metric. | D17: no "registry"; principle 3 | `plan-and-seats` |
| Price and invoicing | (removed) | said in the sheet above. Owner, 2026-12-30 | `plan-and-seats` |
| Neither is decided yet. The seat model is an open question in the research, and nothing is shown here until it is answered. | (removed) | the same sheet. Owner, 2026-12-30 | `plan-and-seats` |

### Product page

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Plumb: every number with its source and owner | unchanged | SEO title, 45 chars, vocabulary fits | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down` |
| Plumb keeps the definition of every metric in one place and shows, right beside the number, where it came from, how fresh it is and who declared it. | Plumb keeps one definition of every metric and shows, beside the number, where it came from, how old it is and who owns it. | D2: owner, not declared | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Sign in | unchanged | fixed button wording | `product-page`, `product-page-card-down`, `cookie-notice` |
| Every number carries its source, its age and the person who defined it | Every number carries its source, its age and its owner | D2: the owner may not be who wrote the definition | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Two people arrive at a meeting with different numbers for the same thing, and the next half hour goes on working out whose number is right. | Two people bring different numbers for the same thing to a meeting, and the next half hour goes to working out which one is right. | American English, plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Open a real card at its own permanent link. No account, and the value is queried from the source when the page is opened. | Open an example card at its permanent link. You do not need an account. The number is queried from its source when the card is opened. | D4, D5; one word for the number; step 8 | `product-page`, `product-page-card-down`, `cookie-notice` |
| Open a live example card | Open an example card | D4, fixed button wording | `product-page`, `product-page-card-down`, `cookie-notice` |
| Your workspace is already set up, so this page has nothing to sell you. | You are signed in, and your workspace is set up. | X1: our reasoning cut | `product-page-analyst` |
| Go to your metrics | unchanged | D17, verb and object | `product-page-analyst` |
| Your metrics are where you left them. | Your definitions are in Metrics. | say what is there | `product-page-analyst` |
| There is nothing to read yet. A first run starts by connecting one source. | You have no metrics yet. Start by connecting a source. | empty state: what is missing, then the next step | `product-page-no-workspace` |
| Connect a source | unchanged | D9, fixed wording | `product-page-no-workspace` |
| A first run starts at one source. | Your first metric needs a source. | our term 'first run' removed | `product-page-no-workspace` |
| Two people, two numbers, half an hour | unchanged | says the problem plainly | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| The number in the deck came from somewhere. The person presenting it usually did not compute it, often cannot see the pipeline behind it, and has no way to check it in the moment they are asked. So the meeting stops being about the decision and becomes about the figure. | The person presenting a number usually did not compute it and often cannot see how it was built. When somebody asks about it in the meeting, they have no way to check. The meeting turns to the figure, and the decision waits. | no 'pipeline' for readers; stop-slop: binary contrast removed | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| What Plumb puts next to a number | unchanged | plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| The definition in plain words, so the number means one thing. | unchanged | plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Its state, said in words rather than in a colour: when it was computed, whether the source could be reached, whether the definition changed since this number was sent. | Its state, in words: the time the number belongs to, whether the source is down, and whether the definition changed after a link was made. | D6, D14, D18, principle 4 | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| The name and the date on the claim, so there is a specific person to ask. | The owner and the date of the definition, so you know who to ask. | D2; 'claim' is our word | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| And one permanent link per metric, so the answer travels instead of being re-explained. | One permanent link per metric, which you can send instead of explaining the number again. | person as the actor | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| We store definitions, not your data | We keep no copy of your data rows | D16: keeps, data rows; a promise the reader would doubt | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Plumb holds definitions, lineage and ownership. It does not hold copies of your rows. The value is queried from your own warehouse at the moment somebody reads it, which keeps your data on your infrastructure and keeps our compliance surface on ours. | Plumb keeps definitions, owners and connection settings. A number is queried from your source, such as Snowflake, BigQuery or Postgres, when somebody opens the card. Your data rows stay in your source. | D1, D16; our compliance reasoning cut | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Trust and security | unchanged | says where it goes | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Questions | unchanged | plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Do readers need an account? | Do people need an account to read a number? | 'reader' only when speaking to the analyst | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| No. A metric card opens at its permanent link with no account at all. | No. Anyone with the link can open the card. They do not need an account. | fixed wording for readers | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Is this a BI tool? | unchanged | the question a buyer asks | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| No. Plumb does not build dashboards and does not visualise data. It makes a single number defensible. | No. Plumb does not build dashboards or visualize data. A card shows one number with its definition, source, age and owner. | do not promise, say what a card shows; D18 | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Where does the number come from? | unchanged | plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| Your warehouse, queried when the card is opened. Snowflake, BigQuery and Postgres in the first release. | From your own source, queried when somebody opens the card. Plumb works with Snowflake, BigQuery and Postgres. | D1; 'first release' is our process | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| What happens when the source is down? | unchanged | plain | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| The card says so, in words, and still shows the definition, the owner and the time of the last successful run. It does not show a stale number and it does not show a dash. | The card says that the source is down and shows no value. You still see the definition, the owner and the time of the last successful run. | principle 4: say what is there | `product-page`, `product-page-analyst`, `product-page-no-workspace`, `product-page-card-down`, `cookie-notice` |
| The card above is the component, not a picture of it. | The card above is an example. | X1: 'component' is our word | `product-page`, `product-page-card-down`, `cookie-notice` |

### Privacy policy

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Privacy policy: what Plumb stores and what it never does | Privacy policy: what Plumb keeps and what it does not | D16: keeps | `privacy` |
| Plumb keeps metric definitions, owners and connection settings. It keeps no copy of your data rows and nothing that identifies the people who read a number. | Plumb keeps definitions, owners and connection settings. It keeps no copy of your data rows and no record of who opens a card. | D16 short list; the old claim also covered signed-in readers, whose name and email are kept | `privacy` |
| Privacy policy | unchanged | H1 matches the rail | `privacy` |
| What does Plumb store about your data? | What does Plumb keep about your data? | D16: keeps | `privacy` |
| Definitions, owners and connection settings. No copy of your data rows. A number is queried from your source when somebody reads it and is not kept afterwards. | Definitions, owners and connection settings. We keep no copy of your data rows. A number is queried from your source when somebody opens the card, and it is not kept afterwards. | fixed data promise; D16 | `privacy` |
| What does Plumb store about the people who read a number? | What does Plumb keep about the people who read a number? | D16: keeps | `privacy` |
| Nothing that identifies you. A card is opened at a permanent link with no account. We count how often a metric is opened, and that count names nobody. | Anyone with the link can open the card. They do not need an account, and nothing that identifies them is kept. We count how often a metric is opened, the state it showed and how often its source was opened, without who opened it. For people who sign in, we keep their name and work email. | fixed reader wording; full list includes name and work email. Changed by the owner on 2026-12-26 after the second audit; the frozen wireframe keeps the old words | `privacy` |
| What does Plumb hold, and what does it never hold? | What does Plumb keep, and what does it never keep? | D16: one verb, keeps | `privacy` |
| Metric definitions, in words | Metric names and definitions, including the previous one, and the query behind each | brief: full list of what we keep, four items. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `privacy`, `trust-security`, `trust-security-document` |
| Owners, and the date on each claim | The owner and date of each definition, who saved it, and a contact for questions if the owner gave one. For a deleted metric: its name, its owner, who deleted it and the date | brief: full list of what we keep, four items. Changed by the owner on 2026-12-24 and 2026-12-29; the frozen wireframe keeps the old words | `privacy`, `trust-security`, `trust-security-document` |
| Connection settings, with secrets write-only | Connection settings, with secrets nobody can read back, and the times of the last successful run and of its data | brief: full list of what we keep, four items. Changed by the owner on 2026-12-26 after the second audit; the frozen wireframe keeps the old words | `privacy`, `trust-security`, `trust-security-document` |
| The link a card was sent as | The name and work email of people who sign in. How often a metric is opened, the state it showed and how often its source was opened, without who opened it | brief: full list of what we keep, four items; old item was false. Changed by the owner on 2026-12-26 after the second audit; the frozen wireframe keeps the old words | `privacy`, `trust-security`, `trust-security-document` |
| We hold | We keep | D16 | `privacy`, `trust-security`, `trust-security-document` |
| We do not hold | We do not keep | D16 | `privacy`, `trust-security`, `trust-security-document` |
| Any copy of your data rows | unchanged | principle 4: a promise the reader would doubt | `privacy` |
| Any credential in readable form, including on our own screens | unchanged | principle 4: a promise the reader would doubt | `privacy` |
| Anything that identifies who opened a card. No cookie, no device identifier, no per-reader log | unchanged | principle 4: a promise the reader would doubt | `privacy` |
| Values as history. There is one last-run timestamp per metric, and it is overwritten | Past values. We keep only two times for each metric, the last successful run and the time of its data, and the next ones replace them | D6: Last successful run. Changed by the owner on 2026-12-26 after the second audit; the frozen wireframe keeps the old words | `privacy` |
| Placeholder, not copy | Not published yet | X1, X4 | `privacy`, `terms` |
| The legal body of this policy is counsel's deliverable. It is not drafted at this stage, because text written here would read like a policy and bind nobody. The three answers above are the product's own claims about its architecture, and they are what the finished document has to carry. | The full text of this privacy policy is not published yet. The answers above say what Plumb keeps and what it does not keep. | X1: our process off the screen | `privacy` |

### Terms of service

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Terms of service for Plumb | unchanged | already follows voice.md | `terms` |
| The terms that govern use of Plumb, including the clause that a prior agreement signed with us takes precedence over these. | unchanged | already follows voice.md | `terms` |
| Terms of service | unchanged | already follows voice.md | `terms` |
| Which agreement takes precedence? | unchanged | already follows voice.md | `terms` |
| If a prior agreement is in effect between your company and Plumb, that agreement takes precedence over these terms. In this market the contract is usually signed before anybody logs in, and the sign-in screen carries the same clause in the same words. | If a prior agreement is in effect between your company and Plumb, that agreement takes precedence over these terms. The sign-in screen says the same. | X1: reasoning cut | `terms` |
| The body of these terms is counsel's deliverable and is not drafted at this stage. What is fixed here is the shell it arrives on: one H1 with the document's name, the last-updated date directly under it, the rail to the other documents, and one column of prose capped for reading. | The full text of these terms is not published yet. | X1 | `terms` |
| The section headings of the finished document are written as questions wherever the content allows it, which is the rule this map applies to all four pages. | To ask about them, write to support@plumb.app. | X1; element kept, filled with the existing support address; step 8 | `terms` |

### Trust and security

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Trust and security at Plumb: we never copy your data rows | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Plumb stores metric definitions, owners and connection settings. Numbers are queried from your warehouse at read time and no copy of your rows is kept. | Plumb keeps definitions, owners and connection settings. A number is queried from your source when a card is opened. We keep no copy of your data rows. | D1, D16 | `trust-security`, `trust-security-document` |
| What Plumb stores, and what it never touches | What Plumb keeps, and what it does not | D16; Plumb does query the source, so "never touches" overstated | `trust-security`, `trust-security-document` |
| Your numbers are queried from your warehouse when somebody reads them. No copy is kept. | Plumb keeps no copy of your data rows. A number is queried from your source, such as Snowflake, BigQuery or Postgres, when somebody opens the card. | D1; first public mention names examples | `trust-security`, `trust-security-document` |
| No copy of your data rows | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| What Plumb is, if you are reading this before you have seen the product. | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Plumb keeps the definition of a metric, the name of the person who declared it, the date they did, and the settings needed to reach your warehouse. It does not keep your data. When somebody opens a number card, the value is queried from your source at that moment and shown with the time it was read. There is no cached copy to leak and no export to secure. | Plumb keeps the definition of a metric, the name of its owner, the date it was defined and the settings needed to reach your source. It does not keep your data rows. When somebody opens a number card, the value is queried from your source at that moment and shown with the time it was queried. | D1, D2, D6; step 8 | `trust-security`, `trust-security-document` |
| What we hold and what we do not | What we keep and what we do not | D16 | `trust-security`, `trust-security-document` |
| Any copy of a customer's data rows | Any copy of your data rows | reader is "you" | `trust-security`, `trust-security-document` |
| Values as history. There is one last-run timestamp per metric, overwritten | Past values. We keep only two times for each metric, the last successful run and the time of its data, and the next ones replace them | D6. Changed by the owner on 2026-12-26 after the second audit; the frozen wireframe keeps the old words | `trust-security`, `trust-security-document` |
| Any credential in readable form, including on our own screens | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Anything that identifies who opened it. No cookie, no device identifier, no per-reader log. One anonymous counter on the metric, naming nobody, and it is never shown in the product | Anything that identifies who opened a card. No cookie, no device identifier, no per-reader log. The counts name nobody and are never shown in the product | "it" lost its referent with the new list | `trust-security`, `trust-security-document` |
| How people sign in | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Certifications, including the one we do not have yet | Certifications | principle 4, or a claim with no source; step 8 | `trust-security`, `trust-security-document` |
| SSO over OIDC and SAML: in the product today | Sign-in: SSO over OIDC and SAML | principle 4, or a claim with no source; step 8 | `trust-security`, `trust-security-document` |
| SOC 2 Type II: not held yet | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Sign-in is through your identity provider over OIDC or SAML. Plumb holds no passwords, so there is nothing here for a password to be stolen from. Warehouse credentials are written to us and never read back, including by us on our own screens. | You sign in through your identity provider over OIDC or SAML. Plumb keeps no passwords. Nobody can read back the credentials for your source, including us on our own screens. | D1, D16; step 8 | `trust-security`, `trust-security-document` |
| SOC 2 Type II is a goal and not yet a fact, and that is stated here rather than left to be discovered during a review. What is true today is the architecture above, and it is the reason the review is shorter than it would otherwise be. | We do not have SOC 2 Type II yet. It is a goal. What is true today is described above. | X1; unproven "shorter review" claim cut | `trust-security`, `trust-security-document` |
| There is no third certification quietly left off this list. When one is held, it is named here with the date it was issued. | When we hold a certification, it is named here with the date it was issued. | principle 4 | `trust-security`, `trust-security-document` |
| Subprocessors | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| What it does | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Who, and what it can reach | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Who | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Identity, sign-in for analysts | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| An SSO provider, WorkOS or Auth0, not yet chosen. Sees an email address and a workspace, never a definition and never a number | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Application hosting | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Not yet chosen. Holds definitions, owners and connection settings, and no data rows, because there are none to hold | Not yet chosen. It will keep what is listed under "We keep" above, and no copy of your data rows | D16; old short list understated what hosting would keep | `trust-security`, `trust-security-document` |
| Your warehouse | Your source | D1 | `trust-security`, `trust-security-document` |
| Yours, not ours. Snowflake, BigQuery or Postgres, reached at read time with the credentials you gave us | Yours, not ours. Snowflake, BigQuery or Postgres, queried when a card is opened, with the credentials you gave us | plain words, D6 | `trust-security`, `trust-security-document` |
| This list is named in full and dated on the page. Where a supplier is not chosen yet, it says so rather than being left out. | Where a supplier is not chosen yet, this list says so. | the page shows no date for the list | `trust-security`, `trust-security-document` |
| Policies | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Privacy policy | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Terms of service | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Subprocessors | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Reporting a vulnerability | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Documents for your review | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Write to security@plumb.app. One route, always open, and no form stands in front of it. Every report is answered by a person. | Write to security@plumb.app. A person answers every report. | principle 2; step 8 | `trust-security`, `trust-security-document` |
| Everything needed to complete a security review is on this page. Documents are the one place we ask who you are, and only for the ones that legally need an NDA. | This page lists what we have for a security review. We ask who you are only for documents that need an NDA. | plain words | `trust-security` |
| How Plumb reaches your warehouse. | How Plumb reaches your source. | D1 | `trust-security`, `trust-security-document` |
| Open, nothing asked. The document itself is not part of the prototype. | Not published yet. To ask about it, write to support@plumb.app. | X1; step 8 | `trust-security` |
| Open, nothing asked. | Not published yet. To ask about it, write to support@plumb.app. | the documents are not linked or published; step 8 | `trust-security-document` |
| The subprocessor list above, as a document. | unchanged | already follows voice.md | `trust-security`, `trust-security-document` |
| Our completed security questionnaire. | Security questionnaire. | principle 4, or a claim with no source; step 8 | `trust-security` |
| Needs an NDA, so it asks for your details. | unchanged | already follows voice.md | `trust-security` |
| Request a document | unchanged | already follows voice.md | `trust-security` |
| Two of these need an NDA and ask for your details. Everything else on this page does not. | The security questionnaire and the data processing agreement need an NDA, so we ask for your details. | only one NDA document is listed above, the form has two | `trust-security` |
| Everything needed to complete a security review is on this page. The two open documents are linked below and ask nothing. The questionnaire needs an NDA, so this is where we ask who you are, and it is the only form on the page. | This page lists what we have for a security review. The questionnaire and the data processing agreement need an NDA, so the form asks who you are. | no links exist; two NDA documents | `trust-security-document` |
| Request a document under NDA | unchanged | already follows voice.md | `trust-security-document` |
| Document | unchanged | already follows voice.md | `trust-security-document` |
| Our completed security questionnaire | Security questionnaire | principle 4, or a claim with no source; step 8 | `trust-security-document` |
| Our data processing agreement | unchanged | already follows voice.md | `trust-security-document` |
| Name | unchanged | already follows voice.md | `trust-security-document` |
| Work email | unchanged | already follows voice.md | `trust-security-document` |
| Company | unchanged | already follows voice.md | `trust-security-document` |
| Request the document | unchanged | already follows voice.md | `trust-security-document` |
| Cancel | unchanged | already follows voice.md | `trust-security-document` |
| Asked because the document is covered by an NDA, not to reach you later. | We ask because an NDA covers the document, not to contact you later. | "we" for a promise | `trust-security-document` |
| There is no SOC 2 Type II report to request. The certification is not held yet, and that is said above rather than left for a review to discover. | removed | X1; step 8 | `trust-security`, `trust-security-document` |

### Pricing

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Plumb pricing: analysts pay, readers never do | unchanged, until 2026-12-31 | SEO title, keeps the intent | `pricing` |
| Seats for the people who write metric definitions. Reading a number with its source, its age and its owner is free, and the metric count is not capped. | Seats for the people in your workspace. Reading a number with its source, its age and its owner is free, and the metric count is not capped. | vocabulary fits, 140 chars | `pricing` |
| What Plumb costs, and what it never charges for | unchanged | SEO H1 from the node | `pricing` |
| Seats for the people who write definitions. Everyone who reads a number is free. | You pay for each person in your workspace. Reading a number is free. | person as the actor. Owner, 2026-12-30 | `pricing` |
| Plumb charges for the people who define metrics, and for nobody else. An analyst who connects a source, writes what a metric means and puts their name on it holds a seat. Everyone who opens a number card, reads its definition, checks where the figure came from and passes it on does so without an account and without a licence. | A seat is for a person who can sign in to your workspace, or who is invited to it. A name on a metric does not take a seat. Anyone with the link can open the card, read the definition, see where the number came from and send it on. They do not need an account or a license. | D2, D3, D15, D18 | `pricing` |
| What Plumb is | unchanged | D: link says where it goes | `pricing` |
| , if you have not seen the product yet. | unchanged | plain | `pricing` |
| The plans | unchanged | plain | `pricing` |
| Team | unchanged | plan name | `pricing` |
| $ per analyst / month | Seat pricing is not set yet. | X4: say plainly what is missing | `pricing` |
| Unlimited metrics | unchanged | states what the plan includes | `pricing` |
| Unlimited readers | unchanged | states what the plan includes | `pricing` |
| SSO over OIDC and SAML | unchanged | states what the plan includes | `pricing` |
| One workspace | unchanged | states what the plan includes | `pricing` |
| Enterprise | unchanged | plan name | `pricing` |
| Custom | unchanged | states the fact | `pricing` |
| Everything in Team | unchanged | states the fact | `pricing` |
| A SOC 2 report when the certification is held. It is  | A SOC 2 Type II report after certification. We are  | person as the actor | `pricing` |
| not held yet | not certified yet | person as the actor | `pricing` |
| A named contact for support | unchanged | states the fact | `pricing` |
| What is never charged for | What we never charge for | active voice | `pricing` |
| Never charged for | (removed) | the heading above says the same. Owner, 2026-12-30 | `pricing` |
| Readers. | unchanged | speaking to the buyer | `pricing` |
| Any number of them, on any plan. | unchanged | plain | `pricing` |
| The number of metrics. | unchanged | plain | `pricing` |
| There is no cap and no tier that raises one. | There is no cap on any plan. | no word of 'tier' games, say the fact | `pricing` |
| The number of times a card is opened. | unchanged | plain | `pricing` |
| Reading is not metered. | Opening a card never adds to your bill. | plain words for 'metered' | `pricing` |
| That is a decision about how this product grows rather than a promotion. A number is worth more the more people can see where it came from, so charging the people who look at it would be charging for the thing that makes it useful. The number of metrics in a workspace is not capped for the same reason: a registry that costs more as it fills up is a registry that stays empty. | More people reading a number does not change what you pay. Neither does defining more metrics. | X1: our reasoning cut; D17 'registry' | `pricing` |
| What a reader can do without an account | What you can do without an account | address the visitor as 'you' | `pricing` |
| Without an account, free | unchanged | column label | `pricing` |
| Needs a seat | unchanged | column label | `pricing` |
| Open a number card at the link somebody sent | Open a number card from a link somebody sent | plain | `pricing` |
| Connect a warehouse as a source | Connect a source | D1, D9 | `pricing` |
| Read the definition, the owner and the date on it | unchanged | D2 | `pricing` |
| Write a definition, or change one | Define a metric, or edit one | D7, D8 | `pricing` |
| Open where the number came from | See where the number came from | D3 | `pricing` |
| Put your name on a definition as its owner | Own a metric | D2 | `pricing` |
| Send the number on as a link | Send the number to somebody as a link | D15 | `pricing` |
| Invite another analyst into the workspace | Invite people to the workspace, as an Admin | only an Admin invites. Owner, 2026-12-30 | `pricing` |
| One axis, and it is the only one that matters here: what a person can do without paying. That list is the whole free tier, and it is also the product's argument. | (removed) | the label of each pair says it already, and a phone has no columns. Owner, 2026-12-30 | `pricing` |
| Questions about billing and about what we store | Questions about billing and what we keep | D16: keeps | `pricing` |
| Does Plumb store my data? | Does Plumb keep my data? | D16: keeps | `pricing` |
| No. Plumb keeps definitions, owners and connection settings. The value is queried from your source at the moment somebody reads it and no copy of your rows is kept. | No. Plumb keeps definitions, owners and connection settings. We keep no copy of your data rows. A number is queried from your source when somebody opens the card. | fixed data promise | `pricing` |
| The detail is on  | More on  | plain | `pricing` |
| trust and security | unchanged | says where it goes | `pricing` |
| What counts as a seat? | unchanged | plain | `pricing` |
| A person who connects a source, writes a definition or puts their name on one. Opening a card, reading its definition, checking where the figure came from and passing it on is not a seat and never becomes one. | A person who can sign in to your workspace, or who is invited to it. A name on a metric does not take a seat. Opening a card, reading its definition, seeing where the number came from and sending it on never takes a seat. | D2, D3, D15 | `pricing` |
| Sign in to start a workspace | Ask for a workspace | verb and object. In the MVP Plumb creates the first workspace on request, so the button leads to Support and contact, 6.7. Owner, 2026-12-28 | `pricing` |
| Sign-in is through your identity provider. By signing in you agree to the  | (nothing) | person as the actor. The button is "Ask for a workspace" now, and the agreement lives on sign-in. Owner, 2026-12-29 | `pricing` |
| Terms of service | (nothing) | goes with the sentence above it | `pricing` |
| , and what we store is set out in the  | What we keep is in the  | D16. The line under the button is only "What we keep is in the Privacy policy." Owner, 2026-12-29 | `pricing` |
| Privacy policy | unchanged | sentence case | `pricing` |

### Documentation

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| How Plumb definitions are written and read | unchanged | already follows voice.md | `documentation` |
| A definition in Plumb is a sentence, not a formula. This is how one is written, and what the states beside a number mean when you read it. | unchanged | already follows voice.md | `documentation` |
| Documentation | unchanged | already follows voice.md | `documentation` |
| How is a definition written? | unchanged | already follows voice.md | `documentation` |
| A definition in Plumb is a sentence, not a formula. It says what the metric counts, on what, and over what period, in words somebody outside the data team can check. | unchanged | already follows voice.md | `documentation` |
| The query underneath it is what makes it executable, and the reader never sees it. When the definition changes, everybody holding a link to that number is told what it used to say. | The query behind the definition is what produces the number. Readers never see it. When the definition changes, the card says so to anyone with an earlier link. | principle 3; D14 | `documentation` |
| Weekly active accounts, as it stands today: | unchanged | already follows voice.md | `documentation` |
| What do the states beside a number mean? | unchanged | already follows voice.md | `documentation` |
| Three states, and there is no fourth. A number with nothing wrong carries its age, not a badge saying it is fine. | A number with nothing wrong shows its age. When something is different, the card says what. | principle 4; the old count contradicted the four rows below | `documentation` |
| As of | Data as of | state names | `documentation` |
| Source is down | unchanged | state names | `documentation` |
| Definition changed | unchanged | state names | `documentation` |
| The query ran and returned a value. The card says how old it is and what cadence is expected: as of 14:05, 20 minutes ago, expected hourly. | The query ran and returned a value. The card says how old the number is when the query returns the time of its data: Data as of 2:05 PM, 20 minutes ago. Expected hourly. | Vocabulary: no cadence; D18 time | `documentation` |
| The source could not be reached when you opened the card. You still get the definition, the owner and the last successful run. No value at all, because we keep no copy of it. | The source could not be reached when you opened the card. You still see the definition, the owner and the last successful run. No value can be shown, because we keep no copy of your data rows. | D12: reason follows | `documentation` |
| The current definition differs from the one your link carried. You get the current value, the current definition and what it used to say. | The definition changed after your link was made. You see the current value and the current definition. If your link was made with the previous definition, you see that one too. | D14. Owner, 2026-12-27 | `documentation` |
| The query returned nothing | The query ran and returned nothing | D10 | `documentation` |
| The query ran and no rows came back. You get the definition, the owner and the time it ran, and never a zero. | No rows came back. You see the definition, the owner and when the source was queried. It is never shown as zero. | states: never a zero; D6 Queried | `documentation` |
| More than one can be true at once, and both are shown. A source that is down and a definition that changed appear together, the source first. An empty result and a changed definition appear together, the empty result first. A source that cannot be reached cannot return an empty result, so that pair never happens. | Two states can be true at once, and the card shows both. When the source is down and the definition changed, the source comes first. When the query returned nothing and the definition changed, the empty result comes first. | principle 3; our reasoning cut | `documentation` |
| No state carries a severity, an owner to chase or anything to close, and no score is computed from them. A state ends when the fact underneath it ends. | A state ends when the fact behind it ends. Plumb does not turn states into a score. | principle 4 | `documentation` |

### Support and contact

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Support and contact at Plumb | unchanged | already follows voice.md | `support`, `support-sent` |
| How to reach a person at Plumb, what to expect, and where to report a security issue. | unchanged | already follows voice.md | `support`, `support-sent` |
| Support and contact | unchanged | already follows voice.md | `support`, `support-sent` |
| How do you reach a person? | unchanged | already follows voice.md | `support`, `support-sent` |
| What happens after you write? | unchanged | already follows voice.md | `support`, `support-sent` |
| Where do you report a security issue? | unchanged | already follows voice.md | `support`, `support-sent` |
| A person answers on working days, and the reply carries their name and the date it was written. There is no queue number and nothing to track. | A person replies on working days. The reply carries their name and the date it was written. | principle 4; voice.md Banned | `support`, `support-sent` |
| Write to support@plumb.app, or use the form below. Both arrive in the same place. | unchanged | already follows voice.md | `support` |
| Send a message | unchanged | already follows voice.md | `support` |
| Your email | unchanged | already follows voice.md | `support` |
| What you need | unchanged | already follows voice.md | `support` |
| Send message | unchanged | already follows voice.md | `support` |
| Write to security@plumb.app. That route is always open and does not go through the form above. | Write to security@plumb.app. That address is always open and is separate from the form above. | plain words | `support` |
| Write to support@plumb.app, or use the form on this page. Both arrive in the same place. | Write to support@plumb.app. Messages from the form on this page arrive in the same place. | the form is not on screen after sending | `support-sent` |
| Message sent | unchanged | already follows voice.md | `support-sent` |
| Nothing else is needed from you. If it is urgent, writing again to support@plumb.app adds to the same thread. | If it is urgent, writing again to support@plumb.app adds to the same thread. | principle 4, or a claim with no source; step 8 | `support-sent` |
| Your message was sent. The reply goes to the address you gave, from a person, with their name on it. | Your message was sent. A person replies to the address you gave, and the reply carries their name. | principle 2: the person acts | `support-sent` |
| Write to security@plumb.app. That route is always open and does not go through the form. | Write to security@plumb.app. That address is always open and is separate from the form. | plain words | `support-sent` |

### 404

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| There is no number at this link - Plumb | unchanged | already follows voice.md | `error-404`, `error-404-signed-in` |
| There is no number at this link | unchanged | H1, D5 link | `error-404`, `error-404-signed-in` |
| A number card was expected at this address. | This link pointed to a number card. | D5: link | `error-404`, `error-404-signed-in` |
| Two things could have happened. | Dana Reyes deleted this metric on August 11. | D13, X2: say what happened | `error-404`, `error-404-signed-in` |
| The link may have expired, or the metric may have been removed. We cannot tell which from here. | Links to this metric no longer work. | X2: links do not expire | `error-404`, `error-404-signed-in` |
| The metric that was here | unchanged | already follows voice.md | `error-404`, `error-404-signed-in` |
| Removed by Dana Reyes on 3 August. | Owner: Dana Reyes, Analytics. | brief; date stated once, above | `error-404`, `error-404-signed-in` |
| She declared this metric, so she is the person to ask. | If somebody sent you this link, you can ask them about it. | X3; no promise of an answer; node 7.1: ask the sender | `error-404`, `error-404-signed-in` |
| Back to the registry | Back to metrics | D17 | `error-404-signed-in` |

### 500

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Something broke on our side - Plumb | unchanged | already follows voice.md | `error-500` |
| Something broke on our side | unchanged | H1: states it is on our side | `error-500` |
| This is Plumb failing, not your data. | Plumb failed to load this page. | states: error only we can fix | `error-500` |
| Nothing was shown to you. | Your source is not the cause. | voice.md example | `error-500` |
| We did not reach your source, so there is no number on this page to doubt. Plumb keeps no copy of your values, so there is no old figure behind this either. | No number was shown. Plumb keeps no copy of your data rows. | D16; no repeat of the line above; step 8 | `error-500` |
| Try this link again | Try again | D11 | `error-500` |

### Maintenance

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Plumb is down for maintenance - Plumb | unchanged | already follows voice.md | `maintenance` |
| Plumb is down for maintenance until 03:00 UTC | Plumb is down for maintenance until 3:00 AM UTC | D18 time format | `maintenance` |
| Definitions, owners and links are unreachable while this window is open. | Cards, links and definitions cannot be opened until maintenance ends. | principle 3 | `maintenance` |
| Your data is not affected. | unchanged | principle 4: a promise the reader would doubt | `maintenance` |
| Plumb holds definitions and owners, not your numbers. Your warehouse is untouched and is still answering everybody else. | Plumb keeps no copy of your data rows. Maintenance on Plumb does not touch your source. | D1, D16; unverifiable "answering everybody else" cut | `maintenance` |
| Try again | unchanged | D11 | `maintenance` |

### Cookie notice

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Cookie notice on Plumb: every number with its source and owner | Plumb: every number with its source and owner | over 60 chars; the banner is a layer on the product page | `cookie-notice` |
| Node 7.4, the cookie notice, rendered where it lives: pinned to a page of the public surface. | Plumb keeps one definition of every metric and shows, beside the number, where it came from, how old it is and who owns it. | X1: our process on screen; same as the host page | `cookie-notice` |
| Plumb uses cookies on this page to measure how the site is used. | unchanged | states the fact | `cookie-notice` |
| Accept | Accept cookies | fixed wording, equal weight | `cookie-notice` |
| Decline | Decline cookies | fixed wording, equal weight | `cookie-notice` |
| Cookie notice | unchanged | aria-label names the region | `cookie-notice` |

### Repair round, 2026-12-24

Strings added when the owner opened the wireframes for one round after the audit. Everything else on the new pages reuses the rows above: `source-layer-*` and `send-*` repeat the state of their card word for word. Removed in the same round: the owner-only card (node 2.10, ПОТІМ) and the promise to pay by invoice, which nobody had decided.

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| (nothing) | Data as of 9:05 AM, 5 hours ago | the age of an overdue number | `number-card-overdue` |
| (nothing) | Later than expected | owner's decision of 2026-12-24: about the data against its own cadence, never a verdict | `number-card-overdue`, `metric-registry`, `documentation` |
| (nothing) | The source answered, but its data has not been updated since 9:05 AM. | says what is true, and that the source is not down | `number-card-overdue`, `source-layer-overdue`, `send-overdue` |
| (nothing) | The source answered, but its data is older than it should be by now. You still see the number, its age and when it was queried. | the same state, explained | `documentation` |
| (nothing) | Questions: analytics@northwind.com | owner's decision of 2026-12-24. A route, not a promise that somebody answers. No contact, no line | `number-card`, `number-card-source-down`, `number-card-empty`, `number-card-definition-changed` |
| (nothing) | Contact for questions | field label is a noun | `define-metric`, `define-metric-running`, `define-metric-ran`, `define-metric-error`, `define-metric-editing` |
| (nothing) | optional | marks the one field that may stay empty | `define-metric` |
| (nothing) | Anyone who opens the card sees this. Use an address your team shares. | hint: who will see it, then how to fill it | `define-metric`, `define-metric-editing` |
| (nothing) | 2:25 PM ET, when you opened this page. The query returned nothing | what came back, beside when | `source-layer-empty`, `source-layer-empty-and-changed` |
| (nothing) | The query returned nothing right now. The card shows its state at the moment it is opened. | what the recipient will meet | `send-empty`, `send-empty-and-changed` |
| (nothing) | The query returned 18,432. | the number before a name goes on it | `define-metric-ran` |
| (nothing) | Queried at 2:25 PM. Check the number, then save the metric. | principle 1 in a preview, then the next step | `define-metric-ran` |
| (nothing) | Queried 2:25 PM | the drawing over the form, beside the number: a time without a word reads as the age of the number | `define-metric-ran`, in colour |
| (nothing) | Define a metric, the query returned a value - Plumb | title | `define-metric-ran` |
| (nothing) | Delete Weekly active accounts? | dangerous action: the question names the object | `define-metric-delete` |
| (nothing) | Every link to this metric will stop working. Readers will see its name, its owner, your name and the date you deleted it. This cannot be undone. | the consequence, in the words of the 404. Written at step 8, drawn 2026-12-24. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `define-metric-delete` |
| (nothing) | Delete a metric - Plumb | title | `define-metric-delete` |
| Metric saved | Weekly active accounts is saved. Open the card | toast: the fact with the name of the metric, then the next step, because the product starts when somebody else opens the card. Owner, 2026-12-24, after the critique of stage 07. The frozen wireframe keeps the first words | `metric-registry-saved` in `design/` |
| (nothing) | Metrics, metric saved - Plumb | title | `metric-registry-saved` |
| (nothing) | As of 9:05 AM, 5 hours ago. Later than expected | compact form: the age first, always | `metric-registry` |
| (nothing) | As of 2:05 PM, 20 minutes ago. Definition changed August 3 | compact form: the age first, always | `metric-registry`, `metric-registry-search` |
| (nothing) | Snowflake is connected. | success is the fact | `connect-source-connected` |
| (nothing) | Plumb reached xy12345.us-east-1, signed in as plumb_reader and found ANALYTICS. You can save this source. | the same three steps the test named, then the next one | `connect-source-connected` |
| (nothing) | Connect a source, connected - Plumb | title | `connect-source-connected` |
| (nothing) | Edit source | same verb as Edit metric | `connect-source-existing`, `connect-source-existing-down` |
| (nothing) | Edit source - Plumb | title | `connect-source-existing` |
| (nothing) | Edit source, source is down - Plumb | title | `connect-source-existing-down` |
| (nothing) | 8 metrics read from this source. | the consequence, before the change. Metrics are ours to count, readers are not | `connect-source-existing` |
| (nothing) | They keep using the current details until you save new ones. | the consequence. Changed by the owner on 2026-12-24 after the full audit; the frozen wireframe keeps the old words | `connect-source-existing` |
| (nothing) | Source is down. Last successful run: 7:40 AM. | the words of node 0.4 | `connect-source-existing-down` |
| (nothing) | 4 metrics read from this source and show no value now. Test the connection to see what failed. | the consequence, then the step | `connect-source-existing-down` |
| (nothing) | This source cannot be deleted. | the reason stands beside a disabled button | `connect-source-existing`, `connect-source-existing-down` |
| (nothing) | 8 metrics read from it. Delete them or move them to another source first. | what to do first | `connect-source-existing` |
| (nothing) | 4 metrics read from it. Delete them or move them to another source first. | what to do first | `connect-source-existing-down` |
| (nothing) | Delete source | verb plus object | `connect-source-existing`, `connect-source-existing-down` |
| (nothing) | A project ID, a service account with read access, and its key. | BigQuery's own names | `connect-source-existing-down` |
| (nothing) | Service account | BigQuery's own name | `connect-source-existing-down` |
| (nothing) | Service account key | BigQuery's own name | `connect-source-existing-down` |
| (nothing) | Project ID | BigQuery's own name | `connect-source-existing-down` |
| (nothing) | Dataset | BigQuery's own name | `connect-source-existing-down` |
| (nothing) | The number above uses the new definition. | says which of the two definitions counted the value; only where there is a value. Owner, 2026-12-24, after the full audit. In `design/`, the frozen wireframe has no such line | `number-card-definition-changed`, `source-layer-definition-changed`, `send-definition-changed` |
| (nothing) | The recipient will not see this change notice. | the link is stamped when it is made, so the notice stays with the sender. Owner, 2026-12-24, after the full audit. In `design/`, the frozen wireframe has no such line | `send-definition-changed`, `send-down-and-changed`, `send-empty-and-changed` |
| (nothing) | Anyone with the link can open the card. They do not need an account. | the consequence, before Save. Owner, 2026-12-24, after the full audit. In `design/`, the frozen wireframe has no such line | `define-metric` and its states |
| (nothing) | A new query counts as a new definition. If you change it, run it once before you save. | the rule, then what to do. Owner, 2026-12-24, after the full audit. In `design/`, the frozen wireframe has no such line | `define-metric-editing`, `define-metric-delete` |

### Drawings of the product page, stage 07

Hidden from assistive technology. The rest of their words repeat strings above.

| Was | Became | Why | Where |
| --- | --- | --- | --- |
| (nothing) | 21,960 | the same metric counted on users: the second number of the meeting | `product-page` in `design/` |
| (nothing) | Your source | names the side where the rows stay | `product-page` in `design/` |
| (nothing) | Definitions, Owners, Connection settings | the three things Plumb keeps, as a list | `product-page` in `design/` |

### The way past a header, stage 08

| Was | Became | Why | Where |
| --- | --- | --- | --- |
| (nothing) | Skip to content | first stop of the keyboard on a page with a header, seen only then | every page in `design/` with a header or the public bar |

### States drawn at stage 12

Written at step 8 for states the IA names and stage 04 did not draw. They got their pages at stage 12, and the last column names the page. Names and addresses are examples.

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| Toast after sign-out, node 0.3 | You are signed out | success is the fact | `sign-in-signed-out` |
| The host could not be reached, node 3.4 | Plumb could not reach Snowflake. Ask your network admin to allow 52.9.0.0/24, then test again. | what happened, then the fix | `connect-source-error-host` |
| Signed in, but the database is not visible, node 3.4 | Plumb signed in to Snowflake but cannot see ANALYTICS. Give plumb_reader read access to it, then test again. | what happened, then the fix | `connect-source-error-database` |
| The address belongs to no workspace, node 1.3 | northwind.com is not set up with Plumb yet. To add it, write to support@plumb.app. | what happened, then the fix. In the MVP we add the domain ourselves. Owner, 2026-12-26 | `sign-in-error-domain` |
| The identity provider did not answer, node 1.3 | Okta did not answer. Your email address is not the cause. Try again in a few minutes. | what happened, then the fix | `sign-in-error-provider` |
| The query returned more than one value, node 4.6 | The query returned more than one value. Change it to return one. | what happened, then the fix | `define-metric-error-values` |
| The query returned nothing in the form, node 4.6 | The query ran and returned nothing. Check it before you save. | a warning, saving stays possible | `define-metric-ran-empty` |
| (nothing), a changed query with the same text, node 2.5 | Dana Reyes changed the query on August 3. The text is the same. | the second line of the changed state; no previous text is shown | `number-card-query-changed` |
| (nothing), editing a metric when only the query changed, node 4.7 | If you save, cards already sent will show that the query changed. Your name and the date will appear on them. | the consequence, without a promise of a previous text. Owner, 2026-12-24 | `define-metric-editing-query` |
| (nothing), a link older than the previous definition, node 2.5 | The definition changed more than once since this link was made. Dana Reyes changed it last on August 3. | the changed state when the text of the link is no longer kept. Only the current definition is shown. Owner, 2026-12-26 | `number-card-changed-twice` |
| (nothing), the query returned no time of its data, nodes 2.3, 2.7 and 4.1 | Queried at 2:25 PM | the only time we know. No age, no expected cadence, no "Later than expected"; in the source section no rows "Data as of" and "Expected update". Owner, 2026-12-26 and 2026-12-28 | the row: `metric-registry-states`; `number-card-untimed`, `source-layer-untimed` |
| (nothing), a row of a metric whose query returned nothing, node 4.1 | The query ran and returned nothing. Queried at 2:25 PM | an empty metric must not look healthy. Owner, 2026-12-27 | `metric-registry-states` |
| (nothing), an overdue row, node 4.1 | As of 9:05 AM, 5 hours ago. Later than expected. Queried at 2:25 PM | late at the last query, not at the moment of reading. Owner, 2026-12-27 | every page of the registry with this row |
| (nothing), the form when somebody comes from "Ask for a workspace", node 6.7 | Ask for a workspace. Work email. Company. What you need. Send request | the words of the button they pressed; the fields as on Trust and security. Accepted by the owner, 2026-12-29 | `support-workspace` |
| (nothing), after it is sent, node 6.7 | Your request was sent. A person replies to the address you gave, and the reply carries their name. | as after a message, with no promise of a time | `support-workspace-sent` |
| (nothing), after "Request the document", node 6.2 | Your request was sent. A person writes to the address you gave about the NDA and the document. | the fact, then what comes next. Owner, 2026-12-29 | `trust-security-sent` |
| (nothing), the card of a signed-in analyst for 30 days after a change, nodes 2.1 and 0.4 | Definition changed August 3 | the words of the registry, beside the definition. Owner, 2026-12-27 | `number-card-analyst-changed` |

**Accepted by the owner, 2026-12-29, drawn at stage 12.** Written for the five states and two messages that had no words.

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| (nothing), the registry cannot be reached, node 4.1 | Plumb could not load your metrics. Try again. Search does not work until they load. | what happened, then the step. Never an empty result | `metric-registry-unreachable`. "Try again" is the button |
| (nothing), the registry after a metric was deleted, node 4.1 | Weekly active accounts is deleted. Its links now say who deleted it and when. | toast: the fact, then what a reader will see | `metric-registry-deleted` |
| (nothing), confirming the deletion of a source with no metrics, node 3.2 | Delete Snowflake, ANALYTICS.PROD? No metric reads from this source. Plumb will delete its connection settings and its key. This cannot be undone. Delete source. Cancel | the question names the object, then the consequence | `connect-source-delete` |
| (nothing), after it, node 3.1 | Snowflake, ANALYTICS.PROD is deleted. | toast: the fact | `sources-deleted` |
| (nothing), testing BigQuery, node 3.3 | Reaching BigQuery. Signing in as plumb-reader. Looking for finance-prod | the three steps of Snowflake in BigQuery's own names | `connect-source-testing-bigquery` |
| (nothing), BigQuery refused, node 3.4 | BigQuery refused the sign-in. Plumb reached BigQuery, so your network is not the cause. Check the service account and its key, then test the connection again. | what happened, then the fix | `connect-source-error-bigquery` |
| (nothing), from a card whose source is down, for a signed-in analyst, node 2.4 | Check the source | the step, beside "Source is down". The card of a reader does not change | `number-card-analyst-down`, and every card with "Source is down" for an analyst |
| (nothing), an action failed, node 0.3 | Weekly active accounts was not deleted. Try again. | toast: what did not happen, by name, then one step | `define-metric-editing-failed`. "Try again" is the link |
| (nothing), no connection while signed in, node 0.3 | You are offline. The metric is not saved. Save it again when you are back online. | toast: the cause, what did not happen, then the step | `define-metric-offline` |
| (nothing), a card that is open when the connection goes, node 2.1 | You are offline. This number was queried at 2:25 PM. | for a reader: what is on the page stays true, with its time | `number-card-offline` |

**Accepted by the owner, 2026-12-29, drawn at stage 12.** Written after the plan of stage 12 was accepted.

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| (nothing), only the source changed, editing a metric, node 4.7 | If you save, cards already sent will show that the source changed. Your name and the date will appear on them. | R3: the consequence, as for a changed query | `define-metric-editing-source` |
| (nothing), only the source changed, on the card, node 2.5 | The definition changed after this link was made. Dana Reyes changed the source on August 3. The text is the same. Now: Snowflake, ANALYTICS.PROD. Before: BigQuery, finance-prod | who, what and when; both sources by name, because the reader cannot see them otherwise | `number-card-source-changed` |
| (nothing), names of the controls in a row of a person, node 5.1 | Role of Marcus Hale. Remove Marcus Hale. Cancel the invitation for sam@northwind.com | for assistive technology only; on the screen the words stay "Role", "Remove" and "Cancel" | every page of 5.1 |
| (nothing), question before a person is removed, node 5.1 | Remove Marcus Hale? They will not be able to sign in to this workspace. Their seat becomes free. Remove Marcus Hale. Cancel | the question names the person, then the consequence. The red button repeats the name | `workspace-remove` |
| (nothing), the same question for an owner of metrics, node 5.1 | Remove Priya Raman? They will not be able to sign in to this workspace. Their seat becomes free. They own 7 metrics. Cards keep their name until you choose another owner. Remove Priya Raman. Cancel | the number of their metrics, then what happens to the cards. Owner, 2026-12-29, node 5.1 | `workspace-remove-owner` |
| (nothing), after a person is removed, node 5.1 | Marcus Hale is removed. 1 more seat is free. | toast: the fact | `workspace-removed` |
| (nothing), after an invitation is sent, node 5.1 | Invitation sent to sam@northwind.com. | toast: the fact | `workspace-invitation-pending` |
| (nothing), after a role is changed, node 5.1 | Marcus Hale is now an Admin. | toast: the fact | `workspace-role-changed` |
| (nothing), the email field is empty, node 5.1 | Enter the email address of the person you invite. | what to do, beside the field | `workspace-invite-error`, live |
| (nothing), the email is not an address, node 5.1 | This address is not complete. Write it like sam@northwind.com. | what is wrong, then the fix | `workspace-invite-error`, live |
| (nothing), the email is already invited, node 5.1 | sam@northwind.com was invited on August 12. The invitation is still waiting. | the fact with its date | `workspace-invite-error` |
| (nothing), the email belongs to a member, node 5.1 | ana@northwind.com belongs to Ana Ferreira, who is already in this workspace. | the fact, with a name | `workspace-invite-error`, live |
| (nothing), an invitation takes a seat, under Send invitation, node 5.1 | An invitation holds a seat until it is accepted. 3 of 5 seats used. | the first sentence stands on two pages already; here it comes before the action | every page of 5.1 but "No seats left", where the refusal says it |
| (nothing), stop a running test, node 3.3 | Stop the test. Then: You stopped the test. The source is not saved. | verb and object, then the fact | `connect-source-testing`, `connect-source-stopped` |
| (nothing), stop a running query, node 4.5 | Stop the query. Then: You stopped the query. The metric is not saved. | the same | `define-metric-running`, `define-metric-stopped` |
| (nothing), the same two for an object already saved, nodes 3.3 and 4.5 | You stopped the test. Your changes are not saved. You stopped the query. Your changes are not saved. | "not saved" alone would be false for a saved source or metric | `connect-source-stopped`; `define-metric-stopped` |
| (nothing), the time of the data, a hint under Query, node 4.4 | To show how old the number is, return the time of its data as a second column. Without it, cards say only when the number was queried. | what to do, then what happens without it | every page of the form |
| (nothing), Postgres on a new source, what you will need, node 3.2 | A host, a database, a user with read access, and a password. | as for Snowflake | `connect-source-postgres` |
| (nothing), fields of Postgres, node 3.2 | Host. Port. Database. User name. Password | the names Postgres uses | `connect-source-postgres` |
| (nothing), under the password of Postgres, node 3.2 | Nobody can read this password back. Plumb never shows it again. | the sentence of the private key with the word of this source. Accepted by the owner, 2026-12-29 | `connect-source-postgres` |
| (nothing), the test of BigQuery passed, node 3.3 | BigQuery is connected. Plumb reached BigQuery, signed in as plumb-reader and found finance-prod. You can save this source. | the sentence of Snowflake in BigQuery's names. Accepted by the owner, 2026-12-29 | `connect-source-connected-bigquery` |

**Accepted by the owner, 2026-12-30, after the eighth audit.** The first four are new, the last three change what was here.

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| (nothing), the source did not answer a run, node 4.6 | Snowflake did not answer. The query did not run and nothing was saved. Check the source, then run the query again. | what happened, then the step. The query is not blamed: nobody has checked it | `define-metric-error-source`. "Check the source" is a link |
| (nothing), the button beside a new key, node 3.2 | Cancel | the saved key stays | `connect-source-replacing-key`, live on every form with a saved key |
| (nothing), an invitation is canceled, node 5.1 | Invitation to sam@northwind.com is canceled. | toast: the fact | `workspace`, live |
| (nothing), the invitation that takes the last seat, node 5.1 | Invitation sent to sam@northwind.com. | the answer comes even when the page then says that no seats are left | `workspace-no-seats`, live |
| The number above uses the new definition. | Left out where the card also says "Later than expected", and where it names both sources | the owner has to stand on the first screen; "Now" says the same | `number-card-overdue-and-changed`, `number-card-source-changed` |
| Own a metric, in the list of what needs a seat | Choose who owns a metric | a name takes no seat, the choice is made by somebody who has one | `pricing` |
| Seven day, the example of a search | last 7 days | the search finds the words as they are typed, and "seven day" is not in "7 days" | `metric-registry-search` |

**Accepted by the owner, 2026-12-30, after the ninth audit.**

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| (nothing), the source answered and the query no longer runs, node 2.4 | Snowflake answered with an error. The query did not run. Last successful run: 2:05 PM yesterday | what happened, and the source is not blamed. No value, as when the source is down | `number-card-query-error` |
| (nothing), the same fact in the source section and in the dialog | 2:25 PM ET, when you opened this page. The source answered with an error. The query does not run right now. | the section and the dialog say what the card says | live, from `number-card-query-error` |
| (nothing), a definition changed today, for an analyst, node 2.1 | Definition changed August 12. Defined on August 12. | the date is that of the change | live, after a metric is saved |
| (nothing), a card with no time of its data, among the states | Queried at. The query returned a value and no time of its data. The card says when the number was queried and not how old it is. | the state was on the card and not in the list | `documentation` |
| A number with nothing wrong shows its age. | A number with nothing wrong shows its age, or when it was queried. | true of a card with no time of its data | `documentation` |
| (nothing), under "Source is down" | If it answered but the query no longer runs, the card says that it answered with an error. | the variant of node 2.4 | `documentation` |
| (nothing), among two states at once | When the data is later than expected and the definition changed, the lateness comes first. | the third pair of node 0.4 | `documentation` |
| For people who sign in, we keep their name and work email. | For people who sign in, we keep their name and work email. For people who are invited, we keep the email address the invitation went to. If you send us a form, we keep what you wrote in it. | the full list of what we keep. A lawyer has not read it | `privacy` |
| The name and work email of people who sign in. | The name and work email of people who sign in, the email of people who are invited, and what you send us in a form. | the same list, shorter | `privacy`, `trust-security` |
| (nothing), names of controls that are read out and not seen, node 5.1 | Role of Dana Reyes. Remove Dana Reyes. Cancel the invitation for Dana Reyes | the verb and the person, because the button shows only the verb | `workspace` and its states |
| An invitation holds a seat until it is accepted, a second time | (removed) | the sentence above says it | `workspace-no-seats` |

**Accepted by the owner, 2026-12-31, after the tenth audit.**

| Was | Became | Rule | Pages |
| --- | --- | --- | --- |
| BigQuery refused the sign-in. Plumb reached BigQuery, so your network is not the cause. Check the service account and its key, then test the connection again. | Plumb could not reach BigQuery. Ask your network admin to allow 52.9.0.0/24, then test again. | a source that is down was not reached. A refused sign-in is an answer, node 0.4 | `connect-source-error-bigquery` |
| (nothing), a source is saved, node 3.1 | BigQuery, finance-prod is saved. | the answer to Save, as for a metric | live, `sources` |
| (nothing), a source that was repaired and that no metric has asked yet, node 3.1 | Last successful run: 7:40 AM | the test passed, so it is not down, and nothing ran on it since | live, `sources` |
| An account identifier, a user with read access, and a key or password. | An account identifier, a user with read access, and a key or password. In Snowflake, set a default warehouse and a default role for this user. | the form does not ask for them, so the person learns it before the test | `connect-source` and its states, Snowflake |
| (nothing), an admin gives up their own rights, node 5.1 | Make yourself an Analyst? You will not be able to manage people or seats. Only another admin can make you an admin again. Make me an Analyst. Cancel | asked before the action, as when a person removes themselves. Nothing is deleted, so the button is not red | live, `workspace-remove` |
| (nothing), the answer to it, in the registry | You are now an Analyst. | what is true now | live, `metric-registry` |
| (nothing), the source answered with an error, a row of the registry, node 4.1 | Snowflake answered with an error. Last successful run: 2:05 PM yesterday | the card says the same in full. Not "Source is down": the source answered | not drawn, stage 13 |
| (nothing), the form of a metric whose query does not run, node 4.7 | The query did not run. Snowflake answered with an error. Change the query, then run it again. | what happened, then the step | not drawn, stage 13 |
| Plumb pricing: analysts pay, readers never do | Plumb pricing: pay for your workspace, readers are free | a seat is a person in the workspace, and an Admin takes one too | `pricing` |
| The owner and date of each definition, who saved it, and a contact for questions if the owner gave one. | The owner and date of each definition, who saved it, who changed the owner and when, and a contact for questions if the owner gave one. | the full list of what we keep. A lawyer has not read it | `privacy`, `trust-security` |
| For people who sign in, we keep their name and work email. For people who are invited, we keep the email address the invitation went to. | For people who sign in, we keep their name, work email and role. For people who are invited, we keep the email address the invitation went to and the role. | the same | `privacy` |
| The name and work email of people who sign in, the email of people who are invited, and what you send us in a form. | The name, work email and role of people who sign in, the email and role of people who are invited, and what you send us in a form. | the same list, shorter | `privacy`, `trust-security` |
| What does Plumb keep about the people who read a number? | What does Plumb keep about people? | the answer names four groups | `privacy` |
| Ask for a workspace, over the answer | Request sent | the call is answered, as "Message sent" | `support-workspace-sent` |
| Request a document under NDA, over the answer | Request sent | the same | `trust-security-sent` |
| Your email address was not the problem. | Your email address is not the cause. | one thought, one sentence | `sign-in-error` |
| select count(distinct account_id) from fact_sessions where ts > dateadd(day, -7, current_date) | select count(distinct account_id), max(ts) from fact_sessions where ts > dateadd(day, -7, current_date) | customer content. The card says how old the number is, so the query returns the time | `define-metric` and its states |
| select count(distinct account_id) from fact_session where ts > dateadd(day, -7, current_date) | select count(distinct account_id), max(ts) from fact_session where ts > dateadd(day, -7, current_date) | the same | `define-metric-error` |
| (nothing), the name of the menu for a screen reader | Main | it was on the pages and never in this file | every page with the header of the analyst |

**Age and cadence, for every place that names them.** Accepted by the owner, 2026-12-31. Not drawn, stage 13.

| Case | Words |
| --- | --- |
| the data is a day old or older | Data as of 2:05 PM on August 9, 3 days ago |
| the cadence is every 15 minutes | Expected every 15 minutes |
| the cadence is hourly | Expected hourly |
| the cadence is daily | Expected daily |
| the cadence is weekly | Expected weekly |

**The cards of the other eleven metrics, accepted by the owner, 2026-12-29.** One page of the card takes the metric from its address. Names, owners and states are those of the registry. The numbers and the definitions are illustrative, and so are the names of the tables, added by batch 6. `design/_build.py` reads this table and writes it into `design/_metrics.js`.

| Metric | Number | Definition | Owner | Source | Table or view |
| --- | --- | --- | --- | --- | --- |
| Activation rate | 41.6% | Share of new accounts that connected a source within 7 days of signing up. | Dana Reyes | Snowflake | FACT_ACCOUNTS |
| Average contract value | $48,200, not shown while the source is down | Yearly value of all signed contracts, divided by the number of contracts. | Priya Raman | BigQuery | CONTRACTS |
| Churned accounts | 37, not shown while the source is down | Accounts whose paid plan ended this month and was not renewed. | Priya Raman | BigQuery | SUBSCRIPTIONS |
| Expansion revenue | $61,300, not shown while the source is down | Extra monthly revenue this month from accounts that already paid last month. | Priya Raman | BigQuery | SUBSCRIPTIONS |
| Gross margin | 78.4%, not shown while the source is down | Revenue less the direct cost of the service, as a share of revenue, last full month. | Priya Raman | BigQuery | LEDGER |
| Monthly active accounts | 24,910 | Distinct accounts with at least one session in the last 30 days, counted on the account, not the user. | Dana Reyes | Snowflake | FACT_SESSIONS |
| Net revenue retention | 108% | Monthly revenue today from accounts that paid 12 months ago, divided by their revenue then. | Dana Reyes | Snowflake | FACT_SUBSCRIPTIONS |
| New accounts | 312 | Accounts created in the last 7 days, without test accounts. | Dana Reyes | Snowflake | FACT_ACCOUNTS |
| Paid seats | 96,240 | Seats on paid plans today, used or not. | Priya Raman | Snowflake | FACT_SEATS |
| Qualified leads | 1,274 | Leads that sales accepted in the last 30 days, each person counted once. | Priya Raman | Snowflake | FACT_LEADS |
| Seven day retention | 63.2% | Share of new accounts with a session on the seventh day after signing up. | Priya Raman | Snowflake | FACT_SESSIONS |

**A sketch for "Update seats", node 5.2. Not accepted and not for stage 12.** It shows what the price of a seat has to decide. The analysis, in Russian: `docs/analysis-update-seats.html`. Dates and numbers are examples.

| Case | Words | Rule | Needs the price |
| --- | --- | --- | --- |
| the number did not change | Change the number of seats first. | the reason beside a blocked button | no |
| fewer seats than are in use | 5 seats are in use. Remove a person or cancel an invitation first. | the fact, then the step. An invitation holds a seat too | no |
| more seats, before the press | 7 seats instead of 5. You pay [amount] today for the days left until September 1, then [amount] a month. | the sum stands before the action, never after it | yes |
| more seats, the answer | You have 7 seats now. 5 are in use. | the fact | no |
| fewer seats, before the press | 4 seats instead of 5, from September 1. Until then you keep 5. Then you pay [amount] a month. | the day it starts, then the sum | yes |
| fewer seats, the answer | You will have 4 seats from September 1. | a fact with a date | no |
| the payment did not go through | The payment did not go through. You still have 5 seats. Check the card, then update the seats again. | what happened, what stayed true, then the step | partly: a card or an invoice |
| somebody who is not an Admin | An Admin can change the number of seats. Ask Dana Reyes. | names a person who can | no |
