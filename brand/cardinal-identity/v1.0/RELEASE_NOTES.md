# Release notes, v1.0.0

**Release 1.0.0.** 17 December 2026. Design to Strategy. 478 files. RC1 and RC2 are preserved in `brand/cardinal-identity/archive/rc1/` and `archive/rc2/`, and as zips in `brand/cardinal-identity/downloads/` (the Trade colour decision record, with the olive, amber and ochre comparison, is in `archive/rc2/trade-colour-comparison/`).

## What this release is

The production set for the approved Cardinal corporate identity: brand guidelines, an asset library, templates, and the palette in machine-readable form. The adoption guide for the five products is in the handoff folder (`docs/handoffs/20261217/`).

Reference artwork: commit `2dafe2d`, `brand/cardinal-identity/round-3/artwork`. The released files carry the same path geometry (checked in `CHECKS.md`). Round 1 to 3 studies and the source files are preserved.

## Changed in 1.0.0 (from RC2)

- **Trade is ochre #8B6A00, the only Trade colour.** The founder approved RC2 as the direction with the recommended Trade colour on 17 December 2026. Olive #68760F, which the RC2 files used provisionally, is retired and appears in no file of this release. Every Trade file changed: the lockups (all eleven variants), the app icon, favicons, avatars, Android adaptive background, the Trade tile among the twenty illustrative icons and the three domain tiles that share its hue, the palette files, the presentation theme and the guidelines.
- **Status.** Trade is Approved. Procurement stays Provisional (the name only).
- **Guidance.** Ochre is the accent closest to a status colour (18° from warning orange). The guidelines now say: never use it for a warning or any status, keep the warning's own orange with icon and words in Trade screens, and check it on real Trade screens and with colour-blind users.
- **The Trade comparison page is no longer in the library.** It was a decision aid; it is kept as the record in `archive/rc2/trade-colour-comparison/`.
- **Names.** Version and file names drop `rc2` (1.0.0).
- Nothing else in the approved identity changed; the lockup rule and the 100-case boundary check are unchanged and re-run against the ochre values.

## Changed in RC2 (from Strategy's RC1 review)

- **Operational lockups.** Neutral dark, neutral small light and neutral small dark files for every product (all-Midnight or all-white wordmark; descriptor in the accent for the surface, with the matching Sora weight). Sign-in and header instructions now say what to do below the preferred 14 px header size.
- **Reversed full-colour lockups.** A new `reversed-lifted` file (first A #CD5E74, Sora Light) covers wordmark cap heights of 12 to 19 px, so the A lifts at 20 px and the descriptor weight changes at 12 px in separate files. `reversed` is now for 20 px and over.
- **One rule.** `lockup-rules.json`, a table in the guidelines and the adoption guide state which file to use by surface, use and cap height.
- **Boundary proof.** 100 cases (every product at 11, 12, 16, 19 and 20 px, light and dark, full-colour and operational) checked against the SVG fills and the descriptor outline; Connect and Procurement proofs in `guidelines/figures/`.
- **Wording.** The sample paragraph in the typography page and the document specimen no longer describe any Connect output; whether Connect produces outbound documents is for the Connect team to confirm.
- Nothing else in the approved identity changed.

## New since Round 3

- Reversed wordmark in two values: #BE2E4B at normal sizes and #CD5E74 (`reversed-small`) under 20 px cap height.
- Clear-space versions of the master, an editable master with one named path per letter, and a construction aid.
- Product lockups in eleven variants each (RC2), including operational files for dark surfaces and the small sizes, and a lifted-A reversed file for cap heights of 12 to 19 px.
- Platform app-icon exports: iOS, Android adaptive foreground and monochrome, Play, PWA any and maskable.
- Favicon set, avatars, palette JSON, CSS tokens and CSV.
- Business card with bleed, letterhead, Word proposal and letterhead templates, a PowerPoint template, and an email signature with a plain-text fallback.
- Fonts with licences, and static instances for Office.

## Interpretations made

- “Below 20 px” for the lifted crimson #CD5E74 is read as the wordmark’s **cap height** under 20 px (about 180 px of wordmark width), the same measure used for the descriptor rule. If the intent was the whole mark’s height, say so and the threshold changes.
- Operational screens use the one-colour Midnight wordmark; the “neutral” lockups keep the descriptor accent.
- The working neutrals #475467 and #D0D5DD, used by the templates, are provisional and live in their own group in the palette.

## Known limits

- Procurement is provisional by name (see the manifest). The fifteen glyphs beyond the five products are illustrative.
- RGB artwork only. CMYK values are naive conversions and no printer proof exists. PDFs from Chromium embed variable fonts as Type 3; a printer may ask for outlined PDFs.
- The Word and PowerPoint templates were verified in LibreOffice, not in Microsoft Office. Headings use the static font “Sora Medium”, so install `fonts/static` first.
- The email signature was rendered in Chromium only.
- No trademark, domain or social-handle clearance. Similarity flags carried forward: Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, and Adobe’s white A on a red tile.
- Sample content is placeholder. Do not promote sample legal suffixes, people, domains, addresses or contact details into live collateral.
