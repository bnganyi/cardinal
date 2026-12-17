# Cardinal website: Round 3 study

An internal, clickable design study. **Not a website.** Nothing is deployed, indexed, tracked or connected to any service. Every name, amount and customer in the examples is invented and labelled as simulated.

Round 3 answers handoff 19. It was corrected after Strategy's copy review (handoff 21): **the default view now carries the approved baseline wording (CRD-WEB-002 v0.4) and nothing else of substance; everything I proposed sits behind a switch.** Round 2 stays unchanged in [`../round-2/`](../round-2/README.md) as the reviewed record.

## Two views

| View | How to open | What you see |
|---|---|---|
| **Baseline (default)** | Open `index.html` | The approved wording (CRD-WEB-002 v0.5). Optional examples are closed. No audience lines, no rule lines, no product status, no rollout wording. |
| **Proposals shown** | Open `index.html?view=proposals`, or **Study controls > Proposals > Shown** | The same pages plus the remaining proposals (the optional Accord illustration, the Trade example's price, the enquiry extras), each with a purple "Proposed" label and a purple edge. |

The comparison of both views with the baseline is in [`baseline-comparison.md`](baseline-comparison.md): what is word for word, what is altered, what is added, and every dynamic state, each with its reason and decision status.

## The question this round answers

"How would you prevent this becoming just a beautifully formatted corporate brochure?" The answer is in the response handoff. In one line: the page offers one hands-on example under the capability it supports, closed by default; Trade has a working one (12 units, eight committed, deliver five). The audience and rule rows I first proposed are dropped from the page (handoff 23) and archived in the review notes: the interaction, not a slogan, demonstrates the point.

## Open it

Open `index.html` in any browser. It is one self-contained file (about 207 KB) and makes no network request. Addresses (after the file name): `#home`, `#people`, `#accord`, `#connect`, `#trade`, `#procurement`, `#contact`, `#contact-people`, `#contact-accord`, `#contact-connect`, `#contact-trade`, `#contact-procurement`, `#privacy`.

## What is on each page (baseline view)

- **Home:** tagline, opening, five products as peers (one link each, underlined, with an arrow), About Cardinal, Talk to Cardinal.
- **Each product page:** icon and title, category, headline, lead, **Ask about X**, the capability groups (titles with their full stops, as in the baseline), the customer-need sections on Accord and Connect (chamas and investment groups; credit unions and microfinance institutions; M-Pesa collections; payments across business applications), the closing sentence with an inline link, links to the other four products. **No product status anywhere.**
- **Accord:** the optional disclosure "See how a contribution is recorded" shows the approved sentence word for word. The before / after illustration is a proposal.
- **Trade:** the optional proof (12 units, eight committed; try the counter, deliver five, record a payment). The simulation's labels and messages are drafted for the study and listed in the comparison.
- **Contact:** the approved fields and states. Extras (form hint, offline detail, the safe-retry promise, receipt extensions) are proposals.

## Study controls (the dark pill, bottom left)

- **Layout:** Desktop, or **Phone, 390 px**.
- **Review notes ("Claims and evidence"):** outlines every claim, says whether it is baseline copy, a proposal, an internal note or an archived alternative (the audience and rule rows), and gives the source, what is still needed and a fallback. Internal notes (ribbons, footer placeholder) show only here.
- **Examples:** closed (default) or open.
- **Proposals:** hidden (baseline, default) or shown.
- **Contact outcome:** Succeeds, Fails, Delivery uncertain.
- **Participant view:** hides every control; Escape brings them back.

## Folders

- `index.html`: the study (generated).
- `source/page.html` and `source/build.py`: editable source and build (`python3 source/build.py`; needs the v1.0 brand library and the font files).
- `tests/run-tests.js`: 98 lab checks (Playwright and axe-core); `tests/results.md` is its output. It also runs the comparison below and fails if any visitor-facing line is neither approved copy nor a declared addition.
- `tests/make-comparison.js`: builds `baseline-comparison.md` from CRD-WEB-002 and the built page. The declared additions and their reasons are in this file.
- `tests/make-screenshots.js`: regenerates `screenshots/` (`base-` pictures are the baseline view, `prop-` pictures show proposals).
- `comprehension-test.md`: the script for sessions with people, for when the founder schedules them.

## What the checks do and do not show

The checks run in headless Chromium on this one file, in both views. They cover reflow from 320 to 1440 px, 200% text, axe-core on every route and state, keyboard use of the Trade example and the form, the form states, the Trade rules (including a 400-action random run of the stock invariants), the claims register, identity fidelity, content hygiene, the comparison with the baseline, and the absence of any product status. **No person has used this study**, no screen reader or other assistive technology has been tried, and no real phone or other browser has been used. Testing with people is deferred by the founder.
