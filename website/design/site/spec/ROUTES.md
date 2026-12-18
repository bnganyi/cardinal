# ROUTES

Status: design specification for the Cardinal corporate website (Design handoff to Code). The reference build in this folder uses **hash routes** (`#/…`) so the single `index.html` runs from a file. Production should use real paths with the same names. Nothing here is deployed.

Copy source: `docs/proposed/CRD-WEB-002_Website_Copy.md` v0.5 and `CRD-WEB-001` v0.6. Page titles and descriptions below are built only from approved text.

## 1. Route table

| Route | Production path | Reference hash | What it is | Title (`<title>`) | Meta description |
|---|---|---|---|---|---|
| Home | `/` | `#/` | Hero, Our products (Mist band + sticky stage + five product cards), About Cardinal | `Cardinal · Run with confidence.` | The approved opening: “Cardinal designs enterprise software for Africa. We believe the size of your organisation should never limit the quality of the systems you can rely on.” |
| Products (anchor) | `/#products` | `#/products` | Home, scrolled to Our products | as Home | as Home |
| Company (anchor) | `/#company` | `#/company` | Home, scrolled to About Cardinal | as Home | as Home |
| People | `/products/people` | `#/products/people` | Product page | `Cardinal People · Workforce management and payroll` | The approved lead paragraph, in full |
| Accord | `/products/accord` | `#/products/accord` | Product page | `Cardinal Accord · Financial services software` | as above |
| Connect | `/products/connect` | `#/products/connect` | Product page | `Cardinal Connect · Payments hub` | as above |
| Trade | `/products/trade` | `#/products/trade` | Product page | `Cardinal Trade · Commerce and distribution management` | as above |
| Procurement | `/products/procurement` | `#/products/procurement` | Product page | `Cardinal Procurement · Enterprise procurement and contracting` | as above |
| Contact | `/contact` | `#/contact?topic=<key\|general>&from=<key>` | The enquiry form | `Talk to Cardinal · Cardinal` | “What would you like to make easier for your organisation?” |
| Privacy | `/privacy` | `#/privacy` | “How we use your information” (layout only; text is placeholder) | `How we use your information · Cardinal` | “How we use your information.” |
| Not found | any unknown path | any unknown hash | Page not found view | `Page not found · Cardinal` | none |

`topic` is one of `people | accord | connect | trade | procurement | general`. `from` (optional) is the product page the visitor came from; it only drives the “back” link. Production should keep the query names, because Strategy’s analytics and the handoff to the form service rely on them.

Product pages are **one template, five contents** (see PRODUCT_TEMPLATE.md). There is no second catalogue and no separate Company page: Company is the About section of Home.

## 2. Navigation

- **Header:** logo returns Home; `Products` and `Company` go to the Home anchors from any page; `Contact` opens the enquiry with *General enquiry*.
- **Footer:** `Products · Company · Contact · Privacy`, all real links.
- **Every “Ask about X”** (hero of each product page and its closing) opens Contact with that product preselected: `#/contact?topic=x&from=x`.
- **“Talk to Cardinal”** (end of About) opens Contact with *General enquiry*.
- Home has an internal list of the five names (Our products band) and a persistent selector on the stage; both **jump on the same page** to that product’s card (`data-jump`), they do not navigate. The product’s **name** on its card is the link to the product page.

## 3. History and scroll rules

1. Every route change is a history entry (`pushState` in production; hash change in the reference).
2. Each history entry carries `{ v:1, y: scrollY, a: activeProductIndex, id }`. It is saved (replace, not push) debounced 160 ms after scrolling, on any link click, on `pagehide`, and after each render.
3. **Back/Forward restores** the scroll position and the selected product on Home (no jump to top, no flash of the wrong plate). Restoration happens after the view is shown and before the “lights up” half of the transition.
4. **New navigation** (a link) goes to the top of the new view, except Home anchors which scroll to their section.
5. **Hash/path equivalents.** `#/products` and `#/company` are *anchors on Home*, not views: opening them directly shows Home scrolled to the section, and the browser address stays as typed.
6. **Latest wins.** If the visitor navigates, presses Back, or picks another product while a transition is running, the running transition is finished instantly (never queued) and the new navigation runs, with no animation if one was cancelled in the last ~700 ms. The page can never be left in the dark or with a tile in flight. This is fuzz-tested (see ACCEPTANCE.md).
7. `scroll-restoration` is set to manual; the app owns it.

## 4. Focus and announcement on route change

- After the new view is shown, focus moves to that view’s `h1` (given `tabindex="-1"`, no visible outline on programmatic focus). On Home, focus goes to the hero `h1`, or, for the `Products` / `Company` anchors, to that section’s heading. Focus is placed with `preventScroll` so it never fights the scroll position.
- After the form is **confirmed**, focus moves to the confirmation (`#confirmed`, `role="status"`).
- After a failed validation, focus moves to the error summary (`#errsum`, `role="alert"`), which lists the problems as buttons that move focus to each field.
- The document title changes with the route (table above). No live-region announcement is added beyond that: the focus move is the announcement.
- First tab stop on every page is the **skip link** (`Skip to content`, visible on focus) to `#main`.

## 5. Metadata for the prototype

- `<meta name="robots" content="noindex, nofollow">` on every route. Production keeps `noindex` until Strategy releases the site.
- `<link rel="canonical" href="https://example.invalid/">` is a **placeholder**. Production sets the canonical per route once the domain is decided (OPEN_DECISIONS.md).
- No analytics, no third-party scripts, no external fonts or requests. Fonts (Sora, Inter) are embedded.
- Social/Open Graph tags are not included; Strategy has not specified them.

## 6. 404

Unknown paths/hashes show the “Page not found” view: heading, a link “Go to the home page”, header and footer intact, `noindex`. In production this must return HTTP 404. The two strings are *declared prototype text* (not in CRD-WEB-002) and are flagged in OPEN_DECISIONS.md.

## 7. Not in scope

Sign-in, support, social, careers, news, search, language switcher, cookie banner (Strategy has not asked for them; add only when specified).
