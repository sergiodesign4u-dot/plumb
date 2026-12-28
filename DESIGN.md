---
name: Plumb
description: A measuring tape that shows the age of a number and never grades it
colors:
  tape: "#ffc917"
  ink: "#17181a"
  paper: "#ffffff"
  concrete: "#e4e5e0"
  string: "#f4502a"
  soft: "#55585c"
  on-ink: "#c4c7c9"
  rule: "#c9cbc5"
  rule-ink: "#3b3e42"
  veil: "rgb(23 24 26/.62)"
  danger: "#b3002d"
typography:
  display:
    fontFamily: "Big Shoulders Display, sans-serif"
    fontSize: "clamp(6.75rem, 1.475rem + 23.45vw, 15rem)"
    fontWeight: 900
    lineHeight: 0.86
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "Big Shoulders Display, sans-serif"
    fontSize: "clamp(1.75rem, 1.136rem + 2.727vw, 2.5rem)"
    fontWeight: 900
    lineHeight: 1
  title:
    fontFamily: "Work Sans, sans-serif"
    fontSize: "clamp(1.25rem, 0.951rem + 1.327vw, 1.625rem)"
    fontWeight: 500
    lineHeight: 1.32
  body:
    fontFamily: "Work Sans, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Work Sans, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  card: "6px"
spacing:
  card: "min(clamp(1.25rem, 5vw, 3rem), 6.25vw)"
  tape: "4.875rem"
components:
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "0 24px"
    height: "52px"
  button-outline-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.tape}"
  button-solid:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.card}"
    padding: "0 24px"
    height: "52px"
  card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
  field:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "0 16px"
    height: "56px"
  source-section:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
---

# Design System: Plumb

Read from the code of the card family and the metric registry on 2026-12-24. The normative values live in `design/system/`, and `design/kit/overview.html` shows every component. This file describes them and adds none.

## Overview

**Creative North Star: "The Measuring Tape"**

Plumb is the builder's weight on a string, and the product checks whether a number stands straight. The language is that world: tape yellow, black metal, concrete, one string colour, numerals printed large. The tape under a number is a ruler of time. It draws how old the number is and never says whether it is good.

**Key characteristics:**

- One very large figure, then its age, then its definition.
- Flat bands that run edge to edge and are divided by 2px ink rules.
- Every doubt has its own large look, and the words always say it too.

## Colors

Saturated ground, black and white content, one colour kept for one meaning.

| Name | Token | Value | Role | Origin |
| --- | --- | --- | --- | --- |
| Tape yellow | `--color-tape` | `#ffc917` | Ground under a card with a value; the header band of every other page; the tape; labels on ink | Taste (owner's choice of the tape); Exact, not judging |
| Ink | `--color-ink` | `#17181a` | Text, rules, borders, the age on the tape, the source section | Tape direction; Exact, not judging |
| Paper | `--color-paper` | `#ffffff` | The card, fields, the dialog | Tape direction |
| Concrete | `--color-concrete` | `#e4e5e0` | Ground under a card with no value; ground of pages that are not a card; quiet areas | Tape direction; Loud, not alarming |
| String orange | `--color-string` | `#f4502a` | A changed definition, and nothing else | Tape direction; Loud, not alarming |
| Delete red | `--color-danger` | `#b3002d` | Deleting, and nothing else | Owner, 2026-12-24; colder than the orange |
| Soft | `--color-soft` | `#55585c` | Secondary text on paper and concrete | Technical: contrast |
| On ink | `--color-on-ink` | `#c4c7c9` | Secondary text on ink | Technical: contrast |
| Rule | `--color-rule` | `#c9cbc5` | Hairline between registry rows | Tape direction |
| Rule on ink | `--color-rule-ink` | `#3b3e42` | Hairline in the source section | Tape direction |
| Veil | `--color-veil` | ink at 62% | Behind the send dialog | Derived from ink |

Measured contrast: ink on tape 11.5, on paper 17.8, on concrete 14.0, on string 5.1. Soft on paper 7.2, on concrete 5.6, on tape 4.6. On-ink on ink 10.5.

**The Ground Rule.** Only under the card does the ground say whether there is a value. While the query runs there is none yet, so the ground is concrete. On every other page yellow is the brand band of the header.

**The String Rule.** Orange is a ground under ink text. As text on paper it reaches only 3.5:1.

### Two themes

Every role of colour has a pair in the dark theme, and the pair is counted against its own ground, not mirrored. Values live in `design/system/tokens.css`. The table is written by `python3 design/_system.py`, which stops when a pair falls under its limit.

<!-- contrast -->
| Role | On | Light | Dark | Limit |
| --- | --- | --- | --- | --- |
| `--bg-changed` | surface | 3.5 | 4.7 | 3 |
| `--bg-late` | surface | 17.8 | 12.9 | 3 |
| `--bg-initials` | surface | 17.8 | 12.9 | 3 |
| `--bg-action` | surface | 17.8 | 16.3 | 3 |
| `--bg-action` | page | 14.0 | 18.6 | 3 |
| `--bg-delete` | surface | 7.1 | 6.8 | 3 |
| `--text-primary` | surface | 17.8 | 12.9 | 4.5 |
| `--text-primary` | page | 14.0 | 14.7 | 4.5 |
| `--text-primary` | page-value | 11.5 | 8.3 | 4.5 |
| `--text-primary` | quiet | 14.0 | 10.8 | 4.5 |
| `--text-primary` | highlight | 11.5 | 8.3 | 4.5 |
| `--text-secondary` | surface | 7.2 | 9.6 | 4.5 |
| `--text-secondary` | page | 5.6 | 10.9 | 4.5 |
| `--text-secondary` | band | 4.6 | 6.2 | 4.5 |
| `--text-secondary` | quiet | 5.6 | 8.0 | 4.5 |
| `--text-on-inverse` | inverse | 17.8 | 20.4 | 4.5 |
| `--text-label-on-inverse` | inverse | 11.5 | 13.2 | 4.5 |
| `--text-on-late` | late | 17.8 | 14.0 | 4.5 |
| `--text-on-changed` | changed | 5.1 | 5.1 | 4.5 |
| `--text-on-tape` | tape-fill | 11.5 | 11.5 | 4.5 |
| `--text-initials` | initials | 11.5 | 14.0 | 4.5 |
| `--text-on-action` | action | 17.8 | 17.8 | 4.5 |
| `--text-delete` | surface | 7.1 | 6.8 | 4.5 |
| `--text-delete` | page | 5.6 | 7.8 | 4.5 |
| `--text-on-delete` | delete | 7.1 | 7.4 | 4.5 |
| `--text-disabled` | disabled | 5.6 | 5.1 | 4.5 |
| `--line-control` | surface | 17.8 | 12.9 | 3 |
| `--line-control` | page | 14.0 | 14.7 | 3 |
| `--line-strong` | surface | 17.8 | 12.9 | 3 |
| `--line-strong` | page | 14.0 | 14.7 | 3 |
| `--line-strong` | page-value | 11.5 | 8.3 | 3 |
| `--line-current` | band | 11.5 | 8.3 | 3 |
| `--line-current` | surface | 17.8 | 12.9 | 3 |
| `--line-delete` | surface | 7.1 | 6.8 | 3 |
| `--line-delete` | page | 5.6 | 7.8 | 3 |
| `--line-disabled` | surface | 7.2 | 6.1 | 3 |
| `--line-disabled` | page | 5.6 | 6.9 | 3 |
| `--line-control-on-inverse` | inverse | 17.8 | 20.4 | 3 |
| `--tape-line` | tape-fill | 11.5 | 11.5 | 3 |
| `--fill-drawing` | surface | 17.8 | 12.9 | 3 |
| `--fill-drawing` | band | 11.5 | 8.3 | 3 |
| `--fill-drawing-on-inverse` | inverse | 11.5 | 13.2 | 3 |
| `--bg-hover` | surface | 17.8 | 12.9 | 3 |
| `--bg-hover` | page | 14.0 | 14.7 | 3 |
| `--text-on-hover` | hover | 11.5 | 14.0 | 4.5 |
| `--text-on-action-hover` | action-hover | 11.5 | 11.5 | 4.5 |
| `--line-focus` | surface | 17.8 | 16.3 | 3 |
| `--line-focus` | page | 14.0 | 18.6 | 3 |
| `--line-focus` | page-value | 11.5 | 10.5 | 3 |
| `--line-focus` | quiet | 14.0 | 13.6 | 3 |
| `--line-focus-on-inverse` | inverse | 11.5 | 13.2 | 3 |
<!-- /contrast -->

## Typography

**Display:** Big Shoulders Display, 800 and 900. Origin: matched to character, numerals printed on a tape.
**Text:** Work Sans, 400, 500 and 600. Origin: matched to character; Plain, not technical.

| Role | Token | Phone 360 | Desktop 1280 | Where |
| --- | --- | --- | --- | --- |
| Value | `--size-value` | 106px / 900 | 229px / 900 | The number. The width of the card is the ceiling |
| Absent value | `--size-absent` | 40px / 900 | 72px / 900 | The words in place of a number |
| Section title | `--size-title` | 28px / 900 | 40px / 900 | Source section, send dialog |
| Definition | `--size-def` | 20px / 500 | 26px / 500 | The current definition |
| Body | `--size-body` | 17px / 400 | 17px / 400 | Everything read, the owner line included; buttons at 600 |
| Small | `--size-small` | 14px / 400 | 14px / 400 | Captions, hints, the second line of a state, footer |

On the product page the number is `--size-figure-card`, counted from its card, and on a slip `--size-figure`. Three more have names: `--size-head` (page heading, 56 to 96px), `--size-name` (metric name in a row, 28px), `--size-lede` (lede and card name). Stage 08 named the rest: `--size-wordmark` 32px, `--size-tape` 26px, `--size-initials-large`, `--size-initials` and `--size-initials-small` 52, 22 and 16px, `--size-state` 17 to 19px, `--size-strong` 18px, `--size-tile` 30 to 48px. **A number is never cut and never broken in two:** from 7 characters it takes `value--long`, from 10 `value--longest`, from 13 `value--most`. The four `--fit` numbers say how wide each length is.

## Layout

The card is one column, at most 736px, with 12px of ground at its sides. Inner inset is `--space-card`, 20 to 48px. Order is fixed: name, value, age, tape, definition, owner, source, actions.

The registry is wide: a header band across the window, then a table of at most 1200px. Below 760px each row becomes a stacked block and keeps its table roles.

A form with nothing beside it is one column of at most 928px, in line with its heading.

## Responsive

One layout that breathes, not a phone version and a computer version. First a value that follows the width, then a cap or a component that asks its container, and a point of the window last.

- **Two points:** `--bp-row-sticks` 22.5rem and `--bp-shell-wide` 43.75rem. Between them the row of a form holds to the bottom of the window. From the second one it lets go, the header takes one line and the dialog stands in the middle.
- **Everything else asks its container,** and the navigation is the same at every width.

Audit of every screen, the thresholds of containers and what a screen may not do: `design/kit/docs/responsive.md`.

## Elevation & Depth

Flat inside, one lift outside. The card lies on the ground, and nothing inside it casts a shadow.

- **Card on yellow** (`--shadow-card`): `0 26px 50px -18px rgb(70 48 0/.45)`. Origin: tape yellow, darkened.
- **On concrete, and the account menu** (`--shadow-plain`): `0 22px 44px -20px rgb(23 24 26/.4)`.
- **In the dark theme** a shadow is not seen, so a sheet on a page with no value, the menu and the dialog get a hairline (`--shadow-edge`).

## Shapes

One radius, 6px (`--radius-card`), for the card, buttons, fields and inset panels. Three exceptions in the code: the send dialog on a phone is a bottom sheet with 12px upper corners, the owner's mark and the radio button are circles, and in the drawings of the product page the link is a pill. Borders and dividers are 2px ink; hairlines are 1px.

## Movement

Something moves only when it does one of three jobs: a **link** shows where a thing came from, a **status** shows that the work goes on, an **answer** shows that a control heard you. Why and what: `design/kit/docs/motion.md`. Values: `design/system/tokens.css`.

- **Three speeds:** `--dur-fast` 150ms for an answer, `--dur-base` 200ms for a small thing that appears, `--dur-slow` 300ms for the dialog and the source section. One turn of a repeat is `--dur-wait`, 1.4s.
- **Small and without a bounce:** 4px or 12px, away from what opened it. Good and bad news move alike, because Plumb gives no verdict.
- **Only `transform` and `opacity` move,** and the colours of a control. Never width, height, position, margin or padding.
- **Less motion is a duty.** The tokens get other values under `prefers-reduced-motion`, so a component that reads them obeys by itself. A thing still appears, only without the way there.
- **A number never counts up.** The tape of a number that loads is grey and empty: yellow and black there would say an age.
- **One page has a show,** the product page, with GSAP. The card a reader opens never does.

## Components

### Buttons

- **Outline:** 2px ink border, transparent, 600 weight, 52px high. 44px inside the definition block and the source section.
- **Solid:** ink ground, paper text. The one main action of a zone: "Define a metric" in the registry at 56px, the full-width action of the send dialog at 52px.
- **Hover:** outline fills with ink and its text turns yellow. The solid button turns yellow. In the dark theme the outline fills with concrete and its text turns ink.
- **Focus:** 3px ink outline, 3px offset, a paper ring inside it. On ink the outline is yellow. The strip of a saved message is white, so its outline is ink.

### The tape

- **As of:** 70 minutes across. The black part is the age, with both times printed.
- **Later than expected:** 7 hours across, and the black part runs into a black explanation.
- **Source is down:** ink hatching, no scale, the last successful run on a plate.
- **Empty:** unprinted white tape with the time of the query.
- **Loading:** the black part moves, and stands still under reduced motion.
- **In a registry row:** 16px high, 8 hours across, now at the right edge.

The tape is drawn in CSS, hidden from screen readers, and repeats times that stand in words beside it.

### Card

Paper on the ground, bands edge to edge. The previous definition sits in a concrete panel, and the words that differ are marked in orange in both texts.

### Source section

An ink block inside the card. Labels are yellow, values white, one hairline per row. Two columns from 620px.

### Owner's mark

The line is set at 17px (`--size-body`), and the contact address is a 44px target. Initials in yellow on an ink circle, 48px on the card and 36px in a row, the same for every person, always beside the name in words.

### Send dialog

A bottom sheet on a phone, a centred 520px dialog from `--bp-shell-wide`. The link stands on yellow and is selected whole.

### Field

2px ink border, paper ground, 56px high, placeholder in soft. An error thickens the bottom edge to 6px of ink and puts the sentence under the field; a disabled field is concrete. Neither uses a hue. A select opens a list of its own look: a white sheet as wide as the box, the chosen row yellow with a tick.

### Navigation

Wordmark, two items, search and the account. The current item carries a 4px ink underline. A reader has no navigation.

## Do's and Don'ts

### Do:

- **Do** put the age and its words next to every value.
- **Do** keep orange for a changed definition.
- **Do** say in words everything the tape draws.

### Don't:

- **Don't** use green, a score or a traffic light: the tape measures and never judges.
- **Don't** use orange for errors or buttons.
- **Don't** use red for anything except deleting: an outline opens the question, a filled button answers it.
- **Don't** set a page in type alone. The owner refused it.
- **Don't** use monospace, except for a query and for an address the analyst copies: there every character counts. Nowhere else.

## Adding to the system

A new thing appears in `design/system/` first and on a screen second. A missing component is an order for the system, not an exception for the screen.

What makes a value, a component, a pattern and a rule of use ready, and the steps for each: `design/kit/docs/architecture.md`.

## Not the product

The look of the documentation pages (`_nav.css`, `research/_page.css`: green, serif, off-white) belongs to this repository, not to Plumb.

## Origins, and what the owner accepted

**Origins traced on 2026-12-24.** From the approved tape direction (`design/concept/directions/tape.css`): `--size-value` (enlarged when the card stood alone on its ground), `--size-def`, `--size-body`, `--size-small`, `--radius-card`. Technical decisions of stage 06, made when the card and the registry were built, with no reference behind them: `--size-absent` (the words must fit a 360px card), `--size-title`, `--space-card`, `--space-tape` (two rows of marks and a time).

**Accepted by the owner on 2026-12-24:** `--color-danger`, `--size-head`, `--size-name`, `--size-lede`, the spaces that are now `--space-8` to `--space-40`. **Accepted by the owner on 2026-12-24 with the product page:** `--size-figure`, `--space-band`, and orange in two drawings of that page (the string of the plumb bob, the second slip). It is an exception for that page only: everywhere else orange marks a changed definition. **Accepted by the owner on 2026-12-24 with connecting a source:** the drawing of the connection on the yellow band, and the dashed edge of a disabled button. No new variable. Red for deleting was accepted for good with the form of a metric; it measures 7.1:1 on paper, 5.6:1 on concrete, 4.6:1 on yellow.

## Sources

`design/system/`, `design/concept/docs/concept.md`, `design/concept/docs/references.md`.
