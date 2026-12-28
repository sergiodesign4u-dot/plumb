# Rules inside design/system/

1. Two levels of tokens, not three: a raw value, and a role of colour that points at it.
2. A component reads colour only through a role. Space, size and radius it reads directly.
3. Two purposes are two roles, even with one value today. One single use is not a role yet.
4. The colour of a state is a role, not a value written in a class. Every role has its pair in `[data-theme="dark"]`, or it does not exist.
5. A new component is five things: css here, words in `design/kit/src/`, an entry in `design/kit/_nav.js`, a row with its level and its behaviour at width in `design/kit/docs/inventory.md`, an `@import` in the group of its level.
6. A pattern stands on three grey screens or more and only places components: no colour, no look of its own.
7. New things come here first, then onto a screen. A screen has no styles of its own.
8. Never `@media`, `@container` or `style` in the file of a screen. A component asks its container; the two points of the window are in `tokens.css`, a third is the owner's decision.
9. Never `transition`, `animation` or `@keyframes` in the file of a screen. Movement lives in a token, a component or a pattern and reads `--dur-*`, `--ease-*`, `--move-*`. Only `transform`, `opacity` and the colours of a control move. A new duration is the owner's decision.
10. Details: `design/kit/docs/architecture.md`. After any change: `python3 design/_build.py`, then `python3 design/_system.py`.
