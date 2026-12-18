# ACCEPTANCE

How to accept the website design. Three layers, kept apart so nobody mistakes one for another:

1. **Lab checks (done, repeatable):** automated, headless Chromium, software-rendered. Run by `tests/`. Results below and in `checks.md`, `phone-headings.json`, `fuzz.json`, `perf-contrast.json`.
2. **Design review (to do, by a person):** judging look, motion, copy and the way the pages feel. Needs the founder or Strategy.
3. **Device and assistive-technology testing (to do, **no tester named**):** the checklist in DESIGN_SPEC §8.

Nothing in layer 1 replaces layers 2 and 3.

## 1. Lab results (reference build)

Run from the scratchpad harness (see the header of `tests/lib.js`): `check.js`, `phone-headings.js`, `fuzz.js`, `perf-contrast.js`, `make-evidence.js`.

| Area | What is checked | Result |
|---|---|---|
| **Approved-copy fidelity** | Every visible text node on every route (Home, five products, Contact in every form state, Privacy, 404) at desktop and phone is either in the corpus built from `CRD-WEB-002` v0.5 (bracketed editorial lines excluded) or in the declared list `source/proto.json` | pass: 9 routes × desktop and phone (18) plus 6 form states = 24 checks |
| **Required copy present** | All approved headings, leads, capability items, closing lines and calls to action appear on their pages | pass (14 checks) |
| **Accessibility (axe-core)** | zero violations on all 9 routes at 1440 and 390 (18), plus the 6 form states (24 checks) | pass |
| **Reflow** | no horizontal scroll on all 9 routes at 320, 390 and 1440, and at 1920 and 2560 on Home, Accord and Contact (33 checks) | pass |
| **200% text** | no horizontal scroll with root text at 200% on every route at 390 and 320 | pass (18 checks). *This found two real faults, now fixed:* the five-name selector on Home did not wrap and ran off the right edge of a 320 px screen at 200% text, and long words/buttons did not break. |
| **Reduced motion** | no running animations; every product card carries its own image; a product page opens at once | pass |
| **Keyboard** | skip link first; header, selector, cards, form reachable and operable; the form can be completed and submitted by keyboard alone; focus lands on the new page heading after every route change | pass |
| **Form** | preselected visible topic; error summary focused; inline errors beside empty fields only; valid entries kept; bad email message; duplicate submit blocked; one simulated record after a double click; confirmed (product and general), not sent, uncertain, offline; uncertain then retry gives a single record | pass |
| **Metadata** | unique title per route; description present; `noindex`; canonical placeholder; no analytics/third-party/network references | pass |
| **Opening** | nothing inert at 250 ms; Explore products works at ~300 ms; header navigation by keyboard works at ~300 ms; Contact works at ~300 ms | pass |
| **Founder’s journeys** | Home → list → Procurement → page → Ask → error → recover → confirmed → back to product → Back to Home on the same product (and again for Accord) | pass |
| **Phone headings (3a)** | for every product × 320/390 px × 100%/200% text × (selector tap, direct jump, Back from the product page): heading whole, below the sticky plate and the selector bar | **60 of 60 cases**; the smallest gap between the heading and the bottom of the sticky plate is 22 px (`phone-headings.json`) |
| **Fuzz (3d)** | 14 sessions × up to 60 randomised actions = **800 actions** (selector, list, card names, header, footer, Ask buttons, Back/Forward, hash changes, scrolling; at random intervals so many land inside transitions; desktop, phone, desktop with reduced motion). After each session: no overlay or flying tile left, not busy, exactly one visible view that matches the route and the address, the page scrolls, no script error | **0 of 14 sessions ended in a broken state** (`fuzz.json`; seeded, repeatable) |
| **Contrast** | measured text contrast over the actual pixels (text hidden, background sampled behind it, worst 5%) on every route at 390, 1440, 1920, 2560 | **1,430 samples, 0 below threshold** (32 spots covering every route, at 390, 1440, 1920 and 2560 px). Lowest ratio for normal-size text 8.04:1 (needs 4.5); for large text 4.73:1 (needs 3). Text scrolled under the fixed header is excluded (it is covered, not read) |
| **Long tasks** | startup long tasks at 1× and 4× CPU slowdown | at 1×: no long task; at 4×: one task of 98 ms, none over 100 ms (**borderline**; the detector was proved with a deliberate 130 ms busy loop). First hero image ready in 118 ms (1×) / 503 ms (4×), from a local file |
| **Size** | one reference file | 2,839 KB, of which plates are 2,514 KB (base64). Production budget is in DESIGN_SPEC §7 |

### What the phone-headings result means (the founder’s “heading behind the image” question)

The 390 px screenshot in the Round 3 comparison was taken **mid-scroll** by the evidence script (it scrolled to an arbitrary offset and captured). It was not a settled view. But the underlying design could have produced the same overlap during a *manual* scroll, because the plate was sticky over the card text and the selector sat over the bottom of the plate. That is now structural: on a phone the plate is a fixed-height view, the selector is its own bar below it, and each card starts below both. Measured result: **the heading is whole, not clipped, and sits 22–78 px below the plate in all 60 settled cases** (including after Back and at 200% text). While a visitor is *actively scrolling*, a heading naturally passes under the sticky plate; that is how any sticky element behaves and is not counted as a fault.

### Two faults the evidence exposed (both fixed, both now tested)

- **Selector off-screen at 200% text on 320 px:** items four and five were beyond the right edge. A coordinate-tap test (below) could not reach them. Fixed by making the stage grid track shrinkable.
- **Procurement symbol white on its page:** a duplicated SVG mask id (see README, item 9). A new check fails on any duplicate id and checks the tile’s glyph.
- **Method note:** on a phone-emulated page Playwright’s own `click()`/`tap()` sometimes scrolls the page first (it judges the element outside the viewport), which made a correct Back restore look broken. The app was not at fault: tests that must not disturb scroll now tap at the element’s coordinates (`L.tap`). Worth knowing for Code’s own end-to-end tests.

## 2. Design review (for a person)

| # | Question | Where to look | Who |
|---|---|---|---|
| D1 | Does the opening feel confident and calm, and is four seconds the right length? | `#/` on a real screen; the desktop recording | Founder |
| D2 | Is the first scroll (the “Our products” band rising over the held hero) the right moment? | `#/` | Founder |
| D3 | Do the five product pages feel equal, and is the Accord-model template right? | `#/products/…` all five | Founder + Strategy |
| D4 | Do the rendered plates carry enough meaning until photography arrives? | all plates; wide sheets in `evidence/sheets` | Founder |
| D5 | Is the form wording kind and clear in every state? | `#/contact` with `?sim=fail`, `?sim=uncertain` | Strategy |
| D6 | Are the declared prototype texts (OPEN_DECISIONS §B) acceptable? | `?review=1` outlines them | Strategy |
| D7 | Is Privacy’s layout right for the text it will hold? | `#/privacy` | Strategy + legal |

## 3. Device and assistive-technology testing (for a person)

See DESIGN_SPEC §8 for the founder’s journey, the device list and what to record. **No tester is named.** Until one is, the following are *unverified*: frame rate and smoothness of every transition on a phone; Safari and Firefox; VoiceOver and NVDA behaviour; text size set in the operating system; real keyboards covering the form on phones; slow networks.

## 4. Acceptance criteria that cannot be met as written

`CRD-WEB-001` AC02, AC04, AC09, AC10 and AC11 refer to demonstrations that the founder set aside. They are listed in OPEN_DECISIONS #1 for Strategy to retire, rewrite or defer. They are **not** failures of the design.

## 5. How to re-run

```bash
cd <scratchpad>/webtest   # a folder with playwright and axe-core installed
export NODE_PATH=$(npm root -g):$PWD/node_modules
node <repo>/website/design/site/tests/check.js            # whole-site lab checks  -> checks.md / checks.json
node <repo>/website/design/site/tests/phone-headings.js   # 60 settled phone cases -> phone-headings.json
node <repo>/website/design/site/tests/fuzz.js             # 800 random actions     -> fuzz.json
node <repo>/website/design/site/tests/perf-contrast.js    # long tasks + contrast  -> perf-contrast.json
node <repo>/website/design/site/tests/make-evidence.js <raw-dir> && python3 <repo>/website/design/site/tests/convert_evidence.py <raw-dir> <repo>/website/design/site/evidence
python3 <repo>/website/design/site/source/build.py        # rebuild index.html from source (add --bake to re-render plates)
```
