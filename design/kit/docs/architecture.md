# Rules of the system

Two ladders share the word "level". They answer different questions.

## Ladder of tokens: where a value comes from

| Level | What it holds | Example |
| --- | --- | --- |
| Primitive | A raw value with its origin | `--color-tape`, `--space-16`, `--radius-card` |
| Semantic | A role of colour, pointing at a primitive | `--bg-page-value`, `--text-secondary` |

There is no third level. A token of one component appears only when one of its states fits no role, and it says why.

## Ladder of components: what contains what

| Level | Rule | Count |
| --- | --- | --- |
| Atoms | Contain nothing from the system | 14 |
| Molecules | Contain atoms | 24 |
| Organisms | Contain molecules, or frame a page. This is the ceiling | 16 |

Patterns stand above them: see "Patterns" below.

## Names of roles

The first word says what the role paints, because the limits of contrast differ.

| First word | Paints | Limit |
| --- | --- | --- |
| `text-` | Ink: letters | 4.5 to 1 |
| `bg-`, `fill-` | Fill: a ground, a mark, a drawing | 3 to 1 where it has to be seen |
| `line-` | Line: an edge, a rule | 3 to 1, a hairline that only divides has none |
| `tape-` | The tape, an object that looks the same in both themes | 3 to 1 for its marks |

Two purposes are two roles, even when the value is the same today. A colour used in one place stays a primitive. There is no role for trust: Plumb gives no verdict on a number.

## What a component reads

- Colour: roles only. A component that reads a raw colour breaks in the other theme.
- Space, size, radius: raw values directly. A theme does not change them.
- A state (hover, pressed, focus, disabled) is a token and never a new colour in the file of a component. Pressed is a ring inside the edge in the colour of the label, so it needs no colour and moves nothing. Disabled has its own roles instead of transparency, so its words stay readable.
- A look depends on a named variant, never on the container it was put into: no rule such as `.dialog .btn`. The file of the container may only place the part inside it: margin, padding, width, a cell of the grid. `_system.py` stops at anything else, at a size that is not in `tokens.css`, and at red outside the button that deletes. A component may still answer to the **width** of its container with `@container`; that changes its layout, not its look.

## Two themes

Every role has a value in the light theme and one in the dark theme, written in the same file. The pairs are not mirrored: contrast is counted against the opposite ground. The tape, the orange and the black areas keep their value on purpose.

## Two folders

| Folder | Holds | Rule |
| --- | --- | --- |
| `design/system/` | The code that the product connects | Nothing of the showcase |
| `design/kit/` | The pages that show the system to a person | No class of the product is drawn here |

The order of files in `index.css` follows the level: atoms, molecules, organisms, patterns. The alphabet would put a dialog before the button inside it.

## Rules of use

What never happens on a screen, although it could. Accepted by the owner, 2026-12-26. The counter read the 69 grey pages, because they hold the whole product. **Composition** is how many and next to what. **Context** is where a thing never stands. "Take another component" is not here: that is the counter-rule on the page of the component.

**Scripts count rules 1 to 5 and 9 to 11** on every coloured page: `design/_build.py` stops and names the page and the rule. Rules 6, 7 and 8 are read by the eye. Owner, 2026-12-29.

This table is the only author. The page of each component named here repeats its rules under "Limits", built from this table.

| # | Rule | Class | Taken from | Components | How to check a new screen |
| --- | --- | --- | --- | --- | --- |
| 1 | No more than one `.btn--main` that can be pressed. A second one waits disabled | Composition | Counter: 52 main buttons, 10 disabled, never two live at once. `wireframes/docs/conventions.md`, one main action on a screen | Button | Count the filled buttons |
| 2 | No `.btn--main` on the card or in the source section. A dialog over the card has its own | Context | Counter: none on 17 pages. Node 2.1. `wireframes/docs/critique.md`, row 5: nine card pages had one | Button, Number card, Source section | Do both actions of the card look equal? |
| 3 | `.value` never stands without `.state` right after it | Composition | Counter: 31 of 31. Principle 1 in `CLAUDE.md` | Value, State line | What is under the number? |
| 4 | One `.card` on a page | Composition | Counter: 31 pages, never two. Principle 3: not another dashboard | Number card | Two numbers side by side are a dashboard |
| 5 | `.header` never stands over a `.card`, and never together with `.bar` | Context | Counter: none of 69. The reader has no menu, `ia/docs/sitemap.md` | Analyst header, Public bar, Number card | Which of the three frames is it? |
| 6 | `.crumb` stands over a card only for the analyst, and never on a page of the first level or on a system page. A section with no page of its own stands in the path as a word, not as a link | Context | Counter: 8 screens of 21 have it. `ia/docs/sitemap.md` | Breadcrumb, Number card, System page | Is there a page or a section above this one for this person? |
| 7 | A blocked control, `.btn`, `.field` or `.select`, never stands without words that say why | Composition | 15 disabled buttons on 4 screens. Critique of stage 07, row A7: both forms broke it, repaired in colour. Widened from buttons to every control by the People screen, step 5. In a row held at the bottom of the window the reason stays with it, `actions__why`: the full audit, 2026-12-26 | Button, Field, Select | Read what stands beside the grey control |
| 8 | `.banner` stands between the heading and the thing it speaks about. `.banner--blocked` stands beside the control it blocks, with room between them, never on top | Composition | Counter: 15 pages of 16, and 4 of 4 for the refusal. The exception, sign-in while loading, was repaired when stage 12 coloured it. The room was added by the People screen, step 5: a refusal touched its button | Banner | Heading, banner, thing |
| 9 | One `.banner` and one `.toast` at most, and never both. A refusal is not counted, and neither is the banner that names the consequence of saving a metric or a source | Composition | Counter: none of 69 has both. The consequence was added by the owner, 2026-12-26: while a metric is edited it stays beside the answer of the run, node 4.7, and while a source is edited beside the answer of the test, node 3.4 | Banner, Toast | Is there one message? |
| 10 | One `.dialog`, and never over an open `.source-section` | Composition | Counter: none of 69 | Dialog, Source section | One layer over the page |
| 11 | `.btn--danger-main` stands only inside a `.dialog`. On the page `.btn--danger` only opens the question. It stands under the sheet of its form, never in the row of Save | Context | Decision of the owner, 2026-12-24: red deletes and does nothing else. The counter has one case, so it proves little. Its place: the owner, 2026-12-28, `_build.py` stops at a deletion inside a form | Button, Dialog | A full red button outside a dialog is a mistake. Is there anything red beside Save? |

## Patterns

A pattern is a composition that already stands on three screens or more. Its file in `design/system/patterns/` only places parts: no colour, no new look. If it needs a look, a component or a variant is missing, and that comes first. When to take a pattern and when single components: the page Patterns, `design/kit/patterns.html`.

| Pattern | File | Classes | Built from | Screens | In colour |
| --- | --- | --- | --- | --- | --- |
| Frame of a page | `page-frame.css` | `.page`, `.page--wide`, `.page--bands` | Analyst header or Public bar, Footer | All but 7.3 | 20 |
| Heading with a way back | `way-back.css` | `.crumb--flush` in a `.page-heading` | Breadcrumb, Page heading | 3.2, 4.4, 5.1, 5.2, 6.5, 6.6 | 6 |
| Page with a side list | `side-page.css` | `.side-page`, `.side-page--end`, `.side-page__main` | Page heading, Side list, Document shell or Settings shell | 5.1, 5.2, 6.4, 6.5, 6.6 | 5 |

In colour the page with a side list has both forms since step 5: the list before the content on 5.1, after it on 6.5.

## Adding to the system

**A new thing appears in `design/system/` first and on the screen second, never the other way round.** A screen has no styles of its own. If a screen needs something that is not here and cannot be added now, it goes as a row into `design/kit/docs/backlog.md`.

**A component** is five things. While one is missing, the component is not ready.

1. `design/system/components/<name>.css`, with its states in both themes
2. `design/kit/src/<name>.html`, the words of its page: anatomy, variants, when to use it, rule and counter-rule, states. The page itself is built by `python3 design/_system.py`
3. An entry in `design/kit/_nav.js`, the registry of the showcase, in the group of its level
4. A row in the table "Consolidation" of `design/kit/docs/inventory.md`, with its level and its behaviour at width, and the new count of that level in "Ladder of components" above
5. An `@import` in the group of its level in `index.css`, not at the end of the file

**Counts about movement change by hand,** whether it moves or not: its level in the table "Components" of `motion.md`, the words "all 54 components" there under "Moments", and the same words in `README.md`, in the rows Responsive and Animation. **If it moves,** also the column "Move" of that table, the row of the moment in "Moments", and "13 moments" in `README.md`.

Three places nobody checks, so go through them by hand: the counts of components, tokens and rules in the status table of `README.md`, the measures of the component in `DESIGN.md`, and the sentence with the total under "Consolidation" in `inventory.md`. A new threshold also changes the count of thresholds in `README.md`.

Two cases the script asks about by name: a class that is not called like its file goes into `CLS` of `design/_system.py`, a component that stands on no coloured page yet into `NOT_YET`.

**A variant** is a named modifier in the file of its component and a row on its page. No script asks for the row.

**A pattern** is a composition that stands on three grey screens or more. It is the same five things one step higher: the file in `design/system/patterns/`, the group Patterns, the `@import` after the components, a row in the table "Patterns" above, and in `pattern_cards()` of `design/_system.py` the screen that shows it. On two screens it stays markup and waits in the list on the page Patterns.

**A value** goes into `design/system/tokens.css` at its level, a raw value or a role, with its origin in a comment. A role has a value in both themes. A role of text or of a line also says in its comment on which grounds it stands and what its limit is, for example `On surface, page: light 0, dark 0, limit 4.5.` The script fills in the measured figures and stops without this sentence. One value stands on one line, with two spaces before its comment: the script stops at a line it cannot read. A size of text shows itself on the page Typography with a sample of its own if `TXT` in `design/_system.py` has one.

**Behaviour at a width** goes from the first to the last: a fluid value, then a cap or an `@container` in the file of the component, then a point. An `@container` asks about one of the thresholds listed in `design/kit/docs/responsive.md`; a new one is a row there first. Whoever places the component declares `container-type`, and never around a dialog. The component gets its words in the column "Behaviour at width" of `inventory.md`.

**A new point** is a decision of the owner. There are two, two is the ceiling, and they are only for what is fastened to the window. A point is named by what changes, never by a device.

**A screen never has `@media`, `@container` or `style`.** If a screen behaves badly at some width, the repair is in its component, its pattern or a token. The script stops when it finds one.

**Movement** goes from the first to the last: a component that is already there brings its own; then a token of `tokens.css`; then the file of the component, on a state it already has; then the file of a pattern. First comes a row in "Moments" of `design/kit/docs/motion.md` with one of the three jobs: without a job there is no movement. Properties are named one by one, only `transform`, `opacity` and the colours of a control. The component gets its words in the column "Movement" of `inventory.md`, also when it does not move, with the reason. **A new duration is a decision of the owner.**

**A screen never has `transition`, `animation` or `@keyframes`.** What moves on each screen is listed in `motion.md`, "Screens". The script stops at a movement in a screen, at a duration written by hand, and at a property that is not on the list.

**A rule of use** is a row in "Rules of use" above with "Taken from" filled in: counted on screens, decided by the owner, or caught by a critique. The pages of its components show it by themselves.

## Where a change goes

| Change | Place |
| --- | --- |
| A value | `design/system/tokens.css`, then `python3 design/_system.py` |
| A look of one component | Its file in `design/system/components/` |
| A composition | Its file in `design/system/patterns/` |
| Behaviour at a width | The file of the component, then its row in `inventory.md`. Points and thresholds: `design/kit/docs/responsive.md` |
| Movement | `tokens.css` or the file of the component, then `inventory.md` and `motion.md` |
| Words | `voice/docs/microcopy.md`, then `edits()` of `design/_build.py` if the grey page keeps the old ones, then `python3 voice/build.py` |
| A screen in `design/` | Never by hand, it is generated |
| A new screen in colour | `design/_build.py` and `design/_names.py`, the steps are below |

## A new screen in colour

The build reads the grey page and writes the coloured one. A name in the list is only the first step: the build stops at a grey class it does not know, one at a time.

1. **The words of its states stand first in the table "States" of the IA node,** `ia/docs/pages/`, and on the html page of that node. A state the node does not have goes there before anything is drawn. Then its states go into the list `files` of `design/_build.py`. **A state that was never drawn starts one step earlier:** a row in `wireframes/docs/screens.md`, then a new grey page in `wireframes/`, with the words of `microcopy.md`, then its line in the registry, `wireframes/_nav.js`: the panel and `design/overview.html` are built from it. The build stops at a grey page that is in neither list. The owner opens the folder for this; a page that is already there is not changed.
2. Every grey class gets the class of the system beside it, in `KIT` of the same file, or `''` when nothing is needed. A name that begins like a known one passes by itself and shows up at the end, among the classes without a rule. A name with an ending stands in the list before the shorter name it begins with, `wf-field--big` before `wf-field`, because the first match wins. A button takes its size from what it stands in, in `PLACE`. If a part has no class in the system, stop: see "Adding to the system".
3. Before the branch, read the row of the screen in `design/kit/docs/responsive.md`, "Audit of the screens": it says what stands where on a phone and on a wide window, and which component does it or is still missing. `build()` gets a branch for the screen: which header, which footer, what the frame of the page is, `roles()` for a table, `settings()` for a page of the workspace. Nothing compares the frame with the grey page, so look at it in the browser. `design/_names.py` puts parts together where one grey block is several components, and adds a wrapper if one is needed. The label of a field gets `class="label"` here too: the grey page has none, and the build stops at a label without a class. A form in the middle of a text is `form--quiet`. **A button in a black banner wears `btn--inverse`, and the banner `banner--large`;** in place of a list that did not load it is `banner--large banner--list`. A plain button there is black on black, and the build stops at it. The frame: `page--bands` for every public page, 6.1 to 6.7, every system page, 7.1 to 7.3, and the page behind 7.4. On a system page a banner and a panel take `--large`. 7.2 and 7.3 have no header for anybody. **It has no sides of its own,** so nothing stands in it bare: a part is a `.band`, a `.hero`, a `.document`, a `.system` or a `page-heading--band`. A heading put straight into it sticks to the edge of the window and touches the bar. `page-heading--band` has sides and no air above: a breadcrumb gives it, and a public page without one takes `page-heading--open`. After `roles()` every row of a table gets `list-row` in `design/_names.py`; a comparison table takes it out again there, as Members does, or its cells move away from their headings. **A row that says how old a number is needs its tape:** in the branch the cell `wf-list__state` gets `data-age`, `asof`, `overdue` or `down`, before the classes are translated, as the registry does with `row()`. The build stops at a row without one. A question, `<details>`, gets `class="disclosure"` and stands in a `.faq`; the build stops at one without a class. A toast in the place of a form that was sent has `role="status"`.
4. Words come from `voice/docs/microcopy.md`. Words the owner changed after the wireframes froze go through `edits()`.
5. A block moves only by a decision of the owner, and the move is written in `edits()` too: the comparison applies the same edits to the grey page. Done once: the message on sign-in while loading, by rule 8.
6. These places count or name the coloured screens, and a script cannot write them: the column "In colour" of the table "Patterns" above, the column "In colour" of "Audit of the screens" in `responsive.md` and the count of coloured screens in the sentence above it, "Screens in colour" in `inventory.md` when the screen has one of the eight components there, the column "Look" of "Screens" in `motion.md`, two numbers in two sentences of `design/kit/src/why.html`, the words "not coloured yet" in `design/kit/src/`, "Where we are" in `README.md` with the count of pages, the same count at the end of `wireframes/docs/screens.md`, the comments that name screens in `design/system/patterns/`, the line of `design/concept/docs/concept.md` that names the coloured screens, under "What this does not prove", and the lines of `README.md` that count coloured screens and components. A component that stands on its first coloured screen leaves `NOT_YET` in `design/_system.py`: the script says so.

Then these scripts, in this order:

| Script | What it has to say |
| --- | --- |
| `python3 design/_build.py` | "structural differences from the wireframes: none" and "classes without a rule in the system: none". It also stops at a grey page that is on no list or no menu, at a line of the menu that leads to no page, at a sentence `microcopy.md` does not have, in the page, its title, a placeholder, a label that is read out or a script of the prototype, at a word that was replaced there, at a verdict or a score on a number, at something kept about a reader, at the dark theme on a page, at a focus ring taken away, and at a black button on a black message. It reads every script a product page loads: a file asked from another site, a key of `sessionStorage` that is not in `KEYS`, or a sentence without its row stops it too |
| `python3 design/_system.py` | "all above their limit". It stops at a weak pair of colours, a missing page or `@import`, a token nobody defined, a raw colour in a component, a tag that gets its look from a container and is not in `TAGS`, orange or red outside their one meaning, a long dash, or a count that is behind in "Patterns" or in `why.html`. The other places of step 6 it does not see |
| `python3 voice/build.py` | Nothing to read, but without it `voice/voice.html` keeps the old words |
| `python3 design/_hub.py` | How many screens of 21 are in colour. 21 of 21 since stage 12, so a new state changes the count of pages and not this one |
| `python3 research/_interview.py` | Only after a change of the card, its source section or its dialog: the copies for the interviews are built from them. "6 card pages". Not between the first talk and the fifth |

`python3 design/_stand.py` rebuilds the page of the concept. It is needed after a change of a colour or of a text in `design/concept/docs/`.

## Headings inside a sheet

Three sizes, by what the heading names. Accepted by the owner, 2026-12-29. The sizes are the first and the last of a phone and a wide window.

| Size | It names | Where |
| --- | --- | --- |
| 28 to 40px, `--size-title` | A thing to read or to answer: a dialog, a part of a document, a plan, the source section, the form of Support | `dialog`, `document`, `panel--plan`, `source-section`, `panel--large` |
| 20px, `--size-lede` | A part of a page that is worked with, larger than the labels under it: settings, the request of a document | `panel--sheet`, the heading of a form in a sheet |
| 17px, `--size-body` | A note beside the main thing | `panel` |

The name of the metric on a card is 20px and is not one of these: the number is the heading there.

## Frame of a page

`<div class="page">` holds three neighbours: the header or the public bar, `<main id="main">`, the footer. A page with a header starts with the link `skip`, "Skip to content": it is seen only when the keyboard reaches it. A card for a reader has no header and no such link.
