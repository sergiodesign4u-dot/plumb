# Design artifacts

Draft of the visual language, stage 06. Stage 07 forms the product `DESIGN.md` from the code and this file. **Values live in `design/system/tokens.css`** since stage 08; this file records the role, the origin and the attribute. Attributes are defined in `design/concept/docs/concept.md`.

## Colour

| Variable | Value | Role | Origin |
| --- | --- | --- | --- |
| `--color-tape` | `#ffc917` | Ground under a card with a value; the header band elsewhere; the tape | Owner's choice of the tape. Exact, not judging |
| `--color-ink` | `#17181a` | Text, the age on the tape, the source section | Tape direction. Exact, not judging |
| `--color-paper` | `#ffffff` | The card | Tape direction |
| `--color-concrete` | `#e4e5e0` | Ground under a card with no value and of other pages; quiet areas | Tape direction. Loud, not alarming |
| `--color-string` | `#f4502a` | A changed definition, and nothing else | Tape direction. Loud, not alarming |
| `--color-soft` | `#55585c` | Secondary text | Matched for contrast |
| `--color-on-ink` | `#c4c7c9` | Secondary text on ink | Matched for contrast |
| `--color-rule`, `--color-rule-ink` | `#c9cbc5`, `#3b3e42` | Hairlines | Tape direction |
| `--color-veil` | ink at 62% | Behind the dialog | Derived from ink |

## Type

| Variable | Value | Role | Origin |
| --- | --- | --- | --- |
| `--font-display` | Big Shoulders Display, 800 and 900 | The value, headings, marks on the tape, metric names | Matched to character: numerals printed on a tape |
| `--font-text` | Work Sans, 400 to 600 | Everything that is read, the definition first | Matched to character. Plain, not technical |

## Form

One radius, 6px. One depth: the card casts a shadow on the ground, the inside stays flat. Blocks run edge to edge and are divided by 2px ink rules.

## The tape

- **Fresh:** 70 minutes across, the black part is the age.
- **Later than expected:** 7 hours across, the black part runs into the black explanation.
- **Source is down:** hatching, no scale, the last successful run on a plate.
- **Empty:** an unprinted white tape with the time of the query.
- **Loading:** the ground is concrete until the number arrives; the black part moves; it stands still under reduced motion.
- **Registry:** 8 hours across, now at the right edge.

It repeats the times that stand in words beside it and is hidden from screen readers.

## Not the product

The look of the documentation pages (`_nav.css`, `research/_page.css`: green, serif, off-white) belongs to this repository, not to Plumb.

## Sources

`design/system/tokens.css`, `design/concept/directions/tape.html`, `design/concept/docs/references.md`.
