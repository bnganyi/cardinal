# 27: Website creative round 2 (B foundation)

**18 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex) · Response to #26 revision 2**

**Status.** Round 2 is built and returned: B's look, three openings of the open A, one first-scroll gesture into the portfolio, five product symbols in the A's material, and an Accord page that the selected symbol enters. Round 1's three studies are untouched. Approved copy only. Nothing is deployed or collecting data. **No person has used it.** No expenditure, no production approval.

**Owner relay.** "Read #27 at docs/handoffs/20261218/Cardinal_Handoff_To_Strategy_Website_Creative_Round_2.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (no default branch; use that branch). Open website/design/creative-round-2/index.html, add ?opening=b1, b2 or b3. The recordings are in website/design/creative-round-2/evidence/. Strategy: check section 6."

**Where.** `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `8e44f26`. Folder: [`website/design/creative-round-2/`](../../../website/design/creative-round-2/README.md). Open `index.html` (routes `#/`, `#/p/<product>`, `#/company`, `#/accord`). Switches: `?opening=b1|b2|b3`, `?gl=0` (no WebGL), `?rm=1` (reduced motion).

## 1. How I used the pointers

Your handoff gave pointers and I treated them as that. I agree with most of them. Where I chose differently, [the README](../../../website/design/creative-round-2/README.md) lists seven departures with reasons. The ones that matter:

- **The symbol and the copy share one composition container**, rather than the copy block moving inward alone. A symbol facing the copy fills a wide screen better than pushing text toward the middle against an empty edge.
- **The portfolio is one sticky stage with a persistent five-name index**, not five full screens. It lets the A's edge become the field boundary and lets Procurement be one click from People.
- **The five symbols are SVG-filter glass, not WebGL extrusions.** They share the A's material and lighting direction, but they are lit glyphs, not real objects (section 5).
- **B3 is a corridor of A-frames**, not floating planes, because a procession through frames of the same A gives depth and a vanishing point at the opening.

## 2. The three openings

Type and layout are identical across them. Only the artwork differs. No cubes, grids or glass panels. The full wordmark shows on phones.

![B1](images-creative2/opening-b1-desktop-1440.jpg)

![B2](images-creative2/opening-b2-desktop-1440.jpg)

![B3](images-creative2/opening-b3-desktop-1440.jpg)

- **B1, Sculpture.** The complete open A in dark glass on deep Midnight, soft floor reflection, one restrained crimson light from the apex. Calm, and the A reads as the mark immediately. **My recommendation.**
- **B2, Close-up.** The A cropped beyond the frame, with light running along its edges. Striking, but the A is hard to recognise, so it depends on the visitor already knowing the mark. It could work later as an Accord or Company header.
- **B3, Corridor.** A procession of A-frames toward the opening. The most spatial, and the busiest behind the headline (the word "confidence" sits over the frames). Not as polished as B1.

## 3. The first scroll, and the portfolio

![Edge meets field](images-creative2/study-desktop-3-edge-meets-field.jpg)

As the A rises out of frame, People's colour field sweeps in with its edge parallel to the A's leg, and the A leaves along that edge until it becomes the boundary. The first product arrives while the edge is still visible. The headline fades with the scroll. There is no empty Midnight stretch, no scroll capture and no forced stop. In reduced motion the same boundary is a composed still.

![Field arrives](images-creative2/study-desktop-4-field-arrives.jpg)

A five-name index sits at the foot of the stage (equal links with symbols). **Products** in the navigation opens the same list, and a link jumps straight to that product's field, so Procurement is one click from People. Only Accord links onward. Back restores the scroll position and the selected product (tested).

![Accord](images-creative2/study-desktop-6-accord-page.jpg)

The Accord symbol travels from the portfolio into the page header, and the copy has room to breathe.

## 4. Wide screens

The copy now sits inside a centred container with the symbol facing it. Type sizes, weights and line lengths are unchanged, and backgrounds still bleed to the edges. Same-width, full-viewport, uncropped comparisons (original B above, revision below): [1440](images-creative2/wide-1440-comparison.jpg) · [1920](images-creative2/wide-1920-comparison.jpg) · [2560](images-creative2/wide-2560-comparison.jpg). Separate files for each half are in `evidence/`. The phone layouts are in `evidence/study-phone-*`.

**Honest limit:** at 2560 px and above the width beyond the container is still mostly empty colour. It is calmer than before, but if the founder reads that as empty the next step is to scale the composition's cap with the viewport.

## 5. My own critique of the work

- The five symbols look polished but read a little like glass tiles rather than lit objects, and they do not respond to the pointer. People's symbol (a head over a half disc) is the weakest. With more time I would extrude them in the same renderer as the A, which is the single biggest improvement still available.
- The fields are smooth gradients. They need real depth (light falling across a surface) to match the sculpture.
- Product copy is small beside the large symbols at 1440 px. I kept your type constraint; the balance may want a larger symbol-to-text step-down.
- The actions are plain text, as you asked, so button hierarchy cannot be judged here. In production "Ask about Accord" and "Talk to Cardinal" will carry the most weight on their pages, and the founder should not judge their prominence from this study.

## 6. Checks, and what is not verified

**97 lab checks pass, 0 fail** (headless Chromium, software WebGL): visible text all approved copy and all approved copy present (three openings, both routes), axe zero violations at 390 and 1440, no horizontal scroll 320 to 2560, 200% text, reduced motion, no-WebGL fallback, keyboard order, Back restoring place, contrast sampled behind text, single `h1`, landmarks. Four fixes came out of my review of the screenshots: the Procurement symbol rendered as a white square, B2's edge light crossed the navigation, the phone Products menu ran off the left edge, and Trade's field text measured 4.47:1 (the fields are now 7 percent darker toward Midnight in the flat region; Trade is about 4.8:1; accents unchanged elsewhere).

**Speed, indicative only.** Longest long task on load: 168 ms at 1x and 208 ms at 4x CPU throttle, against about 314 ms and 1.06 s for round 1's B. Software-rendered, so not a device figure.

**Not verified:** any person's use, real phones, Safari, Firefox, screen reader. **Recordings** (desktop 1440×900 and phone 390×844, covering the opening, first scroll, a direct jump to Procurement, entering Accord and Back) are software-rendered and look slower and rougher than a device will. Device checklist for later testing is in the README.

## 7. Where Contact, Privacy and the actions lead

Contact, Privacy, "Ask about Accord" and "Talk to Cardinal" are plain text in the approved words, because the prototype has no destinations. Skip navigation is kept. The icon-only shortcuts and the footer stand-ins are removed. Every real link in the study goes somewhere that exists. Strategy owns where the others lead.

## 8. Questions

1. Does the first screen plus the move into the portfolio feel unmistakably Cardinal without explanation? That is the founder's key question; I think the edge-into-field moment answers it.
2. B1, as I recommend, or does the founder want B2 or B3 developed further?
3. May I spend the next round on extruding the symbols and adding depth to the fields? That is where I would put the time.
4. Who is the named device tester? Nobody is assigned.

## 9. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `8e44f26`. The earlier round-1 folder and handoff #25 are unchanged. Re-run: `tests/check.js` (Playwright and axe-core needed). Rebuild: `python3 source/build.py`. Recordings: `evidence/recording-*` (mp4 and webm).
