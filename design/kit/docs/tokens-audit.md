# Token audit

Stage 08, step 1, 2026-12-24. Facts, not decisions: nothing was renamed or repaired. Source: `design/kit/kit.css`, 48 coloured pages, `kit.html`, `shell.html`. `wireframes/` was used only to count components over the whole product. The visible summary is `design/kit/pixel-proof.html`. These files were deleted at step 8, git keeps them (`9c665a4`).

Two instruments counted the uses separately: a parser of the stylesheet, and Codex, read-only. **They disagreed once:** ink, 70 against 88. Both are right: 70 declarations hold 88 `var()` calls, because gradients name ink several times. Counted the same way, all 33 variables agree. The table counts declarations.

## Numbers

| What | Before |
| --- | --- |
| Variables in `:root` | 33: 11 colours, 2 shadows, 2 fonts, 10 sizes of text, 7 spaces, 1 radius |
| Variables without an origin | 0 of 33 (origin in `kit.css` or in `DESIGN.md`, "Open") |
| Variables nobody uses | 0 |
| Colours written past a variable | 0, on pages and in the kit |
| Own styles on a coloured page | 0 of 48 pages |
| Sizes of text past a variable | 11 values, in 13 rules |
| Spaces past a variable | 23 values, in 153 places. 30 of the places repeat a value that has a name: 8px 14 times, 16px 12, 24px 3, and 40px once inside a `clamp()` |
| Gutter of the page, `max(16px, calc(50% - 600px))` | written by hand 14 times |
| Rules with a component inside another | 59 selectors, list below |
| Classes in the kit | 147, of them 9 on no coloured page |

## Every variable

| Variable | Value | Declarations | Roles seen in use | Where, by surface (selector and line of `kit.css`) |
| --- | --- | --- | --- | --- |
| `--color-tape` | `#ffc917` | 36 | **11 roles.** Ground of a page whose card has a value; brand band of a header; the tape itself; text on ink; hover text of a button; hover ground of the main button; chosen radio tile; search match; link box in the dialog; focus ring on ink; tile and sheet of a public page | ink (9): `::selection` :47, `.state[data-kind=time]::before` :81, `.attribution::before` :105, `.btn.btn:hover` :113, `.row dt` :135, `.list__owner::before` :179, `.source-section .rows .row dt` :309, `.disclosure--column summary` :344, `.band--ink a` :352<br>fill (20): `body` :48, `.state[data-kind=time]::after` :82, `.btn.btn--main:hover` :115, `.btn.btn--inverse:hover` :118, `.dialog__link` :150, `.header` :159, `.list-head` :165, `.list__state::after` :174, `.list__frag mark` :201, `.choice__item:has(:checked)` :219, `.page--form>.crumb` :245, `.bar` :337, `.band--tape` :351, `.section .tile` :380, `.tile__state::before` :386, `.tile__owner::before` :390, `.transfer__way` :398, `.transfer__words` :399, `.holds>div` :410, `.document .page-heading` :420<br>line (7): `.btn.btn--inverse:hover` :118, `.source-section :focus-visible` :137, `.footer--full :focus-visible` :343, `.band--ink :focus-visible` :352, `.bob__ring` :369, `.transfer__way::after` :398, `.holds>div` :410 |
| `--color-ink` | `#17181a` | 70 | **10 roles.** Main text; ground of ink areas (source section, strip, banner, footer, band); ground of the main button; border of controls; strong rule; marks and age on the tape; ground of the owner's mark; focus ring; current item mark; error edge of a field | fill (29): `::selection` :47, `.state[data-kind=time]::after` :82, `[data-state=down] .state[data-kind=time]::after` :90, `.state[data-kind=late]` :98, `.attribution::before` :105, `.btn.btn:hover` :113, `.btn.btn--main` :115, `.source-section` :132, `.toast--strip` :148, `.list__state::after` :174, `.list__state[data-age=down]::after` :177, `.list__state[data-age=overdue] mark` :178, `.list__owner::before` :179, `select.field` :214, `.connection b` :254, `.connection i` :261, `.connection[data-line=none] i` :262, `.connection[data-line=off] i` :265, `.banner` :274, `.empty::before` :322, `.footer--full` :340, `.band--ink` :352, `.bob__body` :369, `.slips span` :374, `.section .tile--ink` :381, `.tile__state::before` :386, `.tile__state[data-kind=down]::before` :387, `.transfer__rows::after` :397, `.transfer--sheet` :429<br>ink (13): `body` :48, `mark` :53, `[data-state=down] .state[data-kind=time]::before` :91, `.btn.btn--main:hover` :115, `.btn.btn--inverse:hover` :118, `.hint--error` :206, `.connection b:last-child` :255, `.banner--info` :278, `.banner--blocked` :279, `.steps [aria-current]` :281, `.slips span+span` :375, `.tile__owner::before` :390, `.transfer__words` :399<br>line (22): `:focus-visible` :52, `.state[data-kind=time]::after` :82, `[data-state=down] .state[data-kind=time]::before` :91, `.btn` :112, `.source-line` :126, `.toast` :146, `.field` :167, `.list th` :169, `.list__state[data-age=down]::after` :177, `.choice__item` :218, `.choice__item:has(:focus-visible)` :220, `.choice input` :221, `.page--form .form>.actions` :241, `.connection b` :254, `.banner` :274, `.panel--gone` :288, `.disclosure` :293, `.disclosure:last-child` :294, `.compare th` :311, `.empty::before` :322, `.holds>div+div` :411, `.holds li` :413<br>line or lift (6): `.header__nav a[aria-current]` :162, `.field--error` :208, `.secret.field--error` :223, `.side-list a[aria-current]` :305, `.document>.side-list a[aria-current]` :425, `.document>.side-list a[aria-current]` :436 |
| `--color-paper` | `#ffffff` | 40 | **5 roles.** Ground of a sheet (card, form, dialog, menu, prose, list); ground of a field; text on ink; border of the inverse button; inner ring of focus | line or lift (1): `:focus-visible` :52<br>fill (24): `.card` :64, `[data-state=down] .state[data-kind=time]::after` :90, `[data-state=down] .state[data-kind=time]::before` :91, `[data-state=empty] .state[data-kind=time]::after` :93, `.btn.btn--danger-main:hover` :117, `.dialog` :143, `.header__menu` :164, `.field` :167, `.list` :168, `.list__state[data-age=down]::after` :177, `.choice input` :221, `.secret.field--error` :223, `.form` :227, `.page--form .form>.actions` :241, `.connection b:last-child` :255, `.banner--info` :278, `.panel--paper` :287, `.empty` :320, `.band` :350, `.tile__words mark` :384, `.tile__state` :385, `.tile__state[data-kind=down]::before` :387, `.tile__link` :392, `.prose` :426<br>ink (14): `.state[data-kind=late]` :98, `.btn.btn--main` :115, `.btn.btn--danger:hover` :116, `.btn.btn--danger-main` :117, `.source-section` :132, `.toast--strip` :148, `.list__state[data-age=overdue] mark` :178, `.connection b` :254, `.banner` :274, `.footer--full` :340, `.band--ink` :352, `.slips span` :374, `.section .tile--ink` :381, `.transfer--sheet` :429<br>line (1): `.btn--inverse` :118 |
| `--color-concrete` | `#e4e5e0` | 12 | **4 roles.** Ground of a page with no value; quiet area inside a sheet (panel, previous definition, secret); ground of a disabled control; skeleton | fill (11): `body[data-state=down]` :49, `.skeleton` :71, `.btn.btn:disabled` :122, `.field:disabled` :207, `.secret` :224, `.banner--blocked` :279, `.panel` :284, `.definition--before` :289, `.band--concrete` :351, `.section .tile--quiet` :381, `.document` :418<br>line (1): `.field:disabled` :207 |
| `--color-string` | `#f4502a` | 5 | **2 roles.** Definition changed (state line, changed words, tile); drawing of the product page (plumb bob, slip), the accepted exception | fill (4): `mark` :53, `.state[data-kind=changed]` :97, `.slips span+span` :375, `.tile__state[data-kind=changed]::before` :388<br>line (1): `.bob__string` :369 |
| `--color-soft` | `#55585c` | 16 | **4 roles.** Secondary text; text of a disabled control and of a placeholder; dashed edge of a disabled button; hairline of the side list on yellow | ink (13): `.state[data-kind=time] span` :79, `.caption` :102, `.btn.btn:disabled` :122, `.dialog .muted` :151, `.field::placeholder` :167, `.muted` :200, `.list__frag` :201, `.label span` :204, `.hint` :205, `.field:disabled` :207, `.steps li` :280, `.rows .row dt` :308, `.list .list__ghost td` :326<br>line (2): `.btn.btn:disabled` :122, `.document>.side-list a` :435<br>fill (1): `.bob__light` :369 |
| `--color-on-ink` | `#c4c7c9` | 1 | 1 role, one place: second line of the overdue state on ink | ink (1): `.state[data-kind=late] span` :98 |
| `--color-rule` | `#c9cbc5` | 7 | 1 role: hairline on paper | line (7): `.list td` :170, `.list tr` :188, `.steps li` :280, `.side-list a` :303, `.rows .row` :308, `.compare td` :312, `.compare tr` :316 |
| `--color-rule-ink` | `#3b3e42` | 4 | 2 roles: hairline on ink; columns of the transfer drawing | line (3): `.row` :134, `.source-section .rows .row` :309, `.disclosure--column` :344<br>fill (1): `.transfer__rows::after` :397 |
| `--color-veil` | `rgb(23 24 26/.62)` | 1 | 1 role, one place: behind the dialog | line or lift (1): `.dialog` :143 |
| `--shadow-card` | `0 26px 50px -18px rgb(70 48 0/.45)` | 1 |  | box-shadow (1): `.card` :64 |
| `--shadow-plain` | `0 22px 44px -20px rgb(23 24 26/.4)` | 4 |  | box-shadow (4): `[data-state=down] .card` :66, `.header__menu` :164, `.form` :227, `.prose` :426 |
| `--font-display` | `"Big Shoulders Display",sans-serif` | 22 |  | font (22): `.value` :68, `.state[data-kind=time]::before` :80, `.attribution::before` :105, `.source-section h2` :133, `.header__mark` :161, `.list-head h1` :166, `.list__name a` :171, `.list__owner::before` :179, `.wordmark` :198, `.page--form>h1` :247, `.connection b` :254, `.panel--gone strong` :288, `.page-heading h1` :331, `.section h2` :333, `.hero h1` :358, `.slips b` :376, `.tile__words` :383, `.tile__owner::before` :390, `.tile__owner b` :391, `.transfer b` :396, `.holds .caption` :412, `.system h1` :444 |
| `--font-text` | `"Work Sans",sans-serif` | 2 |  | font (2): `body` :48, `.connection__value>span:not(.skeleton)` :259 |
| `--size-value` | `clamp(6.75rem,26vw,15rem)` | 1 |  | font (1): `.value` :68 |
| `--size-absent` | `clamp(2.5rem,9vw,4.5rem)` | 2 |  | font-size (2): `.value--absent` :70, `.band h2` :353 |
| `--size-title` | `clamp(1.75rem,5vw,2.5rem)` | 3 |  | font (2): `.source-section h2` :133, `.section h2` :333<br>font-size (1): `.connection .connection__value` :256 |
| `--size-def` | `clamp(1.25rem,3.2vw,1.625rem)` | 2 |  | font-size (2): `.definition>p:nth-child(2)` :103, `.field--definition` :210 |
| `--size-body` | `1.0625rem` | 3 |  | font (1): `body` :48<br>font-size (2): `.panel h2` :285, `.definition--before>p:nth-child(2)` :290 |
| `--size-small` | `.875rem` | 16 |  | font-size (15): `.footer` :59, `.state span` :75, `.caption` :102, `.btn.btn--compact-phone` :124, `.row dt` :135, `.dialog .muted` :151, `.list th` :169, `.list-count` :180, `.list__frag` :201, `.hint` :205, `.list .list__ghost td` :326, `.disclosure--column summary` :344, `.tile__state` :385, `.tile__owner` :389, `.transfer--sheet .transfer__words` :430<br>font (1): `.connection__value>span:not(.skeleton)` :259 |
| `--space-card` | `clamp(20px,5vw,48px)` | 17 |  | padding (10): `.card__name` :67, `.value` :68, `.value--absent` :70, `.state` :73, `.definition` :101, `.source-line` :126, `.card>.actions` :129, `.source-section` :132, `.form` :227, `.prose` :426<br>left (1): `[data-state=down] .state[data-kind=time]::before` :91<br>margin (3): `.attribution` :104, `.card .definition--before` :109, `.page--form .form>.actions` :241<br>padding-top (1): `.source-section+.actions` :138<br>padding-bottom (1): `.behind` :142<br>padding-inline (1): `.banner--sheet` :277 |
| `--space-tape` | `78px` | 2 |  | padding-bottom (1): `.state[data-kind=time]` :78<br>height (1): `.state[data-kind=time]::after` :82 |
| `--radius-card` | `6px` | 21 |  | border-radius (21): `.card` :64, `.btn` :112, `.toast` :146, `.dialog__link` :150, `.dialog` :155, `.header__menu` :164, `.field` :167, `.choice__item` :218, `.secret` :224, `.form` :227, `.page--form .form>.actions` :241, `.connection b` :254, `.banner` :274, `.panel` :284, `.definition--before` :289, `.slips span` :374, `.section .tile` :380, `.transfer__words` :399, `.holds>div` :410, `.prose` :426, `.transfer--sheet` :429 |
| `--color-danger` | `#b3002d` | 6 | 2 roles by surface: text and edge of the button that opens the question; ground of the button that confirms | line (2): `.btn.btn--danger` :116, `.btn.btn--danger-main` :117<br>ink (2): `.btn.btn--danger` :116, `.btn.btn--danger-main:hover` :117<br>fill (2): `.btn.btn--danger:hover` :116, `.btn.btn--danger-main` :117 |
| `--size-head` | `clamp(3.5rem,8cqi,6rem)` | 5 |  | font (5): `.list-head h1` :166, `.page--form>h1` :247, `.page-heading h1` :331, `.hero h1` :358, `.system h1` :444 |
| `--size-name` | `1.75rem` | 4 |  | font (4): `.list__name a` :171, `.connection b` :254, `.panel--gone strong` :288, `.holds .caption` :412 |
| `--size-lede` | `1.25rem` | 5 |  | font-size (5): `.card__name` :67, `.lede` :199, `.banner--large strong` :276, `.list .list__empty td` :321, `.band--tape` :351 |
| `--space-1` | `8px` | 5 |  | gap (1): `.choice` :217<br>margin (1): `.panel h2` :285<br>margin-top (1): `.panel p+p` :285<br>padding-block (1): `.disclosure summary` :295<br>padding-bottom (1): `.side-list .caption` :302 |
| `--space-2` | `16px` | 20 |  | padding (3): `.choice__item` :218, `.secret` :224, `.banner` :274<br>gap (7): `.secret` :224, `.form--line` :230, `.versions` :237, `.disclosure summary` :295, `.tiles` :379, `.holds` :409, `.system` :443<br>margin-bottom (3): `.form>.hint` :235, `.section h2` :333, `.holds .caption` :412<br>padding-block (1): `.page--form>.crumb` :246<br>margin-top (4): `.page--form>.banner+.actions` :249, `.page-heading .lede` :332, `.band>p+p` :353, `.hero__strip .actions` :361<br>padding-bottom (1): `.document>.side-list` :423<br>margin-block (1): `.system>.connection` :445 |
| `--space-3` | `24px` | 16 |  | padding-bottom (2): `.source-line--last` :127, `.page--form>h1` :247<br>margin (3): `.field-row` :216, `.page--form>.banner` :248, `.prose` :426<br>gap (4): `.form__grid` :232, `.footer--full` :340, `.hero` :357, `.slips` :373<br>margin-top (5): `.page--form>.footer` :250, `.hero .lede` :359, `.holds` :409, `.prose>.transfer` :428, `.document>.side-list .side-list__out` :437<br>padding (1): `.hero` :357<br>padding-top (1): `.document .page-heading` :433 |
| `--space-4` | `40px` | 14 |  | padding-bottom (2): `.connection` :253, `.document .page-heading` :421<br>padding (2): `.footer--full` :340, `.system` :443<br>gap (3): `.footer__columns` :341, `.section .tile` :380, `.settings` :449<br>padding-block (1): `.band--tape` :351<br>margin-top (4): `.slips` :373, `.tiles` :379, `.transfer` :395, `.prose>.panel` :427<br>margin (2): `.document>.side-list` :434, `.prose` :438 |
| `--size-figure` | `clamp(6rem,11cqi,9rem)` | 3 |  | font-size (2): `.value--figure` :69, `.slips b` :401<br>font (1): `.slips b` :376 |
| `--space-band` | `clamp(56px,9cqi,120px)` | 2 |  | padding (2): `.band` :350, `.hero` :357 |

**Local variables,** set by a state and not by the theme: `--run`, `--age`, `--at`, `--major` place the marks of the tape, `--w` the mark of the small tape. Codex lists them as having no origin. Two of the five states explain their numbers in a comment (70 minutes, 7 hours); down, empty, loading and the small tape do not. They belong to the tape, not to the tokens.

## Finding 1. Drift: one role, several values

Candidates. Step 2 decides which are a variant with a reason.

| Role | Values | Where | Remark |
| --- | --- | --- | --- |
| Line height of a button | 1.2 on a link, 1.5 on a `button` | `kit.css:112`, `:114` | `button.btn` inherits it from the page. Not visible in one line, visible as soon as the label wraps |
| Line height of a breadcrumb | 1.3 on a form, 1.5 on a card | `:246`, `:57` | |
| Inner inset of a quiet panel | 20px; 14 / 18 / 16px; `clamp(20px,3cqi,32px)` | `:284`, `:289`, `:286` | The same concrete sheet inside a sheet |
| Large inset | `clamp(20px,3cqi,32px)` three times, `clamp(24px,3cqi,36px)`, `clamp(20px,4cqi,40px)` | `:276`, `:286`, `:410`, `:380`, `:429` | One idea, three formulas |
| Vertical inset of a list cell, heading and body | 14px | `:169`, `:170` | Agrees. Named here because the comparison table uses 12 and 14px |
| Gap of an action row | 12px in a form, 10px in a dialog, 8px on a phone | `:228`, `:153`, `:241` | |
| Wordmark | `.header__mark` and `.wordmark`, the same 32px | `:161`, `:198` | One look, two classes |
| Owner's mark | 48px / 22px, 36px / 16px, 104px / 52px | `:105`, `:179`, `:390` | Three drawings of one atom, two of them black with yellow letters, the tile inverted |
| Small tape | 16px high, 14px high | `:174`, `:386` | The row and the tile draw it separately |
| Hatch of "source is down" | 10 / 26px, 3 / 9px | `:90`, `:177`, `:387` | Scale of the drawing, probably a reason |
| Uppercase size of text, 17 to 19px | `clamp(1.0625rem,3vw,1.1875rem)`, 1.125rem | `:74`, `:295`, `:380` | State line, question, tile |
| Radius | 6px named; 12px, 4px, 99px not | `:143`, `:385`, `:392` | Dialog on a phone, slip and link on a tile |
| Hairline | 1px rule on paper, 1px soft on yellow, 1px ink in a list | `:303`, `:435`, `:413` | Three colours. The two last stand on yellow, where the light rule would not be seen |

Codex also named the pairs 519 / 520 and 699 / 700px as drift. **Taken off:** they are the two sides of one breakpoint. It named line heights from .9 to 1.5 as one group; that is a scale from large display text to body text, not one role.

## Finding 2. One variable, several roles

This is why the second level is needed. Ink holds ten roles, the tape eleven, paper five, concrete four, soft four.

- **Yellow means two different things.** Under the card it says "the value is on the page"; in a header it is the brand band (`CLAUDE.md`, Concept). Today both read one variable.
- **Soft paints text, a dashed line and a hairline.** The limits differ: 4.5:1 for text, 3:1 for an edge.
- **Ink as a ground** (source section, footer, main button) and ink as text will move apart in a dark theme.

## Finding 3. Values past the variables

- **Colours:** none.
- **Font:** `monospace` at `:211`, the field for a query. Allowed by `DESIGN.md`, has no variable.
- **Text sizes without a name, 11:** 1rem `:179`, 1.125rem `:295` `:380`, 1.375rem `:105`, 1.5rem `:396`, 1.625rem `:80`, 2rem `:161` `:198`, 2.25rem `:391`, 3.25rem `:390`, and three fluid ones: 17 to 19px `:74`, 20 to 28px `:269`, 30 to 48px `:383`. Three sizes that would close most of it by role: letters of the owner's mark, marks of the tape, wordmark.
- **Spaces, value and count:** 2px 1, 4px 4, 6px 7, 8px 14, 10px 12, 12px 22, 14px 19, 16px 12, 18px 11, 20px 22, 22px 6, 24px 3, 26px 4, 28px 4, 32px 3, 34px 1, 42px 1, 48px 1, 64px 1, 72px 2, 80px 1, and minus 10 and minus 20px once each.
- **Heights of controls:** 44, 52 and 56px, each repeated by hand; 60px for a question.

## Finding 4. Variables without an origin

None of the 33. Codex, asked separately, found none among them either.

## Finding 5. Components that change by their container

59 selectors restyle one component from inside another. `CLAUDE.md` forbids it, stage 07 named ten of them as modifiers, these are the rest. The groups with a different look, not only a place:

| Where | What changes |
| --- | --- |
| `.document` over `.page-heading`, `.side-list`, `.crumb`, `.caption` | The side list becomes a line that scrolls sideways; the current item is underlined, not marked at the side |
| `.source-section .rows`, `.rows .row` | Colour of labels and hairlines, on paper and on ink |
| `.dialog` over `.actions`, `.muted`, `.btn--wide` | A grid of two columns |
| `.page--form .form>.actions` | A sticky row of buttons on a phone |
| `.section .tile`, `.band--split .slips`, `.band--split .transfer` | Layout of the product page |
| `.holds .caption`, `.panel--gone strong` | A caption set in the display font |
| `.source-section`, `.toast--strip`, `.footer--full`, `.band--ink` over `:focus-visible` | A yellow focus ring on ink, written three times |

## States, for step 5

- **Hover:** button, name in a row, side list. None on a field, a radio tile, a question, a breadcrumb, a header item, a footer link.
- **Pressed:** no `:active` anywhere in the kit.
- **Focus:** one general rule, with the exceptions above.
- **Disabled:** button and field. Both repaint by hand; neither uses opacity.
- **Contrast measured:** soft on yellow 4.64, on concrete 5.65; ink on orange 5.1; red on paper 7.1. **The hairlines measure 1.64 on paper and 1.65 on ink.** They only divide, so no limit applies, but a rule must not become the edge of a control.

## 1. Candidates for roles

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

## 2. Files, by level

All 43 rows of the inventory have a level. One row, one pair of files. Step 2 may fold rows; this table does not.

| Level | Component | css | page | Classes of `kit.css` that move |
| --- | --- | --- | --- | --- |
| atoms | Button | `components/button.css` | `button.html` | `btn`, `btn--compact-phone`, `btn--danger`, `btn--danger-main`, `btn--fit-desktop`, `btn--inverse`, `btn--large`, `btn--main`, `btn--small`, `btn--snug-phone`, `btn--wide`, `btn--wide-phone` |
| atoms | Caption | `components/caption.css` | `caption.html` | `caption` |
| atoms | Disclosure | `components/disclosure.css` | `disclosure.html` | `disclosure`, `disclosure--column` |
| atoms | Field label | `components/label.css` | `label.html` | `label` |
| atoms | Field, many lines | `components/textarea.css` | `textarea.html` | `field--text`, `field--definition`, `field--code` |
| atoms | Field, one line | `components/field.css` | `field.html` | `field`, `field--error`, `field--number` |
| atoms | Hint | `components/hint.css` | `hint.html` | `hint`, `hint--error` |
| atoms | Link | `components/link.css` | `link.html` | `link` |
| atoms | Mark | `components/mark.css` | `mark.html` | `mark` element |
| atoms | Owner's mark | `components/owner-mark.css` | `owner-mark.html` | `.attribution::before`, `.list__owner::before` (drawn twice in pseudo-elements) |
| atoms | Radio | `components/radio.css` | `radio.html` | `choice__item`, `.choice input` |
| atoms | Select | `components/select.css` | `select.html` | `select.field` |
| atoms | Tape | `components/tape.css` | `tape.html` | `.state[data-kind=time]::before/::after`, `.list__state::after` (drawn twice in pseudo-elements) |
| atoms | Value | `components/value.css` | `value.html` | `value`, `value--absent`, `value--figure`, `skeleton` |
| atoms | Wordmark | `components/wordmark.css` | `wordmark.html` | `wordmark`, `header__mark` |
| molecules | Action row | `components/actions.css` | `actions.html` | `actions`, `actions__apart`, `actions__gap` |
| molecules | Attribution | `components/attribution.css` | `attribution.html` | `attribution`, `attribution--contact` |
| molecules | Banner | `components/banner.css` | `banner.html` | `banner`, `banner--blocked`, `banner--info`, `banner--large`, `banner--sheet`, `steps` |
| molecules | Breadcrumb | `components/breadcrumb.css` | `breadcrumb.html` | `crumb` |
| molecules | Comparison table | `components/compare.css` | `compare.html` | `compare` |
| molecules | Definition block | `components/definition.css` | `definition.html` | `definition`, `definition--before` |
| molecules | Empty list message | `components/empty.css` | `empty.html` | `empty`, `list__empty`, `list__ghost` |
| molecules | Field row | `components/field-row.css` | `field-row.html` | `field-row`, `choice`, `secret` |
| molecules | Key and value rows | `components/rows.css` | `rows.html` | `rows`, `row` |
| molecules | List head | `components/list-head.css` | `list-head.html` | `list-head`, `list-count` |
| molecules | List row | `components/list-row.css` | `list-row.html` | `list__name`, `list__state`, `list__owner`, `list__frag` |
| molecules | Page heading | `components/page-heading.css` | `page-heading.html` | `page-heading`, `lede` |
| molecules | Panel | `components/panel.css` | `panel.html` | `panel`, `panel--gone`, `panel--large`, `panel--paper` |
| molecules | Side list | `components/side-list.css` | `side-list.html` | `side-list`, `side-list__out` |
| molecules | Source line | `components/source-line.css` | `source-line.html` | `source-line`, `source-line--last` |
| molecules | State line | `components/state.css` | `state.html` | `state` |
| molecules | Toast | `components/toast.css` | `toast.html` | `toast`, `toast--strip`, `toast--target` |
| organisms | Dialog | `components/dialog.css` | `dialog.html` | `dialog`, `dialog__link` |
| organisms | Listing | `components/listing.css` | `listing.html` | `list` |
| organisms | Number card | `components/card.css` | `card.html` | `card`, `card__name`, `behind` |
| organisms | Source section | `components/source-section.css` | `source-section.html` | `source-section` |
| organisms | Analyst header | `components/header.css` | `header.html` | `header`, `header__account`, `header__menu`, `header__nav`, `header__search-route` |
| organisms | Footer | `components/footer.css` | `footer.html` | `footer`, `footer--app`, `footer--full`, `footer--minimal`, `footer__columns`, `footer__links` |
| organisms | Form | `components/form.css` | `form.html` | `form`, `form--line`, `form__body`, `form__grid`, `form__top`, `versions`, `page--form` |
| organisms | Public bar | `components/bar.css` | `bar.html` | `bar`, `bar__who` |
| organisms | System page | `components/system.css` | `system.html` | `system` |
| organisms | Page section | `components/section.css` | `section.html` | `section`, `band`, `band--concrete`, `band--ink`, `band--split`, `band--tape`, `page--bands`, `faq` |
| organisms | Document shell | `components/document.css` | `document.html` | `document`, `document__body`, `prose` |
| organisms | Settings shell | `components/settings.css` | `settings.html` | `settings` |

**Six drawings have no level in the inventory.** They already stand in the kit, so they need files. Levels by the rule of nesting, accepted by the owner:

| Level | Component | css | page | Classes of `kit.css` that move |
| --- | --- | --- | --- | --- |
| molecules | Connection | `components/connection.css` | `connection.html` | `connection`, `connection--lost`, `connection--plain`, `connection__value` |
| molecules | Transfer | `components/transfer.css` | `transfer.html` | `transfer`, `transfer--sheet`, `transfer__rows`, `transfer__way`, `transfer__words` |
| molecules | Slips | `components/slips.css` | `slips.html` | `slips` |
| molecules | Tiles | `components/tiles.css` | `tiles.html` | `tiles`, `tile`, `tile--ink`, `tile--quiet`, `tile__art`, `tile__link`, `tile__owner`, `tile__state`, `tile__words` |
| molecules | Kept and not kept | `components/holds.css` | `holds.html` | `holds` |
| organisms | Hero | `components/hero.css` | `hero.html` | `hero`, `hero__card`, `hero__claim`, `hero__strip`, `bob`, `bob__body`, `bob__light`, `bob__ring`, `bob__string` |

**Two one-off blocks turned out to stand on two screens,** counted in `wireframes/`:

| Block | Where | Proposal |
| --- | --- | --- |
| Seats used ("3 of 5 seats used") | 5.1 and 5.2, 5 pages | becomes a component, molecule |
| Plain list with bold openings (`tp-ul`) | 6.2 and 6.3, 5 lists on 3 pages | becomes a style of text in `base.css`, next to paragraphs |

**Still one-off,** each on one screen: members table and invitation row (5.1), sign-in gate (1.1), cookie notice (7.4), certification badges (6.2), plan price line (6.3), link box in the dialog (2.8), kept and not kept (6.5, already in the kit), steps of a test (inside Banner).

**To `base.css`:** reset, `body` and its state grounds, text elements, `::selection`, `:focus-visible`, `[hidden]`, `.muted`, `.page`, `.page--wide`, reduced motion.

**No tab bar:** Plumb has none, and the reader has no navigation by rule.

**Every class has a place.** The only hook without a component of its own is `faq`, which goes with Page section.

## 3. Pages of the foundations

| Page | What it shows |
| --- | --- |
| `color.html` | 11 colours, roles over them, pairs of contrast in both themes |
| `typography.html` | 2 fonts, the scale, weights 400 to 900, line heights, the query font |
| `geometry.html` | spaces, radii, heights of controls, gutter and widths of a page (760, 1200px), **shadows, borders and the focus ring** |
| `icons.html` | **Nothing to show.** No page holds an icon or a photo. The only `svg` is the plumb bob, and signs of the interface (plus, arrow of a select, tape, hatch) are drawn in CSS. Proposal: a page of drawn signs, named `signs.html`, in place of icons |

**Does not fit into the four:** motion. Three endless animations (skeleton, tape while loading, line while testing) and one transition of .2s. Proposal: a short block on `geometry.html` until stage 11.

## 4. What step 3 made of it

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
| `.bullets` | nothing, only grey lists | a style of text in `base.css` | Three grey pages need it. Accepted 2026-12-25 |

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
