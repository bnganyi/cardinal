# Creative round 2: Direction B, revised (internal review pack)

Open `index.html` in a browser. It is one self-contained file (about 212 KB, fonts included, no network). Routes: `#/` Home, `#/p/people|accord|connect|trade|procurement` (direct to a product), `#/company`, `#/accord` (the Accord page).
Switches for review: `?opening=b1|b2|b3` (default b1), `?gl=0` (force the no-WebGL fallback), `?rm=1` (force the reduced-motion layout; the real `prefers-reduced-motion` setting does the same).

All visible text is Strategy's approved v0.5 copy, rendered by key from `../creative-round-1/shared/content.json`. No demonstrations, no new copy, no status or readiness wording. Exceptions: the keyboard-only "Skip to content" link, and actions with no destination in a prototype (Contact, Privacy, "Ask about Accord", "Talk to Cardinal") shown as plain text in the approved words (see Review notes).

Everything here is internal review material. It is not a release, has no analytics, and nothing in it is switched on.

## What this is

Handoff #26 asked for B's foundation (clean type, understated navigation, cinematic depth, tagline as dominant as the product names) with the skyline replaced by artwork derived from the open A, C's product colours, three alternative openings, one precise first scroll, a compact portfolio, and a wide-screen fix. This round does that and builds one working Home → Accord → Home study on the preferred opening.

### The three openings (typography and layout are identical across them)

| | Opening | What it is | When I would choose it |
|---|---|---|---|
| **B1** | Sculpture | The complete open A as a bevelled dark-glass object on a Midnight floor, one directed light, a soft reflection, a single restrained crimson glow near the apex. The pointer moves the light slightly. | Calm, ownable, reads as "the mark" at once. The recommendation. |
| **B2** | Close-up | The A cropped beyond the viewport so only the leg edges, the opening and one crimson sliver show; light reveals the chamfers. | Most abstract and expensive-looking, but the A is hard to recognise, and bright edge light crosses the navigation (a header scrim handles contrast). |
| **B3** | Architectural abstraction | A corridor of nine thin A-frame planes receding in depth with fog; crimson only at the far end. No literal buildings. | Most spatial and the strongest first impression of "systems". It needs the most polish and is the busiest behind the headline. |

### The first scroll (one gesture)

The page is a tall rig with a sticky full-height stage, so scrolling is ordinary: nothing is captured, held or snapped, and nothing waits for the animation.
1. The first field (People) sweeps in from the right behind the A. The boundary of the field is parallel to the A's right leg edge. I measure that edge angle from the renderer's projected geometry at load, so the two stay parallel at any viewport size.
2. At the same time the A travels up along its own edge direction. At `qStar` (computed per viewport) the boundary and the leg edge coincide: the A's edge *is* the edge of the product colour field.
3. The A leaves, the field fills the stage, and the People symbol and copy arrive while the glowing edge is still visible. Each later product repeats the same sweep from the right, at the same angle.
A five-link product index stays at the bottom of the stage the whole time (and a Products menu in the header lists the same five links), so any product is one click or one hash from anywhere.

### Portfolio

One sticky stage; colour changes through People #0B7285, Accord #8E2B70, Connect #4F3FC9, Trade #8B6A00, Procurement #3C7A2A. Each product symbol is the identity glyph rendered in the same dark polished-glass material as the A (an SVG filter stack: height map, specular and diffuse light tinted per product, rim light, faint reflection), so the five read as one family. Accord uses the split circle. Procurement is as findable as People: five equal links, no five full screens of scrolling to reach it.

### Product page (Accord)

Click the Accord title: the home symbol flies to the Accord page header (a 760 ms shared-element move), the page opens in Accord's colour, and the approved Accord copy follows with room to breathe. Back returns to the same scroll position and the same selected product (verified in the checks). "Ask about Accord" is plain text (no destination).

### Wide screens

Original B puts the copy block against the right edge, which leaves about two thirds of a wide screen empty. Here the copy sits inside a composition container (max about 1360 px) aligned with the header and the product index; colour fields and the A bleed to the edges. Type sizes, weights, line lengths and spacing are unchanged from B. Evidence: `evidence/wide-1440|1920|2560-comparison.jpg` (original on top, revision below, uncropped viewports at the same scale, caption strips only).

## Where I departed from the pointers

The handoff gave pointers, not a specification; these are the places I chose something other than the literal suggestion.

1. **Composition container, not only "move the block".** I did not just nudge the right-aligned block inwards. The symbol now takes the left half and the copy the right half of one container, because a symbol facing the copy fills the width better than pushing everything to the centre, and the pair stays balanced as the window widens. At very wide sizes it is still a fixed-width composition with bleeding colour, which is a limit (see What I would do next).
2. **A sticky stage with a persistent index instead of five full screens.** The brief allowed either. The stage has one advantage: the A's edge can *become* the field boundary and the next product can use the same edge. It also keeps the five names visible all the time.
3. **Symbols are SVG-filter glass, not WebGL extrusions.** The A is real extruded 3D (WebGL2). The five symbols are flat identity glyphs with a lit material, because extruding person/arrows/stairs/document shapes faithfully is far more code and risk (Accord's split circle and Procurement's masked glyph are not simple polygons), and the SVG version scales, prints and works with no WebGL. The cost: the symbols do not react to the pointer light.
4. **B3 is a corridor of A-frames**, not a set of floating or tilted planes. The brief said planes "derived from the A with depth and perspective"; a procession through frames of the same A gives depth, a vanishing point at the opening, and a clear identity link, and it avoids anything that reads as buildings.
5. **The header has a soft scrim.** Bright edge light in B2 crosses the navigation; a gradient behind the header text (fading out on light sections) keeps contrast above the threshold without a visible bar.
6. **Product colours were adjusted by 7 percent toward Midnight in the flat part of each field** so white text keeps at least 4.5:1 over the lightest pixels (Trade measured 4.47:1 before; it is 4.8:1 now). The identity accents are unchanged everywhere else.
7. **The Products menu on phones is a full-width panel**, not an anchored dropdown (the dropdown ran off the left edge at 390 px).

## Strengths, weaknesses, risks

- **Strengths:** the A does real work: it is the object in the opening and its edge drives the portfolio. One family of materials (A and five symbols). The page is light (CSS and JS about 53 KB, fonts 117 KB). Ordinary scrolling, direct access to every product, a still version that is composed rather than stripped.
- **Weaknesses:** the five symbols look good but a little like polished tiles rather than lit objects. People's symbol (a head over a half-disc) reads least clearly. Product copy is small relative to the large symbols at 1440 px. Fields are smooth gradients; they could carry more depth.
- **Risks:** WebGL2 is software-rendered in my lab, so real-device frame rate is unknown. The edge-parallel gesture depends on measuring the rendered A; if the renderer changes the A's projection the measurement logic must be re-run (it is automatic at load and on resize). Safari and Firefox are untested. Pointer light is a nicety with no touch equivalent.

## Performance (software-rendered headless Chromium; indicative only)

| Measure | Original B (round 1) | This revision |
|---|---|---|
| Long task on load, 1× | about 314 ms | longest 168 ms (2 tasks, 226 ms total) |
| Long task on load, 4× CPU throttle | about 1.06 s | longest 208 ms (3 tasks, 420 ms total) |
| Long tasks while scrolling, 1× / 4× | not measured | 0 / 3 (longest 61 ms) |
| Script + style (uncompressed) | not measured here | 53 KB (budget 450 KB) |
| File size | 228 KB | 212 KB |

Original B's long startup task came from generating its image plates procedurally at load. This version pre-renders nothing heavy: the A is a small mesh drawn by WebGL; the symbols are SVG filters. These numbers come from a software renderer, so GPU timing on a real phone is not measured here and is the main open item.

## Motion degradation

- **Reduced motion** (`prefers-reduced-motion`, or `?rm=1`): no pinned stage, no scroll choreography, no flight. The A is drawn once as a still; the five products are stacked sections with a static diagonal edge in their own colour; the index is a static row. The composition is designed, not a fallback.
- **No WebGL** (`?gl=0`, or when WebGL2 is unavailable): a composed 2D painter draws the A (edge-lit outline and reflection); the choreography is unchanged.
- **Phones:** full wordmark in the header, a smaller A, copy at the bottom of the stage, symbols above it (hidden below 660 px of height), the index as five icon-and-name tabs.

## Evidence

All in `evidence/` (stills are JPEG, uncropped viewports):
- `opening-b1|b2|b3-desktop-1440.jpg` and `-phone-390.jpg`: the three openings at rest.
- `study-desktop-*.jpg` and `study-phone-*.jpg`: the working study for B1 in seven steps (Home, first scroll, edge meets field, field arrives, Accord selected, Accord page, Back with place restored).
- `wide-1440|1920|2560-comparison.jpg` (plus the two uncropped originals each).
- `reduced-motion-still-1440.jpg`, `no-webgl-fallback-1440.jpg`.
- `recording-desktop-1440x900.mp4/.webm` and `recording-phone-390x844.mp4/.webm`, with contact sheets. Each shows: the opening at rest, the first scroll, People to Accord, the Products menu jumping straight to Procurement, the index back to Accord, entering the Accord page, Back with place restored. The recordings were made in a software-rendered browser, so the motion looks slower and rougher than it will on a real device; they show the sequence, not the final smoothness.
- `checks.md` / `checks.json`: the automated results below.

## Lab checks

`tests/check.js` runs on the built file. It checks, per opening and viewport (desktop and phone): every visible text node is approved copy and all approved copy is present, axe (WCAG 2.2 AA and best-practice) with zero violations, no horizontal scroll, no script errors. It also checks reflow at 320, 768, 1920 and 2560, 200% text, the Products menu inside the viewport, a real reduced-motion emulation, the no-WebGL fallback, keyboard (skip link first, Products menu with Enter and Escape and focus return), direct navigation to each product, history (Back restores place), landmarks and one visible h1, no roadmap or readiness wording, text/background contrast sampled from rendered pixels (body 4.5:1, large 3:1, at many positions and widths), and long tasks. See `checks.md` for the current run.
It is machine-tested, in one browser. Nobody has used it. No screen reader, real phone, Safari or Firefox.

## Review notes

- **R1, plain-text actions.** Contact, Privacy, "Ask about Accord" and "Talk to Cardinal" have no destination in a prototype, so they are plain text in the approved words, not links. Strategy owns what they lead to.
- **R2, footer.** Footer has the approved Products, Company, Contact, Privacy labels; the stand-in company line and legal text are removed (no approved wording).
- **R3, icon shortcuts.** B's icon-only tiles are gone. The five names are always visible text.
- **R4, "Unverified claim".** None added in this round; all claims are the baseline copy. Where Strategy's verification is outstanding it stays Strategy's to mark.
- **R5, photography.** None used or implied. No commission is needed for this direction.

## Device-test checklist (Design owns this; no named device tester yet)

Record device, browser, version, connection, and for each: first-load feel, scroll smoothness through the first gesture, jump to Procurement from the menu, Accord in and Back, text legibility on the colour fields, reduced motion.
1. A mid-range Android phone on a constrained mobile connection (Chrome).
2. iPhone Safari, current and one version back.
3. Desktop Safari, Firefox and Chrome with a real GPU, at 1440 and 2560.
4. Keyboard only: skip link, Products menu, index, Accord, Back.
5. A screen reader (VoiceOver or NVDA): heading order, the menu disclosure, the plain-text actions.
6. System reduced motion on, and a window resized through all widths.
7. Record any dropped frames during the first scroll and the Accord flight (browser performance panel or screen capture).

## Unverified

Real-device frame rate and battery; Safari and Firefox behaviour (WebGL2, `color-mix`, `clip-path` animation, `mix-blend-mode`); screen-reader behaviour; how the glass symbols look on low-contrast or very bright phone screens; whether People's symbol reads clearly to someone who has not seen the identity guide.

## What I would do next with more time

1. Replace the SVG-filter symbols with real extrusions in the same renderer as the A, so the pointer light and the reflections match, and test People's symbol alternatives.
2. Give the colour fields real depth (a slow, restrained light inside each field) instead of a soft gradient, and let the A's edge leave a faint trace across the whole stage.
3. Re-compose the product page so the symbol and the headline share the stage with a larger Accord object and a lit edge from the A, and design the next Accord sections with the same material.
4. Run the device checklist and tune the first gesture's timing against real frame rates; decide with data whether B1's pointer light is worth keeping on touch devices.
5. At 2560 px and above, use the extra width for the field edge and light rather than empty colour.

## Source

`source/build.py` builds `index.html` from `page.html`, `style.css`, `gl.js`, `app.js` and the shared content and library of round 1 (`python3 source/build.py`). `gl.js` is the WebGL2 opening renderer (extruded bevelled A, procedural studio light, reflection, three scenes) and the composed 2D fallback; `app.js` holds the choreography, routes, history and the symbol flight.
