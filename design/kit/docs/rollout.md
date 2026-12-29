# Rollout, stage 12

Opened by the owner on 2026-12-29. The accepted plan, in Russian, with the grounds: `docs/plan-stage-12.html`. This file is the working copy: when the two differ, this one is right.

**The interviews were not held.** The plan put five talks before this stage. The owner cannot hold them and opened the stage without them, 2026-12-29. What stays unproved: that a reader sees age in the tape, that the orange is not taken for an error, and that a reader opens the card before using the number. No page may call these tested. The kit stays ready in `research/interview.html`.

## Batches

A gate of the owner stands after each batch.

| # | What | Screens | Pages | State |
| --- | --- | --- | --- | --- |
| 1 | Sources and search | 3.1 with 3.5, 4.3 with its no-match case | 4, planned 3 | Accepted by the owner, 2026-12-29 |
| 2 | Signing in, failure, terms | 1.1, 7.2, 6.6 | 5 | Accepted by the owner, 2026-12-29. Look of 1.1: variant C |
| 3 | Trust, documentation, maintenance | 6.2, 6.4, 7.3 | 4 | Accepted by the owner, 2026-12-29 |
| 4 | Support, pricing, plan, cookies | 6.7, 6.3, 5.2, 7.4 | 5 | Accepted by the owner, 2026-12-29 |
| 5 | Connecting a source, new states | 3.2 to 3.5 | 12, planned about 9 | Accepted by the owner, 2026-12-29 |
| 6 | Registry, new states | 4.1 | 4, planned about 5 | Accepted |
| 7 | Defining a metric, new states | 4.4 to 4.7 | 5 | Accepted |
| 8 | Signing in, people, requests, new states | 1.1, 5.1, 6.2, 6.7 | 11, planned about 10 | Accepted |
| 9 | Number card, new states | 2.1 to 2.7 | 11, planned about 9 | Accepted |

Out of the stage: the restricted card, nodes 2.9 and 2.10, which cannot happen in the MVP; the answer after "Update seats"; the send dialog over every new state of the card.

**Closed 2026-12-29.** 113 of 113 pages in colour, 21 of 21 screens. In scope 113 = done 113 + left out 0.

## Contract

One session builds, because `design/_build.py` writes every coloured page. The steps are "A new screen in colour" in `architecture.md`. Canonical data: `wireframes/docs/conventions.md`, "The canonical illustrative data". Words: `voice/docs/microcopy.md`.

A batch is ready when:

1. `_build.py`, `_system.py` and `_hub.py` stop at nothing.
2. Every page was opened at nine widths from 320 to 1600px, with the width measured, in Chromium and WebKit, in both themes: nothing leaves the page, nothing is cut, no target lower than 44px.
3. A low window, the keyboard, axe and browser text of 200% were tried.
4. Rules of use 6, 7 and 8 were read by the eye.
5. The places of step 6 in `architecture.md` name the new screens, and closed rows left `backlog.md`.

## Additions to the system

| Batch | What | For | Why the inventory of stage 07 did not see it |
| --- | --- | --- | --- |
| 1 | `empty--alone`, a variant of the Empty list message | 4.3, nothing found | It named the case "nothing found" and gave it no look: the page held two renderings, and only the first was looked at |
| 1 | The field of the List head keeps at least 14rem, a long button wraps | 4.3, the button repeats the query | The button was measured with "Define a metric" only. At 768px a longer one left 140px for the search |
| 2 | A banner of a system page with no panel stands across, capped at the width of a form | 7.2, 7.3 | The page was drawn from 7.1, which has a panel |
| 2 | Sign-in gate, an organism, with its plumb bob | 1.1 | It saw the screen and called it one-off, a composition with no look |
| 3 | `page-heading--open`, the air over a heading with no breadcrumb | 6.2, 6.3 | Its only sample stood under a breadcrumb |
| 3 | `page-heading--long`, one long word whole on a phone | 6.4 | Checks looked for overflow, and a word broken in two does not overflow |
| 3 | `band__body`, `band__list`, `band__links`: text, a list and links beside the heading of a section | 6.2 | The product page has a drawing in that place |
| 3 | `standing`, a short statement: held, or not held yet | 6.2 | It called the badges one-off |
| 3 | A tape over the name of a state in Key and value rows | 6.4 | It read the page as text |
| 3 | Transfer stands one under another at text of 200% on a phone | 6.1, 6.2, 6.5 | A drawing is hidden from assistive technology, so nobody measured it |
| 4 | Cookie notice, an organism | 7.4 | It called the strip one-off |
| 4 | Seats and readers, a drawing | 6.3 | The wireframes hold no drawings, and the page stood on type alone |
| 4 | `plans` and `panel--plan` in the Panel | 6.3 | It saw a panel and not the row of two |
| 4 | `form--short`: a short number beside its button | 5.2 | It put the field into the form of one line, which stretches |
| 4 | `form--quiet`: a form inside a text | 6.7 | It read the block as a panel |
| 5 | The buttons of a dialog stand one under another when large text needs the width, `actions--dialog` | 2.8, 3.2, 4.4, 7.4 | Nobody measured a dialog at text of 200% on a phone |
| Closing | `value-length.js`, the class for the length of a number | 2.1, 6.1 | It named the classes and not who gives them |
| 9 | Tape of the card with no time of the data, `data-state="untimed"` | 2.3 | The grey card always had an age |
| 9 | `toast--alert` and `toast--card`: trouble, and a message over a card | 0.3, 2.1 | The toast was drawn for good news only |
| 9 | A step inside the state line, for an analyst | 2.4 | It read the card as the reader sees it |
| 8 | An error under one field of a form in one line | 5.1 | The invite row was drawn without an error |
| 7 | `connection--empty`: the source answered, no value to show | 4.6 | The grey form named three failures and drew one |
| 6 | Tape in a row: nothing returned, and no time of the data, `data-state="untimed"` | 4.1 | The grey rows held four states |
| 6 | `banner--list`: trouble in place of a list | 4.1 | The state had no words and no page |
| 5 | "Save" that waits is reached by Tab, `aria-disabled` | 3.2, 4.4 | It saw a disabled button and not the reason beside it |

## Questions of the helpers

For stage 13.

**After batch 1** a helper with no context coloured 7.2 on a copy by the guide alone. The three scripts passed.

| What was not clear | Where | Outcome |
| --- | --- | --- |
| Which frame, header and size a system page takes | `architecture.md`, step 3 | Written into the step |
| What a failed count in "Patterns" means | `_system.py` | The message names the table, the row and both numbers |
| Which words to change in `responsive.md` | `architecture.md`, step 6 | The step names the sentence, not a number that ages |
| The sample "Our failure" had an ordinary button, the build makes a main one | `design/kit/src/system.html` | Sample repaired |
| The banner is half as wide with no panel beside it | `system.css` | Repaired in batch 2 |
