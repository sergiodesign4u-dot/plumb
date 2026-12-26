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
| Names of the controls in a row | Every field is called "Role" and every button "Remove". By ear nobody knows whom they remove | Words in `microcopy.md` | 1 |
| Question before a person is removed | The node asks for a dialog. There is no text and no grey page. "Remove" stays ordinary on the page, the button of the question is red: the owner, 2026-12-26 | State and words | 1 |
| Answer after an invitation is sent or a role is changed | The toast exists, its words do not | Words in `microcopy.md` | 2 |
| Error of the email: empty, wrong, already invited | An empty invitation is sent. The look of an error exists, the words do not | State and words | 2 |
| Seats in sight while inviting | The node wants the number at that moment. On a phone it stands below all the members | Order of blocks in the node 5.1 | 2 |
| Mark of a person who has not come yet | The email starts to the left of the names above it | Variant of Owner's mark | 3 |
| Reason of a blocked "Save" for the keyboard | Both forms, 3.2 and 4.4: Tab skips the button, as it did on People. The look is ready, the screens still use `disabled` | Two screens | 2 |
| Names of the columns over an empty list on a phone | Sources, empty, 3.1. The Listing keeps them in a hidden line, `list__ghost`. The grey registry has that line and the grey Sources does not, so the build reports a difference | Decision of the owner about the frozen page, or an edit in `edits()` | 3 |

**Found by the full audit of stages 01 to 09, 2026-12-26.** The report, in Russian: `docs/audit-2026-12-26-full.html`. What harmed a person was repaired the same day. The rows below were postponed by the owner.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| Which breakpoints stay: three of the window and nine of the container today | `design/system/`, the list in `DESIGN.md`, "Breakpoints in the code" | Stage 10 |
| Which width variants of a button stay: `wide`, `fit-desktop`, `wide-phone`, `snug-phone`, `compact-phone` | `button.css` | Stage 10 |
| Headings grow with the text of the browser only up to a part of the width of the window. The number on a card is settled: it is as large as the card lets it be, 2026-12-26 | `--size-head` | Stage 10 |
| Empty room to the right of the fields on a wide window | Both forms at 1440px | Stage 10 |
| Rows of the registry are 167 to 193px high on a phone, and the header of a form takes 375 of 800px | 4.1, 3.2, 4.4 | Stage 10 |
| Lines of text up to 91 characters | Long texts and hints on a wide window | Stage 10 |
| The link of the path is 38px high | Breadcrumb | Stage 10 |
| The yellow tape of a loading card looks like a measured age | 2.2 | Stage 11 |
| Durations and curves have no names yet | `transition` in `design/system/components/` | Stage 11 |
| Each row of the registry opens its own card. Today every row opens Weekly active accounts, so a person who tries the prototype gets lost. Needs a definition for each metric | 4.1 | Stage 12 |
| Fields of BigQuery and Postgres. The drawn form is Snowflake only | 3.2 to 3.4 | Stage 12 |
| The card of a changed definition as a signed-in analyst sees it | 2.5 | Stage 12 |
| A way to stop a test or a query that is running | 3.3, 4.6 | Stage 12 |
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
| The header of the analyst leaves with the page, `ia/docs/pages/navigation.md` wants it to stay. The account menu does not close on Escape | Pages with a header | Stage 10 |
| The side list is cut on the right when the text of the browser is 200% in a window of 1280px: "Documentat", "Privacy pol". The column keeps its width while the words grow. Found on 2026-12-26 after the audit | 6.5, look at 5.1 too | Stage 10 |
| A person who widens the space between letters by a browser extension loses a part of the last digit: 25px at 360, 52px at 1280. The size cannot know about it | Value | Stage 10 |
| The short number field of the seats and its button stand 570px apart in a form of one line | 5.2 | Stage 12 |
| The path over an edited metric leads to the ordinary card, not to the card of the analyst | 4.7 | Stage 12 |
| A row of a source says "Last successful run", the words are in `microcopy.md` | 3.1 | Stage 12 |
| States with no screen yet. The full list is two lists together: the table in `wireframes/docs/screens.md` says what each shows, "States with no screen yet" in `microcopy.md` holds the words. Neither is complete alone | All nodes | Stage 12 |
| What the rows "Data as of" and "Expected update" say when the query returned no time | 2.7 | Stage 12, with the owner |
| The words of the button "Sign in to start a workspace": in the MVP we create the first workspace on request | 6.3 | Stage 12 |
| A class for the length of a number is chosen by the count of characters. The product has to do it by itself | Value | Stage 12 |

**Found by the third full audit, 2026-12-27.** The report, in Russian: `docs/audit-2026-12-27.html`. What had an answer was repaired the same day.

| What is missing | Where it shows | Who closes it |
| --- | --- | --- |
| The sticky row of a form covers the field the keyboard has reached: at 320px, and at 360px with browser text of 125%. The room kept for it is 132px, the row is 188 to 333px high | 3.2, 4.4 | Stage 10 |
| On a wide card "Send this number" is 640px and "Where this number came from" 308px. Rule 2 asks for equal actions | 2.1, 2.7 | Stage 10 |
| The drawing over a form shows the number without its time below 520px | 4.4 | Stage 10 |
| A deletion stands inside the sheet for a metric and under it for a source, a refusal above its button there and below it on People. With a reason in the row, the gap between Save and Delete is gone on a phone | 3.2, 4.4, 5.1 | Stage 10 |
| Testing the BigQuery source opens the pages of the Snowflake one | 3.5, with the fields of BigQuery | Stage 12 |
| When only the query changed, the banner still says that the definition changed. The words are in `microcopy.md` | 4.7 | Stage 12 |
| A row of an empty metric, "Queried at" beside "Later than expected", and the date of a change on the card of the analyst. The words are in `microcopy.md` | 4.1, 2.1 | Stage 12 |
| New words of the button "Sign in to start a workspace". Proposed, not accepted: "Ask for a workspace" | 6.3 | Stage 12, with the owner |
| Run and Test do not carry what was typed to the next page and start with empty fields. The product has to keep the text and ask for the fields | 3.2, 4.4 | Stage 13, a line of the handoff |
