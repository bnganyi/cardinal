# Cardinal website: Round 3 study

An internal, clickable design study. **Not a website.** Nothing is deployed, indexed, tracked or connected to any service. Product scope sentences come from the approved copy baseline (`docs/proposed/CRD-WEB-002`); every name, amount and customer in the examples is invented and labelled as simulated.

Round 3 answers handoff 19 (`docs/handoffs/20261217/Cardinal_Handoff_To_Design_Website_Round_3.md`). Round 2 stays unchanged in [`../round-2/`](../round-2/README.md) as the reviewed record.

## The question this round answers

"How would you prevent this becoming just a beautifully formatted corporate brochure?" The answer is in the response handoff, section 1. In one line: each product page states **one rule a visitor can check** (a plain sentence, not a promise), and the page offers **one hands-on example** under the capability it supports. The working example is on **Trade**: a visitor tries to sell stock that is already committed to another customer, and the page refuses with the reason. The example is closed by default, so the page is complete without it.

## Open it

Open `index.html` in any browser. It is one self-contained file (about 200 KB) and makes no network request. Addresses (after the file name): `#home`, `#people`, `#accord`, `#connect`, `#trade`, `#procurement`, `#contact`, `#contact-people`, `#contact-accord`, `#contact-connect`, `#contact-trade`, `#contact-procurement`, `#privacy`.

## What is on each page

- **Home:** the tagline, the opening, five products as peers (one link each, underlined, with an arrow), About Cardinal, Talk to Cardinal.
- **Each product page:** icon and title, category, headline, lead sentence, **"Ask about X"** directly after the lead, three facts (who it is for, status "In development", **a rule you can check**), the capability groups, direction blocks tagged "Direction" where they are not first delivery, one closing link, and links to the other four products.
- **Trade (working example):** under the stock capability, "Try to sell stock that is already promised". Three boards: Stock, Delivery, Money. Three actions: counter sale, delivery, payment. Refusals explain themselves. "Start again" resets it. It is simulated and says so.
- **Accord:** the earlier static example, "See how a contribution is recorded" (simulated; treasurer and member views).
- **Contact:** topic select (General, People, Accord, Connect, Trade, Procurement), preselected from the page you came from. Simulated only; nothing is sent.

## Study controls (the dark pill, bottom left)

- **Layout:** Desktop, or **Phone, 390 px** (a frame, for looking at a phone layout on a desktop).
- **Review notes ("Claims and evidence"):** outlines every claim on the page, coloured by its weakest status, and shows the evidence plan for the product. Statuses: **A** approved requirement, **S** simulated, **D** direction, **U** needs evidence, **P** placeholder.
- **Examples:** closed (default) or open, for Accord and Trade.
- **Rule line:** shown (default) or hidden, to compare.
- **Contact outcome:** Succeeds, Fails, Delivery uncertain.
- **Participant view:** hides every control; Escape brings them back.

## Folders

- `index.html`: the study (generated).
- `source/page.html` and `source/build.py`: editable source and build (`python3 source/build.py`; needs the v1.0 brand library and the font files).
- `tests/run-tests.js`: 84 lab checks (Playwright and axe-core); `tests/results.md` is its output. `tests/make-screenshots.js` regenerates `screenshots/`.
- `screenshots/`: desktop, phone (390) and 320 px pictures.
- `comprehension-test.md`: the script for sessions with people, for when the founder schedules them.

## What the checks do and do not show

The 84 checks run in headless Chromium on this one file. They cover reflow from 320 to 1440 px, 200% text, axe-core on every route and state, keyboard use of the whole Trade example and the form, the form states, the Trade rules (including a 400-action random run of the stock invariants), the claims register, identity fidelity and content hygiene. **No person has used this study**, no screen reader or other assistive technology has been tried, and no real phone or other browser has been used. Testing with people is deferred by the founder.
