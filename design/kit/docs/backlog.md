# Backlog of the system

What the reconciliation of step 6 decided not to add, with the reason and the stage that closes it. Accepted by the owner, 2026-12-25. A stage that closes a row deletes it here.

## Stage 13

The rows of the handoff, gathered here from every audit, 2026-12-31. The tables after the first one are not a part of it: each row there names who closes it.

| What is missing | Where it shows |
| --- | --- |
| **The first line of the plan: the test of the riskiest assumption with cards made by hand,** before anything else is built. The handoff covers the whole product, and this comes first. Owner, 2026-12-30 | `research/docs/cjm-to-be.md`, "Build order"; `research/docs/lean-ux-canvas.md`, block 8 |
| **The list of what this stage gives,** each with the condition that makes it done. The stage starts with it. Owner, 2026-12-31 | `README.md`, "Status" |
| Where the cards made by hand stand: they carry real numbers of customers, so not in this public repository | `research/docs/lean-ux-canvas.md`, block 8 |
| A random address of a card, at least 128 bits. The six characters on the pages are a picture | 2.1, 2.8 |
| An optional field "Table or view". Empty: no row in the source section | 4.4, 2.7 |
| The form of a metric whose query does not run: the banner and the error under the query, words in `microcopy.md` | 4.7 |
| The row of the registry for a source that answered with an error, words in `microcopy.md` | 4.1, 4.3 |
| Age in days and four cadences, words in `microcopy.md`, "Age and cadence" | 2.1, 2.7, 4.1 |
| A second person in the first release: People is not in the MVP, so we add them ourselves after an email. Owner, 2026-12-31 | 5.1 |
| What Snowflake answers when its user has no default warehouse, and the words for it | 3.4 |
| One stylesheet instead of 61 requests for a page. The parts are separate on purpose while the system is built; the product joins them in its build | Every page |
| A person who widens the space between letters by a browser extension loses a part of the last digit: 25px at 360, 52px at 1280. Css cannot read this setting, so the product measures the number with a script. Looked at by stage 10 | Value |
| Run and Test do not carry what was typed to the next page: it shows the drawn example. The product has to keep the text and ask for the fields | 3.2, 4.4 |
| The card under the open send dialog loses its two buttons and becomes 128px shorter. The grey page is built so | 2.8 |
| A printed card has no date of printing | 2.1 |
| The description of the stack in `CLAUDE.md` moves into the handoff. Owner, `docs/decisions.md` | `CLAUDE.md`, "Tech stack hypothesis" |
| "Where do I find this?" First the answer on the documentation page, for each field of each source, then the link beside the field. Owner, 2026-12-30 | 3.2, 6.4 |
| Descriptions, canonical addresses, Open Graph and structured data. The coloured pages have only a title, and all are noindex on purpose. The source is the SEO block of each node, `ia/docs/pages/`, and nothing tells a developer so | Every public page |
| Behaviour that lives only in the scripts of the prototype: focus and scroll to an error, Save that waits again after a change, the fields that change with the source, the checks of an email address, the last admin, the rule of the search | `design/_ctx.js`, `design/_people.js`, `design/_metrics.js`, the end of `design/_nav.js` for what answers a run or a test, `design/system/scripts/value-length.js` for the size of a number |
| A schema of the data and an API. What an owner is: the card says "Dana Reyes, Analytics", the form asks for a name only, and the map says name and role. A person has a role and a status, active or invited | E1 to E5, 2.1, 4.4 |
| The scale of the tape from real times. In the css it is 70 minutes or 7 hours, and there is no rule for a source updated daily or weekly | Tape |
| The link `?v=&t=`: its time names no time zone, and there is no rule for a wrong or missing value | 2.1, 2.8, `wireframes/docs/conventions.md` |
| The contract of a query: types, units, a time limit, read-only access | 4.4 to 4.6 |
| The time limit of a connection test, where a secret is kept, a cadence that nobody checks against the source | 3.2 to 3.4 |
| When an invitation expires and how it is sent again | 5.1 |
| How to serve and build the repository, and `design/kit/docs/` in the list "Where things live" | `README.md` |
| The registry shows the last outcome of every metric and when it was asked, and E1 stores two other times. Either the outcome and its time are kept, or every row is queried when the list opens | 4.1, E1 |
| The first paint of the largest part of the product page on a real phone. In Chromium, slowed 4 times: 1372ms with the show, 176ms without. The owner keeps the show | 6.1, `ia/docs/pages/product-page.md` |
| A lawyer reads the privacy policy: it now names people who are invited and what is sent in a form | 6.5 |

**Found by the full audit of stages 01 to 09, 2026-12-26.** The report, in Russian: `docs/audit-2026-12-26-full.html`. What harmed a person was repaired the same day. The rows below were postponed by the owner.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Whether "The query ran and returned nothing" is read as zero, and whether "Send this number" makes sense on a card with no number | 2.4, 2.6 | The test with people |

**Found by the sixth full audit, 2026-12-29.** The report, in Russian: `docs/audit-2026-12-29.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| A jump to the very end right after the page loads stops 7 to 12px short in Safari, sometimes. Nothing stays hidden after a scroll. It was so before the sixth audit too | 6.1 | Look again when the show is next changed |
| The answer after "Update seats". A rough analysis: `docs/analysis-update-seats.html`. It waits for the price of a seat, question 9 in `research/docs/research.md`. Owner, 2026-12-29 | 5.2 | With the price |

**Found by the seventh full audit, 2026-12-29.** The report, in Russian: `docs/audit-2026-12-29-second.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Pages of the project, not of the product, move sideways on a phone with text of 200%: up to 237px at 360px, `kit/connection.html` the most | `ia/`, `voice/`, `design/kit/`, `research/` | No date. Rare |
