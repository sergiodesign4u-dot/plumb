# Critique of stage 06, 2026-12-24

Two instruments: Codex, read only, on the copies against the wireframes; the browser at 360, 768 and 1440 plus the Impeccable detector.

| # | Finding | By | Status |
| --- | --- | --- | --- |
| 1 | The send dialog declared itself modal and did not trap focus, close on Escape or return focus | Codex | Fixed in `design/_ctx.js` |
| 2 | On a phone the registry lost its table semantics and its column names | Codex | Fixed: explicit table roles, headings stay for screen readers |
| 3 | `data-wf-back` was kept and its handler was not | Codex | Fixed in `design/_ctx.js` |
| 4 | Four shadow colours stood outside `:root` | Codex | Fixed: `--shadow-*`, `--color-veil` |
| 5 | The registry header was wider than a 360 screen | Browser | Fixed |
| 6 | "Where this number came from" wrapped inside its button at 360 | Browser | Fixed |
| 7 | The changed-definition block has no inset | Detector | Withdrawn: the inset is there, 20 to 48px, set through a variable |
| 8 | Stripes and a ruled background are a generated-interface habit | Detector | Withdrawn: here the ruling is a scale and the stripes mean there is no value |

## The stage contract

| Item | Answer |
| --- | --- |
| Question about an existing brand | Done, answered at stage 01: none |
| References with the device taken | Done. Refero through its MCP, Mobbin in the browser |
| Three generated brand plates, palette read from pixels | Skipped by the owner. Origin of values is the approved live page |
| Three layouts of one brand | Changed: three directions were refused, the fourth approved |
| `DESIGN-artifacts.md`, `_theme.css`, the stand | Done |
| Photographs and Solar icons on the screens | Not used. The card has neither in its wireframe, and nothing calls for them |
| Reference and contrast screens in colour, no structural difference | Done, compared by `design/_build.py` on 27 pages |
| Real iPhone | Not done |
