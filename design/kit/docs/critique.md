# Critique log of the kit

One log for `design/kit/`. Stage 07 opened it, stages 08 to 11 add their own sections below. The page a person reads is `design/concept/critique.html`; the summary by class stands on `design/overview.html`.

## Stage 07, 2026-12-24

Instruments: Codex over the files, a reader with a clean context, a design review on live pages, automatic measurements, then a technical audit. Later the same day a full audit read stages 01 to 07 (`docs/audit-2026-12-24-full.html`). Every finding was checked against the files or the page before a repair.

### Defects by class

| Class | Rows | Found | Repaired | Deferred or recorded | Left as it is | Taken off |
| --- | --- | --- | --- | --- | --- | --- |
| Breaks at 360 | A2, A9 | 2 | 2 | 0 | 0 | 0 |
| Focus, targets, words for assistive technology | A1, A4 to A8, D2, D7 | 8 | 7 | 1: landmarks and a skip link, stage 08 | 0 | 0 |
| Meaning of colour, order and rank | A3, A10, B2, B3, B8, B9 | 6 | 4 | 0 | 2: the order comes from the wireframe; the tape prints its times | 0 |
| Hidden variants and papers of the kit | A11 to A13, D5, D6, D9 | 6 | 5 | 1: eleven sizes without a name, stage 08 | 0 | 0 |
| Words and the next step | B1, D4 | 2 | 2 | 0 | 0 | 0 |
| Screens and routes that do not exist | B4 to B7, B10 | 5 | 0 | 4: three wait for stage 12, the riskiest assumption is tested by hand | 1: a help link would lead nowhere | 0 |
| Technical | D1, D3, D8, D10 | 4 | 2 | 1: fonts served from the project, stage 08 | 0 | 1: the prototype is closed to search |
| **Total** | | **33** | **22** | **7** | **3** | **1** |

Nine more claims of the instruments were taken off before they became rows, list C of the page.

**Where the repairs went:** into the kit, the generator, the script of the pages and the documents. None was made on a screen by hand, because the copies are generated.

### The contract of the stage

| Line of the contract | Answer |
| --- | --- |
| `DESIGN.md` from the code, an origin on every variable | Done, nine origins traced at the audit |
| `concept.md` follows the screens, conflicts shown to the owner | Done, three conflicts decided |
| Inventory of the whole product with levels and a census of controls | Done, 43 components |
| `_theme.css` moved into `kit.css`, values unchanged | Done, 23 variables; ten new ones accepted by the owner |
| No own `<style>` in the wireframes before extraction | **Not done.** Seven wireframes keep small rules of their own. The folder was frozen, the rules carry no colour, and the owner was told |
| The two first screens look the same after the move | **Not to the pixel.** Two differences, both shown and accepted: "Close" 12px narrower, "Copy link" grey when copying is not available |
| Own pictures and the prompt for them | Skipped on purpose, no component needs a picture |
| A sample of five to seven screens, each accepted before the next | Done with nine, because the card family is counted as three |
| No structural difference from the wireframes | Done, except words and routes the owner approved. They are listed in `_build.py` and in `microcopy.md` |
| `index.html` is the product page | **Done differently.** It forwards to `product-page.html`, so the page has one address |
| Three critiques and a check of the strategy | Done. No screen tests the riskiest assumption, and that is written down |
| 360px on every coloured page | Done, 48 pages at 320, 360, 1000 and 1280px |
| A real iPhone, a screen reader, real readers | **Not done.** Nine screens were seen in Safari of the simulator |

### For stage 08

- D7 landmarks and a skip link, D8 fonts from the project, D9 eleven sizes without a name.
- Both forms overflow by 41 to 82px at 360px when text is set to 200%.

## Stage 08, 2026-12-25

Instruments: Codex over the files (read only), a reader with a clean context, own measurements in the browser, a technical audit. The page a person reads is `design/kit/audit.html`.

### Defects by class

| Class | Found by | Found | Repaired | Left for later | Taken off |
| --- | --- | --- | --- | --- | --- |
| Accessibility: landmarks and skip link, hints, error field | Technical audit | 3 | 2 | 0 | 1: the field with an error was announced already, and the other error stands on a button |
| Text at 200% | Measured | 1 | 1 | 0 | 0 |
| Understood wrongly, could not understand | Reader | 4 | 4 | 0 | 0 |
| Surface of a role | Script | 3 | 3 | 0 | 0 |
| Raw colour in a component | Script | 2 | 0 | 0 | 2: one place, one job, written in the file |
| Old paths | Codex | 3 | 1 | 0 | 2: history |
| Two roles that met in dark | Codex | 1 | 0 | 0 | 1: decided at step 7 |
| Folders mixed | Codex | 3 | 0 | 0 | 3: they place a sample, the look is the same as on a screen |
| Requests of a page | Technical audit | 1 | 0 | 1: stage 13 | 0 |
| Grey screens, dry run on four | Paper | 4 | 0 | 4: stage 12 | 0 |

**Found while repairing.** Moving the header out of `main` broke the side margins of both forms, because a rule asked for a direct child. The comparison of 48 pages at three widths caught it before the commit.

**Second pass.** 48 pages at 320, 360 and 1280px, before and after the repairs: no visible difference. The one difference in code is the edge of the "We keep" sheet, now transparent over the same yellow.

### The contract of the stage

| Line | Answer |
| --- | --- |
| Two documents of facts, both measures of the forms | Done, `tokens-audit.md` and `census.md` |
| Foundations accepted before the components | Done, step 4 |
| Five things for each of 50 components | Done |
| Three lists of the reconciliation, dead classes included | Done, no dead class |
| Every difference of the moved screens explained | Done, four of them only after the move, accepted by the owner |
| Dry run on grey screens | Done, 4 screens, 4 gaps |
| `kit.html` frozen on the system | **Done differently.** It leads to the hub |
| `icons.html` | **Done differently.** `signs.html`, the product has no icons |
| Pictures of states, retaken by a check | **Done differently.** A script draws them from the css of the component |
| Contrast "done by eye on all pages" in dark | Done by script, six pages also by eye |
| One group for stages 08 to 11 in the project menu | **Skipped,** the menu keeps its 13 stages |
| Theme switch in the product | **Skipped** by the owner's decision |
| A real iPhone, a screen reader | **Not done** |

## Stage 09, 2026-12-26

Instruments: Codex over the files (read only, two passes), a reader with a clean context (two passes; the second built a screen on a copy by the guide), own measurements in the browser, a technical audit with axe. The page a person reads is `design/kit/pixel-proof.html`, "Stage 09".

### Defects by class

| Class | Found by | Found | Repaired | Left for later | Taken off | Note |
| --- | --- | --- | --- | --- | --- | --- |
| A guide that does not work when somebody follows it | Reader, both passes | 7 | 6 | 1 | 0 | One waits for stage 12: names of columns over an empty list |
| Questions with an answer already written | Reader | 2 | 0 | 0 | 2 | The backlog and rule 1 answer them |
| Text at 200% | Browser | 1 | 1 | 0 | 0 | The form of a source |
| Long code out of reach of the keyboard | axe | 1 | 1 | 0 | 0 | Showcase only |
| Documents behind the code: variants, counts, notes | Codex, script, Claude | 7 | 7 | 0 | 0 | Three of them came at the second pass |
| A wrong count of roles | Codex | 1 | 0 | 0 | 1 | It counted 48. The script counts 50, each with a dark pair |
| Raw numbers in a state | Codex | 10 | 0 | 0 | 10 | They repeat the line of the control at rest. No raw colour |
| A class without a rule, a class of the prototype | Codex | 2 | 0 | 0 | 2 | Both are explained in the code |
| Flat type, stripes, foreign colours, dashes | Detector | 20 | 0 | 0 | 20 | The tape and the names of classes |
| Weak contrast in dark | axe | 1 | 0 | 0 | 1 | Read while the colour was changing. At rest: none |
| Pages that move under the pointer | Browser | 1 | 0 | 0 | 1 | Hidden parts of zero size |
| **Total** | | **53** | **15** | **1** | **37** | |

**What the second reader taught.** Codex compared the new guide with the code line by line and called it true. A reader who followed it met two stops and three silent traps. A guide is tested by following it.

### The contract of the stage

| Line | Answer |
| --- | --- |
| Patterns named on three screens, no look of their own, in colour | Done, 3 of 3 |
| Rules of use with a source, shown on the pages of components | Done, 11 of 11 |
| Next screen built from the system alone, nothing added on the way | **Done differently.** Gaps went into the backlog first. Six were then closed in the system by the decision of the owner |
| Guide, page of patterns, rule for additions in four files | Done |
| Codex read only, a reader, own measurements, a technical audit | Done, two passes of Codex and of a reader |
| Stages 08 to 11 as one group in the project menu | **Skipped,** decided at stage 08 |
| Wireframes untouched | Done, 0 files |
| A real iPhone, a screen reader, a reader from the market | **Not done.** The contract does not ask for them, the risk stays |

## Stage 10, 2026-12-27

Five readings. **Own** measurements after every round of changes (tokens, shell and components were changed in one round, not step by step): 55 widths from 320 to 1600px, pixels against the version of the morning, focus from the keyboard, letters in a line, text of 125 and 200%. **An independent reviewer** of the css with a browser. **A reader** with no context, who planned three grey screens from the documents alone. **A technical audit** by `impeccable`: 18 of 20, no P0 and no P1. **Codex did not take part:** its limit was used up. Its mechanical classes are now checks inside `_system.py`, and a browser script looked for a container above every component that asks for one.

### Defects

| # | Defect | Found by | What became of it |
| --- | --- | --- | --- |
| 1 | The row of a form covered the field in focus at 320px, and at 360px with larger text | Third full audit, own | Repaired, point `--bp-row-sticks` |
| 2 | The registry between 700 and 760px: names and states in two and three lines | Own | Repaired, table from 47.5rem |
| 3 | The product page between 900 and 990px: the address and the button in two lines | Own | Repaired, two columns from 62.5rem |
| 4 | Text of 200%: sideways scroll of the form of a source, the role of a member under the button "Remove" | Own | Repaired |
| 5 | Columns of the footer, two and one under it, between 440 and 700px, made on the way | Own | Taken back |
| 6 | The held header showed a slice of the name Plumb at text of 200%, made on the way | Reviewer | Repaired |
| 7 | The held header cut the focus ring of the path, made on the way | Reviewer | Repaired, checked in Chromium |
| 8 | The number on a slip was up to 7% smaller around 1300px, made on the way | Reviewer | Repaired |
| 9 | "Without a container a component always looks as in a wide place" was false for half of them | Reader | Repaired |
| 10 | The row of the audit for Pricing named a token where a component is missing | Reader | Repaired, stage 12 makes it |
| 11 | Whose 40rem a form in one line asks about, which panels are containers, how a query is written, what happens after a third point is allowed | Reader | Repaired |
| 12 | `impeccable`: "black text outside the palette" on six pages | Detector | False, it does not follow the stylesheet |
| 13 | A tall field, the definition or the query, reached by the keyboard can have its lower part under the row of the form or below the window: 18 of 1310 stops, on narrow windows and at larger text. Its beginning is always in sight | Own | Left: the field grows with its text and the cursor starts at its beginning |

### The contract of the stage

| Line | Answer |
| --- | --- |
| Census over four places, a decision for each of the 21 screens, behaviour for each of the 51 components | Done |
| Two points at most, in `rem`, each with a reason, named by the change | Done, two |
| Sizes of text fluid with a part in `rem`, none switched at a width | Done |
| No width rules in the file of a screen, the ban in two places | Done, and the script stops at one |
| One carrier of the navigation at each width | Done, 55 widths |
| Roll-call of components, N = M + K | Done: atoms 14 = 5 + 9, molecules 23 = 17 + 6, organisms 14 = 12 + 2 |
| Nothing different at 360px | **Done differently.** 40 of 55 views are the same to a pixel. Fifteen carry repairs that the backlog had sent to this stage |
| Every difference on a wide window has a row | Done: `responsive.md` and `tokens-audit.md` |
| New behaviour only with a job behind it | Done, none was needed |
| A line of text at most 75 letters | Done, measured |
| The dark theme on a wide window | Four pages looked at at 1440px, not all: it is not in the MVP |
| No size of text without a part in `rem` | **One exception,** the caps in `vw` and `cqi`: `responsive.md`, "Typography" |
| Review by the owner at step 2 | **Skipped,** the owner asked for the stage to run without stops |
| Codex | **Not done,** see above |
| A real iPhone, a screen reader | **Not done** |
| Wireframes untouched | Done, 0 files |

## Stage 11, 2026-12-28

Five readings. **Own:** the computed style of 52 coloured pages and 70 pages of the showcase, at 360 and 1280px in Chromium and 390px in WebKit, normally and with less motion asked for; every frame of eight pages at 360 and 1500px for a sideways scroll in the middle of a movement; focus, the way back, a change of the setting in the middle of the show. **Codex** over the files. **A reader** with a clean context, who planned three grey screens from the documents. **`impeccable`,** its detector and its list for an audit.

### Defects

| # | Defect | Found by | What became of it |
| --- | --- | --- | --- |
| 1 | Loading: a yellow tape with a black part looked like a measured age | Second full audit | Repaired at step 4 |
| 2 | The first screen of the product page was seen, taken away and brought in again, up to 4 frames | Own | Repaired: it waits from the first paint, 2 seconds at most |
| 3 | On a wide page the columns of the footer played their coming by themselves, on loading and when the window crossed 700px | Reader | Repaired in `disclosure.css` |
| 4 | The script let a duration by hand pass in `base.css` | Codex | Repaired |
| 5 | The script let an expensive property pass when it stood in `transition-property` | Own | Repaired |
| 6 | The census spoke of the net in `base.css` as if it were still there | Codex | Repaired |
| 7 | Not said: whether a toast leaves, from where the one on Support comes, whether "You are signed out" is a toast | Reader | Repaired in `motion.md` |
| 8 | The sample of `margin-left` in the showcase | Codex, twice | Taken off: it is there to show what is forbidden, and the page says so |
| 9 | Names of the blocks on Sign in and Support | Reader | Taken off: known rows of the backlog, stage 12 |
| 10 | "Side tab" on an arrow, sizes and colours "outside `DESIGN.md`", stripes | Detector | False: the arrow is a drawing, the numbers are in the file of GSAP, and the detector does not follow the stylesheet |

### By role

| Role | Elements | Duration before | Now |
| --- | --- | --- | --- |
| Answer: ground and words of a control | Button, Field, Select, Radio | 200ms | 150ms |
| Link, small | Menu of the account, Disclosure, list of a select, Toast, Banner | At once | 200ms |
| Link, large | Dialog, Source section | At once | 300ms |
| End of a wait | The number that has come | At once | 200ms |
| Status | Bars, scale, line of a test | 1.4s, 1.8s, 1s | 1.4s |

### The contract of the stage

| Line | Answer |
| --- | --- |
| Census before the moments, from the css and from a browser | Done |
| Every moment has one of three jobs and a state that exists | Done, 13. One waits for its state: the toast that leaves |
| Three speeds, three curves, no literal, no `transition: all` | Done, the script stops at one |
| At most three references, each for a named moment | **None taken,** the owner agreed |
| Roll-call of components, N = M + K | Done: atoms 14 = 7 + 7, molecules 23 = 3 + 20, organisms 14 = 3 + 11, patterns 3 = 0 + 3 |
| A stop after each level of the ladder | **Done differently:** all three levels were shown at once |
| Only `transform` and `opacity` | **One exception,** the colours of a control, the owner |
| Less motion: nothing longer than 1ms, repeats stand still, nothing disappears | Done, with no net |
| The tone of each state against its words | Done, no words changed |
| Between pages, at a point of the layout | Decided: no |
| The table of defects shown to the owner before the repairs | **Done differently:** the confirmed ones were repaired at once and reported |
| Movement of each of the 21 screens, for stage 12 | Done |
| A real iPhone, a weak phone, a screen reader | **Not done** |
| Wireframes untouched, no new screens | Done |

## Stage 12, 2026-12-29

Four readings of the whole product after nine accepted batches. **Own:** the third census, every page in two engines, axe, the walks, a look at all 113 pages side by side. **Codex,** read-only, on the source. **Detector** of `impeccable`. **Helper** with no context, after batch 1. The report shown to the owner before the repairs, in Russian: `docs/audit-stage-12.html`.

### Defects

| # | Defect | Found by | What became of it |
| --- | --- | --- | --- |
| 1 | The source section repeats the definition and its owner | Second full audit | Repaired, one row fewer |
| 2 | At text of 200% the time on the tape is cut | Own | Repaired |
| 3 | The size of a long number depends on a class somebody has to write | Second full audit | Repaired, a script counts |
| 4 | One heading is 20px before a form is sent and 17px after | Own, census | Repaired |
| 5 | Three sizes of headings in white sheets and no rule | Full audit | The rule is written |
| 6 | `.bullets` is worn by nobody | Own, census | Taken off |
| 7 | Seven places in four documents speak of grey screens that wait | Own, Codex | Repaired |
| 8 | "Try again" on 7.2 and 7.3 leads nowhere | Codex | Taken off: an empty address loads the page again, which is the job |
| 9 | "Last successful run" over an empty answer | Codex | Taken off: the row names the run before, which returned a value |
| 10 | Black text outside the palette, a flat hierarchy | Detector | False, it does not follow the stylesheet |

### The contract of the stage

| Line | Answer |
| --- | --- |
| The estimate shown before the work, nodes without a grey page named | Done: 2.9 and 2.10 are out |
| Three debts closed before the first batch | **Done differently:** the rows of the backlog went into the batches, by the accepted plan |
| Batches by flow, canonical data named once | Done, nine |
| Contract in a file | Done, `rollout.md` |
| One helper for one screen | **Done differently:** one session, because one script writes every page |
| The guide tested by somebody else | Done once, after batch 1 |
| No styles in a screen, no class outside the system | Done, counted on 113 pages |
| New components with file, page, registry, `@import` and row | Done, the script stops at a missing one |
| Why the inventory did not see it, on every addition | Done |
| Every page accepted: 360px, both themes, both engines | Done. **`/impeccable critique` for each batch: not done,** the eye and the measurements stood in for it |
| Third census, controls without a form | Done, none |
| Every entry of the registry opens | Done: 113 of 113, in the panel and on the hub |
| Wireframes untouched | **Done differently:** opened by the owner for new pages; no old page changed |
| A real iPhone, a screen reader, a living reader | **Not done** |
