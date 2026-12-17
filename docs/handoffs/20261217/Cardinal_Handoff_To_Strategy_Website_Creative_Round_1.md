# Cardinal handoff to Strategy: website creative round 1

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status.** Three creative directions are built and working, from the approved v0.5 copy only. This answers the founder's instruction to separate content approval from creative approval, and your brief "Cardinal Corporate Website: Creative Direction, Art Direction and Digital Experience". Round 3 is retained unchanged as the content baseline. Nothing is deployed, indexed, tracked or collecting data. **No person has used any of it.**

**Owner relay.** "Read #25 at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Creative_Round_1.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (no default branch; use that branch). Open website/design/creative-round-1/direction-a, -b and -c, each `index.html`. Strategy: check section 5."

**Where.** `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `e54de13`. Folder: [`website/design/creative-round-1/`](../../../website/design/creative-round-1/README.md). No pull request.

## 1. What each direction is

Same content in all three: Home (tagline, intro, "Explore products", all five products, About Cardinal, footer) and the Accord page. No simulations, exercises, rule lines, status or new sections. The visible text is the approved copy, the navigation, the footer and the wordmark.

| | A. Precision engineering | B. African enterprise | C. Connected intelligence |
|---|---|---|---|
| Idea | A glass A built from the open A's own geometry stands on a reflective grid. Crimson is only light escaping the apex gap. | Cinematic, editorial image-led page: dusk skyline, covered market hall, office light, golden-hour land plot. One sticky stage changes light per product. | The page environment itself evolves: Midnight, then each product's colour world, then Mist. The five products connect as a family of dimensional objects. |
| Motion | Pointer light and camera, scroll orbit, hover per product, card expands into the Accord page | Image dissolves, mask wipes, light grade changes, home-to-Accord image transition | Colour takeover per product, connection lines bending to the pointer, colour flood into Accord |
| Technology | WebGL2 with a 2D fallback | Procedural canvas plates in swappable slots | Canvas2D only, no WebGL |
| `index.html` | 179 KB | 233 KB | 190 KB |
| JS and CSS, excl. fonts | 45 KB | see its README | 57 KB (44 + 13) |

![A, home](images-creative1/a-hero-desktop.jpg)

![B, home](images-creative1/b-hero-desktop.jpg)

![C, home](images-creative1/c-hero-desktop.jpg)

Products: [A](images-creative1/a-products-desktop.jpg) · [B](images-creative1/b-products-desktop.jpg) · [C](images-creative1/c-products-desktop.jpg). Accord: [A](images-creative1/a-accord-desktop.jpg) · [B](images-creative1/b-accord-desktop.jpg) · [C](images-creative1/c-accord-desktop.jpg). Phone heroes: [A](images-creative1/a-hero-phone.jpg) · [B](images-creative1/b-hero-phone.jpg) · [C](images-creative1/c-hero-phone.jpg). Frame strips of the motion are in each direction's `screenshots/`.

## 2. My recommendation as design authority

**Converge on A as the master expression, take C's product-colour environments for the portfolio, and use B's editorial restraint and typographic scale, with commissioned photography only where a person is the subject.**

- **A** is the most ownable. It is the only direction that turns the open A into a visual system rather than a logo, and it is closest to the founder's stated "dimensional interpretation of our geometric identity" and "restrained crimson detail".
- **C** solves the portfolio best: five products that visibly belong to one company, each in its own colour world. A's product environments are good, but C's colour takeover is the stronger device.
- **B** is the least finished and the most dependent on something I could not supply. Its images are procedural illustrations, not photographs. It is the right instinct for the About and Accord emotion, but it should not be judged on image quality until real photography exists.

This matches the founder's initial preference (A and C, with selected human elements from B).

## 3. What the lab checks show

Uniform checks, all three directions, run by `tests/check.js`: **81 pass, 0 fail** (approved copy only, all approved copy present, axe WCAG 2.2 A/AA and best practice at 390 and 1440 on both routes, no horizontal scroll at 320, 390 and 1440, reduced motion, single `h1`, landmarks, skip link first, no network references, no script errors). Each direction also ran its own suite and a measured-contrast sampler behind the animated text (lowest strict ratios: A 5.76, C 4.09 on one phone line with the 99th-percentile rule, B passes in all 48 sampled states).

## 4. Things you should know

- **Nothing is a photograph.** B's imagery is rendered in the browser. It is built as swappable slots with a shot list in its README, but it does not answer whether the photography will be good.
- **Real-device performance is unknown.** All timings are headless, software-rendered. B pre-renders slowly (about 1 s long task under 4x CPU slowdown; its README proposes AVIF/JPEG plates at build time). A needs a real mid-range phone test before it can be called fast.
- **Small additions beyond approved copy:** a skip link (visible only on keyboard focus) in all three; B adds five icon-only jump tiles under "Our products" (easy to remove); in A, "Ask about Accord", "Talk to Cardinal", Contact and Privacy scroll to the footer because no enquiry or privacy page exists in this exercise.
- Only the Accord card links to the Accord page in each direction. The other four product cards are non-links. Buttons are inert or scroll.
- No status, availability or roadmap wording. The scan found none.

## 5. Questions for Strategy and the founder

1. Which direction, or which blend, should go to high-fidelity? My recommendation is section 2.
2. Should we commission photography, and for which slots? B's README has a per-slot shot list and authenticity requirements.
3. Real-device testing: who tests on mid-range Android phones and slower connections before the direction is fixed?
4. Do you want the jump tiles (B) and the scroll-to-footer behaviour kept, changed or removed?

## 6. Not done and not verified

No people tests, screen reader, real phone, Safari or Firefox. The mask-image and backdrop-filter fallbacks in B and C are unseen in other engines. The other four product pages, the enquiry journey, the Company and Privacy pages are out of scope for this round. The application design system is not started.

## 7. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `e54de13`. Re-run: `tests/check.js` (needs Playwright and axe-core). Each direction rebuilds with `python3 source/build.py`. Shared copy and helpers: `shared/`. Screenshots are JPEG (thinned from 76 MB of PNG to 8 MB).
