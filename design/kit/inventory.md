# Component inventory

Stage 07, step 2. Read on 2026-12-24 from all 69 wireframe pages (21 screens) and `ia/docs/sitemap.md`. It covers the whole product, not only the coloured screens. **43 components: 15 atoms, 17 molecules, 11 organisms.**

**Entry rule:** two or more screens, where a state is not a separate screen. Form controls enter with one. **Level** = 1 + the highest level inside; three is the ceiling. Two readings of the rule: a block that composes several texts is a molecule even with no atom inside (Banner, Toast), and a frame of the screen is an organism whatever it holds (Analyst header, Public bar, Footer). The level sets the order in which stage 08 loads the files.

**Two atoms are not in the wireframes:** the tape and the owner's mark were added at stage 06. They are listed because the screens in colour already carry them.

**No component needs a photograph or an icon.** The 69 pages hold no `img`, no `svg` and no picture placeholder.

## Level 1, atoms

| Component | Contains | Variants | States drawn | Screens / pages: nodes | Photo |
| --- | --- | --- | --- | --- | --- |
| **Button** | nothing | See the census: 4 ranks, one content form, sizes by container | ordinary, disabled, running (label changes to "Running") | 18 / 64: 1.1, 2.1, 2.7, 2.8, 3.1, 3.2, 4.1, 4.4, 5.1, 5.2, 6.1, 6.2, 6.3, 6.7, 7.1, 7.2, 7.3, 7.4 | no |
| **Caption** | nothing | above a block, column label in a stacked table | ordinary | 16 / 55: 1.1, 2.1, 2.7, 2.8, 3.2, 4.4, 5.1, 5.2, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 7.1, 7.4 | no |
| **Disclosure** | nothing | question, footer column | closed, open. Footer columns are closed at 360 and open from 700px | 8 / 13: 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.4 | no |
| **Field label** | nothing | plain, with "optional", with a note ("returns one value") | ordinary | 7 / 22: 1.1, 3.2, 4.4, 5.1, 5.2, 6.2, 6.7 | no |
| **Field, many lines** | nothing | text, query (code) | filled, empty, error | 2 / 7: 4.4, 6.7 | no |
| **Field, one line** | nothing | text, email, search, password, number | empty, placeholder, filled, error | 8 / 26: 1.1, 3.2, 4.1, 4.4, 5.1, 5.2, 6.2, 6.7 | no |
| **Hint** | nothing | help, error text under a field, note before the actions | ordinary, error | 2 / 12: 3.2, 4.4 | no |
| **Link** | nothing | in a sentence, on its own line, contact address, navigation item, row name | ordinary, current page | 20 / 68: 1.1, 2.1, 2.7, 2.8, 3.1, 3.2, 4.1, 4.4, 5.1, 5.2, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.1, 7.2, 7.4 | no |
| **Mark** | nothing | changed words (orange, from stage 06), search match | ordinary | 5 / 12: 2.1, 2.7, 2.8, 4.1, 4.4 | no |
| **Owner's mark** | nothing | card, row | ordinary. Added at stage 06; the wireframe has the name only | 6 / 35: 2.1, 2.7, 2.8, 4.1, 6.1, 7.4 | no |
| **Radio** | nothing | tile with a label | chosen, not chosen | 1 / 6: 3.2 | no |
| **Select** | nothing | one form | ordinary, disabled | 4 / 17: 3.2, 4.4, 5.1, 6.2 | no |
| **Tape** | nothing | card, row | as of, later than expected, source is down, empty, loading. Added at stage 06 | 7 / 36: 2.1, 2.7, 2.8, 3.1, 4.1, 6.1, 7.4 | no |
| **Value** | nothing | number, words in place of a number | ordinary, absent, loading (skeleton) | 5 / 31: 2.1, 2.7, 2.8, 6.1, 7.4 | no |
| **Wordmark** | nothing | link in a header, text on sign-in | ordinary, current page | 16 / 40: 1.1, 3.1, 3.2, 4.1, 4.4, 5.1, 5.2, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.1, 7.4 | no |

The product has no checkbox and no switch, so neither is listed.

## Level 2, molecules

| Component | Contains | Variants | States drawn | Screens / pages: nodes | Photo |
| --- | --- | --- | --- | --- | --- |
| **Action row** | Button | 1, 2 or 3 actions; destructive action set apart | ordinary | 14 / 51: 2.1, 2.7, 2.8, 3.2, 4.4, 5.2, 6.1, 6.2, 6.3, 6.7, 7.1, 7.2, 7.3, 7.4 | no |
| **Attribution** | Owner's mark, Link | owner, owner with a contact | ordinary | 5 / 31: 2.1, 2.7, 2.8, 6.1, 7.4 | no |
| **Banner** | text | problem, information, progress with steps, blocked action | one look per variant | 7 / 18: 1.1, 3.2, 4.4, 5.1, 7.1, 7.2, 7.3 | no |
| **Breadcrumb** | Link | 1 level, 2 levels | shown to the analyst only on the card | 8 / 34: 2.1, 2.7, 3.2, 4.4, 5.1, 5.2, 6.5, 6.6 | no |
| **Comparison table** | Caption | two columns | stacked rows with column labels at 360 | 2 / 3: 6.2, 6.3 | no |
| **Definition block** | Caption, Mark | current, previous | ordinary, changed | 6 / 33: 2.1, 2.7, 2.8, 4.4, 6.1, 7.4 | no |
| **Empty list message** | Link | nothing yet, nothing found | ordinary | 2 / 3: 3.1, 4.1 | no |
| **Field row** | Field label, any field, Hint, Button | field, group of radios, secret already set | ordinary, error, disabled | 6 / 21: 1.1, 3.2, 4.4, 5.1, 6.2, 6.7 | no |
| **Key and value rows** | text | on paper, on ink | ordinary | 3 / 10: 2.7, 5.2, 6.4 | no |
| **List head** | Field, Button | with search, without search | ordinary, zero, with a query | 2 / 6: 3.1, 4.1 | no |
| **List row** | Link, Tape, Owner's mark, Mark | metric, source | as of, later than expected, source is down, definition changed, with a found fragment | 2 / 5: 3.1, 4.1 | no |
| **Page heading** | text | with a lede, with a date, with an explanation | ordinary | 11 / 17: 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.1, 7.2, 7.3, 7.4 | no |
| **Panel** | Caption, Button | note, plan, tombstone, not published yet | ordinary | 7 / 15: 3.2, 6.2, 6.3, 6.5, 6.6, 6.7, 7.1 | no |
| **Side list** | Caption, Link | documents, settings | ordinary, current page | 5 / 8: 5.1, 5.2, 6.4, 6.5, 6.6 | no |
| **Source line** | Button | with an action | ordinary | 5 / 31: 2.1, 2.7, 2.8, 6.1, 7.4 | no |
| **State line** | Tape | as of, later than expected, source is down, empty, loading, definition changed | the variants are the states | 5 / 31: 2.1, 2.7, 2.8, 6.1, 7.4 | no |
| **Toast** | text | one form | shown, shown by address (`:target`) | 3 / 9: 2.8, 4.1, 6.7 | no |

## Level 3, organisms

The first eight hold no other organism. The last three do, and load after them.

| Component | Contains | Variants | States drawn | Screens / pages: nodes | Photo |
| --- | --- | --- | --- | --- | --- |
| **Analyst header** | Wordmark, Link, account menu | one form | current item; account menu closed, open | 7 / 24: 3.1, 3.2, 4.1, 4.4, 5.1, 5.2, 7.1 | no |
| **Dialog** | Toast, Action row | send, confirm deletion | ordinary, copied, no clipboard | 2 / 10: 2.8, 4.4 | no |
| **Footer** | Disclosure, Link | full (13 pages), app (24), minimal (31) | ordinary | 20 / 68: 1.1, 2.1, 2.7, 2.8, 3.1, 3.2, 4.1, 4.4, 5.1, 5.2, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.1, 7.2, 7.4 | no |
| **Form** | Field row, Action row, Panel | page form, short form in a line, form in a panel | ordinary, error, running, passed, saved value | 7 / 22: 1.1, 3.2, 4.4, 5.1, 6.2, 6.7, 7.4 | no |
| **Listing** | List row, Empty list message | metrics, sources | filled, found, not found, empty | 2 / 6: 3.1, 4.1 | no |
| **Number card** | Value, State line, Definition block, Attribution, Source line, Action row, Key and value rows | reader, analyst, public (no send), source section open | every state of the State line and two combinations | 5 / 31: 2.1, 2.7, 2.8, 6.1, 7.4 | no |
| **Public bar** | Wordmark, Button | guest, signed in (name, no button) | ordinary | 8 / 13: 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.4 | no |
| **System page** | Page heading, Banner, Panel, Action row | not found, our failure, maintenance | ordinary | 3 / 4: 7.1, 7.2, 7.3 | no |
| **Document shell** | Side list, Page heading, Key and value rows, Form | with a side list, without | ordinary | 4 / 5: 6.4, 6.5, 6.6, 6.7 | no |
| **Page section** | anything | public page, settings block | ordinary | 6 / 13: 5.1, 5.2, 6.1, 6.2, 6.3, 7.4 | no |
| **Settings shell** | Side list, Page section, Breadcrumb | people, plan and seats | ordinary | 2 / 5: 5.1, 5.2 | no |

## Census of controls

Taken in a browser at 360 and 1280. **953 controls at each width, 915 of them visible;** the other 38 appear only for an analyst or for one kind of search. No control exists at one width only. At 360 the links of the full footer sit inside closed columns.

| Family | Count | Family | Count |
| --- | --- | --- | --- |
| Footer links | 184 | Contact links on the card | 31 |
| Buttons | 170 | Links in text | 30 |
| Header items | 96 | Side list items | 28 |
| Field labels | 85 | Names in a row | 28 |
| Disclosures | 61 | Account menu | 24 |
| One-line fields | 60 | Radios, each with its tile | 18 + 18 |
| Breadcrumb links | 38 | Many-line fields | 13 |
| Wordmark | 37 | Selects | 32 |

### Button: rank by container

Rank is read from the markup and position. Emphasis (filled, outline, on ink) is not read here: a grey page has none. Stage 08 fills it from the coloured screens.

| Rank | Count | Containers |
| --- | --- | --- |
| Main action of a zone | 52, of them 10 disabled | form 18, dialog 9, product page hero 5, list head with search 5, invitation 4, sign-in 3, list head 2, system page 2, trust page 2, pricing 1, support 1 |
| Secondary | 113, of them 3 disabled | card 44, dialog 19, members row 15, form 11, public bar 11, source section 8, cookie notice 2, system page 1, trust form 1, seats 1 |
| Destructive, opens a question | 4, of them 2 disabled | metric form 2, under the source form 2 |
| Destructive, confirms | 1 | dialog |

- **Content:** a label, always. No icon in front, no arrow behind, no icon alone.
- **Size:** set by the container. Small (44px) in a row, in the public bar, beside a secret, in the definition block and in the source section; medium (52px) in a card, a form and a dialog; large (56px) in a list head, a hero, on a system page, on sign-in and beside a field in a one-line form. Taken from the coloured screens on 2026-12-24; sign-in and the one-line form are not coloured yet.
- **Folded together:** links and `button` elements that look alike, and full width against own width, which is layout.

### One job, several forms

| Job | Forms | What to do |
| --- | --- | --- |
| Field row | four sets of classes: `wf-field-row`, `wf-fld`, `tp-field`, a bare `label` | one component |
| Error on a field | `wf-field--flagged` with `wf-inline`; `wf-field--bad` with `wf-hint--bad` | one state |
| Help under a field | `wf-help`, `wf-hint` | one component |
| Breadcrumb | `wf-crumb`, `wf-crumbs` | one component |
| List head | `wf-listhead`, `wf-listing__bar` | one component, two variants |
| Header of a table | sources say "Name, sorted A to Z", metrics say "Name" with an arrow | one form: "Name" with the arrow, and the order in words for assistive technology |
| Previous definition | concrete panel on the card, `wf-prev` in the editor | one component |
| Lede under a heading | `pp-lede`, `tp-lede`, `sys__lead` | one component |
| Test the connection, Run, Run again | main before the check passes, secondary after it | keep: the rank follows the next step |
| Delete metric | secondary in the form, main in the dialog | keep: one opens the question, one answers it |
| Open an example card, Go to your metrics, Connect a source | a button and a text link on the product page | keep: node 6.1 allows one main action |
| Copy link | `a` on eight pages, `button` on one | prototype only; a button in the product |

### Controls without a family

| Control | Where | Decision |
| --- | --- | --- |
| "Where do I find this?" | 3.2, 4.4 | Leads nowhere. Out of the colour copies by the owner, 2026-12-24, until the documentation (6.4) exists |
| Account menu | analyst header | Part of the header, the only menu in the product |
| Seats number with "Update seats" | 5.2 | One-off layout; the field itself is a variant of the one-line field |

### Variants of place, named on 2026-12-24

The critique found rules that changed a component because of where it stood. Each is a modifier now, with the same look: `value--figure`, `source-line--last`, `definition--before` on the card, `toast--strip`, `disclosure--column`, `connection--plain`, `banner--large`, `banner--sheet`, `panel--large`, `transfer--sheet`. `btn--snug-phone` is the button of a dialog on a phone, `btn--fit-desktop` the button of a list head from 700px, `btn--compact-phone` the button in the sticky row of a form. The shadow of the card follows the state of the page and stays a state.

## One-off

Not components: they have no level and are not counted in the 43. Where one is already coloured, its classes stand in `kit.css`, because a coloured page has no styles of its own.

Members table (5.1), sign-in gate (1.1), cookie notice with two equal actions (7.4), certification badges (6.2), kept and not kept lists (6.5), the permanent link box in the send dialog (2.8), seat price rows (5.2), plan price line (6.3), the steps of a connection test (3.3, inside Banner).

**Two drawings are not one-off:** Connection stands on three screens (3.2, 4.4, 7.1) and Transfer on two (6.1, 6.5). The wireframes hold no drawings, so they are counted apart from the 43, and stage 08 gives each a file of its own.

**Built at stage 07 for the product page (6.1) and used only there, except Transfer:** Hero (the claim beside a live card), Slips (one thing counted twice), Tiles (the four sentences, each with a drawing), Transfer (rows stay, words move). **For connecting a source (3.2):** Connection, the line from the source to Plumb: not tested, being tested, connected, broken. **For defining a metric (4.4):** the same line ends in a slot for the number; the definition field in the size the reader sees; the two definitions side by side. **For the privacy policy (6.5):** Kept and not kept, two lists as a full sheet and an empty outline; the document shell got its colour. **For the 404 (7.1):** Lost link, the line that leads to an empty outline, and the panel of what is gone. **For the registry:** the empty list with its labels on a phone, and the message as a strip under the header. They stand in the kit because a coloured screen carries no style of its own.

## Folded together, and by what

- **Banner** takes `wf-banner`, `wf-blocked`, `wf-run`, `wf-progress` and `sys__said`: each is one bold fact and an explanation.
- **Panel** takes `wf-aside`, `tp-box`, `wf-mark`, `wf-contact`, `tp-plan` and `sys__tomb`: a title or caption and a body on a quiet ground.
- **Side list** takes the documents rail and the settings rail. The caption is present only in the first; the list of pages and the current item are the same.
- **Source section** (2.7) is the open condition of the number card, not a component of its own.

## Left for later

- Seven states have words in `voice/docs/microcopy.md` and no screen, so they are not in the tables.
- The destructive button is red (`btn--danger`, `btn--danger-main`), accepted by the owner on 2026-12-24.
