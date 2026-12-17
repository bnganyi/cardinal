# Checks, v1.0.0

Run by `source/release/finalise.py` on 17 December 2026. **31 passed, 0 failed.**

## Completed checks

| Area | Check | Result | Detail |
|---|---|---|---|
| Inventory | Every registered file exists | Pass | 478 registered |
| Inventory | Every file on disk is in the manifest | Pass |  |
| SVG | All 117 SVG files parse | Pass |  |
| SVG | No external references or embedded rasters | Pass |  |
| SVG | Artwork is outlined (no live text; the construction aid is exempt) | Pass |  |
| PNG | 278 PNG files open and match their documented pixel size | Pass |  |
| PNG | Transparent files have transparent pixels; opaque files (iOS, Play, avatars, maskable, touch icon) have none | Pass |  |
| Fidelity | 19 released vector files carry the same path geometry as the approved Round 3 artwork (commit 2dafe2d) | Pass |  |
| Fidelity | Corporate app icon geometry matches Round 3 | Pass |  |
| Lockups | Every product has all 11 lockup files (5 products, 55 SVG files) | Pass |  |
| Lockups | Boundary check: 100 cases (5 products, cap heights 11, 12, 16, 19, 20 px, light and dark, full-colour and operational): the file the rule chooses has the expected first-A fill, letter fill, descriptor fill and descriptor weight | Pass |  |
| Lockups | In every boundary case the descriptor is at least 4.5:1 and the first A at least 3:1 (4.5:1 under 20 px) on the surface the file is for | Pass |  |
| Lockups | The wordmark outlines are identical in every full-colour lockup variant; only fills and descriptor weight differ | Pass |  |
| Favicons | favicon.ico holds 16, 32 and 48 px images | Pass | [16, 32, 48] |
| Favicons | 16 px favicon uses the small cut | Pass |  |
| Palette | Corporate values match the approved brief (#0B1628, #B51232, #BE2E4B, #CD5E74) | Pass |  |
| Palette | Every dark-surface product accent is at least 4.5:1 on Midnight | Pass | people 4.78; accord 4.88; connect 4.7; trade 4.53; procurement 4.72 |
| Palette | Every product accent is at least 4.5:1 as text on white | Pass |  |
| Palette | Three separate groups present: corporate identity, product accents, operational status | Pass |  |
| Trade | The retired Trade colours (olive #68760F and #7A862C, richer amber #B45309) appear in no text, SVG, CSS, JSON or HTML file of the release | Pass |  |
| Trade | Every light-surface Trade lockup (4 files, including the one-colour files that keep an accent) carries ochre #8B6A00 in its descriptor; the icon, palette and presentation theme use the same value | Pass |  |
| Palette | CSS tokens contain every JSON colour | Pass |  |
| PDF | 12 PDFs open, and every font in them is embedded | Pass |  |
| Print | Business card is two pages at 91 × 61 mm (85 × 55 trim plus 3 mm bleed) | Pass | 258 x 173.04 pts |
| Print | Letterhead is one A4 page | Pass |  |
| Templates | Word templates open (python-docx) and convert in LibreOffice; deck opens (python-pptx) with 6 slides and 6 layouts | Pass | 6 slides, 6 layouts |
| Email | Signature is table-based with inline styles only (no <style>, <script>, web fonts or remote images) | Pass |  |
| Email | Plain-text fallback present | Pass |  |
| Placeholders | No sample person, domain, phone or address from the Round 3 proofs in templates, print or email files | Pass |  |
| Confidentiality | No financial, personnel or internal-discussion terms from the strategy document in text files (keyword scan; not a substitute for review) | Pass |  |
| Confidentiality | Same keyword scan over the visible text of the HTML files | Pass |  |

Also done by eye: contact sheets of the PNG exports (light and dark), the business card and letterhead rendered from their PDFs, the three Office templates rendered in LibreOffice, the email signature rendered in Chromium, and the guidelines PDF (all pages as thumbnails, the colour, mark and misuse pages at reading size).

## Pending (not done)

- **Printer proofs and CMYK or spot conversion.** No physical proof has been seen. CMYK values are naive conversions.
- **Real-device checks of app icons.** iOS, Android (adaptive masks, themed icons) and PWA installs have not been tried on devices.
- **Accessibility testing.** Contrast is calculated. No testing with colour-blind users; no audit of live screens.
- **Word and PowerPoint.** Templates were opened with python-docx and python-pptx and rendered in LibreOffice. They have not been opened in Microsoft Office.
- **Real email clients.** The signature was rendered in Chromium only, not in Outlook, Gmail or Apple Mail.
- **Trademark, domain and social clearance.** Strategy owns it. Nothing has been cleared.
- **Fabrication and signage proofs.** Reception and conference drawings are mockups.
