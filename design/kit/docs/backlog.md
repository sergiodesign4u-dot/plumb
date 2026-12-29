# Backlog of the system

What the reconciliation of step 6 decided not to add, with the reason and the stage that closes it. Accepted by the owner, 2026-12-25. A stage that closes a row deletes it here.

| What is missing | Where it shows | Why it waits | Who closes it |
| --- | --- | --- | --- |
| Bar of the cookie notice | 7.4, 1 grey page | After the MVP. The two buttons exist | Stage 12 |
| Narrow page with one field | 1.1, 3 grey pages | A composition of field, button and banner, not a component. It has no sheet, so it is not a Form. Four parts have no answer yet: the name Plumb without a bar, the ground and size of the heading, the legal line under the button, the width of the button | Stage 12. Stage 09 looked: it stands on one screen, so it is not a pattern |
| Two plans side by side | 6.3, 1 grey page | One place. The paper panel is the nearest relative | Stage 12 |
| Two short statements, such as "SOC 2 Type II: not held yet" | 6.2, 2 grey pages | One place | Stage 12 |
| Look of a value that is not set yet, such as "Price not set yet" | 5.2, 1 grey page | Found by the dry run of step 9. One screen, and it goes when the price is set | Stage 12 |
| One stylesheet instead of 57 requests for a page | Every page | The parts are separate on purpose while the system is built; the product joins them in its build | Stage 13, a line of the handoff |
| Message above the field on sign-in while loading, by rule 8 of the rules of use | 1.1, 1 grey page | The wireframe is frozen and has it under the button. Decided by the owner, 2026-12-26 | Stage 12 |

**Found by the People screen, step 5 of stage 09, 2026-12-26.** The four pages of 5.1 were built from the system alone. Nothing was drawn on the screen by hand. Six of its twelve gaps were closed in the system the same day: the Members table with its refusal, the room under a form in one line, the heading of a sheet, a table that keeps to its sheet, a blocked field that the keyboard reaches. The rows below wait for stage 12. Priority 1 harms a person, 2 slows them down, 3 is a detail.

| What is missing | What it was needed for | What closes it | Priority |
| --- | --- | --- | --- |
| Names of the controls in a row | Every field is called "Role" and every button "Remove". By ear nobody knows whom they remove | The words are accepted, in `microcopy.md`. The screen | 1 |
| Question before a person is removed | The node asks for a dialog. The words are accepted, there is no grey page. "Remove" stays ordinary on the page, the button of the question is red: the owner, 2026-12-26 | State and words | 1 |
| Answer after an invitation is sent or a role is changed | The toast exists, its words are accepted | State | 2 |
| Error of the email: empty, wrong, already invited | An empty invitation is sent. The look of an error exists, the words are accepted | State | 2 |
| Seats in sight while inviting | The node wants the number at that moment. On a phone it stands below all the members | Order of blocks in the node 5.1 | 2 |
| Mark of a person who has not come yet | The email starts to the left of the names above it | Variant of Owner's mark | 3 |
| Reason of a blocked "Save" for the keyboard | Both forms, 3.2 and 4.4: Tab skips the button, as it did on People. The look is ready, the screens still use `disabled` | Two screens | 2 |
| Names of the columns over an empty list on a phone | Sources, empty, 3.1. The Listing keeps them in a quiet line, `list__ghost`, seen on a narrow page. The grey registry has that line and the grey Sources does not, so the build reports a difference | Decided: the same line as in the registry, by an edit in `edits()`. The grey page stays. Owner, 2026-12-28 | 3 |

**Found by the full audit of stages 01 to 09, 2026-12-26.** The report, in Russian: `docs/audit-2026-12-26-full.html`. What harmed a person was repaired the same day. The rows below were postponed by the owner.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Each row of the registry opens its own card. Today every row opens Weekly active accounts, so a person who tries the prototype gets lost. Decided: one page takes the metric from its address. The definitions are accepted, in `microcopy.md` | 4.1 | Stage 12 |
| Fields of BigQuery on a new source and in the test, and fields of Postgres anywhere. BigQuery is drawn for a saved source only | 3.2 to 3.4 | Stage 12 |
| The card of a changed definition as a signed-in analyst sees it, with the date of the change. The words are in `microcopy.md` | 2.5 | Stage 12 |
| A way to stop a test or a query that is running. Decided: a button that returns to the form with what was typed. The words are accepted, in `microcopy.md` | 3.3, 4.6 | Stage 12 |
| New words on the grey page: "its name, its owner, who deleted it and the date", `microcopy.md` | 6.2 | Stage 12 |
| The registry after the first metric is saved: it shows 12 rows, and the new metric says "Definition changed August 3" | 4.1 | Stage 12 |
| Headings inside white sheets have different sizes | Forms, People, source section | Stage 12 |
| The source section repeats what the card above it says | 2.7 | Stage 12 |
| An empty registry has no button inside its sheet | 4.2 | Stage 12 |
| One sentence that says an invitation takes a seat | 5.1 | Stage 12 |
| Whether "The query ran and returned nothing" is read as zero, and whether "Send this number" makes sense on a card with no number | 2.4, 2.6 | The test with people |

**Found by the second full audit, 2026-12-26.** The report, in Russian: `docs/audit-2026-12-26-second.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| A person who widens the space between letters by a browser extension loses a part of the last digit: 25px at 360, 52px at 1280. The size cannot know about it | Value | Stage 13, a line of the handoff: css cannot read this setting, the product measures the number with a script. Looked at by stage 10 |
| The short number field of the seats and its button stand 570px apart in a form of one line | 5.2 | Stage 12 |
| The path over an edited metric always leads to the card with a number. Somebody who came from the card of a source that is down lands on another state than the one they left | 4.7 | Stage 12 |
| A row of a source says "Last successful run", the words are in `microcopy.md` | 3.1 | Stage 12 |
| States with no screen yet. The full list is two lists together: the table in `wireframes/docs/screens.md` says what each shows, "States with no screen yet" in `microcopy.md` holds the words. Neither is complete alone | All nodes | Stage 12 |
| The source section when the query returned no time: both rows, "Data as of" and "Expected update", are taken out and "Queried at" stays. Owner, 2026-12-28 | 2.7 | Stage 12 |
| A class for the length of a number is chosen by the count of characters. The product has to do it by itself | Value | Stage 12 |

**Found by the third full audit, 2026-12-27.** The report, in Russian: `docs/audit-2026-12-27.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Testing the BigQuery source opens the pages of the Snowflake one | 3.3 and 3.4, with the fields of BigQuery | Stage 12 |
| When only the query changed, the banner still says that the definition changed. The words are in `microcopy.md` | 4.7 | Stage 12 |
| A row of an empty metric, "Queried at" beside "Later than expected". The words are in `microcopy.md` | 4.1 | Stage 12 |
| New words of the button "Sign in to start a workspace". In the MVP we create the first workspace on request. Decided: "Ask for a workspace", and it leads to Support and contact, 6.7. Owner, 2026-12-28 | 6.3 | Stage 12 |
| Run and Test do not carry what was typed to the next page and start with empty fields. The product has to keep the text and ask for the fields | 3.2, 4.4 | Stage 13, a line of the handoff |
| Header of the table on Sources: "Name" with the arrow, as in the registry, and the order in words for assistive technology. The grey page still says "Name, sorted A to Z" | 3.1 | Stage 12 |
| A form inside a text. `.form` is a white sheet, and on Support it lands on the white sheet of the text. It needs a variant with no sheet of its own | 6.7 | Stage 12, before Support is coloured |

**Found by the sixth full audit, 2026-12-29.** The report, in Russian: `docs/audit-2026-12-29.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| The search of the registry is grey, `wireframes/metric-registry-search.html`, and the search of three coloured pages leads there | 4.3 | Stage 12 |
| "Ask for a workspace" on the form of Support: its heading and the field "Company". The words are in `microcopy.md` | 6.7 | Stage 12, together with Pricing |
| Under the button of Pricing only the link to the Privacy policy stays. Owner, 2026-12-29 | 6.3 | Stage 12 |
| Heading of a public page with no breadcrumb. `page-heading--band` has no air above, so the heading touches the bar. A named variant with the air of the hero, and room between its paragraphs. Found by building Pricing on a copy | 6.2, 6.3 | Stage 12, before Pricing is coloured |
| The answer after "Request the document": we write to the address. The words are in `microcopy.md`. Owner, 2026-12-29 | 6.2 | Stage 12 |
| A jump to the very end right after the page loads stops 7 to 12px short in Safari, sometimes. Nothing stays hidden after a scroll. It was so before the sixth audit too | 6.1 | Look again when the show is next changed |
| The answer after "Update seats". A rough analysis: `docs/analysis-update-seats.html`. It waits for the price of a seat, question 9 in `research/docs/research.md`. Owner, 2026-12-29 | 5.2 | With the price, not at stage 12 |

**Found by the seventh full audit, 2026-12-29.** The report, in Russian: `docs/audit-2026-12-29-second.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Two messages: an action failed, and no connection, for the analyst and for a reader with a card open. Neither has a screen or a state in the list. The words are accepted, in `microcopy.md` | Node 0.3, 2.1 | Stage 12 |
| Three outdated lines in `wireframes/docs/screens.md`: 13, 60 and 152 speak of the forms and the header as not drawn yet | `wireframes/docs/screens.md` | Stage 12, when the owner opens the folder |
| "Later than expected" and "Definition changed" together. The rule is in node 0.4 | 2.3 with 2.5 | Stage 12 |
| The words "who saved it" on the grey page, as on Privacy | 6.2 | Stage 12 |
| The card under the open send dialog loses its two buttons and becomes 128px shorter. The grey page is built so | 2.8 | Stage 13, a line of the handoff |
| A printed card has no date of printing | 2.1 | Stage 13, a line of the handoff |
| Pages of the project, not of the product, move sideways on a phone with text of 200%: up to 237px at 360px, `kit/connection.html` the most | `ia/`, `voice/`, `design/kit/`, `research/` | No date. Rare |
