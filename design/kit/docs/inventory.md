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
| **Form** | Field row, Action row, Panel | page form, short form in a line, form in a panel | ordinary, error, running, passed, saved value | 6 / 22: 3.2, 4.4, 5.1, 6.2, 6.7, 7.4 | no |
| **Listing** | List row, Empty list message | metrics, sources | filled, found, not found, empty | 2 / 6: 3.1, 4.1 | no |
| **Members table** | Owner's mark, Select, Button, Banner | wide, two lines on a narrow sheet | ordinary, invited, refused with its reason | 1 / 4: 5.1 | no |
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

Not components: they have no level and are not counted in the 43. Where one is already coloured, its classes stand in the system, because a coloured page has no styles of its own.

Members table (5.1), sign-in gate (1.1), cookie notice with two equal actions (7.4), certification badges (6.2), kept and not kept lists (6.5), the permanent link box in the send dialog (2.8), seat price rows (5.2), plan price line (6.3), the steps of a connection test (3.3, inside Banner).

**Two drawings are not one-off:** Connection stands on three screens (3.2, 4.4, 7.1) and Transfer on two (6.1, 6.5). The wireframes hold no drawings, so they are counted apart from the 43, and stage 08 gives each a file of its own.

**Screens of eight components that came after the tables above.** Read by stage 10: these are the pages to look at when one of them changes its width.

| Component | Screens in colour | Grey, waits for stage 12 |
| --- | --- | --- |
| Connection | 3.2, 4.4, 7.1 | none |
| Kept and not kept | 6.5 | 6.2 |
| Seats used | 5.1 | 5.2 |
| Slips, Tiles, Hero | 6.1 | none |
| Transfer | 6.1, 6.5 | none |
| Source section | 2.7 | none |

**What each screen does at each width is already decided** in the section "Responsive" of 14 node pages in `ia/docs/pages/`: `connect-source`, `define-metric`, `legal-and-content`, `metric-registry`, `number-card`, `pricing`, `product-page`, `send`, `sign-in`, `source-layer`, `sources`, `system-pages`, `trust-security`, `workspace`.

**Built at stage 07 for the product page (6.1) and used only there, except Transfer:** Hero (the claim beside a live card), Slips (one thing counted twice), Tiles (the four sentences, each with a drawing), Transfer (rows stay, words move). **For connecting a source (3.2):** Connection, the line from the source to Plumb: not tested, being tested, connected, broken. **For defining a metric (4.4):** the same line ends in a slot for the number; the definition field in the size the reader sees; the two definitions side by side. **For the privacy policy (6.5):** Kept and not kept, two lists as a full sheet and an empty outline; the document shell got its colour. **For the 404 (7.1):** Lost link, the line that leads to an empty outline, and the panel of what is gone. **For the registry:** the empty list with its labels on a phone, and the message as a strip under the header. They stand in the kit because a coloured screen carries no style of its own.

## Folded together, and by what

- **Banner** takes `wf-banner`, `wf-blocked`, `wf-run`, `wf-progress` and `sys__said`: each is one bold fact and an explanation.
- **Panel** takes `wf-aside`, `tp-box`, `wf-mark`, `wf-contact`, `tp-plan` and `sys__tomb`: a title or caption and a body on a quiet ground.
- **Side list** takes the documents rail and the settings rail. The caption is present only in the first; the list of pages and the current item are the same.
- **Source section** (2.7) is the open condition of the number card, not a component of its own.

## Left for later

- Seven states have words in `voice/docs/microcopy.md` and no screen, so they are not in the tables.
- The destructive button is red (`btn--danger`, `btn--danger-main`), accepted by the owner on 2026-12-24.

## Consolidation

Stage 08, step 2, 2026-12-24. **Accepted by the owner, 2026-12-24.** No code was written at this step. The owner had already decided, at step 1: the six drawings get files of their own, "seats used" becomes a component.

**50 components: 14 atoms, 23 molecules, 13 organisms.** Since 2026-12-26 there are 51: the Members table joined the organisms. Before: 43 rows, 6 drawings without a level and one block counted as one-off, which makes 50. Two moves cancel out: "Field, many lines" folds into Field, and the source section leaves the card. The list got no shorter, because stage 07 had already folded it; what goes down is the number of drawings of one thing: the tape from four to one, the owner's mark from three to one, the wordmark from two to one.

**Rule of division:** the zones and their order. A different look with the same zones is a variant.

| Level | Component | Axes and values |
| --- | --- | --- |
| atoms | **Button** | **emphasis:** outline, main, on ink, delete, confirm deletion. **size:** 44, 52, 56px, set by the place. **content:** a label, always |
| atoms | **Caption** | one form; display letters over a list of what is kept |
| atoms | **Disclosure** | **place:** question, footer column |
| atoms | **Field** | **content:** one line, number, text, definition, query. **state:** error, disabled. Takes in "Field, many lines" |
| atoms | **Field label** | with a note or without |
| atoms | **Hint** | help, error |
| atoms | **Link** | in a sentence, on a line of its own |
| atoms | **Mark** | **meaning:** changed (orange), found (yellow) |
| atoms | **Owner's mark** | **size:** 36, 48, 104px. Black, inverted on ink |
| atoms | **Radio** | one form, chosen or not |
| atoms | **Select** | one form |
| atoms | **Tape** | **size:** card, small (16px). **state:** as of, later, down, empty, loading, unprinted |
| atoms | **Value** | **content:** number, words, skeleton. **size:** card, figure |
| atoms | **Wordmark** | one form |
| molecules | **Action row** | in a form, in a dialog, stuck to the bottom of a phone |
| molecules | **Attribution** | owner, contact |
| molecules | **Banner** | **emphasis:** problem (black), news (outline), refusal (concrete). **size:** ordinary, large |
| molecules | **Breadcrumb** | one form |
| molecules | **Comparison table** | one form |
| molecules | **Connection** | **state:** not tested, testing, connected, broken. **content:** two names, a name and a value, a lost link |
| molecules | **Definition block** | current, before the change |
| molecules | **Empty list message** | one form, in a table or alone |
| molecules | **Field row** | **content:** field, group of radios, secret already set |
| molecules | **Kept and not kept** | one form |
| molecules | **Key and value rows** | on paper, on ink |
| molecules | **List head** | with a search, without |
| molecules | **List row** | metric, source |
| molecules | **Page heading** | with a lede, with a date |
| molecules | **Panel** | **emphasis:** quiet, paper, gone (dashed). **size:** ordinary, large |
| molecules | **Seats used** | one form. New: it stands on two screens |
| molecules | **Side list** | a column, a line that scrolls on a phone |
| molecules | **Slips** | one form |
| molecules | **Source line** | one form |
| molecules | **State line** | **state:** as of, later, down, empty, loading, changed |
| molecules | **Tiles** | **emphasis:** yellow, quiet, ink |
| molecules | **Toast** | in a dialog, a strip under the header |
| molecules | **Transfer** | on a band, on a sheet |
| organisms | **Dialog** | send, confirm deletion |
| organisms | **Listing** | metrics, sources |
| organisms | **Members table** | a table, two lines a person on a narrow sheet. Added at stage 09, step 5 |
| organisms | **Number card** | reader, analyst, public |
| organisms | **Source section** | one form. Was a part of the card; its zones are its own: heading, rows, close |
| organisms | **Analyst header** | one form |
| organisms | **Footer** | full, app, minimal |
| organisms | **Form** | page form, one line, inside a panel |
| organisms | **Public bar** | guest, signed in |
| organisms | **System page** | not found, our failure, maintenance |
| organisms | **Hero** | one form |
| organisms | **Page section** | **emphasis:** paper, concrete, yellow, ink. One column or two |
| organisms | **Document shell** | with a side list, without |
| organisms | **Settings shell** | people, plan and seats |

**Emphasis of the button.** In the product: 170 buttons (52 main, 113 secondary, 4 open a deletion, 1 confirms it). In the coloured sample, 112 visible at one width: outline 65, main 34, on ink 8, delete 4, confirm 1. "Confirm deletion" occurs once in the product. It stays: the one place where a mistake cannot be undone has to look different.

**Not an axis:** the width of a button. `--wide`, `--wide-phone`, `--fit-desktop`, `--snug-phone` and `--compact-phone` are layout, stage 10 decides which stay.

**A fourth axis: state,** for Tape, State line and Connection. It does not fold into the three, because a state comes from data and not from a designer.

### Drift that stays, with its reason

| What | Why |
| --- | --- |
| State line, 17 to 19px | At 18px the main line of the ordinary card wraps to two lines at 360px. Measured |
| Inset of the previous definition, 14 to 18px | With the 20px of a panel the changed card grows by 14px at 360px. Measured |
| Size of the owner's mark: 36, 48, 104px | Size by place: row, card, tile |
| Hatch of "source is down", two scales | Follows the size of the tape |
| Corners of 12px and 99px | A sheet that rises from the bottom of a phone; the link drawn on a tile |
| Three colours of a hairline | By ground: paper, ink, yellow |
| Line heights from .86 to 1.8 | From the largest numeral to a line of small text |

**Not decided: the 23 values of space.** Folding them into a short scale would move almost every screen by 1 to 3px. They go into `tokens.css` as they are, and the owner sees them side by side on the page of geometry at step 4. The same for eleven sizes of text.

### Controls without a form, closed

| Control | Screen | Decision |
| --- | --- | --- |
| Main button across a narrow column; signing in | Sign-in | Main, large, full width. While signing in it stays live, because it is the way to try again; a banner says what is happening, wireframe `sign-in-loading`. Corrected at step 9 |
| Two equal buttons of the cookie notice | Cookie notice | Two outline buttons of 52px. Neither is main, because the choices are equal |
| Small button in a row of a table | People | Outline, 44px |
| Form in one line | People, Plan and seats | Form, one line; its button is 56px, the height of the field |
| Number field with its button | Plan and seats | Field, number, in the same one-line form |
| Form inside a panel, support form | Trust and security, Support | The ordinary form sheet. The paper panel is for a plan on the pricing page |
| Link on its own line | Trust and security, People | Link, on a line of its own |
| Found words in a list | Search in the registry | Mark, found: yellow |
| List head without a search, row of a source | Sources | List head without a search; list row, source |
| Message of an empty list on its own page | Sources | Empty list message, alone |
| Comparison table | Trust and security, Pricing | As in the kit |
| Side list of the settings | People, Plan and seats | Side list, column. On a phone it is the line that scrolls |
| Link inside a banner | 500, Maintenance | Underlined, in the colour of the banner text |
| Hover, pressed, disabled of everything but the button | All screens | Decided with each component at step 5. Links underline, controls take one shared ground |

### Map of renames

Step 6 carries it out in the generator, stage 12 reads the last column. Pages are counted in `design/`.

| Was | Becomes | Coloured pages | Nodes in the grey product |
| --- | --- | --- | --- |
| `.header__mark` | `.wordmark` | 16: registry, both forms, 404 | analyst header |
| `.attribution::before`, `.list__owner::before`, `.tile__owner::before` | `.owner-mark` with `--small`, `--large` | 32: card family, registry, product page | 2.1, 2.7, 2.8, 4.1, 6.1, 7.4 |
| `.state[data-kind=time]::before/::after` | `.tape` | 30: card family, product page | 2.1, 2.7, 2.8, 6.1, 7.4 |
| `.list__state::after`, `.tile__state::before` | `.tape--small` | 7: registry, product page | 3.1, 4.1, 6.1 |
| `.empty::before`, `.list__empty td::before` | `.tape--blank` | 1: empty registry | 3.1, 4.1 |
| `.list__empty` | `.empty` | 1: empty registry | 3.1, 4.1 |
| `.list__frag mark` | `.mark--found` | 0 | 4.1 search |
| `mark` | `.mark` | 17: card family, form of a metric, registry | 2.1, 2.7, 2.8, 4.1, 4.4 |
| `.list__state[data-age=overdue] mark` | `.mark--late` | 2: registry | 4.1 |
| `select.field` | `.select` | 12: both forms | 3.2, 4.4, 5.1, 6.2 |
| `.choice__item`, `.choice input` | `.radio`; the group stays `.choice` | 6: connecting a source | 3.2 |
| `.source-section .rows .row`, `.rows .row` | `.rows--ink`, `.rows` | 8: source section | 2.7 |
| `.dialog .actions` | `.actions--dialog` | 10: dialogs | 2.8, 4.4 |
| `.page--form .form>.actions` | `.actions--sticky` | 12: both forms | 3.2, 4.4 |
| `.document>.side-list` | `.side-list--line` | 1: privacy policy | 6.4, 6.5, 6.6, settings |
| `.document .page-heading`, `.page--form>h1`, `.connection` | `--band`, the yellow band, on the heading and the connection | 15: both forms, privacy policy, 404 | 3.2, 4.4, 6.4 to 6.7 |
| `.holds .caption`, `.panel--gone strong` | `.caption--display` | 3: privacy policy, 404 | 6.5, 7.1 |
| `.source-section`, `.toast--strip`, `.footer--full`, `.band--ink` over `:focus-visible` | one role for the ring, set by the ink ground | all of these | the same |
| `.section .tile*` | `.tile*` | 4: product page | 6.1 |
| `.header__search-route` | `.header__route` | 16: registry, both forms, 404 | analyst header |
| `.dialog .muted`, `.dialog>p` | `.dialog__note`, `.dialog__text` | dialogs | 2.8, 4.4 |
| `.section.band` | `.band`; the class `section` goes | product page | 6.1 |
| `.section.prose` | `.prose` | privacy policy | 6.4 to 6.7 |
| `.document>*`, `.document__body` | `.document` > `.side-page.side-page--end` > the parts (the grid became a pattern at stage 09) | privacy policy | 6.4 to 6.7 |
| `.system~.footer` | `.footer--wide` | 404 | 7.1 to 7.3 |
| `.hero__claim` | `.page-heading.hero__claim` | product page | 6.1 |
| `.list__empty`, `tr.list__ghost` | `tr.list__blank` with `.list__ghost` and `.empty` inside | empty registry | 3.1, 4.1 |

Added at step 6, 2026-12-25: `.definition p` to `.definition__text`; `.tile mark` to `.mark--plain`; rows of a list to `.list-row`; `.secret.field--error` to `.secret--error`; the date of a document to `.page-heading__date`; `.crumb` inside a page heading to `.crumb--flush`; `.attribution--contact` joins `.attribution`; `.source-line--last` and `.connection--plain` go; the grey `tp-ul` becomes `.bullets`. All of them are carried out by `design/_names.py`.

### Classes nobody wears

| Class | Coloured pages | Grey product | Decision |
| --- | --- | --- | --- |
| `actions__apart` | 0 | 0 | Delete. The gap before a deletion is `actions__gap` |
| `list__frag` | 0 | 1 page, search | Keep, waits for stage 12 |
| `link` | 0 | 30 links in text | Keep |
| `field--number` | 0 | 1 page | Keep |
| `form--line` | 0 | 2 screens | Keep |
| `panel--paper` | 0 | 1 screen | Keep |
| `compare` | 0 | 2 screens | Keep |
| `empty` | 0 | 1 page | Keep, takes in `list__empty` |
| `settings` | 0 | 2 screens | Keep |

## Built (step 5)

| Component | Level | File | Page | States |
| --- | --- | --- | --- | --- |
| Button | atoms | `design/system/components/button.css` | `design/kit/button.html` | pointed at, pressed, keyboard focus, disabled |
| Caption | atoms | `design/system/components/caption.css` | `design/kit/caption.html` | none, not interactive |
| Disclosure | atoms | `design/system/components/disclosure.css` | `design/kit/disclosure.html` | pointed at, pressed (the same), keyboard focus |
| Field | atoms | `design/system/components/field.css` | `design/kit/field.html` | pointed at, keyboard focus, error, disabled |
| Field label | atoms | `design/system/components/label.css` | `design/kit/label.html` | none, not interactive |
| Hint | atoms | `design/system/components/hint.css` | `design/kit/hint.html` | none, not interactive |
| Link | atoms | `design/system/components/link.css` | `design/kit/link.html` | pointed at, pressed (the same), keyboard focus |
| Mark | atoms | `design/system/components/mark.css` | `design/kit/mark.html` | none, not interactive |
| Owner's mark | atoms | `design/system/components/owner-mark.css` | `design/kit/owner-mark.html` | none, not interactive |
| Radio | atoms | `design/system/components/radio.css` | `design/kit/radio.html` | pointed at, pressed, keyboard focus, chosen |
| Select | atoms | `design/system/components/select.css` | `design/kit/select.html` | pointed at, keyboard focus, disabled |
| Tape | atoms | `design/system/components/tape.css` | `design/kit/tape.html` | none of a control; five states of the data |
| Value | atoms | `design/system/components/value.css` | `design/kit/value.html` | none, not interactive |
| Wordmark | atoms | `design/system/components/wordmark.css` | `design/kit/wordmark.html` | pointed at, pressed (the same), keyboard focus |
| Action row | molecules | `design/system/components/actions.css` | `design/kit/actions.html` | none, the buttons keep theirs |
| Attribution | molecules | `design/system/components/attribution.css` | `design/kit/attribution.html` | none, the address is a Link |
| Banner | molecules | `design/system/components/banner.css` | `design/kit/banner.html` | none, not interactive |
| Breadcrumb | molecules | `design/system/components/breadcrumb.css` | `design/kit/breadcrumb.html` | none, the parent is a Link |
| Comparison table | molecules | `design/system/components/compare.css` | `design/kit/compare.html` | none, not interactive |
| Connection | molecules | `design/system/components/connection.css` | `design/kit/connection.html` | none of a control; four states of the test |
| Definition block | molecules | `design/system/components/definition.css` | `design/kit/definition.html` | none, not interactive |
| Empty list message | molecules | `design/system/components/empty.css` | `design/kit/empty.html` | none, not interactive |
| Field row | molecules | `design/system/components/field-row.css` | `design/kit/field-row.html` | none, the control keeps its own; the secret has an error |
| Kept and not kept | molecules | `design/system/components/holds.css` | `design/kit/holds.html` | none, not interactive |
| Key and value rows | molecules | `design/system/components/rows.css` | `design/kit/rows.html` | none, not interactive |
| List head | molecules | `design/system/components/list-head.css` | `design/kit/list-head.html` | none, the field and the button keep theirs |
| List row | molecules | `design/system/components/list-row.css` | `design/kit/list-row.html` | pointed at (the whole row), pressed (the same), keyboard focus |
| Page heading | molecules | `design/system/components/page-heading.css` | `design/kit/page-heading.html` | none, not interactive |
| Panel | molecules | `design/system/components/panel.css` | `design/kit/panel.html` | none, not interactive |
| Seats used | molecules | `design/system/components/seats.css` | `design/kit/seats.html` | none, the way out is a Link |
| Side list | molecules | `design/system/components/side-list.css` | `design/kit/side-list.html` | pointed at, pressed (the same), keyboard focus, current page |
| Slips | molecules | `design/system/components/slips.css` | `design/kit/slips.html` | none, a drawing |
| Source line | molecules | `design/system/components/source-line.css` | `design/kit/source-line.html` | none, the button keeps its own |
| State line | molecules | `design/system/components/state.css` | `design/kit/state.html` | none of a control; six states of the data |
| Tiles | molecules | `design/system/components/tiles.css` | `design/kit/tiles.html` | none, not interactive |
| Toast | molecules | `design/system/components/toast.css` | `design/kit/toast.html` | none, the link inside is a Link |
| Transfer | molecules | `design/system/components/transfer.css` | `design/kit/transfer.html` | none, a drawing |
| Analyst header | organisms | `design/system/components/header.css` | `design/kit/header.html` | pointed at, keyboard focus, current place, account open |
| Dialog | organisms | `design/system/components/dialog.css` | `design/kit/dialog.html` | none, the buttons keep theirs |
| Document shell | organisms | `design/system/components/document.css` | `design/kit/document.html` | none, the side list keeps its own |
| Footer | organisms | `design/system/components/footer.css` | `design/kit/footer.html` | none, links and columns keep theirs |
| Form | organisms | `design/system/components/form.css` | `design/kit/form.html` | none, fields and buttons keep theirs |
| Hero | organisms | `design/system/components/hero.css` | `design/kit/hero.html` | none |
| Listing | organisms | `design/system/components/listing.css` | `design/kit/listing.html` | none of a control; an empty list |
| Members table | organisms | `design/system/components/members.css` | `design/kit/members.html` | none, the select and the button keep theirs; invited, refused |
| Number card | organisms | `design/system/components/card.css` | `design/kit/card.html` | none of a control; six states of the data |
| Page section | organisms | `design/system/components/section.css` | `design/kit/section.html` | none |
| Public bar | organisms | `design/system/components/bar.css` | `design/kit/bar.html` | none, the button keeps its own |
| Settings shell | organisms | `design/system/components/settings.css` | `design/kit/settings.html` | none, the side list keeps its own |
| Source section | organisms | `design/system/components/source-section.css` | `design/kit/source-section.html` | none, the button keeps its own |
| System page | organisms | `design/system/components/system.css` | `design/kit/system.html` | none |

## Patterns (stage 09)

A level above the components: compositions that stand on three screens or more. The screens and the counts are in `design/kit/docs/architecture.md`, "Patterns".

| Pattern | File | Page | Built from |
| --- | --- | --- | --- |
| Frame of a page | `design/system/patterns/page-frame.css` | `design/kit/page-frame.html` | Analyst header or Public bar, Footer |
| Heading with a way back | `design/system/patterns/way-back.css` | `design/kit/way-back.html` | Breadcrumb, Page heading |
| Page with a side list | `design/system/patterns/side-page.css` | `design/kit/side-page.html` | Page heading, Side list, Document shell or Settings shell |
