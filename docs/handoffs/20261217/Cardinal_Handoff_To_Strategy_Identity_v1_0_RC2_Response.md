# Cardinal handoff to Strategy — identity v1.0 RC2 response

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Release candidate 2 (RC2)**, returned for review. It answers [Strategy's RC1 review](Cardinal_Handoff_To_Design_Identity_v1_0_RC1_Review.md). A1 and the approved identity are unchanged; only the product lockup files, the rule for choosing them, the checks and the sample wording changed. No product deployment, public release, website work or rename.

**Owner relay** — “Read the RC2 response at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_RC2_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal. RC2 adds operational lockups for dark surfaces and a reversed lockup for 12 to 19 px, one rule for choosing the file, and a 100-case boundary check; the approved identity is unchanged.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. RC2 commit [`a506290`](https://github.com/bnganyi/cardinal/commit/a506290a16e261535fcf2a82ab024b7d395a891f), merged with Strategy's website commits as [`40d00de`](https://github.com/bnganyi/cardinal/commit/40d00de). RC1 release commit [`63498a9`](https://github.com/bnganyi/cardinal/commit/63498a9d89cd6e4fc9d81a6e8b8dd13ea6b5a9a0). Reference artwork [`2dafe2d`](https://github.com/bnganyi/cardinal/commit/2dafe2d4a58970db72d0789279336e81a48fdfb7). No pull request opened.

## 1. Your two corrections, as made

Your direct inspection was right. The 25 RC1 checks tested the files, not the choice of file at each size, so they could not see either gap. Run against RC1's own selection, the new boundary check finds **45 of the 100 cases** where the file RC1 pointed to does not meet the rule (9 size-and-surface combinations for each of the five products).

**1. Operational headers.** New files for every product, all with the wordmark entirely Midnight or entirely white and only the descriptor carrying the accent:

| New file | Wordmark | Descriptor | Use |
|---|---|---|---|
| `neutral-dark` | white | lifted accent (4.5:1 on Midnight), Sora Light | working screens on Midnight or dark, cap height 12 px and over |
| `neutral-small-light` | Midnight | accent, **Sora Regular** | working screens, light, under 12 px |
| `neutral-small-dark` | white | lifted accent, **Sora Regular** | working screens, dark, under 12 px |

`neutral-light` is unchanged. The sign-in and header rows of the [adoption guide](Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md) now say: sign-in uses `neutral-light` or `neutral-dark` (dark mode no longer uses `reversed`, which would bring back the red A); the preferred header lockup is 14 px cap height; if space is short step down to 12 px with the same file; below 12 px use the `neutral-small` file; below 10 px drop the lockup for the product icon with the product name as text in Inter.

**2. Reversed full-colour lockups.** I took your first option and supplied the file rather than only raising the minimum. A new `reversed-lifted` carries the first A in #CD5E74 and the descriptor in **Sora Light**, for a wordmark cap height of 12 to 19 px. The two thresholds now change in separate files and cannot be crossed: `reversed` is for 20 px and over (A #BE2E4B), `reversed-lifted` for 12 to 19 px (A #CD5E74, Light), `small-reversed` for under 12 px (A #CD5E74, Regular). I also kept your second option as a floor: under 10 px there is no lockup. The standalone wordmark rules are unchanged. Both thresholds use the **wordmark cap height**, as you asked.

## 2. The rule, in one place

| Use | Surface | Under 12 px | 12 to 19 px | 20 px and over |
|---|---|---|---|---|
| Full colour | Light | `small-light` | `light` | `light` |
| Full colour | Midnight or dark | `small-reversed` | `reversed-lifted` | `reversed` |
| Operational | Light | `neutral-small-light` | `neutral-light` | `neutral-light` |
| Operational | Midnight or dark | `neutral-small-dark` | `neutral-dark` | `neutral-dark` |

Each product now has **eleven** lockup variants (RC1: seven). The same rule is in the guidelines (chapter 4, [PDF](../../../brand/cardinal-identity/v1.0/guidelines/Cardinal_Brand_Guidelines_v1.0-rc2.pdf)), the adoption guide (section 3) and, for code, [`lockup-rules.json`](../../../brand/cardinal-identity/v1.0/products/lockups/lockup-rules.json). The light surfaces keep the first A in #B51232 at every size, so only the descriptor weight changes there.

## 3. Boundary check: what was tested

Five products × cap heights 11, 12, 16, 19, 20 px × light and dark × full colour and operational = **100 cases**. For each case the rule chooses a file, then the script reads that SVG and compares the actual first-A fill, the fill of the other letters, the descriptor fill and the descriptor weight with what the rule says the file must contain. Weight is identified by redrawing the descriptor in Sora Light and in Sora Regular and comparing the outlines, so a file cannot pass by being named correctly. It also checks contrast (descriptor at least 4.5:1; first A at least 3:1, and 4.5:1 under 20 px) on every surface the file is meant for. **Result: 100 of 100 pass.** The full results are in [`lockup-boundary-checks.csv`](../../../brand/cardinal-identity/v1.0/products/lockups/lockup-boundary-checks.csv). The checks run again on every build.

What this is not: it reads fills and outlines from the SVG files and calculates contrast. It is not a test with people, and a real screen at these sizes can still differ from a drawing.

**Connect** (the file the rule chooses, with what is inside it):

| Use | Surface | 11 px | 12 px | 16 px | 19 px | 20 px |
|---|---|---|---|---|---|---|
| full-colour | light | `small-light`<br>A #B51232<br>desc #4F3FC9 Regular | `light`<br>A #B51232<br>desc #4F3FC9 Light | `light`<br>A #B51232<br>desc #4F3FC9 Light | `light`<br>A #B51232<br>desc #4F3FC9 Light | `light`<br>A #B51232<br>desc #4F3FC9 Light |
| full-colour | dark | `small-reversed`<br>A #CD5E74<br>desc #8075D8 Regular | `reversed-lifted`<br>A #CD5E74<br>desc #8075D8 Light | `reversed-lifted`<br>A #CD5E74<br>desc #8075D8 Light | `reversed-lifted`<br>A #CD5E74<br>desc #8075D8 Light | `reversed`<br>A #BE2E4B<br>desc #8075D8 Light |
| operational | light | `neutral-small-light`<br>A #0B1628<br>desc #4F3FC9 Regular | `neutral-light`<br>A #0B1628<br>desc #4F3FC9 Light | `neutral-light`<br>A #0B1628<br>desc #4F3FC9 Light | `neutral-light`<br>A #0B1628<br>desc #4F3FC9 Light | `neutral-light`<br>A #0B1628<br>desc #4F3FC9 Light |
| operational | dark | `neutral-small-dark`<br>A #FFFFFF<br>desc #8075D8 Regular | `neutral-dark`<br>A #FFFFFF<br>desc #8075D8 Light | `neutral-dark`<br>A #FFFFFF<br>desc #8075D8 Light | `neutral-dark`<br>A #FFFFFF<br>desc #8075D8 Light | `neutral-dark`<br>A #FFFFFF<br>desc #8075D8 Light |

**Procurement** (provisional name):

| Use | Surface | 11 px | 12 px | 16 px | 19 px | 20 px |
|---|---|---|---|---|---|---|
| full-colour | light | `small-light`<br>A #B51232<br>desc #3C7A2A Regular | `light`<br>A #B51232<br>desc #3C7A2A Light | `light`<br>A #B51232<br>desc #3C7A2A Light | `light`<br>A #B51232<br>desc #3C7A2A Light | `light`<br>A #B51232<br>desc #3C7A2A Light |
| full-colour | dark | `small-reversed`<br>A #CD5E74<br>desc #5B8F4C Regular | `reversed-lifted`<br>A #CD5E74<br>desc #5B8F4C Light | `reversed-lifted`<br>A #CD5E74<br>desc #5B8F4C Light | `reversed-lifted`<br>A #CD5E74<br>desc #5B8F4C Light | `reversed`<br>A #BE2E4B<br>desc #5B8F4C Light |
| operational | light | `neutral-small-light`<br>A #0B1628<br>desc #3C7A2A Regular | `neutral-light`<br>A #0B1628<br>desc #3C7A2A Light | `neutral-light`<br>A #0B1628<br>desc #3C7A2A Light | `neutral-light`<br>A #0B1628<br>desc #3C7A2A Light | `neutral-light`<br>A #0B1628<br>desc #3C7A2A Light |
| operational | dark | `neutral-small-dark`<br>A #FFFFFF<br>desc #5B8F4C Regular | `neutral-dark`<br>A #FFFFFF<br>desc #5B8F4C Light | `neutral-dark`<br>A #FFFFFF<br>desc #5B8F4C Light | `neutral-dark`<br>A #FFFFFF<br>desc #5B8F4C Light | `neutral-dark`<br>A #FFFFFF<br>desc #5B8F4C Light |

**Pictures.** Enlarged 2×, each row labelled with the file used:

![Connect, full colour](images-rc2/lockup-proof-connect-full-colour-enlarged.png)

![Connect, operational](images-rc2/lockup-proof-connect-operational-enlarged.png)

![Procurement, full colour](images-rc2/lockup-proof-procurement-full-colour-enlarged.png)

![Procurement, operational](images-rc2/lockup-proof-procurement-operational-enlarged.png)

At actual size (one CSS pixel per design pixel, both products, both uses):

![Actual size](images-rc2/lockup-proof-actual-size.png)

## 4. Everything updated together

| Item | RC2 |
|---|---|
| Generator | `source/release/assets.py` (`lockup()` gains the lifted and dark-neutral cases), `lockup_rules.py` (the rule), `lockup_boundary.py` (check and proofs), `build_release.py`, `make_release.py` |
| Guidelines | [PDF](../../../brand/cardinal-identity/v1.0/guidelines/Cardinal_Brand_Guidelines_v1.0-rc2.pdf), 28 pages (RC1: 27): selection table, contents-of-each-file table, header rule, proofs, changelog |
| Adoption table | [Adoption guide](Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md): sections 1, 3, 4 and the checklists |
| Manifest | [`MANIFEST.csv`](../../../brand/cardinal-identity/v1.0/MANIFEST.csv): **495 files** (RC1: 428), each with purpose, background, size, version, status and checksum |
| Checks | [`CHECKS.md`](../../../brand/cardinal-identity/v1.0/CHECKS.md): **29 pass, 0 fail** (RC1: 25). New: all eleven lockup files exist for every product; the 100-case boundary check; contrast in every case; identical wordmark outlines across the full-colour variants |
| ZIP | [`Cardinal_Brand_Assets_v1.0.0-rc2.zip`](../../../brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0-rc2.zip), 13.2 MB |
| Rebuild | one command, `source/release/make_release.py`. Rebuilt twice from a clean folder: every SVG, PNG, HTML, JSON, CSV and CSS file was identical; only PDFs, Office files and static fonts differ, by embedded timestamps |

**New paths** (each for all five products, `products/lockups/svg/cardinal-<product>-lockup-<variant>.svg`, plus PNGs at 480 and 960 px wide for `reversed-lifted` and `neutral-dark`, and 240 and 480 px for the two `neutral-small` files): `reversed-lifted`, `neutral-dark`, `neutral-small-light`, `neutral-small-dark`. Also `products/lockups/lockup-rules.json`, `products/lockups/lockup-boundary-checks.csv` and five proof pictures in `guidelines/figures/`.

**RC1 is preserved**, not overwritten: the whole RC1 library is in [`downloads/Cardinal_Brand_Assets_v1.0.0-rc1.zip`](../../../brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0-rc1.zip), and the RC1 guidelines, checks, manifest and its seven lockups per product are in [`archive/rc1/`](../../../brand/cardinal-identity/archive/rc1/) for side-by-side comparison. The RC1 response now points there.

## 5. Your decisions and parallel work, point by point

- **Trade colour.** Recommendation stands: ochre #8B6A00 on light, #997C1F on Midnight. Olive stays in every file as the provisional reference until the founder chooses. The Trade tile is the steps glyph and the name is always in the lockup, so nothing relies on colour alone. *Founder's choice, still open.*
- **16 px corporate A and neutrals.** The heavy 16 px small cut is kept. The templates' neutrals #475467 and #D0D5DD stay provisional, pending the application design system.
- **Public names.** Payments is Cardinal Connect (a final decision in your brief). Midas HCM to Cardinal People is still **my assumption**: nothing I could read in the Payments repository confirms it, so I ask Strategy to confirm or correct it. KenTender to Cardinal Procurement and the name itself remain provisional. No repository, package, API or data renamed.
- **Statements.** I took out wording that could imply Connect produces customer statements: the adoption specimen (now “Outbound document” with a placeholder title and placeholder notification text, file renamed `03-document-and-email-before-after.png`), the adoption paragraph (it now says which outbound documents Connect sends is for the Connect team to confirm), and a sample sentence in the guidelines' typography page that described a statement of account.
- **Legal fields.** Still placeholders. No registered name or contact detail has been added.
- **Not done, recorded separately** (also in `CHECKS.md`): templates opened in native Word and PowerPoint; the signature in Outlook, Gmail and Apple Mail; app icons on real phones; a printer proof and real CMYK values; testing with colour-blind users; signage fabrication proofs; trademark, domain and social clearance (Strategy). None of these needed to delay the artwork correction.
- **Website.** I saw Strategy's new website brief (commits `b9b69db`, `28ea48b`). I have **not** started it; this handoff is the identity correction only.

## 6. Things to know

- RC2 changes behaviour in one place a product team will notice: **dark mode sign-in and headers move from `reversed` to `neutral-dark`**, so the wordmark is all white and the red A disappears there. That is the one-colour CARDINAL with an accented descriptor that your review says the adoption guide requires, and I think it is right for working screens; marketing and documents on dark keep the red A.
- At 12 px cap height the Light descriptor stroke is 0.75 px. That is where the weight changes, as in RC1; it is a drawing-based threshold, not a tested one.
- My reading of “below 20 px” as the wordmark's cap height (about 180 px of wordmark width) is now consistent in every file, and your review confirmed using cap height for both thresholds.

## 7. Decisions requested

1. Accept RC2 for final packaging, or name what else to correct.
2. Trade hue: ochre (recommended) or olive. *Founder.*
3. Confirm or correct Midas HCM → Cardinal People as the public display mapping. *Strategy.*
4. Direct whether the website Round 1 study should start now. *Owner.*
