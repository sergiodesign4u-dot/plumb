# Responsive

Stage 10, 2026-12-27. One layout that breathes, not three versions. This file is the author of the census, the audit, the points and the thresholds. How each component behaves is the column "Behaviour at width" in `inventory.md`. The page is `design/kit/responsive.html`, built from here.

## Three ways

From the first to the last. The next one is taken only when the one before it cannot do the work.

1. **Fluid.** A size, a gap or a column that follows its place: `clamp()`, `auto-fit`, `flex-wrap`. Nothing switches.
2. **Container.** A cap on the width, and `@container`: a component asks how much room it was given, not how wide the window is.
3. **Point.** `@media`, only for what is fastened to the window itself.

Everything that adapts is in `rem`, `%`, `ch` or `fr`. Pixels stay for what a finger or an eye measures: the height of a control, a border, a shadow, a drawing. `rem` in a point answers to the size of text a person chose, so somebody with large text on a wide screen gets the narrow layout, which is the one that fits.

## Points

Two for the whole product, named by what changes and not by a device. Two is a ceiling. A third is a decision of the owner, and after it the number in the check `len(BP) <= 2` of `_system.py` changes too.

| Point | Value | What changes | Why nothing fluid could do it | Found on |
| --- | --- | --- | --- | --- |
| `--bp-row-sticks` | 22.5rem, 360px | From here the row of a form holds to the bottom of the window. Narrower it stands in its place | `position` has no values in between. At 320px, and at 360px with text of 125%, the row was 188 to 333px high and covered the field in focus | 3.2, 4.4 |
| `--bp-shell-wide` | 43.75rem, 700px | The header takes one line, the dialog leaves the bottom edge, the row of a form lets go of it, the columns of the footer stand open | The order of the header and the place of the dialog switch, they do not stretch. The script that opens the footer asks the same question | 2.8, 3.2, 4.1, 6.1 |

`@media` is computed before `var()`, so `@media (min-width: var(--bp-shell-wide))` is silently never true. The query holds the number written out, and `_system.py` stops when an `@media` holds a number that is not in `tokens.css`.

**Rejected.** 520 and 620px: a size of text and the columns of the rows, both fluid now. 768 and 1024px were never here: they are widths of devices.

## Container thresholds

Local to a component, so they are not tokens. They are listed here, and `_system.py` stops when the code and the table differ, so the css and the row are written together. A query is written `(width>=32rem)` for what a wide place adds and `(width<32rem)` for what a narrow place takes away, always in `rem`.

| Threshold | Who asks | What changes |
| --- | --- | --- |
| 14rem | Members table, Transfer | Role and button one under another, the two halves of the drawing too: text of 200% on a phone |
| 32rem | Field row, Connection, Transfer | Three radios in a line, the time beside the number, wider gaps |
| 40rem | Members table, Form, Field, Comparison table, System page | A table, a form in one line, two sheets side by side |
| 47.5rem | List head, List row, Listing, Form, Sign-in gate | The registry becomes a table, the form gets its second column, the plumb bob of sign-in stands beside the column |
| 56.25rem | Page with a side list, Side list, Page section, Slips, Tiles | Two columns |
| 62.5rem | Hero | The promise beside the card. Narrower, the address and the button on the card broke in two |
| 75rem | Hero | The plumb bob has room to hang |

`container-type` is declared by whoever places the component: `.page--wide>main`, `.page--bands`, `.card`, `.document`, `.settings`, `.form`, `.form__top`, `.panel--sheet`, `.gate`. Without one above it no query of the component ever matches: a list stays a table on a phone, a form stays one column on a computer, and nothing warns about it. Never around a dialog: a container holds a fixed element inside itself.

## Width and grid

| Token | Value | Work |
| --- | --- | --- |
| `--container-page` | 75rem | Content of a wide page |
| `--container-card` | 47.5rem | Page of a card, the card itself is 46rem |
| `--container-form` | 58rem | A form with nothing beside it |
| `--container-text` | 49ch | A line of running text, measured: 75 letters at most |
| `--container-lede` | 42ch | A sentence under a heading |
| `--grid-gap` | 1rem | Between equal sheets |
| `--grid-col-min` | 17.5rem | The narrowest sheet in a grid of equals |

The count of columns is not a token: `auto-fit` counts them. These are geometry, so they have no pair in the dark theme.

## Shell

**The form of the navigation does not change. Branch C.** Three questions, answered from `ia/docs/pages/navigation.md`:

| Question | Answer |
| --- | --- |
| How many places on the first level | Two, Metrics and Sources. They fit one line at every width |
| Is there a second level that has to stay in sight | Not for the whole product. The settings and the documents have a list of their own, and it is a pattern |
| Does a screen take the side for new behaviour | No, see "New behaviour" |

So there is no bar at the bottom, no menu behind a button and no rail. One header carries the places at every width, and a reader has no header at all. **What stage 10 added:** the header stays when the page is scrolled, as the node asked. In a narrow window only the line with Metrics, Sources and Search stays, 44px. Escape closes the account menu and gives the focus back.

## Typography

Every fluid size is `clamp(least, rem + part of the width, most)`. The part in `rem` keeps it growing with the text of the browser. Both ends are the values of stage 08, so nothing moved at 360px or at the width where the old size was already the largest. In between the size is a little larger or smaller than it was. No size of text is switched by a point or a threshold. **One exception to the part in `rem`:** a cap in `vw` or `cqi` on what has to fit in one line of a phone, `20vw` on the headings of a page, `9vw` and `40cqi` in Connection. It acts at large text only: the word stays whole and grows less than the text around it. The rows are in `tokens-audit.md`, the samples on the page Typography.

The number on a slip was multiplied by 1.3 at 900px. Now it grows by itself. The words of a short row went from 14 to 17px in one step at two different widths. Now they are one size, `--size-tight`.

## Census

What stood in the code on the morning of 2026-12-27, before the stage. Counted by a search over four places.

| Place | What was there | What became of it |
| --- | --- | --- |
| `design/system/` | 18 `@media` with 3 widths: 520, 620 and 700px. 14 `@container` with 9: 340, 512, 520, 640, 700, 760, 900, 960 and 1200px. **10 different widths together**, because 520 and 700 stand in both | 6 `@media` with 2 widths, 22 `@container` with 7. 9 different widths, every one listed above |
| `design/*.html`, the screens | None: no `@media`, no `style`, no `<style>`. The hub `overview.html` is not a screen | None. `_system.py` stops if one appears |
| `design/kit/`, the showcase | Its own 700 and 1000px for the panel, not the product | One moved to the threshold of the list |
| `wireframes/`, frozen | 600, 700, 760 and 900px | Not touched |

There are more `@container` than before, because lists and fields asked the window and now ask their place.

## Audit of the screens

All 21 screens of the product. **Same:** the layout does not change, only sizes follow. **Wider:** the same blocks take another order. **New:** something the phone does not have. Source: the sections "Responsive" of `ia/docs/pages/`, checked in the browser for the seventeen coloured screens. For a grey screen the row is what stage 12 has to build.

| Node | Screen | In colour | Decision | At 360px | On a wide window | What does it |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 | Sign in | yes | Same | One column, field and button of full width | The same column, capped, in the middle | Sign-in gate, 47.5rem |
| 2.1 | Number card | yes | Same | One column in a fixed order | The same order, the card stops at 46rem. It never spreads: that would be a dashboard | Frame of a page, `--container-card` |
| 2.7 | Source section | yes | Wider | The label above the value | The label beside the value. The section stays under the card | Key and value rows, fluid |
| 2.8 | Send dialog | yes | Wider | A sheet from the bottom | A box in the middle, the card readable behind it | Dialog, `--bp-shell-wide` |
| 3.1 | Sources | yes | Wider | Rows of three lines | A table of three columns | Listing, 47.5rem |
| 3.2 | Connect a source | yes | Wider | What you will need above the fields, the row of actions held at the bottom | The panel beside the fields | Form, 47.5rem. Action row, both points |
| 4.1 | Registry | yes | Wider | Rows of three lines, no sideways scroll | A table of three columns | Listing, List row, List head, 47.5rem |
| 4.4 | Define a metric | yes | Same | One column, the row of actions held at the bottom | The same column, capped at 58rem. Two columns would make the query equal to the definition. Only two versions of a definition stand side by side | Form, `--container-form` |
| 5.1 | People | yes | Wider | The list of sections in one line, a member in two lines | The list beside the sheets, members in a table where the sheet has 40rem | Page with a side list, Members table |
| 5.2 | Plan and seats | no | Wider | As 5.1 | As 5.1 | Page with a side list |
| 6.1 | Product page | yes | Wider | Promise, card, everything one under another | The promise beside the card, split bands, tiles in two rows | Hero, Page section, Tiles, Slips |
| 6.2 | Trust and security | yes | Wider | The table as two lists | The table as a table | Comparison table, 40rem |
| 6.3 | Pricing | no | Wider | Plans one under another | Plans in a row | Comparison table, 40rem. The plans in a row have no component yet: stage 12 makes it, with `auto-fit` and `--grid-col-min` as in `holds.css` |
| 6.4 | Documentation | yes | Wider | The list in one line above the text | The list beside the text | Page with a side list |
| 6.5 | Privacy policy | yes | Wider | As 6.4 | As 6.4 | Page with a side list, Kept and not kept |
| 6.6 | Terms of service | yes | Wider | As 6.4 | As 6.4 | Page with a side list |
| 6.7 | Support and contact | no | Same | One column, a form | The same, the form capped | Document shell, Form |
| 7.1 | Not found | yes | Wider | One column | Two sheets side by side | System page, 40rem |
| 7.2 | Our failure | yes | Same | One column | The same, capped | System page |
| 7.3 | Maintenance | yes | Same | One column | The same, capped | System page |
| 7.4 | Cookie notice | no | Same | A strip with two equal buttons at the bottom | The same strip | Waits for stage 12, `backlog.md` |

7 same, 14 wider, none new.

**Between the two columns, at 700 to 900px,** there is no third look. The threshold in the last column decides: a screen looks as at 360px until its container has that width. At 900px the registry, the forms and the sheets of a system page already stand wide, a page with a side list just turns (56.25rem), and the hero of the product page is still narrow (62.5rem).

## New behaviour

**None, on purpose.** The one pair of a list and a detail is the registry and the card, 4.1 and 2.1. A card beside the list was considered and refused: the card is a page with a permanent address, that address is what people send, and no job asks to read a number while looking at a list of others. Numbers side by side are the first step to a dashboard, which principle 3 forbids. If interviews show an analyst who walks the registry card by card, this row is opened again.

## Widths where it used to break

The worst widths stand between the points. A pass from 320 to 1600px, step 40, and step 10 near the points, read every page at every width.

| Width | What happened | Repair |
| --- | --- | --- |
| 320px, and 360px with text of 125% | The row of a form covered the field in focus | It stands in its place below `--bp-row-sticks` |
| 519px and less | The time of the number disappeared from the drawing over a form | It stands under the number |
| 700 to 760px | The registry was a table already, and its names and states broke into two and three lines | The table starts at 47.5rem |
| 900 to 990px | The address and the button on the card of the product page broke in two | The hero gets its second column at 62.5rem |
| 1280px with text of 200% | The side list was cut: "Documentat" | The threshold is in `rem`, so the list becomes a line |

## What a screen may not do

- No `@media`, no `@container`, no `style` in the file of a screen. Ever. If a screen behaves badly at some width, the repair is in its component, its pattern or a token
- No new point. A component that needs another width asks its container, and the threshold gets a row above
- No name of a device in a class or a token
