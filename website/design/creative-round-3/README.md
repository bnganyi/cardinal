# Creative round 3: the original Direction B, refined

Internal review notes. Not public copy. All visible text is Strategy's approved v0.5 copy, nothing added.

**What this is.** The founder rejected round 2 (the glass A sculptures, glass symbols and colour fields) and asked for the original B, refined with transitions, with the issues from earlier review fixed. Nothing from `creative-round-2/` is used here. This build starts from `creative-round-1/direction-b/` and keeps its imagery, type sizes, weights, line lengths, colours and tone.

Open `index.html` in a browser. Routes: `#/` (home), `#/products`, `#/products/<people|accord|connect|trade|procurement>`, `#/company`, `#/accord`. `?rm=1` forces the reduced-motion version.

## 1. What changed from original B, and why

| Issue in original B | What this build does |
|---|---|
| On wide screens the copy sat at the far right and about two thirds of the screen was empty (founder, via Strategy #26) | Header, hero copy, product copy and the index sit in one centred container (max 1380 px). Scrims are ellipses anchored to that column, so the plate still bleeds to both edges. Type sizes are unchanged. Compared at 1440, 1920 and 2560 in `evidence/compare-*.jpg`. |
| Five icon-only jump tiles under "Our products" (not equal, not named; Procurement was hard to reach) | Five equal named links ("Cardinal People … Cardinal Procurement") in the portfolio list, and the same five as a persistent index at the foot of the stage. Procurement is one click from People. |
| Footer and header actions that went nowhere (`#`) | Contact, Privacy, "Ask about Accord" and "Talk to Cardinal" have no destination in this study. They show as **plain text**, not links or buttons (section 5). |
| Home and Accord felt like two pages | A calm page change: lights go down, the Accord symbol travels from its place in the portfolio to its place in the Accord header, lights come up. Back reverses it and returns to the same scroll position and selected product. |
| Startup cost (about 314 ms long task at 1x, about 1.06 s at 4x) | Imagery is **baked at build time** (WebP) instead of painted by script at load. Measured: no long task at 1x, one 50 ms task at 4x (section 4). |
| Hard hand-over from hero to products | The hero is held while the Mist "Our products" band rises over it like a curtain (ordinary scrolling, no scroll capture). |

Not changed on purpose: the imagery, the copy, the wordmark, the colour, the typography, the order of the page.

## 2. Motion language

One idea: **calm, long and decelerating; light changes, objects do not bounce.** Nothing flashes, springs or overshoots. No transition waits for the visitor, and no scroll is captured or paused.

Tokens (`styles.css`, mirrored in `app.js`): `--e-out cubic-bezier(.16,.84,.24,1)` for arrivals, `--e-io cubic-bezier(.7,0,.2,1)` for travelling, `--e-soft cubic-bezier(.4,0,.2,1)` for fades; durations 0.45 s (micro), 0.9 s (reveal), 1.4 s (transition), 2.2 s (dissolve), 3 s (opening).

| Moment | What happens | Reduced-motion alternative |
|---|---|---|
| Load | The scene rises out of darkness (brightness and a 1.1 to 1.0 scale over 3 s). The headline words arrive one by one, then the lead, then the button, then the header. About 4 s in all. | Everything present at once, no animation |
| Idle hero | Two plates cross-dissolve every 11 s. A slow pointer parallax (14 px at most). Both pause when the tab is hidden or the hero is off screen. | Static first plate |
| First scroll | The hero stays put and dims, the headline eases away, and the Mist band rises over it with a soft shadow edge. | Normal scrolling, no dimming |
| Product to product | Plates dissolve through a soft moving mask (about 2 s), not a slide. Scrolling up reverses the direction. The copy cross-fades. The index line in the product's colour draws across. A jump from a link dissolves once to the chosen product and ignores the plates in between. | Each product is an inline card with its own image |
| Hover and focus | The active plate lifts very slightly and a glow in the product colour comes up to 16 %. Focus on a card selects it. | Same, without movement |
| Home to Accord and back | Lights down (0.9 s), the product symbol travels (1.4 s), lights up (1.4 s). Back is the reverse and lands on the saved place. | Immediate change, no travel |
| Pull quote and band | Words fill in as the quote crosses the viewport. The band image drifts 46 px behind its mask. | All words shown, no drift |

## 3. Images, and how to replace them

The images are still procedural illustrations, not photographs. Each is rendered once at build time by `source/bake.js` (the scene code in `source/img/*.js` is unchanged from round 1) and embedded as WebP: desktop 1920 × 1200 and phone 840 × 1050, quality 0.8. 18 plates, about 1.5 MB base64 in total. A seeded grain tile is baked the same way.

Swapping in a real photograph needs no layout or motion work:

```js
CardinalSlots.set('accord', { desktop: 'accord-1920.webp', mobile: 'accord-840.webp' });
CardinalSlots.reset('accord');   // back to the baked plate
```

Slots and the shot each needs (`source/slots.json` holds the ids, focal points and alt text):

| Slot | Used for | Shot |
|---|---|---|
| hero-a, hero-b | Home hero | Dusk skyline with a working crane, then an office facade at dusk |
| people | People | Open-plan office in window light |
| accord | Accord | Plot of land at golden hour with survey markers |
| connect | Connect | Elevated road interchange at dusk with light streaks |
| trade | Trade | Warehouse aisle, racking and stock |
| procurement | Procurement | Green-toned building facade |
| about | Company band | City at morning |
| accord-hero, accord-branch | Accord page | Same landscape; a branch office at dusk |

Rebuild: `python3 source/build.py` (uses the cached bake; `--bake` re-renders).

**Open question for the founder (not changed).** Strategy raised that the skyline with a crane could read as a property developer, and that the Accord landscape stresses land. The founder prefers the original B imagery, so it is unchanged. If it is revisited, only the two hero plates and `accord` need to change; the layout, motion and the slot API do not.

## 4. Measured, in software-rendered headless Chromium

| Measure | Result |
|---|---|
| File size, single `index.html`, no network references | 1.8 MB (limit 2.5 MB) |
| Longest long task at load, 1x CPU | none (0 tasks over 50 ms) |
| Longest long task at load, 4x CPU throttle | 50 ms, one task |
| Time to first image | about 0.1 s at 1x, about 0.4 s at 4x |
| Contrast of every text element over the images, measured by pixel at 517 samples (1440, 1920, 2560 and 390 px; hero, each product, company band) | 0 below the WCAG threshold; lowest 4.68:1 (company paragraph, on the Mist band) |
| Lab checks (`checks.md`, `tests/check.js`) | 43 pass, 0 fail: approved-copy-only text, all approved copy present, axe (0 violations at 390 and 1440, both routes), no horizontal scroll from 320 to 2560, 200 % text, reduced motion, keyboard, Back restore, five equal links |
| Detector sanity check | A deliberate 130 ms busy loop is detected, so "none" means none |

The long-task and timing figures come from a software renderer with a throttled CPU. They show the script is light. They are not real-phone figures.

## 5. Review notes: actions with no destination

These are text, not links, because there is no page to go to. Each is a gap for Strategy, not a design choice.

| Where | Text | Needs |
|---|---|---|
| Header, footer | Contact | An enquiry page or route |
| Hero (Accord page) | Ask about Accord | The enquiry route with the product prefilled |
| Company section | Talk to Cardinal | The enquiry route |
| Footer | Privacy | A privacy page |

## 6. Departures from the pointers

1. **The first-scroll gesture is a curtain, not the A's edge.** The pointer was to turn the A's angled edge into the product colour field's edge. With the A sculpture withdrawn (founder), there is no A in the scene. A rising band is the calmest equivalent.
2. **The page change is lights down, travel, lights up.** The stage plates are mirrored on desktop and the Accord hero is not, so a plate that expands into the Accord hero would visibly jump. Lights-down hides the swap and lets the symbol carry the continuity.
3. **The index lives in the stage** (persistent), as well as the list in the Mist band, so a visitor never has to scroll back to move between products.
4. **The header turns light as soon as a Mist section is within reach**, not when it is under it, so a dark band is never drawn over Mist.

## 7. Not done, not verified

- **No person has used this.** It was tested by machine only.
- Not tried on real phones, mid-range Android over a constrained connection, Safari, Firefox, or with a screen reader.
- The recordings (`evidence/recording-*.mp4|webm`) are software-rendered and look rougher than a device will.
- The Procurement symbol and the Trade colour (#C9A227 for text on dark) follow the identity guidance but have not been checked on a physical display.
- Device testing is assigned to Design, but no device tester is named.

### Device-test checklist (for whoever is named)

1. Mid-range Android, constrained connection: time to first image, any dropped frames in the hero choreography and the first scroll.
2. Safari (iOS and macOS): the soft-mask dissolve, `@property` colour, sticky stage, Back restore.
3. Firefox: same list.
4. Keyboard only: skip link, header, list, index, an Accord visit, Back.
5. Screen reader: the portfolio list and index read as five named links; the stage announces the selected product.
6. Reduced motion on: the composed static page, and Accord opens at once.
7. 200 % browser zoom and 320 px width.

## 8. What I would do next

1. Commission or select photography for the hero, Accord and Company slots; the slot API is ready.
2. Give the enquiry route a real destination so the five plain-text actions become real links.
3. Look at the soft horizon seam in the Connect plate (the road deck meets the city silhouette in a hard line on the right at 1440). It is in the original B art, so I left it.

## Files

`index.html` (the study) · `source/` (`build.py`, `page.html`, `styles.css`, `app.js`, `bake.js`, `slots.json`, `img/`, `baked/plates.json`) · `tests/` (`check.js`, `perf-contrast.js`, `make-evidence.js`) · `checks.md/json`, `perf-contrast.json` · `evidence/` (comparisons at 1440, 1920, 2560, 390 and 320; frame strips; desktop and phone recordings).
