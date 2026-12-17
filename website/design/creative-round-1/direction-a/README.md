# Direction A: Precision engineering

Internal design note for the creative round. Not website copy. Open `index.html` (one self-contained file, no network). Routes: `index.html` (homepage) and `index.html#/accord` (representative product page). `index.html?gl=0` forces the no-WebGL fallback.

## Concept

The open A is treated as a construction rule, not a logo to repeat. Two sheared legs lean to a narrow gap at the apex. Everything else in the scene is built from the same primitive: sheared boxes, thin sheets and hairline edges on a midnight floor with a faint grid and a mirror reflection.

- **Homepage hero:** a large glass A stands on the floor. Wide translucent strata and two vertical planes pass through and around it, read as connected systems seen edge-on. Small nodes sit on the legs. The only crimson on the page is light escaping the apex gap and a faint pool on the floor beneath it.
- **Five products:** each gets its own composed environment from the same grammar, in its on-midnight accent: People as a network of nodes, Accord as accumulating layers with the A behind, Connect as two facing legs with flows crossing the gap, Trade as a structured grid of stock blocks, Procurement as nested interlocking frames.
- **About:** the two legs close toward each other as you scroll, and the crimson slit sharpens as the gap narrows. The Accord page closes on the same figure.
- **Technique borrowed in spirit, not copied:** Linear's restraint and edge-light treatment of surfaces, Vercel's geometry and grid floor, Resend's single-colour confidence on a dark canvas. The A grammar, the strata and the product environments are Cardinal's own.

## Motion and interaction (all working in `index.html`)

- **Choreographed entrance:** legs rise one after the other, strata and planes arrive, headline words reveal in sequence, the crimson light comes on last (`screenshots/12-motion-strip-hero-entrance.jpg`).
- **Pointer depth:** light and camera follow the pointer; on touch or an idle pointer the light drifts on its own (`14-motion-strip-pointer-response.jpg`).
- **Scroll evolution:** camera orbits and dollies, strata separate, gap widens (`13-motion-strip-scroll-evolution.jpg`). About and the Accord stack are driven by section progress.
- **Product hover/focus:** per product: People spreads and lights the links, Accord lifts its layers, Connect speeds the packets, Trade slides a row, Procurement aligns the frames. Border and glow take the product colour.
- **Home to Accord:** the product art expands from its card to full screen, then dissolves into the Accord hero, whose own intro plays (`15-motion-strip-home-to-accord.jpg`). Back and forward use a short cross-fade.

## How motion degrades

| Condition | Behaviour |
|---|---|
| `prefers-reduced-motion` | One composed static frame per scene, no parallax or scroll evolution, no veil, no word reveals, no CSS animation. Render loop idle (0 frames in 1.5 s measured). See `10-reduced-motion-hero.jpg`. |
| No WebGL2 | The same scenes are painted by a small 2D projection fallback (`11-no-webgl-hero.jpg`). |
| Hidden tab | Loop stops (0 frames while hidden). |
| Off-screen scenes | Not rendered (only on-screen targets draw). |
| Small or low-power devices | Device pixel ratio capped at 1.5 (2 on large screens), fewer nodes, smaller strata; resolution steps down automatically if the shared context averages over 22 ms per frame. |

## Performance budget (measured)

| Item | Measured | Budget |
|---|---|---|
| `index.html`, total | 179 KB (110 KB gzip) | n/a |
| CSS + JS, excluding fonts | 45 KB | about 450 KB |
| Fonts (Sora, Inter, subset woff2, inlined) | 117 KB | n/a |
| External requests | 0 | 0 |
| DOMContentLoaded / first scene drawn | 64 ms / 229 ms in headless Chromium, software GL | n/a |

One WebGL context renders every scene into a shared canvas and copies the result to each element's own 2D canvas, so scrolling stays native and context count stays at one. No three.js: the engine is about 14 KB of hand-written WebGL2.

## Checks run (headless Chromium, software GL)

`tests/results.md`: 42 pass, 0 fail. Includes: no console errors; no external requests; no horizontal scroll at 320, 360, 390, 768, 1024 and 1440 px on both routes, and at 200% root font size at every width up to 768 px; every visible text block is word-for-word approved copy (`../shared/content.json`); no status or rollout wording; axe-core (WCAG 2.2 A/AA and best practice) with 0 violations at 390 and 1440 px on both routes; keyboard order starts at the skip link and every stop shows a focus outline; Enter on the Accord card changes route and moves focus to the heading; Back returns; reduced-motion, no-WebGL and hidden-tab behaviour; touch targets at least 24 px.

`tests/contrast-results.txt`: worst-case text contrast over the animated scenes, measured behind the text with the text hidden: 593 element samples over 78 states (both routes, 1440 and 390 px, three pointer positions each). Lowest measured 5.76:1; no failures. Small text in product colours uses lifted tints computed to hold at least 6:1 on the lightest panel tone.

## Strengths

- The most direct expression of the approved identity: the A is the generator of every image.
- Distinct product environments that still belong together.
- Small, fast, self-contained; degrades cleanly.
- Minimal copy dependence: nothing here needs words beyond the approved text.

## Weaknesses and risks

- **Cool and technical.** It signals engineering confidence well. It says less about the people and organisations Cardinal serves; that is where Direction B is stronger.
- **Reads as software-adjacent.** Glass and grid are a familiar vocabulary for developer tools. Cardinal's business audience may expect warmth; the combination with B's human imagery would address this.
- **Three-dimensional language ages.** Translucent sheets and edge lines are current now. The crimson-through-the-gap idea is more durable than the rendering style.
- **Product environments are abstractions.** They suggest what each product does (people network, layers, flows, stock, frames) but do not show product screens. Real screens, when approved for use, should replace or sit beside them.
- **Heavier on low-end phones than a static page.** Mitigated, not eliminated, by the measures above.

## What production would need (internal)

- Real-GPU profiling on mid-range Android and iOS devices; the adaptive resolution thresholds here are untested outside software rendering.
- Safari, Firefox and older Chromium testing (WebGL2 and `mask-image`, `color-mix`, `:has` are used).
- Screen-reader and switch-control testing with people; focus order review for the route transition.
- A decision on the placeholder "Contact" and enquiry destinations: every enquiry button currently scrolls to the footer.
- Poster image and meta/social images for sharing; indexing remains off (`noindex`).
- Real product imagery if and when approved for public use.

## Limits of what was verified

- Only software-rendered headless Chromium. No real GPU, no phone, no Safari or Firefox.
- No testing with people, screen readers or other assistive technology.
- Frame rate on real hardware is unmeasured. The 229 ms first-draw figure is software rendering and is not representative.
- Contrast was measured by pixel sampling across 78 states, not exhaustively; fast pointer movement across all positions was not swept.
- Pointer and scroll behaviour was exercised programmatically, not by hand on a trackpad or touch screen.

## Content exceptions

- A visible-on-focus "Skip to content" link (functional accessibility label, not marketing copy).
- Every enquiry button ("Ask about Accord", "Talk to Cardinal") and "Contact" in the navigation scroll to the footer, which holds the approved footer links. "Privacy" also goes to the footer because no privacy page exists in this exercise.
- Accessible names (`aria-label`) on the wordmark links.

## Files

`index.html` · `source/` (`page.html`, `style.css`, `engine.js`, `scenes.js`, `app.js`, `build.py`) · `tests/` (`run.js`, `contrast.js`, `contrast.py`, `make-screenshots.js`, `results.md`, `results.json`, `contrast-results.txt`) · `screenshots/`

Rebuild: `python3 source/build.py` (needs `fontTools` and `brotli`). Checks: run `tests/run.js` with Playwright and axe-core on `NODE_PATH`.
