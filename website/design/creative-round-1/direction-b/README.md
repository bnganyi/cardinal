# Direction B: African enterprise (cinematic, editorial)

Creative Round 1 for the Cardinal corporate website. Same approved content as the baseline (CRD-WEB-002 v0.5, via `../shared/content.json`); no new copy, no simulations, no new pages. This direction changes only how the site is art-directed and how it moves.

Open `index.html` in a browser. It is one self-contained file (no network, no build step to view). Routes: `#/` (home) and `#/accord` (representative product page). `#/products`, `#/company`, `#/contact` scroll to the matching section of the home page. Add `?motion=reduce` to force the reduced-motion version (the operating-system setting is also honoured, live).

## What the concept is

A visitor should feel they have arrived at a serious, confident company before they read a word. The model is Apple's editorial pacing, not Apple's look: very large, light Sora headlines; long still frames that earn their time; one sticky full-bleed stage that changes light, not layout, as you scroll; and a restrained palette (Midnight, Mist, Cardinal crimson used only as a point of light).

The imagery rule is the point of the direction. Nothing here is a stock office, a handshake or a map of Africa. Every frame shows the places and moments Cardinal's customers actually inhabit: a city at dusk and the same city in morning light, a glass facade, a surveyed plot on which a group is about to build, a branch office at closing time, a warehouse, a night interchange. The African setting is carried by the subject (a chama buying land, an employer meeting payroll, a distributor's warehouse) and by the light, not by motifs.

| Where | Frame | Why this frame |
|---|---|---|
| Hero (cycles) | Dusk city, then morning facade | "Run with confidence." Dusk to morning is the promise: the books are closed and right by the time the city wakes. |
| People | Branch office, late light | People who keep the organisation running. |
| Accord | Golden-hour plot, strings and flags | The chama's first piece of land (the approved About copy). |
| Connect | Interchange at night, long-exposure trails | Many channels, one hub. |
| Trade | Warehouse, shafts of light on racking | Stock that is really there. |
| Procurement | Glass-and-concrete facade, cool green-toned daylight | A public building, a process in daylight. |
| About | Morning city band | Opening line of the brand, in daylight. |

## What was built

- **Image system (the real work).** No photography exists yet, so each plate is an art-directed, procedurally rendered "photograph" (`source/img/*.js`): layered scenes with atmospheric haze, bloom, split-toned grade, vignette and film grain, rendered to Canvas2D at load. Desktop plates are 1600×1000; mobile plates are re-composed portrait plates (900×1125), not crops.
- **Image slots.** Every picture is a slot with an art-direction record (scene, focal point for desktop and mobile, alt text, tone). `window.CardinalSlots.set(id, {desktop, mobile})` replaces a plate with a real photograph without touching layout, wipes or parallax. `tests/proof.js` proves that nothing moves or resizes when a plate is swapped.
- **Motion (all with a purpose).** Hero plate cycle with a light-leak exposure change; word-by-word headline reveal; layered parallax in the hero; a sticky product stage whose five plates wipe into each other with a flash of light and a per-product accent colour; a pull-quote that reads itself as you scroll; a home-to-Accord transition that blooms through light and lands on the new page. Nothing loops except the hero cycle, which pauses when the tab is hidden, the hero is off screen or reduced motion is on.
- **Reduced motion.** The static version is composed, not stripped: the product plates move inline into each product card, headlines are fully set, there is no cycle, parallax, grain, light leak or reveal. 

## Strengths

- Immediately reads as a premium, confident company; the first screen works with no copy at all.
- The content is untouched, so the content-approval and creative-approval tracks stay separate.
- The slot system makes the likely next step (commissioned photography) a swap, not a redesign.
- Product identity is carried by light and one accent colour, which scales to more products without new layouts.
- One 233 KB file, no third-party requests.

## Weaknesses and risks

- **The imagery is procedural illustration, not photography.** It is good enough to judge the art direction and the pacing; it is not good enough to ship as the final brand image. People in particular (the office and plot scenes) are stylised silhouettes. This is the largest gap between the prototype and the finished site.
- **Photography is the critical path.** The direction only fully lands with authentic photography, which needs a commission, access and consent. If it is cut or stock is substituted, the direction collapses toward the cliché it was designed to avoid.
- **Main-thread rendering.** Plates render in idle callbacks on the main thread. Measured (headless Chromium, this container): on desktop, 9 of 221 frames over 50 ms during a 6-second scroll, longest task 314 ms; with a 4× CPU slowdown standing in for a mid-range phone, longest task about 1.06 s and all plates ready in 8.3 s (the hero is ready in 1.3 s). Real phones will differ and must be tested. Fix before launch: pre-render the plates to AVIF/JPEG at build time (the slot API already accepts images), or render in a worker with OffscreenCanvas.
- **Hero dims on small screens.** To pass text contrast over a bright morning facade and the sunset sky, the hero scrim is heavy on phones; the city is quiet there. Photography with a darker lower third would give the same legibility without the scrim.
- **Dependence on pacing.** A site that makes its case through stillness and light needs good photography and a patient visitor; it is less scannable than a feature-led layout. The approved content is short, which suits it.
- The five in-page product tiles under "Our products" are jump links added to the approved structure (arrow and tick glyphs are non-text). They are a small extension of the baseline and can be removed.

## Long-term implications

Twenty or more products are handled by the stage pattern (one plate, one accent, one card) and the slot list, not by new page designs. Each product needs one plate family, one accent colour and a lock-up; the cost is the photography budget per product, which is the honest scaling constraint of this direction.

## Image-sourcing plan (to replace each plate)

Principles: commission, do not license. Photograph real customer-type settings in Kenya first, with named consent and model releases; no stock libraries, no staged handshakes, no continent maps, no sunsets over savannah, no children in a school uniform pointing at a laptop. Show competence, not poverty or exoticism: people at work in daylight, hands, rooms, ledgers, screens only when they are the real product (screens must be real screens and approved by the product owners). Shoot wide and leave headline space as marked below; deliver RAW plus 3200 px AVIF/JPEG; supply a separate portrait composition for each (not a crop).

| Slot id | Brief | Desktop crop | Mobile crop | Light and tone |
|---|---|---|---|---|
| `hero-a` | Nairobi skyline from a rooftop or ridge at blue hour, lights coming on; no landmarks that date the shot | Subject right of centre, dark left third for headline | Tall, horizon at 47%, dark lower half | Dusk, cool with warm windows |
| `hero-b` | Same position at first light, or a glass facade in morning sun | Bright upper right, quiet lower left | Facade rising to a bright top corner | Morning, warm |
| `people` | A working branch office or workshop in late light: colleagues reviewing something together | Figures lower right, window light left | Figures lower third | Warm late afternoon |
| `accord` | A group of members on a plot they have bought or are surveying; string lines or pegs visible | Horizon at 50%, group small and low | Horizon at 31%, group in lower third | Golden hour |
| `accord-branch` | A savings-and-credit office at closing: ledgers, a counter, one person finishing up | Window wall left, desk right | Desk lower third | Dusk, interior lamps |
| `connect` | A distribution or payment point (kiosk row, loading bay, bank hall) in motion; long exposure acceptable | Movement across the lower third | Movement diagonally | Night, practical lights |
| `trade` | A real distributor's warehouse or shop floor, ordered racking, daylight from above | One-point perspective, centred | Taller aisle | Daylight shafts |
| `procurement` | A public or institutional building exterior in cool daylight, people entering | Façade right, sky left | Façade rising | Daylight, cool |
| `about` | Wide morning city or construction in progress | Wide band, 5:2 | Band, 3:2 | Morning |

Replacing a plate: `CardinalSlots.set('accord', { desktop: 'img/accord-d.avif', mobile: 'img/accord-m.avif' })` (or edit the slot records in `source/build.py` for a permanent change). Alt text and focal points live in the same record.

## Measured facts

- File: `index.html` 233,429 bytes, of which fonts (Sora and Inter subsets, embedded) 119 KB, CSS 21 KB, JS 63 KB (image engine 48 KB, app 15 KB).
- Load (headless Chromium, desktop and mobile viewports): first hero plate ready in about 0.4 s, all eight home plates in 1.6 to 2.6 s; JS heap 10 to 21 MB.
- Automated checks (`tests/check.js`, `tests/contrast.js`, `tests/proof.js`): 30 + 22 pass, 0 fail; worst-case contrast sampling passes in 39 states (3 widths).
  - Copy fidelity: every visible text node on both routes is approved copy (64 on home, 30 on Accord), and the required passages are present word for word.
  - axe-core: no violations at 1440 and 390 on both routes, with and without reduced motion.
  - Reflow: no horizontal scroll from 320 to 1920 on both routes; 200% text size passes.
  - Keyboard: the skip link is first, 14 tab stops each show a focus outline.
  - Contrast sampler: hides all text, takes the lightest or darkest 0.5% of pixels behind each text run and compares with the text colour; header text and the crimson full stop pass over every plate state. Runs scrolled under the fixed header are skipped (they are not readable by design; the header itself is tested).
  - Slot swap: no element moved or resized, desktop and mobile, and reset restores the plate.
  - Reduced motion: no infinite animation running, no hero cycle after 11 s, plates inline in cards, light leak off.
- Frame strips: `screenshots/strip-hero-transition.jpg`, `strip-stage-wipe.jpg`, `strip-home-to-accord.jpg`. Frames are real captures at the recorded times (ms from trigger; each capture costs about 100 to 300 ms, so intervals are uneven). `tests/make-screenshots.js` then `python3 tests/make-strips.py` regenerate them.

## What has not been verified

- No person has used it; no user testing, no comprehension or preference testing.
- No real device: all numbers are headless Chromium in a container with software rendering. No Safari, Firefox or mobile browser, no screen reader (axe is automated and does not replace one).
- Frame rate and memory on real mid-range phones; battery cost of the cycle and parallax.
- `mask-image` feathering on the page transition is feature-detected, with a hard-edged clip-path fallback that has not been viewed in a browser lacking the feature.
- Cross-browser behaviour of `clip-path` stage wipes and `@property` is untested outside Chromium.

## Content-rule exceptions (non-baseline text or elements)

- "Skip to content": visible only on keyboard focus.
- Image `aria-label` descriptions (alt text for the plates).
- The in-page product tiles under "Our products" (jump links, using the approved product names) and the arrow and tick glyphs (non-text).

## Files

```
index.html                  the deliverable (built; open it)
source/build.py             builds index.html from ../shared/content.json + the files below
source/page.html            document template
source/styles.css           all styling and motion
source/app.js               slots, stage, hero cycle, parallax, router, transitions
source/img/*.js             the image engine and seven scenes
tests/check.js              copy fidelity, axe, reflow, 200% text, keyboard
tests/contrast.js           worst-case text contrast over imagery
tests/proof.js              slot swap and reduced motion
tests/perf.js               indicative timings
tests/make-screenshots.js   screenshots and frame captures
tests/make-strips.py        frame strips
screenshots/                1440 and 390 stills, reduced-motion stills, three frame strips
```

Rebuild: `python3 source/build.py`. Tests need Node with `playwright` and `axe-core` (`NODE_PATH` set to both) and Chromium.
