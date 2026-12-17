# Cardinal corporate identity: first-round review

**Status:** concepts for owner review. Not approved. The website and the product design system have not been started and wait for approval of an identity direction.

## Open this first
`Cardinal_Corporate_Identity_Review.html` is a single self-contained file (fonts and drawings are embedded). Open it in any browser. It holds the recommendation, six challenges to the brief, four creative directions (A Crest, B Compass, C Engineered C, D Ledger) and the comparison.

Each direction shows: wordmark and symbol, colour and type, product extensions, app icons and a 20-product stress test, stationery, a sample homepage opening, and an assessment.

## Files
- `assets/direction-*/` holds 68 SVG drawings (wordmarks, symbols, icons, stationery). Wordmarks are outlined paths and do not need the fonts installed.
- `source/` rebuilds everything from code.

## Rebuild
```bash
cd source
./fetch_fonts.sh                 # open-licence fonts (SIL OFL) from google/fonts
pip install fonttools brotli uharfbuzz
python3 build/fonts_build.py     # subsets and embeds the fonts
mkdir -p out && python3 build/build.py out
```
The newest upstream Inter may differ slightly from the one used for the committed file; only embedded font bytes change.

## Limits
- All people, addresses and the registration line on stationery are placeholders.
- No trademark, domain or social-handle clearance has been done, and there has been no user testing.
- The confidential strategy document supplied no figures, customer, financial or capability content to any design or copy.
- Product names other than Cardinal Connect are working names. Books, CRM and Insights are illustrative only.

## Round 2 (16 December 2026)
`round-2/Cardinal_Corporate_Identity_Round_2_Review.html` is the single-file review of 17 monochrome studies, six palettes, red and operational status, and the portfolio system. `round-2/assets/` holds 72 SVG drawings and `palettes.json`. The written response is in `docs/handoffs/20261216/`. These are studies for founder review, not an approved identity.

Rebuild (from `source/`):
```bash
./fetch_fonts.sh                 # now also fetches Hanken Grotesk
pip install fonttools brotli uharfbuzz
python3 build/fonts_build.py
mkdir -p out && python3 round2/r2_build.py out
```
Round 1's recommendation of Direction C is withdrawn.

## Round 3 (16 December 2026)
`round-3/Cardinal_Corporate_Identity_Round_3_Review.html` develops Route 2 (the open A): refined A and spacing, accent placement, compact A, product family, Connect screen and eight finished applications. `round-3/artwork/` holds 55 editable outlined SVGs, an email-signature PNG and `palette.json`. The written response is `docs/handoffs/20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_3_Response.md`. Studies for founder review, not final artwork.

Rebuild (from `source/`):
```bash
./fetch_fonts.sh && python3 build/fonts_build.py
pip install fonttools brotli uharfbuzz pillow numpy
mkdir -p out && python3 round3/r3_build.py out
```

## v1.0 release (17 December 2026)

The approved identity (Route 2, Open A, treatment A1, with ochre #8B6A00 as the Trade accent) is released as version 1.0.0 in [`v1.0/`](v1.0/README.md): brand guidelines (PDF and editable HTML), the asset library with a manifest, templates, palette tokens and the check results. A single download is in [`downloads/`](downloads/) (`Cardinal_Brand_Assets_v1.0.0.zip`). The shared adoption guide for the five products is in `docs/handoffs/20261217/`. Release candidates 1 and 2 are kept in [`archive/`](archive/) and as zips in `downloads/`; the Trade colour decision record is in `archive/rc2/trade-colour-comparison/`. Rebuild everything with `source/release/make_release.py` (see the v1.0 README). The studies in `round-2/` and `round-3/` are preserved unchanged.
