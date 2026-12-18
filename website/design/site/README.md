# Cardinal website: complete site study (internal)

Design authority: Claude Design. Built on the founder-selected **Creative Round 3** (the refined original B), which is unchanged in `../creative-round-3/`. This is the complete website *design* with a working reference build and a specification for Code. **It is not deployed, indexed or connected to anything.** No form data leaves the page.

## What is here

| Path | What |
|---|---|
| `index.html` | The reference build: one self-contained file (2.8 MB, everything embedded, no network). Open it in a browser. |
| `spec/` | The specification for Code: `ROUTES.md`, `PRODUCT_TEMPLATE.md`, `FORM_CONTRACT.md`, `DESIGN_SPEC.md`, `ACCEPTANCE.md`, `OPEN_DECISIONS.md` |
| `source/` | `build.py` (builds `index.html`), `parse_copy.py` (reads `CRD-WEB-002` into `content.json` verbatim), `page.html`, `styles.css`, `app.js`, plate scenes (`img/`), `slots.json`, `bake.js`, `baked/plates.json`, `proto.json` (the declared non-approved text) |
| `tests/` | `check.js` (whole-site lab checks), `phone-headings.js`, `fuzz.js`, `perf-contrast.js`, `make-evidence.js`, `convert_evidence.py`, `lib.js` |
| `checks.md`, `checks.json`, `phone-headings.json`, `fuzz.json`, `perf-contrast.json` | Results of the last run |
| `evidence/` | `screens/` (every screenshot, JPEG), `sheets/` (contact sheets), `recordings/` (the first acceptance journey, webm + mp4) |

## How to open each route

`index.html` followed by:

| Address | Opens |
|---|---|
| `#/` | Home (hero, Our products, About Cardinal) |
| `#/products` · `#/company` | Home, scrolled to Our products / About Cardinal |
| `#/products/people` · `accord` · `connect` · `trade` · `procurement` | the five product pages |
| `#/contact` | the enquiry, General enquiry |
| `#/contact?topic=accord&from=accord` | the enquiry with Accord preselected and a way back to Accord |
| `#/privacy` | Privacy layout (placeholder text only) |
| anything else | the “Page not found” view |

Switches (add to the address before the `#`, e.g. `index.html?sim=fail#/contact`):

- `?sim=ok` (default) · `?sim=fail` · `?sim=uncertain` · `?sim=offline`: what the **simulated** receiving end answers when the form is sent. No network request is ever made.
- `?review=1`: shows a small review panel (including the simulator switch) and draws a dashed outline around every piece of text that is **not** in `CRD-WEB-002` (the declared prototype text). Hidden by default.
- `?rm=1`: forces the reduced-motion version (the system setting is also honoured, live).

## What changed from Round 3

1. **Complete site.** Home plus five product pages from one template (Accord is the model), Contact, Privacy and a Not-found view, with real links everywhere. No second catalogue and no separate Company page.
2. **Product pages.** Each has its own B-style plate (hero plus a second plate or the plate behind its second capability group), its accent, full approved copy, an “Ask about …” action at the top and bottom, and a closing line. Four new plates were made (`people-2`, `connect-2`, `trade-2`, `procurement-2`).
3. **Enquiry.** The form with preselected, visible, editable Topic; every state with approved copy; simulated delivery with idempotent retry. Details in `spec/FORM_CONTRACT.md`.
4. **Navigation.** “Contact” and “Talk to Cardinal” are real; Products and Company work from any page; the footer’s four links are real.
5. **Opening.** The four-second atmosphere is kept, but the header, headline, lead and button now appear and work from the first frames (previously the header and button waited for the artwork). Verified clickable and keyboard-operable at ~300 ms.
6. **Phone stage restructured** (see the heading finding below).
7. **Connect plate seam repaired** (see `evidence/sheets/connect-seam-before-after-1440.jpg`): the hard horizontal line where the city silhouette ended at about half height is gone; the ground now blends in from the horizon. Wide crops of every plate at 1920 and 2560 are in `evidence/sheets/wide-*.jpg`.
8. **Selector and header at large text.** Two real faults found by the 200%-text test at 320 px and fixed: the Home selector (five names) ran off the right edge instead of wrapping, and the header, long headline words and long buttons did not wrap or break.
9. **Procurement’s symbol disappeared on its page (found while reading the wide-screen sheets).** The Procurement icon is built with an SVG mask; the same mask id appeared on its Home card and on its page, and the browser resolved the id to the first copy, which sits in the hidden Home view, so the tile showed as a plain white square (also while it flew from the card). Every icon instance now gets unique ids, the flying clone is re-id'd, and a test fails on any duplicate id.
10. **Navigation under pressure.** A navigation, Back, or product pick during a transition finishes the running transition instantly and proceeds (latest wins). Fuzz-tested.
11. **Card headings at 200% text on a 320 px phone** were clipped at the right edge (“Cardinal A…”); they now wrap (long words break).

## Status at hand-over (wrap-up, honest)

| Item | Status |
|---|---|
| **390 px Accord heading** | **Fixed** in every settled case measured: 5 products × 320 and 390 px × 100% and 200% text × selector tap, direct jump and Back = 60 of 60, heading whole, 22–78 px below the sticky plate. Nothing is known to misbehave in a settled view. Still true: a heading passes under the sticky plate *while a visitor is scrolling* (any sticky element does this), and none of it is verified on a real phone. |
| **Connect seam at 1440 px** | **Fixed**: the hard line at about half height is gone (`evidence/sheets/connect-seam-before-after-1440.jpg`). Crops of every plate at 1920 and 2560 px were reviewed and show no other seam. |
| **Usability during the opening** | **Verified in the lab**: nothing inert at 250 ms; “Explore products”, header navigation by keyboard, and Contact all work at about 300 ms. Not verified on a device. |
| **Fuzz** | **14 sessions, 800 randomised actions, 0 ended in a broken state** (desktop, phone, desktop with reduced motion; seeded). Run before the last three CSS/markup fixes (card-heading wrap, symbol ids, selector grid); the final whole-site check was re-run after them, the fuzz was not. |
| **Whole-site check** | see `checks.md` (one final run after the last build). |
| **Open: stale wide sheets** | `evidence/sheets/wide-1920-product-*.jpg` and `wide-2560-product-*.jpg` and their `screens/wide-*-page-*` were captured *before* the Procurement symbol fix, so the Procurement page tile shows as a white square there. The live build is fixed (see item 9 below and `tests/check.js`). Re-capture with `make-evidence.js <dir> seam`. |
| **Open: perf and contrast** | measured on the build before the last three fixes; the fixes are CSS wrapping and an id rename, not expected to change them, but they were not re-measured. |

## Finding: “the Accord heading is behind the image” at 390 px

*Question from the founder:* is it a mid-scroll capture or does it persist after settling?

*Answer:* **the screenshot was mid-scroll** (my evidence script captured at an arbitrary offset). However the old layout *could* put a card heading under the sticky plate while the visitor was scrolling by hand, and the selector overlaid the bottom of the plate. I restructured the phone stage so that cannot persist: the plate is a fixed-height view, the selector is its own bar below it, and each card starts below both. **Measured settled result: 60 of 60 cases visible** (five products × 320 and 390 px × 100% and 200% text × selector tap, direct jump and Back), with the smallest gap between heading and plate at 22 px. A heading still passes under the sticky plate *while the visitor is scrolling*, like any sticky element. Settled views for every case are in `evidence/sheets/mobile-*.jpg`.

The fix also uncovered that at 200% text on a 320 px screen the selector did not wrap (items four and five were off-screen); that is fixed too.

## Departures from the pointers (Strategy’s handoff 29)

- **Recordings, not live devices.** The pointer asked for recordings “at desktop and phone width”; they are software-rendered lab recordings and say so. Device recordings need the tester that is not yet named.
- **Header wraps instead of shrinking** at large text. The pointer did not say; shrinking text would defeat text enlargement.
- **Back link** shows the product’s approved name with an arrow rather than a written “Back to …” sentence, so no new visible words were invented (the spoken label carries “Back to …”).
- **Opening faster for the interactive parts only.** The pointer said keep the four-second atmosphere and make headline/action/navigation usable immediately; I kept the atmosphere and shortened only the text/button entrance (about 1.1 s) so they are clearly visible, not merely clickable, in the first moment.

No other departures. The identity, copy and colour decisions are untouched.

## Declared text that is not in `CRD-WEB-002`

Listed in full in `spec/OPEN_DECISIONS.md` §B and generated into `source/proto.json`: the four field error messages, five privacy placeholders, the 404 heading and link, the skip link, and the study banner (“This is a demonstration…”, which is approved copy but must be removed at build). The test fails if any other visible text appears.

## Copy changes Design believes are needed (not applied)

See `spec/OPEN_DECISIONS.md` §C (shorter meta descriptions; the Connect boundary line; the Contact page title).

## Not verified (honest list)

- Anything on a **real device** (frame rate, touch, text-size settings, keyboard covering the form).
- **Safari and Firefox**; **VoiceOver and NVDA**.
- **Slow or lost networks**; a real form service.
- The plates are **rendered placeholders**, not photographs.
- All timings and recordings are from software-rendered headless Chromium with no GPU; real devices will render the effects differently (usually smoother, sometimes not).
- The reference file embeds every image; production loading “by need” (DESIGN_SPEC §7) has not been built or measured.

## Next steps

1. Strategy: decide OPEN_DECISIONS #1–#4 (acceptance criteria, Connect line, Privacy text, what “confirmed” promises).
2. Founder: design review (ACCEPTANCE §2) and name a device tester.
3. Code: build from `spec/`, start with the product template and the form contract; keep the plates as separate files loaded by need.
4. Founder + Strategy: photography commission (OPEN_DECISIONS #9).

## Rebuild

```bash
python3 source/build.py            # rebuilds index.html (reuses baked plates)
python3 source/build.py --bake     # re-renders the plates first (needs Node + Playwright)
```
