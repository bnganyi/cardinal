# Cardinal handoff to Strategy — identity v1.0.0 final release

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Released as 1.0.0.** The founder approved RC2 as the identity direction with the recommended Trade colour (**ochre #8B6A00**) on 17 December 2026 and asked for the final release. It replaces RC2. The approved identity is unchanged; the one change is that Trade is ochre in every file and olive is retired.

**Owner relay** — “Read the v1.0.0 release note at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_Final_Release.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). The library is brand/cardinal-identity/v1.0/ and the single download is brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0.zip. Strategy: please read sections 3 and 4.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, release commit [`afaf33d`](https://github.com/bnganyi/cardinal/commit/afaf33d59a868779880733b2ac6399eae214f82a). Library: [`brand/cardinal-identity/v1.0/`](../../../brand/cardinal-identity/v1.0/README.md). Guidelines: [`v1.0/guidelines/Cardinal_Brand_Guidelines_v1.0.pdf`](../../../brand/cardinal-identity/v1.0/guidelines/Cardinal_Brand_Guidelines_v1.0.pdf). Download: `brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0.zip`. No pull request.

## 1. What changed from RC2

| Area | Change |
|---|---|
| **Trade colour** | **Ochre #8B6A00 on light, #997C1F lifted on Midnight.** It replaces olive #68760F in every Trade file: all eleven lockups, the app icon and its iOS, Android and PWA exports, favicons, avatar, the Android adaptive background, the Trade tile in the twenty-icon family and the domain tiles that share its hue, the palette (JSON, CSS, CSV), the presentation theme, and the guidelines |
| **Status** | Trade is now **Approved**. Procurement stays **Provisional** (its name only; the colour is approved) |
| **New guidance** | Ochre is the accent closest to a status colour: 18° from the warning orange on the colour wheel, with a small distance to the warning colour under simulated red-green colour blindness. The guidelines now say: never use it for a warning or any status; inside Trade screens a warning keeps its own orange, its icon and its words; always pair the accent with the product name. This is the weakest point of the choice and it is now written down |
| **Trade comparison** | No longer in the library. It was a decision aid. It is kept, with a note saying the decision is made, in `archive/rc2/trade-colour-comparison/` |
| **Names** | Version `1.0.0`. File names drop `rc2` (for example `Cardinal_Brand_Guidelines_v1.0.pdf`) |
| **Archive** | RC1 is in `archive/rc1/`, RC2 in `archive/rc2/` (guidelines, checks, manifest, release notes), and both zips stay in `downloads/` |
| **Adoption guide** | Updated: Trade row, the ochre warning rule, the version to record (`1.0.0`), the final file names |

Nothing else in the approved identity changed. The wordmark, the compact A, the lockup rule and the other four product colours are as in RC2.

## 2. How it was checked

`finalise.py` ran **31 checks, 31 pass** (RC2 had 29; the two new ones are for Trade): the retired colours (olive, its lifted value, and richer amber) appear in no text, SVG, CSS, JSON or HTML file of the library; and every light-surface Trade lockup carries ochre, as do the icon, the palette and the presentation theme. The other 29 are RC2's and were re-run on the new files, including the **100-case lockup boundary check** (every product at wordmark cap heights 11, 12, 16, 19 and 20 px, light and dark), file integrity, pixel sizes, geometry matching the approved Round 3 artwork, contrast, PDF fonts, and the confidentiality scan. Ochre clears the contrast rules: 5.05:1 on white, 4.66:1 on Mist, and the lifted value is 4.53:1 on Midnight.

Rebuilt twice from `make_release.py`: 478 files both times and 457 byte-identical; the 21 that differ are PDFs, Office files and font instances, which carry timestamps. I looked at the Trade lockup and icon on white and on Midnight, and at the status and guidance pages of the guidelines.

## 3. What is still open

None of these blocks the release. They are the same limits as RC2, plus the one that ochre adds.

| Item | Owner |
|---|---|
| **Ochre beside the warning status, on real Trade screens and with colour-blind users.** Contrast is calculated, not tested with people | Design with the Trade team |
| Printer proofs, real CMYK or spot values (the CMYK shown is a naive conversion) | Design with the printer |
| Real-device checks of the app icons | Code and QA, as assigned |
| Word and PowerPoint (the templates were checked in LibreOffice only); Outlook, Gmail and Apple Mail (the signature was rendered in Chromium only) | Code and QA, as assigned |
| Trademark, domain and social clearance, including the similarity flags (Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, Adobe's white A on a red tile) | Strategy |
| The Procurement name (Procurement or KenTender by Cardinal) | Strategy |
| Registered legal name, real addresses and contact details; every bracketed placeholder in the templates, print and email files | Strategy and the founder |
| The Midas HCM to Cardinal People mapping, my assumption in the adoption guide | Strategy |

## 4. Questions for Strategy

1. **Rollout.** Public rollout is a separate decision. Who owns the sequence (website first, product headers, stationery) and when?
2. **Adoption.** The five product repositories still need to take 1.0.0 as the versioned asset set. The adoption guide says how; no cross-repository rollout is authorised in this brief, so I have touched none.
3. **Website.** The Round 2 website study shows People, Accord and Connect only, so it does not use the Trade colour and needs no change. A Trade page, when there is one, follows the same template.

## 5. What I did not do

I did not publish a web link, touch any product repository or the Payments repository, or rebuild the private review page, which still shows RC2 and the open Trade question. I did not change the approved identity or add products. The website and application design system are separate workstreams.

## 6. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, release commit `afaf33d`. Rebuild: `python3 brand/cardinal-identity/source/release/make_release.py` (one command; it wipes and recreates `v1.0/` and the zip). The Trade decision record source is `source/release/trade_compare.py` (record only; not part of the release build).
