# Cardinal identity assets, v1.0.0-rc2

**Release candidate, pending review.** Prepared 17 December 2026. The corporate identity itself (master wordmark A1, compact A, palette) is approved and is not reopened here. Everything else in this folder is a candidate until reviewed.

## Start here

| I need | Use |
|---|---|
| To know the rules | `guidelines/Cardinal_Brand_Guidelines_v1.0-rc2.pdf` (editable source: the `.html` beside it) |
| The logo on a light page | `wordmark/svg/cardinal-wordmark-full-colour.svg` (PNG: `wordmark/png/`) |
| The logo on Midnight or a dark page | `wordmark/svg/cardinal-wordmark-reversed.svg` (use `reversed-small` when the cap height is under 20 px) |
| A one-colour logo | `...-midnight.svg`, `...-black.svg`, `...-white.svg` |
| A product lockup | `products/lockups/svg/cardinal-<product>-lockup-<variant>.svg`. Eleven variants; choose by surface, use and wordmark cap height with `products/lockups/lockup-rules.json` (the table is in the guidelines, chapter 4). Working screens: `neutral-light`, `neutral-dark`, `neutral-small-light`, `neutral-small-dark`. |
| An app icon for a store or device | `app-icons/<product or corporate>/` (`ios/`, `android/`, `pwa/`) |
| A favicon set | `favicons/` (copy the files and `favicon-snippet.html`) |
| Colours in code | `palette/cardinal-tokens.css` or `palette/cardinal-palette.json` |
| A business card, letterhead, proposal, slides | `print/` and `templates/` |
| An email signature | `email/` |
| Fonts | `fonts/` (licences in `fonts/licences`; static files in `fonts/static` for Office) |
| Which file does what | `MANIFEST.csv` or `MANIFEST.json` |
| Whether the release was checked | `CHECKS.md` |

## Folder map

`wordmark/` · `compact-a/` · `favicons/` · `avatars/` · `app-icons/` · `products/` (lockups, icons, glyphs) · `family-20-illustrative/` · `palette/` · `masters/` · `print/` · `templates/` · `email/` · `fonts/` · `guidelines/` · `trade-colour-comparison/`

## Status words

- **Approved**: use freely within the guidelines.
- **Provisional**: usable, but may change. Trade (accent colour pending the founder’s selection; the files use olive #68760F) and Procurement (the name is provisional; the colour is approved).
- **Candidate**: shown for a decision, not for use (the Trade colour alternatives).
- **Illustrative**: shows how the family extends; commits Cardinal to nothing.
- **Placeholder content**: templates and print files whose names, addresses and legal lines are bracketed placeholders. Replace every one; verify the registered legal name first.
- **Third-party (SIL OFL 1.1)**: fonts, redistributed with their licences.

## Rules that matter most

1. Cardinal is the public name; Cardinal ICT only in legal contexts. Midas is retired; Payments is Cardinal Connect.
2. The wordmark is never retyped, recoloured per product, stretched or given effects. Crimson is the first A only.
3. Operational red is for errors and destructive actions. Brand crimson is never a button, panel or error colour.
4. Product accents appear on brand surfaces only, never as the sole signal of status.

## Reproducing the release

```bash
cd brand/cardinal-identity/source
./fetch_fonts.sh && python3 build/fonts_build.py
cd release && python3 make_release.py
```

Needs Python 3 (uharfbuzz, fontTools, Pillow, lxml, python-docx, python-pptx), Node with Playwright and Chromium, LibreOffice, and `pdftoppm`/`pdfinfo`. `make_release.py` redraws every file from the Round 3 geometry engine, renders PNGs and PDFs with Chromium, builds the templates, runs `finalise.py` (manifest, checks, this README, the zip) and prints the totals. Rebuilt twice in place: every SVG, PNG, HTML, JSON, CSV and CSS file came out byte-identical; the PDFs, the Office templates and the static font files differ only by embedded timestamps.

## Limits

See `RELEASE_NOTES.md` and `CHECKS.md`. Trademark, domain and social clearance has not been done and is owned by Strategy.
