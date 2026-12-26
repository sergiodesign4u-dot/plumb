# Census of forms

Read in a browser from computed styles, not from the stylesheet. Counts only; step 2 decides.

## Measured BEFORE the system (step 1), 2026-12-24

**How.** Playwright, 48 coloured pages, widths 360 and 1280px. The width was measured on every page: `clientWidth` equal to the window, no sideways scroll on any. The panel of the prototype was blocked, so only the product was read. A control is a link, a button, a label, a field, a `summary`, or an element that brings its own pointer cursor. **654 controls at each width, 617 of them visible.** Hidden ones: the breadcrumb of an analyst on the reader's card, and buttons for an analyst.

30 properties were stored for each control, then grouped. Two controls count as one form when font size, side padding, minimal height, ground, text colour, border colour and line height agree.

### 1. Drift inside a family

360 and 1280 together, visible controls only. A family that is not listed has one value of every property.

| Family | Seen | Property | Values |
| --- | --- | --- | --- |
| Button | 224 | text size | 17px 198, 14px 26 (row of a form on a phone) |
| | | side padding | 8px 114, 22px 76, 16px 34 |
| | | height | 52px 174, 44px 34, 56px 16 |
| | | **line height** | **1.2 on links 180, 1.5 on `button` 44** |
| | | border colour | ink 176, soft 26 (disabled), white 16 (on ink), red 6 |
| | | ground | none 146, ink 50, concrete 26 (disabled), red 2 |
| Footer link | 232 | height | 45px 162 (short footer), 44px 70 (full footer) |
| Breadcrumb | 30 | **line height** | **1.3 28, 1.5 2** |
| | | height | 38px 28, 41px 2 |
| Disclosure | 62 | text size and colour | 18px ink 32 (question), 14px yellow 30 (footer column) |
| Header item | 128 | mark of the current page | 30 with a line, 98 without |
| Field, many lines | 24 | text size | definition 20 and 26px, query 17px in monospace |
| Side list | 12 | current item | a line under it on a phone, at the side on a desktop |
| Radio, field, select, label, row name, contact link, wordmark | 472 | none | one form each, apart from chosen and not chosen |

**Border colour, the costliest drift, is clean:** every colour of a border has a reason (disabled, on ink, deleting).

**Two real drifts of controls, both of line height.** The rest follows an axis of the inventory: rank, size by container, state.

At 360px the buttons have **19 forms,** at 1280px also 19. By rank and state, 112 buttons a width: outline 63, main 25, main disabled 9, on ink 8, outline disabled 2, delete 2, delete disabled 2, confirm deletion 1.

**Low targets at 360px:** breadcrumb 38 and 41px; row name 34px, but the whole row is the target; three links on the product page 20 to 24px, inside sentences. All meet the 24px minimum of WCAG 2.2 or its exception for text.

### 2. One job, several forms

| Words | Forms | Reason known? |
| --- | --- | --- |
| Close | small on ink in the source section; medium outline in the dialog | yes, the container |
| Copy link | a link on 8 pages, a disabled `button` on 1 | prototype only |
| Delete metric | red outline in the form; red ground in the dialog | yes, one asks, one answers |
| Run, Run again, Test the connection | main before the check passes, outline after | yes, the next step |
| Save metric, Save source | disabled, then main | yes |
| Plumb (wordmark) | `header__mark` for an analyst, `wordmark` in public | **no:** same look, two classes |
| Connect a source, Open an example card, Go to your metrics | large main button in the hero, a text link in the yellow band below | yes, node 6.1 allows one main action |
| Owner's initials | 48px on the card, 36px in a row, 104px on a tile | **no:** one atom drawn three times |
| Tape | large on the card, small in a row, small on a tile | **no:** one atom drawn three times |
| Documentation, Support and contact, What Plumb is, Trust and security, Sources, Metrics | header, breadcrumb, footer, side list | yes, different navigation |

### 3. Control without a form

Inventory of the whole product minus what is drawn in colour. **Fourteen rows.** Step 2 closes each with a decision.

| Form | Screen | State today |
| --- | --- | --- |
| Large main button across a narrow column, and the same while signing in | 1.1 | no form |
| Two equal buttons of the cookie notice | 7.4 | no form |
| Small button in a row of a table | 5.1 members | size exists, the row does not |
| Form in one line: field, choice, button | 5.1, 5.2 | class `form--line`, no coloured screen |
| Number field with its button | 5.2 | class `field--number`, no coloured screen |
| Form inside a panel; support form | 6.2, 6.7 | classes `panel--paper`, no coloured screen |
| Link on its own line | 6.2, 5.1 | class `link`, no coloured screen |
| Found words in a list | 4.1 search | class `list__frag`, no coloured screen |
| List head without a search, row of a source | 3.1 | no coloured screen |
| Message of an empty list on a page of its own | 3.1 | class `empty`, no coloured screen |
| Comparison table | 6.2, 6.3 | class `compare`, no coloured screen |
| Side list of the settings | 5.1, 5.2 | class `settings`, no coloured screen |
| Text link inside a banner of our failure and of maintenance | 7.2, 7.3 | no coloured screen |
| Hover, pressed and disabled of everything but the button | all | no form; step 5 |

**Class in the kit that no screen wears and no node asks for:** `actions__apart`.

### Taken off at checking

| Row | Why |
| --- | --- |
| Open account menu | Exists in the kit and in the header, closed on a page until it is pressed |
| Breadcrumb on a reader's card | Hidden on purpose: only an analyst sees it |
| Three breadcrumbs with a height of 0 | The same hidden ones |
| White ring around 22 buttons | Focus set by the script when a dialog opens, not a form |

## Measured AFTER the system (step 6)

**How, 2026-12-25.** The 48 coloured pages were translated to the classes of the system in the browser, with `design/system/index.css` in place of `kit.css`, at 360 and 1280px. The files in `design/` did not change, so this is a trial of the product on the system; step 8 repeats it on the real pages. The same definition of a control, one counter for both sides (text size, side padding, minimal height, ground, text, border, line height), so "before" here differs from the 19 forms counted at step 1.

| Measure | Before | After |
| --- | --- | --- |
| Controls on the 48 pages, at each width | 654 | 654 |
| Families of controls | 16 | 16 |
| Forms of a button at 360px | 16 | 14 |
| Forms of a button at 1280px | 14 | 12 |
| Forms of a breadcrumb | 2 | 1 |
| Drift of line height between a link and a `button` | yes | none |
| Pages wider than the window | 0 | 0 |

Heights of pages move by 2 to 60px. Checked by element on four form pages: every shift comes from the fold of spaces (6 to 8px above a hint and under a label, 26 to 28 or 24px insets). Step 8 explains the rest page by page.

**Unexplained difference: one.** Small text of the strip "Later than expected" is white, it was `--color-on-ink`. Step 5 missed it. The owner keeps white, 2026-12-25.

### 1. Missing in the system

| What the product needs | Where | Proposal |
| --- | --- | --- |
| Bulleted list inside a text | Pricing, trust and security: 3 grey pages | Add now as a style of text. It repeats, and every page of documents will need it |
| Row of a member: role to choose, "Remove" | Workspace: 4 grey pages | Stage 12, as already decided with the settings |
| Bar of the cookie notice | Cookie notice: 1 grey page, after the MVP | Stage 12. Its two buttons exist, the bar does not |
| Narrow page with one field | Sign-in: 3 grey pages | Stage 12. Field, button and banner exist; the page is put together from them |
| Two plans side by side | Pricing: 1 grey page | Stage 12, from the paper panel |
| Two short statements, "SOC 2 Type II: not held yet" | Trust and security: 2 grey pages | Stage 12. Used in one place only |

### 2. Drawn past the system

No inline style, no style on a page. Old names only:

| Old in the product | New in the system | Coloured pages |
| --- | --- | --- |
| 27 rows of the map of renames, accepted at steps 2 and 5 | see `docs/inventory.md` | all 48 together |
| `.definition p` | `.definition__text` | 32 |
| Two paragraphs of the owner, `.attribution` and `.attribution--contact` | one `.attribution` with the mark and both lines | 30 |
| `.page--form>.crumb` | `.crumb--flush` inside the page heading | 12 |
| `.tile mark` | `.mark--plain` | 4 |
| `.source-line--last` | not needed, the card does it | 4 |
| `.list tbody tr` | `.list-row` | 2 |
| `.connection--plain` | not needed, it is the default | 2 |
| `.secret.field--error` | `.secret--error` | 1 |
| `.document .page-heading .caption` | `.page-heading__date` | 1 |
| Script `_ctx.js`: looks for `.header__search-route` and `.secret.field--error` | the new names, or "Search" and the jump to an error stop working | 16 |

### 3. Worn by nobody

| Class | Coloured pages | Grey pages | Where |
| --- | --- | --- | --- |
| `compare` | 0 | 3 | pricing, trust and security |
| `settings` and its 2 parts | 0 | 5 | workspace, plan and seats |
| `seats`, `seats__count` | 0 | 5 | workspace, plan and seats |
| `form--line` | 0 | 5 | workspace, plan and seats |
| `field--number` | 0 | 1 | plan and seats |
| `panel--paper` | 0 | 3 | support, pricing |
| `list__count` | 0 | 1 | sources |
| `list__frag`, `mark--found` | 0 | 1 | search in the registry |
| `link` | 0 | in text | pricing, workspace |

No dead class. `actions__apart` was not carried over.

### Rows "control without a form" of step 1

Fourteen rows, 13 closed. **Open: 1.** The small button in a row of a table (members, 5.1) was closed at stage 09 by the Members table. Two equal buttons of the cookie notice (7.4): the buttons are closed, the bar that holds them is not.
