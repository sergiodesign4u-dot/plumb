# Motion

Stage 11, begun 2026-12-28. This file is the author of the census, the moments and the reasons for the numbers. The values are in `design/system/tokens.css`. The page is `design/kit/motion.html`, built from here.

## Three jobs

A movement does one of three jobs, or it is not in the product.

- **Link.** Shows where a thing came from. It moves away from what opened it, a short way, once.
- **Status.** Shows that the work goes on. An even repeat, only while somebody waits.
- **Answer.** Shows that a control heard you. It is over before the finger leaves.

"It looks livelier" is not a job in the product. The one exception is the product page, see "Public pages". Everywhere, a number never counts up and a card never lifts under the pointer.

## Durations

| Token | Value | Job | Why this number |
| --- | --- | --- | --- |
| `--dur-fast` | 150ms | Answer | Slower than about 150ms stops reading as an answer. The product had 200ms here |
| `--dur-base` | 200ms | Link and end of a status, inside one component | The only duration the product already had, on 242 visible elements |
| `--dur-slow` | 300ms | Link, a large surface: the dialog and the source section | A large thing at 200ms reads as a blink. One and a half of the base |
| `--dur-wait` | 1.4s | Status, one turn of a repeat | The middle one of 1, 1.4 and 1.8s, which three drawings had each for itself. Owner, 2026-12-28 |

Three speeds are the ceiling. The turn of a repeat is not a speed: nobody waits for it to end. Another duration is a decision of the owner.

## Curves

| Token | Value | Where | Why |
| --- | --- | --- | --- |
| `--ease-standard` | cubic-bezier(.4,0,.2,1) | A change in place, and a repeat that goes there and back | Starts and stops softly |
| `--ease-enter` | cubic-bezier(0,0,.2,1) | Something appears | Starts at once and slows down, as a tape that is pulled out and stops. It never passes its place |
| `--ease-even` | linear | The line while a connection is tested | It runs one way without an end, so any other curve would show a jerk at each turn |

No spring and no bounce: beside "Source is down" they read as an alarm or as a joke. **No curve for leaving:** nothing in the product leaves by itself yet. It comes with a toast that goes away, and in the MVP none does.

## Distances

| Token | Value | Where |
| --- | --- | --- |
| `--move-sm` | 4px | Small things: menu, list of a select, toast, banner, answer of a question |
| `--move-md` | 12px | Large things: dialog, source section |

## Less motion

A person can ask their system for less motion. For some it is nausea or migraine, so it is a duty of the product and not a setting in it.

The block stands in `tokens.css` right under the tokens and gives them other values: the three speeds become 1ms, both distances 0, the turn of a repeat 0s. A component that reads the tokens obeys without a line of its own. A turn of 1ms would flicker; a turn of 0s stands still, which is why that one is different. **A state never disappears:** the thing still appears, only without the way there.

Here `@media` works with variables, and at stage 10 it did not. There the question itself held a variable. Here the question is plain and the variable is set inside it.

**There is no net under it, since step 5.** A rule in `base.css` used to stop everything on every page. It hid the very thing it guarded against: a component that does not read the tokens looked obedient. It is gone, and `design/_system.py` does its work: it stops the build when the block for less motion is gone or lacks a token, when another file gives a token of movement another value or asks about less motion itself, when a duration is written by hand, when something but the cheap properties moves, and when a page loads a script it should not. Decided at step 5, 2026-12-28; the first three were added by the fifth audit the same day, because the script was silent there.

**The showcase is not guarded.** `design/kit/_page.css` and the words of its pages may move things on purpose: they show the dear way beside the cheap one, and ten times slower.

### What the tokens do not reach

Read in a browser with less motion asked for: 52 coloured pages at 360 and 1280px in Chromium and at 390px in WebKit, and 70 pages of the showcase. **Nothing in the product is left out: 0 rows.** Two things obey in a way of their own.

| What | How it obeys |
| --- | --- |
| The three repeats: bars, scale, line of a test | A turn of 0s, so they stand still. The mark on the scale rests outside it |
| The show of the product page, which has seconds of its own | The script does nothing at all |

| Element | Normally | Less motion |
| --- | --- | --- |
| Button, Field, Select, Radio | 150ms | 1ms |
| Menu of the account, Disclosure, list of a select, Toast, Banner, number that has come | 200ms | 1ms |
| Dialog, Source section | 300ms | 1ms |
| Bars, scale, line of a test | 1.4s, a repeat | 0s, still |

Everything that appears still appears: no element stays hidden on any of these pages.

## Price of a frame

A browser draws a frame in up to three steps: it lays the page out, paints it, and puts the painted sheets together. `transform` and `opacity` need only the last one.

| What moves | Allowed | Why |
| --- | --- | --- |
| `transform`, `opacity` | Yes | Only the sheets move |
| `background-color`, `color` on a control | Yes, the owner, 2026-12-28 | One control is painted again, nothing is laid out |
| `width`, `height`, `top`, `left`, `margin`, `padding` | No | The page is laid out again on every frame |
| `box-shadow`, `filter`, `background-position` | No | Painted again on every frame |

Measured on 2026-12-28 in Chromium with the processor slowed 4 times, 2.5 seconds each.

| Movement | Before | Now | Paints before | Paints now |
| --- | --- | --- | --- | --- |
| Scale while a number loads | `background-position` | `transform` | 602 | 0 |
| Line while a connection is tested | `background-position` | `transform` | 602 | 0 |

The show of the product page costs more, 908 paints on a scroll through the page, and its longest frame took 17ms. It is one page, each part plays once, and only the plumb bob moves again. `will-change` stands nowhere.

## Moments

Taken from all 69 grey pages, `ia/docs/flows.md` and the states of all 54 components. Accepted by the owner, 2026-12-28.

| No | Moment | Job | Component | Level | Duration | Found in | Done |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | The dialog opens: send, delete | Link | Dialog | organism | slow | screens | Yes |
| 2 | The source section opens under the card | Link | Source section | organism | slow | screens | Yes |
| 3 | The menu of the account opens | Link | Analyst header | organism | base | states | Yes |
| 4 | A question or a column of the footer opens | Link | Disclosure | atom | base | states | Yes |
| 5 | The list of a select opens | Link | Select | atom | base | states | Yes |
| 6 | "Link copied" and "is saved" appear | Link | Toast | molecule | base | screens | Yes |
| 7 | The answer appears after Run or Test | Link | Banner | molecule | base | screens | Yes |
| 8 | A number is awaited: the bars | Status | Value | atom | wait | screens | Yes |
| 9 | A number is awaited: the tape | Status | Tape | atom | wait | screens | Yes |
| 10 | A connection is tested: the line | Status | Connection | molecule | wait | screens | Yes |
| 11 | The number has come | Status | Value | atom | base | screens | Yes |
| 12 | A control is pointed at | Answer | Button, Field, Select, Radio | atom | fast | states | Yes |
| 13 | A radio is chosen | Answer | Radio | atom | fast | states | Yes |

**No toast goes away by itself in the MVP.** The owner, 2026-12-29. Every toast stays until the next page, on every screen, with one exception: "You are offline" over a card goes when the connection is back.

**Moment 6, from where:** a plain `.toast` comes from below, in a dialog and in the place of a form that was sent. `toast--strip` under the header and `toast--card` over a card come from above.

## Screens

What moves on each of the 21 screens, for whoever builds the next one. The components bring it: a screen adds nothing and writes nothing. The numbers are those of the table of moments.

| Node | Screen | Moments | Look |
| --- | --- | --- | --- |
| 1.1 | Sign in | 7 when the provider is asked or refuses, 12. 6 for "You are signed out" | Colour |
| 2.1 | The number card | 6 when the connection goes, 12. While the number loads 8 and 9, then 11 | Colour |
| 2.7 | Where this number came from | 2, 12 | Colour |
| 2.8 | Send this number | 1, 6 after Copy link, 12 | Colour |
| 3.1 | Sources | 3, 6 after a deletion, 12 | Colour |
| 3.2 | Connect a source | 3, 5, 7, 10, 12, 13, and 1 for a deletion | Colour |
| 4.1 | Metric registry | 3, 6 after a save or a deletion, 12 | Colour |
| 4.4 | Define a metric | 3, 5, 6 when a save or a deletion did not happen, 7, 8, 10, 11, 12, and 1 for a deletion | Colour |
| 5.1 | Workspace and people | 3, 5, 12, and 1 for the question before a person is removed, 6 after an invitation, a removal or a new role | Colour |
| 5.2 | Plan and seats | 3, 12 | Colour |
| 6.1 | Product page | 4, 12 and the show, "Public pages" | Colour |
| 6.2 | Trust and security | 4, 12, 5 in the request for a document and 6 after it is sent | Colour |
| 6.3 | Pricing | 4, 12 | Colour |
| 6.4 | Documentation | 4, 12 | Colour |
| 6.5 | Privacy policy | 4, 12 | Colour |
| 6.6 | Terms of service | 4, 12 | Colour |
| 6.7 | Support and contact | 4, 6 after it is sent, 12 | Colour |
| 7.1 | 404 | 3 and 12 when signed in. Without an account nothing: it has links only | Colour |
| 7.2 | 500 | 12 | Colour |
| 7.3 | Maintenance | 12 | Colour |
| 7.4 | Cookie notice | 4, 12. The notice itself is there when the page opens | Colour |

**Moment 4 on a public page** is a question or a column of the full footer that a person opens on a phone. From `--bp-shell-wide` the script opens the columns, so there they are simply there. **The show does not spread by itself:** another public page gets it only when the owner says so.

## Components

Stage 11, steps 3 and 4. Every component of the inventory has a verdict, and the numbers add up. What each one does stands in the column "Movement" of `inventory.md` and on its page.

| Level | All | Move | Do not move in the product |
| --- | --- | --- | --- |
| atoms | 14 | 7: Button, Disclosure, Field, Radio, Select, Tape, Value | 7, and one of them has a part in the show: Owner's mark |
| molecules | 24 | 3: Banner, Connection, Toast | 21, and three of them have a part in the show: Slips, Tiles, Transfer |
| organisms | 16 | 3: Dialog, Source section, Analyst header | 13, and three of them have a part in the show: Hero, Page section, Number card |

**Why the rest stays still:** it has no state of its own, or its answer is an underline or a ring, which has to be there at once.

## States of a screen

Each state against the tone of its words. The words are from `voice/docs/microcopy.md` and none of them was changed.

| State | Its words | Duration | Curve | How far | From where | Agrees |
| --- | --- | --- | --- | --- | --- | --- |
| Loading, a card | "Querying Snowflake" | `--dur-wait`, a repeat | standard | The bars stay in place, the mark goes along the scale | Along the scale | Yes, after a repair: a yellow tape with a black part said an age that nobody knew yet |
| Loading, a test or a run | "Testing the connection" | `--dur-wait`, a repeat | even | Two dashes a turn | From the source to Plumb | Yes |
| Error | "Snowflake refused the sign-in." | `--dur-base` | enter | `--move-sm` | From above, from the drawing of the connection | Yes. No shake and no red, as the words give no alarm |
| Success | "Snowflake is connected." | `--dur-base` | enter | `--move-sm` | From above, the same as the error | Yes. The voice says the fact and does not celebrate |
| The number has come | The number itself | `--dur-base` | enter | 0 | In its own place | Yes. It never counts up |
| Empty, nothing returned, source is down, definition changed | "The query ran and returned nothing", "Source is down", "The definition changed after this link was made" | None | None | 0 | It is there when the page opens | Yes. A state that moves reads as an incident, principle 2 |

**Good and bad news move alike, on purpose.** Plumb never gives a verdict on a number, and a different movement for each would be one.

**`value--came` is set by the code of the product** when a number takes the place of the bars. A card that opens with its number does not wear it. In the prototype the pages are separate, so only the page after a run wears it, 4.4.

## Patterns

Three patterns, none moves: 3 = 0 + 3. The frame of a page, the heading with a way back and the page with a side list only place parts, and they are on the page from its first moment. The panel of a list and its detail does not exist: stage 10 decided against it.

## Between screens

**No movement between pages.** The owner, 2026-12-28. Every moment of the job "link" happens inside one page: 1 to 7 in the table of moments. No pair of pages in it needs a passage, and the dialog and the source section already say where they come from when they appear. The other way is one line in `base.css`, which passes every page into the next one, also where nothing is linked.

**Nothing moves when the layout changes at a point.** The owner, 2026-12-28. It changes while a person drags the edge of the window and does not read. No surface exists on a wide page only, so there is no exception.

## What does not move

Why each component stays still is in the column "Movement" of `inventory.md` and on its page. Three things there have no component of their own.

| What | Why |
| --- | --- |
| The ring of the keyboard focus, and the ring inside a pressed button or radio | It says where one is now. A ring that is late says it wrong |
| A control that becomes blocked | The words beside it say why |
| The ground of a card, concrete while the query runs and yellow when the number is there | One thing moves at a time, and the number is that thing |

## Public pages

**The product page has a show, and it is the only page that has one.** Asked for by the owner on 2026-12-28. A visitor there is not reading a number before a meeting, they are meeting Plumb for the first time, so a movement may also show the idea.

| What | How it moves | What it says |
| --- | --- | --- |
| Plumb bob | Comes down on its string, swings and stops upright. Swings again when the page is scrolled or a pointer goes past | The name of the product: a plumb line always finds the vertical |
| Tape on the card and on the tiles | Is pulled out from its left end. The owner's mark on a tile grows a little into its place | The age of a number is measured |
| Headings | Line by line from under their own edge. The lines break where the browser broke them, so nothing below jumps | Reading order |
| Card, tiles, texts, questions | Rise a little, once, when they are reached | Reading order |
| Two slips with two numbers | Are put down from two sides | Two people, two numbers |
| Rows and words | The rows stay, the arrow is drawn, the words cross over | We keep no copy of the rows |

- **GSAP 3.15.1,** with ScrollTrigger and SplitText, from our own folder `design/system/vendor/gsap/`. No address of a visitor goes to a third party. 50 KB compressed
- **The script is `design/system/scripts/public-motion.js`,** and its own numbers stand in one line at its top. They are seconds of the show and never go into the product
- **The card a reader opens by a link never loads it.** `_system.py` stops when another page does. Another public page is a decision of the owner
- **The first screen waits for its entrance** from the first paint, `public-motion-first.js`, and shows itself after 2 seconds whatever happens. Shown once, it is not taken away again when GSAP comes later
- **Without the script the page is whole.** Less motion asked for: the script does nothing. A part that waits below comes in by scrolling, by the keyboard and for printing. The browser itself says when a part is reached, so a turned tablet or a folded panel leaves nothing empty
- **The number stays a number:** it never counts up, on this page too

## References

**None, on purpose and with the reason.** The owner agreed on 2026-12-28.

| Source | What happened |
| --- | --- |
| MotionSites, words about the character of a movement | The free limit was used up, 3 prompts of 3 |
| `githubstatus.com`, the leader of our benchmark, opened 2026-12-28 | Its menu of updates opens with no movement at all, so there was nothing to take |

The character comes from `voice/docs/voice.md` instead: say what is known, calmly, and give no verdict. In movement that is short, small, without a bounce, and the same for good and bad news.

## Census

Read on 2026-12-28 before any change, twice: from the css, and from a browser on all 52 coloured pages at 360 and 1280px. Both widths gave the same numbers.

| What moved | Property | Duration | Curve | Visible elements |
| --- | --- | --- | --- | --- |
| Button | background, color | .2s | ease | 131 |
| Field and select | background-color | .2s | ease | 93 |
| Radio | background-color | .2s | ease | 18 |
| Line while a connection is tested | background-position | 1s, endless | linear | 2 |
| Bars in place of a number | opacity | 1.4s, endless | ease-in-out | 2 |
| Tape while a number loads | background-position | 1.8s, endless | cubic-bezier(.65,0,.35,1) | 1 |

- **4 durations and 4 curves,** each written by hand in its component
- **`transition: all`:** none. **Movement in the file of a screen:** none
- **Properties that make the browser lay the page out again:** none. Two repeats moved a background, which is painted again on every frame. Since step 4 they move by `transform`
- **With less motion asked for:** everything stopped, and only because of the one rule that stood in `base.css` then. Without that rule nothing obeyed. Today the tokens do it, "Less motion"
