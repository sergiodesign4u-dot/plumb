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
