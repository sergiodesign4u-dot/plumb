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
| Molecules | Contain atoms | 23 |
| Organisms | Contain molecules, or frame a page. This is the ceiling | 13 |

Patterns stand above them from stage 09.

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
- A look depends on a named variant, never on the container.

## Two themes

Every role has a value in the light theme and one in the dark theme, written in the same file. The pairs are not mirrored: contrast is counted against the opposite ground. The tape, the orange and the black areas keep their value on purpose.

## Two folders

| Folder | Holds | Rule |
| --- | --- | --- |
| `design/system/` | The code that the product connects | Nothing of the showcase |
| `design/kit/` | The pages that show the system to a person | No class of the product is drawn here |

The order of files in `index.css` follows the level: atoms, molecules, organisms. The alphabet would put a dialog before the button inside it.

## Adding a component

1. `design/system/components/<name>.css`
2. `design/kit/src/<name>.html`, the words of its page. The page itself is built by `python3 design/_system.py`
3. An entry in `design/kit/_nav.js`, the registry of the showcase, in the group of its level
4. A row in `design/kit/docs/inventory.md`
5. An `@import` in the group of its level in `index.css`, not at the end of the file

## Where a change goes

| Change | Place |
| --- | --- |
| A value | `design/system/tokens.css`, then `python3 design/_system.py` |
| A look of one component | Its file in `design/system/components/` |
| Words | `voice/docs/microcopy.md` |
| A screen in `design/` | Never by hand, it is generated |
| A new screen in colour | Its name in the list `files` of `design/_build.py`, then `python3 design/_build.py` |

## Frame of a page

`<div class="page">` holds three neighbours: the header or the public bar, `<main id="main">`, the footer. A page with a header starts with the link `skip`, "Skip to content": it is seen only when the keyboard reaches it. A card for a reader has no header and no such link.
