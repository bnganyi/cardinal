# Cardinal website: Round 1 study

An internal, clickable design study. **Not a website.** Nothing here is deployed, indexed, tracked or connected to any service. Every name, amount and sentence about product scope is either from the Strategy brief or an invented sample, and the review layer marks every claim that is still unverified.

## Open it

Open `index.html` in any browser (double-click it). It is one self-contained file (about 160 KB): fonts, wordmark and icons are inside it, and it makes no network request.

Routes (type them after the file name, for example `index.html#accord`):

| Address | Page | Status in this study |
|---|---|---|
| `#home` (also `#products`, `#company`) | Home with the Products and Company sections | Built |
| `#accord` | Cardinal Accord | Built: complete product page |
| `#people`, `#connect` | Cardinal People, Cardinal Connect | Built as concise outlines in the same structure; the review layer marks them as outlines |
| `#contact`, `#contact-accord`, `#contact-people`, `#contact-connect` | Contact, with the product context kept | Built, with simulated states |
| `#privacy` | Placeholder privacy page | Placeholder |

## Study controls (the dark "Study controls" pill, bottom left)

- **Layout:** Desktop, or **Phone, 390 px** (shows the real phone layout inside a frame on a desktop screen).
- **Review notes:** dashed outlines on every unverified claim, with a side panel giving the evidence needed and the fallback wording (the claims list, C01 to C21).
- **Accord example:** closed (the page as a visitor first sees it) or open, with a member view and a treasurer view.
- **Contact outcome:** what the simulated send does: succeeds, fails (not sent), or delivery uncertain. "Offline" is shown if the browser itself is offline.
- **Participant view:** hides every control, for sessions with people. Press **Escape** to bring the controls back.

## What was used

- Identity: Cardinal brand library v1.0 RC2 (`brand/cardinal-identity/v1.0/`): the full-colour wordmark, the three product icons, Sora and Inter (SIL Open Font License), Midnight for actions, product accents only on product labels. The identity was not changed.
- Content: the Strategy brief (Revision 2) and CRD-WEB-001 v0.2 in `docs/proposed/`. Nothing from the confidential strategy document is used.

## Folders

- `index.html`: the study (generated).
- `source/page.html` and `source/build.py`: the editable source and the build (`python3 source/build.py`; needs the font files from the brand library).
- `tests/run-tests.js`: the lab checks (Playwright and axe-core). `tests/results.md` and `results.json` are its latest output. `tests/make-screenshots.js` regenerates `screenshots/`.
- `screenshots/`: phone (390 px) and desktop (1440 px) pictures of every page and state.
- `comprehension-test.md`: the script for the sessions with people.

## What is and is not proven

The lab checks pass, but they are not people. No person has used this study yet. See the response handoff for exactly what was tested, what was only reviewed by the designer, and what could not be tested.
