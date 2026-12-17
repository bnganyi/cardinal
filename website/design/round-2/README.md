# Cardinal website: Round 2 study

An internal, clickable design study. **Not a website.** Nothing is deployed, indexed, tracked or connected to any service. Every name, amount and sentence about product scope is either from the Strategy brief or an invented sample, and the review layer marks every claim that is still unverified.

Round 2 refines the Round 1 study ([`../round-1/`](../round-1/README.md), kept unchanged as the reviewed record) after Strategy's review (handoff 12). The page set is the same: Home, Accord (complete), People and Connect (outlines), Contact. Nothing was added.

## Open it

Open `index.html` in any browser. It is one self-contained file (about 180 KB) and makes no network request. Addresses (after the file name): `#home`, `#accord`, `#people`, `#connect`, `#contact`, `#contact-accord`, `#contact-people`, `#contact-connect`, `#privacy`.

## What changed since Round 1

| Strategy's note | What Round 2 does |
|---|---|
| 1. Make the product links discoverable | Each product name on Home has a persistent underline and an arrow (hidden from screen readers). The whole entry is still the tap target and there is still one link per entry |
| 2. Shorten Home; stop showing "Enquiry only" | The shorter sentence is the default, the Round 1 sentence is an option. The three "Enquiry only" labels are gone from Home. Product pages say "To get started: Send us an enquiry", a contact option, and state no availability |
| 3. Make Company earn its space | Compact layout, shorter statement, invitation and button on one line. The "both sides of a record" statement is an option, to be approved by the founder |
| 4. Edit the product template | Audience and users combined into one row. The heading that repeated the closing button is removed. The People four-stage graphic is removed (Accord's role comparison and Connect's boundary diagram stay) |
| 5. Show the product family | Option: the approved full-colour product lockup in each detail header, to compare with icon and title. The default stays icon and title |
| 6. Proof at mobile sizes | Before and after pictures at 1440 and 390 px, plus 320 px checks, in the response handoff |

## Study controls (the dark pill, bottom left)

As in Round 1 (layout, review notes, Accord example, contact outcome, participant view) plus four **options to compare**:

- **Home sentence:** Shorter (default) or Current.
- **Accord headline:** "One clear record" (default), "Manage and inform" (Strategy's proposal) or "Records to follow".
- **Company statement:** Current (default) or "Two sides of a record".
- **Product header:** Icon and title (default) or Lockup.

Defaults are my recommendation. Nothing is approved.

## Folders

- `index.html`: the study (generated).
- `source/page.html` and `source/build.py`: editable source and build (`python3 source/build.py`; needs the brand library and fonts).
- `tests/run-tests.js`: 56 lab checks (Playwright and axe-core); `tests/results.md` is its output. `tests/make-screenshots.js` regenerates `screenshots/`.
- `screenshots/`: phone, desktop and 320 px pictures, including the options.
- `comprehension-test.md`: the script for sessions with people (updated: first tap).

No person has used this study. See the response handoff for exactly what was tested and what was not.
