# Token audit

Stage 08, step 1, 2026-12-24. Facts, not decisions: nothing was renamed or repaired. Source: `design/kit/kit.css`, 48 coloured pages, `kit.html`, `shell.html`. `wireframes/` was used only to count components over the whole product. The visible summary is `design/kit/pixel-proof.html`. These files were deleted at step 8, git keeps them (`9c665a4`). The lists that led to these decisions were taken out on 2026-12-26: git keeps them too (`0fd5667`).

Two instruments counted the uses separately: a parser of the stylesheet, and Codex, read-only. **They disagreed once:** ink, 70 against 88. Both are right: 70 declarations hold 88 `var()` calls, because gradients name ink several times. Counted the same way, all 33 variables agree. The table counts declarations.

## Candidates for roles

| Role | Seen in |
| --- | --- |
| Ground of the page: value present | `body`, `:48` |
| Ground of the page: no value, or not a card | `body[data-state]`, `.document`, `.band--concrete` |
| Ground of the brand band | `.header`, `.list-head`, `.bar`, `.page--form>h1`, `.connection`, `.document .page-heading` |
| Ground of a sheet | `.card`, `.form`, `.dialog`, `.prose`, `.list`, `.header__menu` |
| Ground of a quiet area | `.panel`, `.definition--before`, `.secret`, `.banner--blocked` |
| Ground of an ink area | `.source-section`, `.toast--strip`, `.banner`, `.footer--full`, `.band--ink`, `.transfer--sheet` |
| Main text, secondary text, text on ink, secondary text on ink, accent text on ink | `body`; `.caption`, `.hint`, `.muted`; ink areas; `:98`; `.row dt`, `.disclosure--column` |
| Main action, its text, its hover | `.btn--main` |
| Edge of a control | `.btn`, `.field`, `.choice__item` |
| Hairline on paper, on ink, on yellow | `.list td`, `.row`, `.document>.side-list a` |
| Focus ring, on light and on ink | `:52`, `:137` |
| Definition changed | `mark`, `.state[data-kind=changed]` |
| Deleting: text and edge, ground | `.btn--danger`, `.btn--danger-main` |
| The tape: strip, age, marks | `:82`, `:174`, `:386` |
| Chosen | `.choice__item:has(:checked)` |

**One place only, so not a role yet:** `--color-on-ink` (second line of the overdue state), `--color-veil` (behind the dialog), `--shadow-card` (card on yellow).

**There is no role for trust.** The stage asks for one by default. In Plumb it is forbidden: no verdict on a number.

## What step 3 made of it

`design/system/tokens.css` and `base.css`, 2026-12-24. Connected to nothing yet. All 33 old values are in it unchanged; four names changed: `--space-1` to `--space-4` became `--space-8`, `--space-16`, `--space-24`, `--space-40`, because the number is now the size in pixels.

**36 roles, each with a dark pair,** counted over the 48 pages in the browser. Every pair that carries a limit passes it in both themes; the figures stand beside each token.

**Seven new colours, all for the dark theme** (`--color-night`, `sheet`, `slate`, `deep`, `tape-dark`, `rose`, `ash`). The light theme got none.

**Kept as a role by exception:** `--bg-delete` with `--text-on-delete`, one place on one screen. Red on a dark sheet measures 2.3:1, so it needs a pair.

**Used once, stays a primitive.** Step 9 looked again. Four became roles or took one: the overdue line, the time on the tape, the side list, the button on black. The veil, the plumb bob and the selected text stay raw, one place each:

| Where | Colour |
| --- | --- |
| Second line of the overdue state | `--color-on-ink` |
| Behind the dialog | `--color-veil` |
| Light on the plumb bob; hairline of the side list on yellow | `--color-soft` |
| String of the plumb bob; the second slip (the accepted exception for orange) | `--color-string` |
| Time printed on the age of the tape | `--color-tape` |
| Columns of the transfer drawing | `--color-rule-ink` |
| Owner's mark on a tile, inverted | `--color-tape`, `--color-ink` |
| Edge of the button on black | `--color-paper` |
| Selected text | `--color-ink`, `--color-tape` |

**Not tokens:** line heights and weights stay inside the rule of the text they belong to, measures of a drawing stay with the drawing, durations wait for stage 11. **Not here yet:** hover, pressed and focus, step 5.

**Fonts** are served from `design/system/fonts/`, two families, four files, under the OFL. Widths of ten test lines are equal to the ones from Google.

## NAMED CHANGES OF THE LOOK

The only three lawful sources in this stage. Step 8 explains every pixel by a row here. Format: variable or class, was, became, why.

### Merged drift (step 3)

Accepted by the owner, 2026-12-24. The insets are merged in `tokens.css` (`--space-inset`), the other rows are carried out by the component they name at step 5. All seven were tried on 48 pages at 320, 360 and 1280px: no sideways scroll, no button changes its height.

| Variable or class | Was | Became | Why | Where it shows |
| --- | --- | --- | --- | --- |
| Line height of `button.btn` | 1.5 | 1.2 | A link and a button of one rank differ only when the label wraps | Not on the screens we have |
| Line height of `.crumb` | 1.5 on a card, 1.3 on a form | 1.3 | One breadcrumb | Card of an analyst, 3 to 4px shorter |
| Height of the small tape, `.tile__state::before` | 14px | 16px | One small tape in a row and on a tile | Product page, 2px |
| Corner of `.tile__state` | 4px | 6px | The only 4px corner in the product | Product page |
| Gap of `.dialog .actions` | 10px | 12px | One gap of an action row; 8px stays in the sticky row of a phone, where three buttons must fit | Dialogs, 2px |
| Inset of `.section .tile` | 24 to 36px | 20 to 32px | One large inset for a banner, a panel, a list of what is kept and a tile | Product page: 53px shorter at 360, 10px at 1280 |
| Inset of `.transfer--sheet` | 20 to 40px | 20 to 32px from 520px up; 16px on a phone stays | The same | Privacy policy: 19px shorter at 1280, 3 to 4px on a phone |

### Review of the foundations (step 4)

**Accepted by the owner on 2026-12-24.** The scales are folded in `tokens.css`; the edge comes with the file of the tape. Side padding of a button is therefore 24px, was 22px.

| What | Was | Proposed | Why | Seen where |
| --- | --- | --- | --- | --- |
| Spaces | 22 steps | 11: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 | Steps of 2px do the same work | Tried on 48 pages at 320, 360 and 1280: no overflow, no button height, no new wrap. The registry is 60px shorter at 1280 |
| Text sizes | 21 | 18: drawing into name, owner into wordmark, lost into def | One step from a neighbour, the same work | Product page, privacy, 404 |
| Edge of every small tape | None, the hatched one has it | 1px of `--line-strong` | On a dark sheet the black end, the age, disappears | Registry, tile of the product page |

**Repaired in the dark theme before showing it.** None of these changes the light theme.

| What | Repair |
| --- | --- |
| Time printed on the yellow of the tape was light on yellow | New role `--text-on-tape`, ink in both themes |
| Empty tape was black on a dark sheet | Its marks read `--line-strong` |
| Words on the orange strip were light on orange | They read `--text-on-changed` |
| Marked words on the yellow tile were black on dark | They read `--text-primary` |
| `--color-tape-dark` leaned to olive | `#443700` became `#523c00` |

After the repairs the text of 48 pages was measured in the dark theme at 360px: every pair of text and solid ground passes its limit. Step 5 carries the repairs into the files of the components.

### States (step 5, the button)

Eight roles for the states joined the 36: `--bg-hover`, `--text-on-hover`, `--bg-action-hover`, `--text-on-action-hover`, `--line-focus`, `--line-focus-gap`, `--line-focus-on-inverse` and, with the field, `--bg-hover-quiet`. Two raw values: `--shadow-press`, `--border-focus`. No token belongs to one component:

| Variant of the button | Hover | Fits a role? |
| --- | --- | --- |
| Outlined | `--bg-hover` | yes |
| Main, on black | `--bg-action-hover` | yes, one role for both |
| Opens a deletion | `--bg-delete` | yes, the look of the button that confirms |
| Confirms it | `--bg-surface` with `--text-delete` | yes, the look of the button that opens |

Pressed is new to the product: a ring of 3px inside the edge. Everything else about the button looks as it did in `kit.css`, except the two named changes, the side padding and the line height.

### Atoms (step 5)

Compared with `kit.css` at 360 and 1280px, 21 cases by computed style, the tape and the owner's mark by eye. Everything else is equal.

| Class | Was | Became | Why |
| --- | --- | --- | --- |
| `.hint`, `.label`, gap to the field | 6px | 8px | The fold of spaces |
| `.field--text`, inset above and below | 14px | 12px | The fold; the height is set by the lines |
| `.value`, inset above | 6px | 8px | The fold, the card is 2px taller |
| `.value--absent`, inset above and below | 14 and 18px | 12 and 16px | The fold, 4px shorter |
| `.tape`, time of the data | 10px from the bottom | 8px | The fold; with the edge the letters stand where they stood |
| `.tape[data-state=down]`, box of the time | 6 by 10px | 8 by 12px | The fold |
| `.tape--small` | no edge | 1px edge | Accepted at step 4 |
| `.wordmark` in the header of the analyst | `.header__mark` | the same letters | One wordmark, accepted at step 2 |

New looks that the product did not have: the quiet ground of a field, a select and a radio that is pointed at (`--bg-hover-quiet`); the ring inside a pressed radio; a thicker underline of a link that is pointed at; an underline under the wordmark and the question; the bar of an error that stays under the ring of focus. New raw values: `--mark-small`, `--mark`, `--mark-large`, the three sizes the owner's mark already had.

### Molecules (step 5)

Compared with `kit.css` at 360 and 1280px, 65 pairs of elements by computed style on the coloured screens and on the new pages. Comparison table and Seats used have no coloured screen, so they had nothing to be compared with. Everything else is equal.

| Class | Was | Became | Why |
| --- | --- | --- | --- |
| Insets of 14, 18, 22, 26, 28 and 36px | per rule | the nearest step of the scale, 1 to 4px away | The fold of spaces, accepted at step 4 |
| `.actions--dialog`, gap | 10px | 12px | Accepted at step 2 |
| `.crumb`, line height | 1.5 on a card, 1.3 on a form | 1.3 | Accepted at step 2 |
| `.row`, gap between name and value on a phone | 2px | 4px | The fold |
| `.tile`, `.transfer--sheet`, inset | 24 to 36px, 20 to 40px | `--space-inset`, 20 to 32px | Accepted at step 2 |
| `.tile__state`, corner | 4px | 6px | Accepted at step 2 |
| `.tile__owner b`, `.transfer b` | 36px, 24px | 32px, 28px | Three captions, accepted at step 4 |
| Lines of the side list | `--color-soft` read directly | `--line-hair-on-page` | A component reads roles only. New role, the same colour in light |

New looks that the product did not have: the name of a list row is underlined when any part of the row is pointed at; a line of the side list is underlined; Seats used, which stood only in grey. New role: `--line-hair-on-page`. No new raw values.

### Organisms (step 5)

Compared with `kit.css` at 360 and 1280px: 16 organisms and variants, by place, size, type and colour, on the coloured screens and on the new ones. Colours and sizes of type are equal everywhere. Differences are heights and places, up to 12px. Settings shell, the one-line form, and two system pages have no coloured screen, so they had nothing to be compared with.

| Class | Was | Became | Why |
| --- | --- | --- | --- |
| Insets of 14, 18, 22, 26, 28 and 34px | per rule | the nearest step of the scale, 1 to 4px away | The fold of spaces, accepted at step 4 |
| `.dialog`, inset from 700px | 34px | 32px | The fold |
| `.hero h1`, letter spacing | -.01em | none | It is the page heading now, one look for every heading |
| `.band--split`, gap of the slips | 72px | 64px | The fold |
| `.header__nav` on a phone | shared a line when it could | always the second line | At 360px it fitted beside the account by 3px, and the order broke |
| Black areas, keyboard ring | a rule for each area | `--line-focus` and `--line-focus-gap` set by the area | The map of renames: one role for the ring |

New looks that the product did not have: the links of the header, its account and its menu are underlined when pointed at; Settings shell, which stood only in grey. No new roles, no new raw values. Primitives of colour read by a component, each in one place: `--color-veil` (dialog), `--color-string` and `--color-soft` (plumb bob), as listed above.

### Dark pairs moved apart (step 7)

Light does not move: checked on 48 pages at 360 and 1280px, the same colours, shadows and heights. Accepted by the owner, 2026-12-25.

| Role | Was | Became | Why |
| --- | --- | --- | --- |
| `--bg-late`, `--text-on-late` | `--bg-inverse`, `--text-on-inverse` | own pair, light in dark | A black mark on a dark sheet had 1.3:1 and was lost |
| `--lift-page` | `--shadow-plain` read directly | the same in light, `--shadow-edge` in dark | A shadow is not seen on a dark ground |
| `--lift-dialog` | nothing | nothing in light, `--shadow-edge` in dark | The dialog ran into the form behind it |

Escaped from step 5: a component was looked at alone, on the ground of its own page. Files touched: `state`, `mark`, `card`, `form`, `document`, `header`, `dialog`. New raw values: `--shadow-edge`, `--shadow-none`, no new colour.

### Moved to classes of the system (step 6)

The new names are written in `design/_names.py` and put on by `_build.py`. The pages of `design/` took them at step 8, together with the stylesheet. Checked against a translation made in the browser: 48 of 48 pages have the same structure and height.

| Class | Was | Became | Why |
| --- | --- | --- | --- |
| Rows of the map of renames | old names | names of the system | `inventory.md`, no change of look beyond the tables above |
| `.state[data-kind=late] span` | `--color-on-ink`, light grey | `--text-on-inverse`, white | Step 5 missed it, found by the trial. Accepted 2026-12-25: the orange strip works the same way, and grey would be a role with one place |
| `.bullets` | nothing, only grey lists | a style of text in `base.css` | Three grey pages need it. Accepted 2026-12-25. Taken off 2026-12-29: those pages got `band__list` and nobody wore it |

### The move (step 8)

48 pages at 360 and 1280px, before and after: every line of text and every box by computed style and place. Page: `design/kit/move.html`. `kit.css`, `_kit.py`, `shell.html` and `trial/` are deleted, git keeps them (`9c665a4`).

**Defects, repaired in the system.** Both came from step 5.

| Where | What was lost | Repair |
| --- | --- | --- |
| `.connection__value .skeleton` | The width: the empty slot was 0px wide from 520px up | `width:3.1em` in `connection.css` |
| `.list__blank` on a phone | The line under the message | `listing.css` |

**Differences no list had.** Accepted by the owner, 2026-12-25.

| Class | Was | Became | Why |
| --- | --- | --- | --- |
| `.tile__state` tape | Black part near the left, 29% | At the right end, 4.2% | One small tape, as in the registry |
| `.crumb` of a document | weight 500 | 600 | One breadcrumb |
| `.banner strong` | 700, the default of the browser | 600 | One first line of a banner |
| `.definition__text` before the change, in a form from 520px up | line 1.5 | 1.32 | One definition |

The dark theme was walked on the 96 moved views: no text under its limit, no pair moved apart.

## Stage 10, 2026-12-27: values that follow the width

The first column of numbers is what a person saw at 360, 700 and 1440px before, the second what they see now. "Place" is the width of the container for a size counted from it.

| Token | Was | Became | Before | After | Why |
| --- | --- | --- | --- | --- | --- |
| `--size-value` | `clamp(6.75rem,26vw,15rem)` | `clamp(6.75rem,1.475rem + 23.45vw,15rem)` | 108 / 182 / 240 | 108 / 188 / 240 | A part in `rem`: it grows with the text of the browser |
| `--size-figure-card` | `clamp(6rem,28cqi,9rem)` | `clamp(6rem,.708rem + 25.8cqi,9rem)` | 101 / 144 / 144 | 104 / 144 / 144 | A part in `rem`: it grows with the text of the browser |
| `--size-figure` | `clamp(6rem,11cqi,9rem)`, times 1.3 from 900px | `clamp(6rem,.68rem + 13.46cqi,11.7rem)` | 96 / 96 / 187 | 96 / 105 / 187 | The switch at 900px became growth |
| `--size-head` | `clamp(3.5rem,8cqi,6rem)` | `clamp(3.5rem,2.429rem + 4.762cqi,6rem)` | 56 / 56 / 96 | 56 / 72 / 96 | A part in `rem`: it grows with the text of the browser |
| `--size-absent` | `clamp(2.5rem,9vw,4.5rem)` | `clamp(2.5rem,.864rem + 7.27vw,4.5rem)` | 40 / 63 / 72 | 40 / 65 / 72 | A part in `rem`: it grows with the text of the browser |
| `--size-title` | `clamp(1.75rem,5vw,2.5rem)` | `clamp(1.75rem,1.136rem + 2.727vw,2.5rem)` | 28 / 35 / 40 | 28 / 37 / 40 | A part in `rem`: it grows with the text of the browser |
| `--size-tile` | `clamp(1.875rem,3.6cqi,3rem)` | `clamp(1.875rem,1.459rem + 1.85cqi,3rem)` | 30 / 30 / 48 | 30 / 36 / 48 | A part in `rem`: it grows with the text of the browser |
| `--size-def` | `clamp(1.25rem,3.2vw,1.625rem)` | `clamp(1.25rem,.951rem + 1.327vw,1.625rem)` | 20 / 22 / 26 | 20 / 25 / 26 | A part in `rem`: it grows with the text of the browser |
| `--size-state` | `clamp(1.0625rem,3vw,1.1875rem)` | `clamp(1.0625rem,.897rem + .733vw,1.1875rem)` | 17 / 19 / 19 | 17 / 19 / 19 | A part in `rem`: it grows with the text of the browser |
| `--size-tight` | 14px, 17px from 520 or 700px | `clamp(.875rem,.453rem + 1.875vw,1.0625rem)` | 14 / 17 / 17 | 14 / 17 / 17 | One fluid size instead of two switches |
| `--space-4` to `--space-80`, `--space-tape`, the marks of an owner | pixels | the same in `rem` | same | same | Room grows with the text |
| `--width-card` | 760px | `--container-card`, 47.5rem | same | same | One family of names |
| `--space-side` | 16px by hand, 6 times | `min(1rem,5vw)` | 16 | 16 | At text of 200% the sides do not eat a phone |
| `--space-card` | `clamp(20px,5vw,48px)` | in `rem`, at most 6.25vw | 20 / 35 / 48 | 20 / 35 / 48 | The same |
| `--container-page`, `--container-form`, `--container-text`, `--container-lede` | 1200px by hand; none; 56, 62 and 70ch; 46ch | 75rem, 58rem, 49ch, 42ch | up to 91 letters in a line | up to 75 | Measured letter by letter on 52 pages |
| `--grid-gap`, `--grid-col-min` | columns by hand | 1rem, 17.5rem | same | same | The count of columns comes from the room |
| `--bp-row-sticks`, `--bp-shell-wide` | 520, 620, 700px | 22.5rem, 43.75rem | | | `responsive.md`, "Points" |

Heights of controls stay in pixels: a finger does not grow with the text.
