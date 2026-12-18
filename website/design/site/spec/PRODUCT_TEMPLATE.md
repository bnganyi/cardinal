# PRODUCT_TEMPLATE

One template renders all five product pages (People, Accord, Connect, Trade, Procurement). Accord is the model. The five pages must stay structurally identical so no product reads as an afterthought; they differ only in copy, the product accent colour and their plates.

## 1. Page anatomy (top to bottom)

| # | Section | Theme | What it holds | Source in `CRD-WEB-002` |
|---|---|---|---|---|
| 1 | **Header** (fixed) | dark, turns light after the hero | logo, Products, Company, Contact | `[Navigation]` |
| 2 | **Hero** `.hero--p` | dark | full-bleed product plate (the product’s own B-style image) under scrim; eyebrow (the product’s symbol tile + “Cardinal X” + its one-line kind); `h1` headline, word-by-word reveal; lead paragraph; **Ask about X** button | `## Cardinal X` (name, kind line), `### headline`, the lead paragraph, the product’s CTA line |
| 3 | **Capability groups** | light (Mist) | One group (People, Trade, Procurement): a 2×2 grid of four **bold lead + sentence** items (`groups--solo`, `lead-list--grid`). Two groups (Accord, Connect): the first group is a two-column section (heading left, sticky on wide screens; items right) | `####` group headings and the bullet/paragraph lines under them |
| 4 | **Second group or band** | dark | If the product has a second group (Accord, Connect): a full-width `cu` section, its plate behind a mask, the group heading and paragraph over a shade. Otherwise (People, Trade, Procurement): a plain image band with no text, the product’s second plate | second `####` group and its paragraph |
| 5 | **Closing** | light | accent bar, the approved “Tell us …” sentence in the pull-quote style, **Ask about X** button (dark) | the closing line and the CTA |
| 6 | **Footer** | dark | Products · Company · Contact · Privacy, large faint A | `[Footer]` |

The header and footer are shared with every route. No section holds anything that is not approved copy; **no status, availability or roadmap label appears anywhere**.

## 2. Slot-by-slot mapping

| Template slot | Content key | Approved text (all five, verbatim from `content.json`, itself generated from the Markdown) |
|---|---|---|
| eyebrow name | `name` | “Cardinal People” … |
| eyebrow kind | `kind` | e.g. “Workforce management and payroll” |
| `h1` | `headline` | the `###` heading |
| lead | `lead` | the paragraph under the heading |
| hero button | `cta` | “Ask about Cardinal X” (link text is the approved CTA; target `#/contact?topic=x&from=x`) |
| group heading | `groups[n].heading` | `####` text (Accord, Connect only) |
| capability item | `groups[n].items[i]` | `{ b: bold lead, t: sentence }`; keep the bold lead as the first words of the item |
| group paragraph | `groups[n].paragraph` | the paragraph form (Accord’s second group, Connect’s second group) |
| closing | `closing` | “Tell us …” sentence |
| closing button | `cta` | same as the hero button |

**Bracketed editorial lines are not public copy and are not rendered:** `[Optional proof]`, `[Optional disclosure]`, `[Boundary illustration]`, `[Navigation]`, `[Footer]` markers and similar. Per the founder, the demonstrations are set aside, so the template has **no demonstration slot** (see OPEN_DECISIONS.md #1 for the acceptance criteria that still mention them).

## 3. Per-product values

| Key | Accent on light / on dark | Hero plate | Second plate | Groups | Template variant for section 4 |
|---|---|---|---|---|---|
| `people` | `#0B7285` / `#3C8E9D` | `people-hero` (= office in morning light) | `people-2` (office at dusk) | 1 (4 items) | band |
| `accord` | `#8E2B70` / `#B26F9E` | `accord-hero` (= plot of land, golden hour) | `accord-branch` (behind the second group) | 2 | `cu` over the plate |
| `connect` | `#4F3FC9` / `#8075D8` | `connect-hero` (= elevated interchange at dusk) | `connect-2` (glass facade, behind the second group) | 2 | `cu` over the plate |
| `trade` | `#8B6A00` / `#C9A227` | `trade-hero` (= warehouse aisle, daylight) | `trade-2` | 1 (4 items) | band |
| `procurement` | `#3C7A2A` / `#6FA85E` | `procurement-hero` (= terraced facade, daylight) | `procurement-2` | 1 (4 items) | band |

Accents come from identity v1.0.0 and are used as: the symbol tile, the closing accent bar, link/focus accent on that product’s page, and the stage glow on Home. Body text never uses an accent for colour alone.

## 4. Behaviour

- **Entry** from Home uses the lights-down / tile-travel / lights-up transition: the product’s symbol tile lifts from its card and settles as the eyebrow tile on the page (`fly` clone; 480 ms down / 720 ms up in the fast variant when interrupted; full 900 ms / 1400 ms otherwise). Reduced motion: an instant switch with a short fade.
- **Entry by direct link** shows the page already in place with the hero choreography (no tile travel, since there is nothing to travel from).
- **Back** returns to Home with the same product selected and the same scroll position.
- **Hero choreography:** nothing is inert. The header, headline, lead and button are usable from the first frame; the headline words, lead and button settle within about 1.1 s while the artwork rises over about 4 s. Clicking or pressing Tab during that time works.
- **Reveal** of the group headings and closing sentence is a one-time fade/rise; with reduced motion they are simply shown.

## 5. Adding a sixth product (portfolio scaling)

1. Add the product to `CRD-WEB-002` using the same headings (the parser fails the build if a section is missing).
2. Add its symbol to the identity set (already specified by the product-family rules in the identity v1.0.0 guidelines) and an accent pair.
3. Add two plate seeds to `slots.json` (`<key>-hero`, `<key>-2`) or two photographs in the same slots.
4. The selector, the home cards, the list, the footer and the product page are generated from the same list; nothing else changes. The home selector stays one row up to six products on a phone; beyond that, it wraps (the bar already wraps). **Twenty products would need a different Home portfolio** (a filterable index), which is a design decision for later; this template does not pre-empt it.
