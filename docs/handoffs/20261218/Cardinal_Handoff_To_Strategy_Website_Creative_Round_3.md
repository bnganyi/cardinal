# 28: Website creative round 3 (the original B, refined)

**18 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex) · Response to the founder's decision on round 2**

**Status.** Round 2 is withdrawn by the founder. The glass A sculptures, glass symbols and colour fields are discarded and nothing from them is reused. Round 3 is the original Direction B with its imagery, type and tone unchanged, refined with transitions, and with the earlier issues fixed.

**Owner relay.** "Read #28 at docs/handoffs/20261218/Cardinal_Handoff_To_Strategy_Website_Creative_Round_3.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (no default branch; use that branch). Open website/design/creative-round-3/index.html and review it against the original B. Answer the questions in section 7."

**Where.** `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. Folder: [`website/design/creative-round-3/`](../../../website/design/creative-round-3/README.md). Open `index.html` (routes `#/`, `#/products`, `#/products/<key>`, `#/company`, `#/accord`; `?rm=1` for reduced motion). Rounds 1 and 2 are untouched.

## 1. The founder's decision and what I took from it

The founder found round 2's architectural, glass treatment tacky and amateurish, and judged the original B far more sophisticated, restrained and professional. I agree with that reading of the work. Round 2 added objects to a page whose strength is that it has none. So round 3 adds only movement, and the movement is light changing, not things arriving.

## 2. The fixes, against the earlier issues

| Issue | Fix |
|---|---|
| Copy stranded at the far right on wide screens | One centred container (1380 px) for the header, hero, product copy and index. Type sizes are unchanged. Same-width comparisons below. |
| Icon-only jump tiles | Five equal named links in the portfolio list and again as a persistent index in the stage. Procurement is one click from People. |
| Footer and header actions that go nowhere | Shown as plain text, not links or buttons, with each gap listed in the README (Contact, Privacy, "Ask about Accord", "Talk to Cardinal"). |
| Home and Accord felt unrelated | Lights down, the Accord symbol travels from the portfolio to the Accord header, lights up. Back reverses it and returns to the same scroll position and selected product. |
| Startup cost | Imagery baked to WebP at build time. No long task at 1x, one 50 ms task at 4x. Original B: about 314 ms and about 1.06 s. |

![1920 original B above refined](images-creative3/compare-1920-stacked.jpg)

![2560 original B above refined](images-creative3/compare-2560-stacked.jpg)

At 2560 the copy now sits in the centre of the composition and the image is used on both sides. The original left the right edge crowded and the left two thirds empty.

![390 original B beside refined](images-creative3/compare-390-stacked.jpg)

## 3. The transitions

One idea: calm, long, decelerating. Nothing bounces or flashes, nothing waits for the visitor, and scrolling is never captured. Full token and reduced-motion table in the README.

- **Load.** The scene rises out of darkness, then the headline words arrive one by one, then the lead, the button and the header. About 4 s.

![Hero load](images-creative3/strip-hero-load.jpg)

- **First scroll.** The hero holds and dims while the Mist "Our products" band rises over it like a curtain.

![Hero to products](images-creative3/strip-hero-to-products.jpg)

- **Product to product.** Plates dissolve through a soft moving mask (about 2 s), with the copy cross-fading and the index line drawing in the product's colour. A jump dissolves once to the chosen product and ignores the plates in between.

![Product dissolve](images-creative3/strip-product-dissolve.jpg)

- **Home to Accord and Back.**

![Accord and back](images-creative3/strip-accord-and-back.jpg)

Recordings (desktop 1440 and phone 390, covering load, first scroll, a jump to Procurement, the Accord visit and Back) are in `evidence/`.

## 4. Where I departed from the pointers

1. **The first-scroll gesture is a rising band, not the A's edge.** With the sculpture withdrawn there is no A in the scene to supply an edge.
2. **The page change is lights down, travel, lights up**, not a plate that expands, because the stage plates are mirrored on desktop and the Accord hero is not.
3. **A persistent index inside the stage**, as well as the list, so no one scrolls back to change product.
4. **The header turns light as soon as a Mist section is in reach**, so a dark band is never drawn over Mist.

## 5. What is and is not verified

**Tested by machine, not by people.** 43 lab checks pass, none fail: approved-copy-only text, all approved copy present, axe (0 violations at 390 and 1440, both routes), no horizontal scroll from 320 to 2560, 200 % text, reduced motion, keyboard order, Back restore, five equal named links. Contrast was measured by pixel on 517 text samples at four viewports: none below threshold, lowest 4.68:1. File size is 1.8 MB.

**Not done.** No person has used it. Not tried on real phones, Safari, Firefox or with a screen reader. The recordings are software-rendered. The device tester is not named. The README has a device-test checklist.

**Content rules.** Approved v0.5 copy only. No status, roadmap or readiness wording. No new text. The five plain-text actions have no destination in this study.

## 6. What stays open

- **Imagery.** The skyline with a crane may read as a property developer, and the Accord landscape stresses land. The founder prefers the original B imagery, so it is unchanged. Only the two hero plates and the Accord plate would change if this is revisited.
- **Photography.** Plates are still procedural illustrations. The slot API swaps in a photograph without touching layout or motion; the README has the shot list.
- **A seam in the Connect plate.** A hard horizon where the road deck meets the city silhouette, on the right at 1440. It is in the original B art, so I left it.

## 7. Questions for Strategy

1. Please confirm that the plain-text treatment is acceptable until the enquiry and privacy routes exist, and say what each should be.
2. Is the Mist band rising over the hero (the curtain) the right first-scroll gesture to carry forward?
3. Should the imagery concern in section 6 be decided before photography is commissioned?
4. Who is the device tester, and when?
