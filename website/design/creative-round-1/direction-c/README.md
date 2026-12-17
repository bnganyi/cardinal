# Direction C: Connected intelligence

Creative round 1, Cardinal website. One of three creative directions. Internal design document: this README is not website copy and nothing in it appears on the page.

Open `index.html` (one self-contained file, no network). Routes: `#/` (home) and `#/accord` (Accord page). Everything visible on the page is approved copy (CRD-WEB-002 v0.5, word for word), the navigation (Products, Company, Contact), the footer (Products, Company, Contact, Privacy) and the approved wordmark. No other text was added.

## 1. Concept

The five products are not five brochures; they are five parts of one system. The page behaves like an environment that responds to where you are in it.

- **The environment evolves as you scroll.** The hero is Midnight. Each product row takes the whole environment over in that product's colour world (deep base mixed from Midnight and the product's accent, a pool of light that follows the product's object, product-specific hairline patterns). The about and credit-union sections rise as a Mist sheet with an angled top edge (the 21 degree open-A leg angle from the identity). Midnight to product-coloured light to Mist is the journey.
- **Connections between the products.** Fine curves link the five product objects. They form as each row is reached and bend toward the pointer. On a phone they become a left spine. They are abstract: they depict no data flow and nothing live.
- **Dimensional illustrations.** Each product is an abstract constructed object (People: rings and nodes; Accord: stacked strata; Connect: flowing hexagonal nodes; Trade: stepping cells; Procurement: brick-bonded plates with brackets). The hero is a constellation of the five around the Cardinal A. They are drawn by a small software 3D renderer on Canvas2D: extruded prisms, perspective camera, per-face lighting, soft stacked-stroke shadows, ground rings and travelling light dots. They turn gently toward the pointer.
- **Home to Accord transition.** Clicking the Accord card floods the screen from the click point in Accord's base colour, swaps the route underneath, focuses the Accord heading and fades out. Back works. Opening `#/accord` directly has no transition.

## 2. Rationale

- The brief asks for a captivating site that does not read like a brochure, using only approved copy and no demonstrations. With the words fixed, the design has to carry the idea. Colour takeover, light and constructed objects say "a family of products that belong together" without a sentence of claim.
- Techniques studied and re-expressed, not copied: scroll-driven colour environments and light that follows content (the kind of staging seen on the best fintech and developer-tool sites), choreographed route transitions, and pointer-responsive depth. Here they use only the approved palette, the 21 degree angle from the A, the crimson hairline, Sora and Inter.
- Pure Canvas2D, no WebGL and no libraries: smaller, no GPU dependency, no fallback to maintain, and the stills and the live view come from the same code.

## 3. Strengths

- Clear story of unity: the five products share one environment, one light and one angle.
- The product pages and the home page feel like the same place; the flood transition reinforces that.
- Light on the wire: 190 KB for the whole page including fonts; JS 44 KB and CSS 13 KB.
- The reduced-motion version is a composed still, not a broken animation.
- Strong for a wide screen, workable on a phone.

## 4. Weaknesses

- The illustrations are abstract. They make the products feel related but say nothing about what each product does; the approved copy has to do that alone.
- The hero depends on the pointer for its second state. On touch screens it stays in its resting pose.
- The page is darker and more dramatic than the other directions; the mid-page Mist sheets are the only relief.
- The Trade object sits partly behind the Cardinal A's right leg in the hero, a natural depth occlusion that could read as untidy.
- The hero crimson hairline can graze text at some widths (contrast still passes).

## 5. Risks

- A canvas environment is more to maintain than static CSS. A new product means a new object, a new world and a new pattern.
- Twenty or more products would crowd the five-object constellation; the hero arrangement does not scale past about seven without redesign. The product rows scale; the hero does not.
- The look is bespoke. Without the engine's author, small changes are slower than in a plain CSS site.
- Visual drama can outweigh the copy. The approved text is quiet; the page must not make it look timid.

## 6. Performance budget (measured)

| Item | Measured | Budget |
|---|---|---|
| index.html (everything, including fonts) | 190 KB (194,297 bytes); 115,044 bytes gzip | not set |
| JS (engine, scenes, environment, app) | 44 KB | JS + CSS excluding fonts about 450 KB |
| CSS | 13 KB | (together with JS: 56 KB) |
| Network requests | 0 | 0 |
| Environment frame, 1440, software rendering | 6.1 ms (+0.8 ms per visible illustration) | 16.7 ms |
| Phone layout, full frame, software rendering | 4.7 ms | 16.7 ms |

Timings are from headless Chromium with no GPU, a pessimistic proxy. They are not measurements on real devices.

## 7. Motion and how it degrades

- `prefers-reduced-motion`: no animation loop; a composed still is drawn once; worlds switch instantly; entrance reveals are visible at once; the route change is instant with no flood.
- Hidden tab: the animation loop stops (0 frames in 0.5 s) and resumes when the tab is shown.
- Off-screen: only illustrations currently visible are drawn.
- Pixel ratio capped at 1.5 on desktop and 1.25 below 700 px (checked: a 3x phone gets 1.25).
- No WebGL, so there is no WebGL fallback to build.
- `backdrop-filter` is used for the solid header bar after scrolling; where unsupported the bar is still opaque enough to read.

## 8. How real product screens would slot in (internal note only)

If the team later supplies approved product screens, they would replace the abstract objects as flat planes inside the same scene: the renderer already draws planes with perspective, lighting and shadow, so a screen would be placed on a prism face, keeping the same camera, light and hover turn. Nothing on the page today depicts real screens, data, transactions or customers. This note is for the design team and must not be turned into page copy.

## 9. Quality checks and honest limits

Lab result (`tests/results.md`, `tests/results.json`, from `tests/run-tests.js`): **44 pass, 0 fail, 3 informational**. Covers: no script errors and no network requests; copy fidelity on both routes at 1440 and 390 (every visible text node approved, every approved passage present word for word, no status or roadmap wording, only the Accord card linking to the Accord page); axe-core zero violations on both routes at 390 and 1440; contrast measured against the real rendered background (lowest strict ratio on any text line 4.09 against a 4.5 target, passing by the 99th percentile rule; most lines 5.70 or higher); no horizontal scroll from 320 to 1920 px; keyboard order and visible focus; mobile menu; routing and Back; reduced motion; frame time; loop pause; weight; fonts.

Declared exception to the copy rule: the skip link "Skip to content" is visible only when focused by keyboard.

Not verified:
- No person has used the page. No real phones, no other browsers (Chromium only), no screen reader.
- Frame timings are software-rendered, not real-GPU or real-device figures.
- axe reports three colour-contrast items to review on each route at 1440; they are covered by the pixel-sampling contrast check, not by a person.
- Fonts are subset to Latin only.
- The Contact and Privacy links and the call-to-action buttons are inert. Procurement, People, Connect and Trade have no pages of their own.
- Cross-browser behaviour of the clip-path flood and `backdrop-filter` has not been tested outside Chromium.

## 10. Files

- `index.html`: the built page.
- `source/page.html`, `source/style.css`, `source/engine.js`, `source/scenes.js`, `source/env.js`, `source/app.js`, `source/build.py`: source. Rebuild with `python3 source/build.py` (reads `../shared/content.json` and `../shared/lib.py`).
- `tests/run-tests.js`: lab checks (needs axe-core on `NODE_PATH` and Playwright). `tests/make-screenshots.js` and `tests/stitch.py`: screenshots.
- `screenshots/`: 14 views at 1440 and 390: hero in two states, the five product takeovers, about, Accord top and full page, reduced-motion hero and Accord, scroll-evolution strips and home to Accord transition frames.
