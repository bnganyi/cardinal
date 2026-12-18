# DESIGN_SPEC

Design authority: Claude Design. Direction: the refined original B (founder-selected, Creative Round 3). The look is a restrained, editorial dark/light rhythm with one idea per screen and long, calm motion. Nothing is decorative that does not carry meaning. Identity v1.0.0 is final and is not reopened here.

The reference build is `index.html` (single file); the values below are the ones in `source/styles.css`, `source/app.js` and `source/slots.json`. **Where this document and the code differ, tell Design; do not guess.**

## 1. Typography (Sora for display and UI, Inter for reading; both embedded, no external requests)

| Role | Font / weight | Size (clamp, rem / vw) | Line | Tracking |
|---|---|---|---|---|
| Home hero title | Sora 300 | 2.4rem → 11.4vw → 8.7rem (phone); 4.6rem → 9.2vw → 8.7rem (≥761 px) | .94 | −.045em |
| Product hero title | Sora 300 | 2rem → 9vw → 3.2rem (phone); 3rem → 6.2vw → 6rem | 1.02 | −.035em |
| Section display | Sora 300 | 2.6rem → 7.4vw → 7rem | .98 | −.04em |
| Section display (medium) | Sora 300 | 2.1rem → 4.6vw → 4.2rem | 1.04 | −.035em |
| Pull quote | Sora 300–400 | about 1.4rem → 2.2vw → 2.2rem | 1.12–1.2 | −.02em |
| Lead / body large | Inter 400 | 1.06rem → 1.45vw → 1.4rem | 1.5 | 0 |
| Body | Inter 400 | 1rem | 1.55 | 0 |
| Capability bold lead | Sora 600 | 1.05rem | 1.3 | 0 |
| UI / buttons | Sora 600 | .98rem | 1.15 | 0 |
| Navigation | Inter 500 | .8rem → 1.1vw → .95rem | 1 | .01em |

Rules: sizes are in `rem` so they follow the visitor’s text size; **200% text enlargement must not clip, overlap or scroll sideways** (tested at 320 and 390). At 200% on a 320 px screen, long words break (`overflow-wrap:anywhere`) rather than overflow. Maximum measure for reading text 35em (lead) and 62ch (body). No text is set in an accent colour on a plate.

## 2. Colour and tokens

- **Surfaces:** Midnight `#0B1628` (dark sections, body background), Mist `#F3F6FA` (light sections), ink `#0B1628`, muted text `#3b4757` on Mist (≥ 8:1), white on dark at .9 (lead) and .74 (nav quiet links, ≥ 4.5:1 measured over the plates).
- **Crimson** `#B51232` / `#BE2E4B` appears in the first A of the logo, as the arrow on the light “Ask” button, and (lighter, `#ff6f8a`) as the full stop of the Home headline. It is never used for state, error or links.
- **Product accents** (identity v1.0.0): People `#0B7285` (dark `#3C8E9D`), Accord `#8E2B70` (`#B26F9E`), Connect `#4F3FC9` (`#8075D8`), Trade `#8B6A00` (`#C9A227`), Procurement `#3C7A2A` (`#6FA85E`). The accent carries the product’s identity only: symbol tile, stage glow, the closing bar and the focus ring on that page. **Never the only signal** for state or meaning.
- **Focus:** 3 px solid ring (`#fff` on dark, Midnight on light), 3 px offset, always visible, never removed.
- **Disabled button:** reduced opacity plus a text change (“Sending your enquiry…”), not colour alone.

## 3. Layout, spacing, breakpoints

- **Container:** max 1380 px content width; side padding `clamp(20px, 5vw, 76px)`; the container is centred, so on 1920 and 2560 px screens the extra width is image and atmosphere, not stretched copy. Plates run edge to edge.
- **Section rhythm:** vertical padding `clamp(88px, 13vw, 190px)` for major sections; 20–52 px between items inside a section.
- **Breakpoints (min-width / max-width):** phone ≤ 760 px (header 62 px, stacked, stage restructured); tablet/laptop 761–899 px; two-column groups and grid lists from 900 px; large-screen refinements from 1440; tested to 2560. Below 360 px nav type and gaps tighten.
- **Header:** fixed; 76 px (62 px phone), transparent over dark heroes with a soft top gradient; turns Mist with a hairline when over light sections; wraps to a second line rather than overflowing at 200% text on 320 px.
- **Tap targets:** at least 44 × 44 px (selector items, buttons, form controls).

## 4. Motion (tokens and every transition)

Language: calm and long, no bounce, nothing flashes, no scroll capture and no forced stops. **Ordinary scrolling is always the visitor’s.**

| Token | Value | Use |
|---|---|---|
| `--e-out` | `cubic-bezier(.16,.84,.24,1)` | things settling |
| `--e-io` | `cubic-bezier(.7,0,.2,1)` | dissolves, wipes |
| `--e-soft` | `cubic-bezier(.4,0,.2,1)` | light, exposure, fades |
| `--d1…--d5` | .45 / .9 / 1.4 / 2.2 / 3 s | micro / reveal / transition / dissolve / exposure |

| Transition | Duration / easing | What moves | Reduced-motion alternative |
|---|---|---|---|
| Opening | headline words 1.05 s, 55 ms stagger; lead and button .55 s / .8 s; artwork rises over ~3–4 s | words rise out of masks; lead and button fade up; header fades in at once; the hero scene exposes | everything is shown immediately; the scene is static |
| First scroll (Home) | scroll-driven, no timing | the “Our products” band rises over the held hero like a curtain | the band simply follows the hero |
| Product to product (stage) | 2.2 s dissolve, `--e-io` | plates dissolve through a soft moving mask; accent glow crossfades | instant plate swap; no mask |
| Home → product page | lights down .9 s, tile travels, lights up 1.4 s (fast variant 480 / 720 ms when interrupted) | `.vt` overlay fades in, the product’s symbol tile flies from its card to the eyebrow, overlay lifts | instant switch with a .01 s fade |
| Back | the reverse; restores scroll and selected product | as above | instant |
| Reveals | .9 s `--e-out`, once | pull quote words, group headings, closing | shown |
| Hover/focus | .45 s | button lift (−2 px), underline draw | none beyond colour/outline change |

`prefers-reduced-motion: reduce` is honoured live (and by `?rm=1`). Nothing essential depends on animation finishing: every control is usable from the first frame, and a navigation during a transition **finishes it instantly** and proceeds.

## 5. Home stage and phone behaviour

- **Stage (Home, “Our products”):** a sticky stage holds the five product plates (masked dissolve) and a **persistent equal selector** naming all five products; five full-height cards scroll over it, each with the product name (link), kind, and text. The selector is a row of five named links (Procurement is as easy to reach as People); it jumps within the page.
- **Phone:** the stage is restructured so copy is never covered: the sticky plate is a fixed-height view (`max(200px, 32svh)`), the selector is its **own bar directly below the plate** (wraps, ≥ 44 px targets), and each card’s content starts below both (`padding-top: plates height + 22px`). The measured result (all five products, 320 and 390, 100% and 200% text, after selector tap, direct jump and Back) is in ACCEPTANCE.md and `phone-headings.json`.
- **Wide screens:** copy stays in the 1380 px container; plates bleed; at 2560 px the crops keep the focal points below.

## 6. Plate inventory (images)

Imagery is **rendered at build time** from procedural scenes (no photographs yet) and baked to WebP, 1920 × 1200 (desktop) and 840 × 1050 (mobile). Every plate is a swappable slot (`CardinalSlots.set(id, {desktop, mobile, fd, fm, alt})`; `slots.json` lists defaults). Focal points `fd` (desktop) and `fm` (mobile) are fractions of width and height that stay in frame under `object-fit: cover`.

| Slot id | Scene | Tone | Focal d / m | Baked KB d / m | Where |
|---|---|---|---|---|---|
| hero-a | city skyline, wet plaza, crane | dusk | .55,.5 / .5,.5 | 60 / 35 | Home hero |
| hero-b | glass and concrete facade, looking up | morning | .45,.5 | 77 / 55 | Home hero (alternating) |
| people | bright office, two people | morning | .5,.5 | 46 / 28 | stage; People hero (`people-hero`) |
| accord | plot with string lines and flags | golden hour | .5,.5 / .55,.5 | 208 / 111 | stage; Accord hero (`accord-hero`) |
| connect | elevated interchange, light streaks | dusk | .5,.5 | 163 / 83 | stage; Connect hero (`connect-hero`) |
| trade | covered warehouse aisle | daylight | .5,.5 | 127 / 61 | stage; Trade hero (`trade-hero`) |
| procurement | terraced facade | daylight | .5,.5 | 74 / 53 | stage; Procurement hero (`procurement-hero`) |
| about | skyline in morning mist | morning mist | .5,.62 / .5,.4 | 31 / 19 | About |
| accord-branch | plot, second view | golden hour | | 64 / 33 | Accord second group |
| people-2 | office at dusk | dusk | | 65 / 33 | People band |
| connect-2 | glass facade | dusk | | 78 / 55 | Connect second group |
| trade-2 | warehouse hall, second view | daylight | | 125 / 61 | Trade band |
| procurement-2 | facade, green | daylight | | 75 / 52 | Procurement band |
| grain | film grain tile | n/a | | 97 | overlay |

Each plate has descriptive `alt` text in `slots.json`. **Plates are placeholders for commissioned photography in the same slots** (a shot list is in OPEN_DECISIONS.md #9). Hero images carry no information a visitor needs, so `alt` stays short.

## 7. Performance budgets (reference vs target)

| Measure | Budget for production | Reference build, measured |
|---|---|---|
| First load, critical (HTML + CSS + JS + fonts + first hero plate) | ≤ 350 KB over the network | reference is one 2.8 MB file for review only |
| Plates | **loaded by need**: the Home hero plate first; stage plates after first paint; a product’s own two plates when its page or card is near; never all at once on a phone | all embedded (2.5 MB base64) |
| Long tasks | none over 100 ms at 1×; none over 200 ms at 4× throttle | see ACCEPTANCE.md |
| Layout shift | 0 on route change | not measured in lab |
| Mobile data (first view) | ≤ 700 KB | not measured |

Code should serve each plate as a separate WebP/AVIF with `srcset` for the two baked sizes, preload only the first hero plate, and load the rest on `IntersectionObserver` or on card proximity. The inline `<script type="text/plain" id="pl-…">` embedding in the reference exists only to keep the study one file.

## 8. Journey and device checklist (for the people who test it)

The founder’s journey (≈3 minutes): open Home → watch the opening for four seconds → scroll once to Our products → select Procurement → open its page → press “Ask about Cardinal Procurement” → see Topic already set → try Send with nothing entered → see the summary → complete the three required fields → Send → read the confirmation → return to the product → press Back until Home.

| Device / browser | Check | Record |
|---|---|---|
| iPhone (Safari, small and large) | whole journey; text size set to the largest; Reduce Motion on and off | screen recording; anything that stutters; any heading hidden behind an image |
| Android (Chrome, mid-range) | whole journey; selector bar; keyboard opening over the form | screen recording; frame-rate impressions; form fields visible above the keyboard |
| Laptop (Chrome, Safari, Firefox) | journey; Back/Forward; window resize through 1440 / 1920 | recording; any layout jump |
| Wide display 2560 px | Home and one product page | screenshot; empty or stretched areas |
| Keyboard only | skip link, header, selector, Ask button, form, Back | where focus is lost or unclear |
| Screen reader (VoiceOver and NVDA) | route changes announce the page title and move to the heading; error summary; confirmation | what is read, what is missing |

**No tester is currently named** (OPEN_DECISIONS.md #10). Everything above is unverified until a person runs it.
