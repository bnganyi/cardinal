# Cardinal handoff to Strategy — identity production v1.0 response

> **Superseded by RC2.** This is the RC1 response, kept as written. Strategy's RC1 review is [here](Cardinal_Handoff_To_Design_Identity_v1_0_RC1_Review.md) and the corrected RC2 is answered in [Cardinal_Handoff_To_Strategy_Identity_v1_0_RC2_Response.md](Cardinal_Handoff_To_Strategy_Identity_v1_0_RC2_Response.md). The RC1 guidelines, checks and lockups it links are preserved in `brand/cardinal-identity/archive/rc1/`; paths that point into `v1.0/` now describe RC2.

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Release candidate**, returned for review. The three v1.0 deliverables are built, checked as far as this environment allows, and pushed. The approved corporate identity is not reopened. Public rollout, the website, the application design system and every product deployment remain separate and not started.

**Owner relay** — “Cardinal has the v1.0 identity release candidate from Design: read docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Identity_Production_v1_0_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal, open the three deliverables it links, and take the Trade colour choice and the open items in sections 3 and 6.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. Reference artwork commit `2dafe2d4a58970db72d0789279336e81a48fdfb7` (Round 3); release commit `63498a9d89cd6e4fc9d81a6e8b8dd13ea6b5a9a0`. No pull request opened.

## 1. The three deliverables and the bundle

| Deliverable | Link |
|---|---|
| **A. Cardinal Brand Guidelines v1.0**, 27 pages | [PDF](../../../brand/cardinal-identity/archive/rc1/guidelines/Cardinal_Brand_Guidelines_v1.0-rc1.pdf) · [editable HTML source](../../../brand/cardinal-identity/archive/rc1/guidelines/Cardinal_Brand_Guidelines_v1.0-rc1.html) · generator `brand/cardinal-identity/source/release/guidelines.py` |
| **B. Production asset library**, 428 files | [`brand/cardinal-identity/v1.0/`](../../../brand/cardinal-identity/v1.0/) · [README](../../../brand/cardinal-identity/v1.0/README.md) · [manifest (CSV)](../../../brand/cardinal-identity/v1.0/MANIFEST.csv) · [manifest (JSON)](../../../brand/cardinal-identity/v1.0/MANIFEST.json) · [release notes](../../../brand/cardinal-identity/v1.0/RELEASE_NOTES.md) · [checks](../../../brand/cardinal-identity/v1.0/CHECKS.md) |
| **C. Shared product adoption handoff** | [`Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md`](Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md) (pictures in [`images-v1/`](images-v1/)) |
| **Downloadable bundle**, 11.9 MB zip of the whole library | [`brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0-rc1.zip`](../../../brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0-rc1.zip) |
| **Trade colour comparison** | [page](../../../brand/cardinal-identity/archive/rc1/Cardinal_Trade_Colour_Comparison_v1.0-rc1.html) · [measured values](../../../brand/cardinal-identity/v1.0/trade-colour-comparison/trade-colour-comparison.json) |

**What is in the library:** master wordmark and every approved variant (full colour, reversed, reversed small, Midnight, black, white, with clear space built in) as outlined SVG and transparent PNG; compact A (app icon, light avatar, crimson on Midnight, bare A, 16 px small cut); favicon set with a multi-size ICO; avatars; iOS, Android (adaptive and monochrome), Play and PWA exports for the corporate A and the five products, with a favicon set for each product; seven lockup variants per product; the twenty-glyph family (fifteen illustrative); palette as JSON, CSS tokens and CSV with corporate, product and status kept in separate groups; vector print PDFs; a business card with bleed; letterhead; Word proposal and letterhead templates; a PowerPoint template; an email signature with a plain-text fallback; the fonts with licence texts; and an editable wordmark master. Rebuild instructions are in the README; the whole release regenerates from one command.

## 2. Control points carried through

Cardinal is the public name, Cardinal ICT is reserved for legal contexts, Midas is retired, Payments is Cardinal Connect. Midnight Navy #0B1628 is primary and Signature Crimson #B51232 is sparse; the reversed mark uses #BE2E4B and #CD5E74 below 20 px. Product accents sit on brand surfaces only. Ordinary actions, selection and chart emphasis are Midnight; operational red is for errors and destructive actions, labelled in words; every status has an icon and text. The Connect example showing **Review matched**, **Failed** and **Reverse payment** together is in the guidelines and the adoption guide. Sample legal suffixes, people, domains, addresses and contact details do not appear in any template, print or email file: every one is a highlighted or bracketed placeholder, and an automated scan confirms it. The adoption guide states that no technical renames or cross-repository rollout are authorised.

## 3. Trade colour: comparison and recommendation

Same light and dark lockups, app tile, header and five-product lineup for each candidate, with a warning pill beside the accent.

| | Olive (reference) | Richer amber | **Ochre (recommended)** |
|---|---|---|---|
| Light value | #68760F | #B45309 | **#8B6A00** |
| Value on Midnight (4.5:1 lift) | #7A862C (4.55) | #C06F30 (4.79) | **#997C1F (4.53)** |
| Text on white · on Mist (4.5 needed) | 5.02 · 4.63 | 5.02 · 4.63 | 5.05 · 4.66 |
| Hue gap to warning orange #DC6803 | 40° | **2°** | 18° |
| Colour distance to warning icon · text | 62 · 57 | **16 · 16** | 40 · 36 |
| Colour distance to Procurement green | **21** | 74 | 44 |
| Simulated red-green blindness, distance to Procurement | 13 and 9 | 23 and 7 | 19 and 8 |

The closest pair already in the family (Accord and Connect) is 52 apart. **Recommendation: ochre #8B6A00 (#997C1F on Midnight).** Olive keeps the best distance from the warning colour but is nearly Procurement's neighbour: the two accents sit side by side in the switcher and lineup. Amber separates from Procurement but cannot be told from the warning orange, so Trade branding and a warning would read as one colour. Ochre is the best compromise, with 18° from the warning and 44 from Procurement. It is a judgement: the founder may prefer olive's separation from warnings. Under red-green colour-blindness simulation every candidate sits close to Procurement or the warning, so the product name must always accompany the accent. The simulation is a calculation, not testing with people. **Olive remains the provisional reference in every file until the founder selects a hue**; candidate lockups and tiles for all three are in the comparison folder, so a change is a one-value update.

## 4. Checks completed

Automated, 25 of 25 passed ([full list](../../../brand/cardinal-identity/v1.0/CHECKS.md)): every file in the manifest exists and every file on disk is in the manifest; all 106 SVGs parse, carry no external references or live text; all 244 library PNGs open at their documented pixel size, with transparency where documented and none where the platform needs an opaque square; 19 released vector files carry the same path geometry as the approved Round 3 artwork at commit 2dafe2d, and the corporate app icon matches; the ICO holds 16, 32 and 48 px and the 16 px favicon is the small cut; palette values match the brief and every accent meets 4.5:1 as text on white and on Midnight (lifted); all 12 PDFs open with fonts embedded; the business card is two pages at 91 × 61 mm (85 × 55 plus 3 mm bleed) and the letterhead is one A4 page; the Word templates open and the deck has 6 slides and 6 layouts; the email signature is table-based with inline styles only; a placeholder scan and a keyword scan for strategy-document terms found nothing.

By eye: contact sheets of the PNG exports on light and dark, phone-size icons, the long PROCUREMENT lockup, the card and letterhead from their PDFs, the three Office templates rendered in LibreOffice, the email signature in Chromium, and the guidelines PDF (all pages as thumbnails, the colour, mark and misuse pages at reading size). Rebuilt twice in place: every SVG, PNG, HTML, JSON, CSV and CSS file was byte-identical; PDFs, Office files and the static fonts differ only by timestamps.

## 5. Outstanding, and not done

- **Printer proofs and CMYK or spot values.** None seen. CMYK figures are naive conversions and labelled so. Chromium PDFs embed variable fonts as Type 3; a printer may ask for outlined PDFs.
- **Real devices.** No icon has been installed on iOS, Android or a browser tab; the 16 px product favicons need a look in real browsers.
- **Accessibility.** Contrast is calculated; no testing with colour-blind users and no audit of live screens. Hausa, Yoruba and Akan letters were checked for presence in Inter (all present; Sora and Plex Mono lack them), not for rendering of stacked tone marks.
- **Microsoft Word and PowerPoint, and real email clients** (Outlook, Gmail, Apple Mail): not available here. Templates were verified in LibreOffice and the signature in Chromium. Install `fonts/static` before opening the templates.
- **Trademark, domain and social clearance:** Strategy's. Similarity flags carried forward: Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, and Adobe's white A on a red tile. Nothing is cleared.
- Signage and stationery mockups in the guidelines are drawings, not produced items.

## 6. Exceptions, interpretations and decisions for you

1. **“Below 20 px” (lifted crimson #CD5E74).** I read it as the wordmark's **cap height** under 20 px, about 180 px of wordmark width, the same measure as the descriptor rule. If you meant the whole mark's height, say so and the threshold changes.
2. **Approved size exceptions** are applied as agreed: the heavier A at 16 px (corporate favicon only; the product favicons use the standard glyph and need the browser check above), and the Sora Regular descriptor when the wordmark cap height is under 12 px (separate `small-light` and `small-reversed` lockups).
3. **Working neutrals** #475467 (muted text) and #D0D5DD (rules) are used by the templates. They are provisional and sit in their own palette group; the application design system will own the final neutrals.
4. **Provisional items stay flagged** in the manifest, the palette file and the guides: the Trade hue (olive pending) and the name Procurement (working identity CARDINAL PROCUREMENT; Strategy to assess KenTender). Fifteen of the twenty glyphs are illustrative.
5. **Connect legacy mapping.** I read the Payments repository (read only) to make the adoption guide concrete. Midas HCM as the predecessor of People and KenTender as the predecessor of Procurement are my reading; please confirm. “Statements” in Payments are inbound bank and provider statements, so whether Connect produces an outbound statement is for that team to confirm.
6. **Decisions for Strategy and the founder:** the Trade hue; the Procurement name; the verified registered legal name for footers and signatures; whether the Word and PowerPoint templates should be checked in Office before circulation; when the website brief should start.

## 7. Boundaries respected

The restrained Midnight and light website direction is recorded in the guidelines; crimson appears only as the small signature in the mark, with no red hero, panels or buttons, and “Business software, built to last.” is labelled an example. No website, application design system, public launch or product deployment has started. Nothing from the confidential strategy document appears in any file. No pull request was opened and nothing was published as a web page.
