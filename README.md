# Plumb

**Live: https://sergiodesign4u-dot.github.io/plumb/**

- Foundation Research: https://sergiodesign4u-dot.github.io/plumb/research/research.html
- Personas: https://sergiodesign4u-dot.github.io/plumb/research/personas.html
- JTBD: https://sergiodesign4u-dot.github.io/plumb/research/jtbd.html
- CJM As-Is: https://sergiodesign4u-dot.github.io/plumb/research/cjm-as-is.html
- CJM To-Be: https://sergiodesign4u-dot.github.io/plumb/research/cjm-to-be.html
- Interview kit: https://sergiodesign4u-dot.github.io/plumb/research/interview.html
- IA Flows: https://sergiodesign4u-dot.github.io/plumb/ia/flows.html
- IA Concept map: https://sergiodesign4u-dot.github.io/plumb/ia/concept-map.html
- IA Sitemap (node tree): https://sergiodesign4u-dot.github.io/plumb/ia/sitemap.html
- IA Structure (node hub, block bank, audit): https://sergiodesign4u-dot.github.io/plumb/ia/structure.html
- Wireframes (all screens, coverage, state matrix): https://sergiodesign4u-dot.github.io/plumb/wireframes/overview.html
- Voice (principles, vocabulary, every string): https://sergiodesign4u-dot.github.io/plumb/voice/voice.html
- UI + Visual (screens in colour, coverage): https://sergiodesign4u-dot.github.io/plumb/design/overview.html
- Tokens + Components (the system): https://sergiodesign4u-dot.github.io/plumb/design/kit/overview.html
- Design System (guide: why, how to use, how to grow): https://sergiodesign4u-dot.github.io/plumb/design/kit/why.html
- Responsive (points, thresholds, every screen at every width): https://sergiodesign4u-dot.github.io/plumb/design/kit/responsive.html
- Animation (tokens of movement, moments, live samples): https://sergiodesign4u-dot.github.io/plumb/design/kit/motion.html
- Concept (the visual language, live states, palette): https://sergiodesign4u-dot.github.io/plumb/design/concept/concept.html

Metric trust tool for B2B teams. One place holds the canonical definition of every metric, and the provenance, freshness and breakage of a number are shown right where the number is read.

This repository holds the whole design pipeline for the product, not just the research phase: every stage adds its documents and its own page you can open in a browser.

**Where things live**

- `CLAUDE.md` - project rules, brief and boundary. Loaded in every session.
- `docs/decisions.md` - decision log. What was done, why, what was rejected and on what grounds.
- `ia/docs/pages/_template.md` - the empty form for a new node of the IA.
- `design/_panel.js`, `design/kit/_theme.js` - run before the first paint: the panel is open or folded, the showcase is light or dark. Not a part of the product. What a product page does by itself is `design/_ctx.js`.
- `AGENTS.md` - entry point for the external read-only auditor.
- `_nav.js` - the single navigation registry of the project. Every page renders its sidebar from it.
- `_nav.css` - the look of that sidebar, in one place.
- `research/_page.css` - the shared look of the six research pages, extracted at stage 02 so that they do not carry several editions of the same stylesheet.
- `research/` - everything we know about the market and the people. Shared by stages 01, 02 and CJM.
- `research/_interview.py` - builds the interview kit: its page and, in `research/interview/`, the cards for a participant. Run it after a change of the card.
- `.nojekyll` - required. GitHub Pages runs Jekyll by default and Jekyll skips paths starting with an underscore, which is where the whole navigation lives.

## People

Index only. The conclusions live in the files and on the pages, and a second edition of the same text would diverge from the first.

- `research/docs/personas.md` - the Observations inventory of what the research says about people and what it does not, two behavioural personas with a source on every line, the primary mark and what it does, and fourteen holes each with an addressee.
- `research/docs/jtbd.md` - one main job and five related in "when / I want / so that" form, emotional and social jobs, the matrix of jobs against personas and functions, the MVP core, the orphan cross-check, and the two-instrument critique with its residual risks.
- Pages: [Personas](https://sergiodesign4u-dot.github.io/plumb/research/personas.html) and [JTBD](https://sergiodesign4u-dot.github.io/plumb/research/jtbd.html).

`personas.md` has one writer after stage 02: the CJM step that mines real feedback. Every other stage reads it and returns a contradiction as a finding rather than editing it or re-describing the persona somewhere else.

## Wireframes

The grey clickable prototype, and the last stop before the product has a visual language. **Open [All screens](https://sergiodesign4u-dot.github.io/plumb/wireframes/overview.html)**: it carries the entries by flow, the coverage map of every screen, the state matrix and the contract.

- `wireframes/<screen>.html` is the ordinary condition of a screen, `wireframes/<screen>-<state>.html` is one state. **Every state is its own page**, so the prototype navigates between them.
- `wireframes/docs/screens.md` is the state matrix and the top line records the reference screen and the first flow. `conventions.md` is the contract, `critique.md` is the log of the critique.
- `wireframes/_wf.css` is the single source of appearance and it stays grey. `wireframes/_nav.js` is the registry of screens and the global components.
- **Frozen since stage 05 closed.** Voice was the last stage to edit it; the owner opened it on 2026-12-24 for the repair round after the audit and twice on 2026-12-26, for its notes and for the texts of its documents. Concept and UI colour COPIES of these screens in `design/`, and stage 12 rolled out the rest of the product from the same structure. It opened the folder for the new states, and so did the repairs after the eighth audit; it is frozen again.

## Voice

How Plumb speaks. **Open [Voice](https://sergiodesign4u-dot.github.io/plumb/voice/voice.html)**: principles, vocabulary, what is never written, and every string before and after.

- `voice/docs/voice.md` holds the rules, `voice/docs/microcopy.md` owns every interface string, `voice/docs/critique.md` is the log of the critique. SEO strings stay in `ia/docs/pages/`.
- `voice/screens/` holds the before and after shots.
- `voice/build.py` builds the page from the three files: `python3 voice/build.py`. Do not edit `voice.html` by hand.

## Status

| Stage | Status |
| --- | --- |
| Foundation Research | Done. Fifteen competitors, benchmark on trust at the point of reading, canvas, funnel, chosen pattern, critique in two instruments, page published |
| User Research (Personas + JTBD) | Done. Two behavioural personas with the reader as primary, one main job and five related, matrix, MVP core of two jobs, critique in two instruments, both pages published |
| CJM (As-Is + To-Be) | Done. Seven As-Is phases with four evidenced barriers and no measured emotion, nine mined sources, four growth zones, six traced To-Be steps, eleven backlog items with one orphan cut, two critiques in two instruments, both pages published |
| Information Architecture (Base + Detail) | Done. Base: entity inventory, thirteen screens in five clusters by intent, navigation with the main job at zero taps, four flows, traceability matrix, two critiques. Detail: 42 nodes with 32 MVP, a block bank built by page type from live competitor pages plus craft references, eighteen specified node pages with SEO decided ahead of drawing, audit in two instruments over both axes plus a second pass, four scope labels changed by it, and a third pass on 2026-08-18 that ran the stage contract as a checklist and rebuilt the three renders the closing step had left on pre-audit counts, four pages published |
| Wireframes | Done. A grey clickable prototype of the whole product: 21 screens on 69 pages after the repair round of 2026-12-24, every state its own page, the card as the reference screen and flow 1 assembled end to end. Styles consolidated into one stylesheet with six collisions caught, critique in five instruments with 30 findings repaired, and every page measured at 360 |
| Voice | Done. An own voice from scratch: four principles, tone by phase, one word per thing, microcopy rules. Text of all 21 screens on 53 pages rewritten, every string with its was and became, SEO strings synced back to the IA, critique in two instruments with a second pass, page published. Not tested on a real reader |
| Concept | Done. The visual language is a measuring tape that shows the age of a number, proved on the card family and the registry: 27 pages in colour with no structural difference from the wireframes, critique in two instruments, page published. Not tested on a real reader |
| UI + Visual | Done. Ready: the language, a kit of components that stage 08 turned into the system, and a sample of 9 screens of 21 in colour, 48 pages with their states on the day the stage closed, 2026-12-24: the card, its source section, the send dialog, the registry, the product page, connecting a source, defining a metric, the privacy policy and the 404. Not tested on a real reader or a real iPhone |
| Tokens + Components | Done. Two levels of tokens, 100 raw values and 50 roles of colour in two themes; 54 components, each with its file, page and states; the coloured pages stand on the system. What is still missing is in `design/kit/docs/backlog.md`. The dark theme stays in the system and is not in the MVP. Audit: `design/kit/audit.html`. Not tested on a real iPhone or with a screen reader |
| Design System | Done. The system has a guide, `design/kit/why.html`, three patterns with their pages, eleven rules of use and one rule for additions. The People screen was built from the system alone and showed 12 gaps: all are closed since. Audit in three instruments with a second pass: `design/kit/pixel-proof.html`. Not tested on a real iPhone or with a screen reader |
| Responsive | Done. One layout with two points of the window, 360 and 700px in `rem`, and seven thresholds of containers, in place of ten widths. A decision on all 21 screens, behaviour at width for all 54 components, text sizes that grow with the text of the browser, a header that stays. Read at 55 widths from 320 to 1600px and at browser text of 200%: `design/kit/pixel-proof.html`, "Stage 10". Codex could not take part, its limit was used up; another independent reviewer stood in. Not tested on a real iPhone or with a screen reader |
| Animation | Done. Three speeds, three curves and two distances with names, 13 moments with one of three jobs each, a verdict on movement for all 54 components, and less motion by the tokens alone: `design/kit/motion.html`. The product page has a show of its own with GSAP |
| Rollout | Done. All 21 screens are in colour, 113 pages with their states when the stage closed, 116 after the audits of 2026-12-30, in nine batches accepted by the owner. No state is left without a page. The third census read every control of the product; four readings of the whole and seven repairs: `design/kit/pixel-proof.html`, "Stage 12". Not tested on a real iPhone, with a screen reader or on a real reader |
| Handoff | Not started |

**Where we are, 2026-12-30.** Twelve stages of thirteen are closed, 01 to 12. All 21 screens are in colour, 116 pages with their states. **Next is stage 13, Handoff.** Its rows wait in `design/kit/docs/backlog.md`, "Stage 13".

- **The interviews were not held.** The owner cannot hold them and opened stage 12 without them, 2026-12-29. So nobody outside the project has read the card, and the riskiest assumption is untested. The script and the cards stay ready in `research/interview.html`; they come before the release, and before a first talk its section "Before the first talk" applies.
- **The log of stage 12:** batches, additions and why nobody saw them earlier are in `design/kit/docs/rollout.md`. `wireframes/` is frozen again. The accepted plan: [docs/plan-stage-12.html](docs/plan-stage-12.html), the closing check: [docs/audit-stage-12.html](docs/audit-stage-12.html), both in Russian.
- **"ПОТІМ" in the sitemap** speaks of the release of the product and not of a stage of design, so those screens are in colour too. Confirmed by the owner, 2026-12-29.
- **Audits, all in Russian, all repaired:** [01 to 05](docs/audit-2026-12-24.html), [01 to 07](docs/audit-2026-12-24-full.html), [first full](docs/audit-2026-12-26-full.html), [second](docs/audit-2026-12-26-second.html), [third](docs/audit-2026-12-27.html), [fourth](docs/audit-2026-12-28.html), [fifth](docs/audit-2026-12-28-second.html), which read stage 11 and the interview kit, [sixth](docs/audit-2026-12-29.html), which read the script of the interviews line by line, [seventh](docs/audit-2026-12-29-second.html), which added scripts that count the rules of use. **The eighth,** [before stage 13](docs/audit-2026-12-30.html), found 43 things. The owner accepted every recommendation, and 39 are repaired; the help link and three more wait in the backlog, "Stage 13". **The ninth,** [the same day](docs/audit-2026-12-30-second.html), read the paths beside those repairs and found 40 more. Again every recommendation was accepted; 39 are repaired and one waits for stage 13.
- **Waiting for the owner:** the price of a seat and four choices about changing seats, laid out in [docs/analysis-update-seats.html](docs/analysis-update-seats.html), in Russian, before a first paying team; what a free reader sees when the source's own permissions restrict the number (question 7 in `research/docs/research.md`). Not urgent: every card of the MVP is readable.
- **Open in the look:** whether readers see age in the tape and whether the orange reads as an error: nobody has been asked. Seen in Safari of the iPhone simulator, not on a real iPhone or with a screen reader. The product was tried in Firefox by a script, 2026-12-29.
- **Open in the product:** nobody has read the words or tested the riskiest assumption (question 4); the privacy page promises no cookie for a person who opens a card and does not describe the cookies of the site.
- **Hypotheses to set again:** targets for Retention and Referral in `research/docs/aarrr.md`, which now count opens because readers are not identified; the threshold for "Later than expected", twice the expected interval.

## Concept

The visual language. **Open [Concept](https://sergiodesign4u-dot.github.io/plumb/design/concept/concept.html).**

- `design/system/` is the only place where visual values and component classes live: `tokens.css`, `base.css`, a file for each component and, in `patterns/`, for each pattern. `design/kit/overview.html` shows them all and is built by `python3 design/_system.py`. `DESIGN.md` records their roles and origins.
- `design/*.html` are colour copies of all 21 screens with their states, listed in `design/overview.html`. `python3 design/_build.py` builds them from `wireframes/`; do not edit them by hand.
- `design/concept/docs/` holds the attributes, the references and the critique. `python3 design/_stand.py` builds the Concept page.

## Licence

© 2026 Serhii Shevchenko. All rights reserved. You are welcome to read this repository, run it on your
computer and quote it with a link. Any other use needs my written permission: see [`LICENSE`](LICENSE).
Parts that belong to other people are listed in [`THIRD-PARTY-NOTICES.txt`](THIRD-PARTY-NOTICES.txt).
