# Cardinal website: private staging build

A host-independent static website. Every page is its own complete HTML file with a real URL; the approved content renders **without JavaScript**; JavaScript only adds the motion, transitions and interaction of the design reference (`website/design/site/`, read only). Nothing here is deployed. Staging is private and not indexable; the same architecture is intended for production (see `DEPLOY.md`).

## Build, serve, test

```bash
cd website/staging
pip install -r requirements.txt          # Pillow, fontTools, Brotli (pinned)
python3 build.py                         # one command: src/ -> dist/ (staging mode)
python3 -m http.server -d dist 8080      # quick look (fine for browsing; its 404 page is not ours: use tests/server.js for exact behaviour)
node tests/check.js                      # builds, serves dist/ on a plain static server, runs every check; writes checks.md and checks.json
```

The tests need Node 22, `playwright@1.63.0` (with Chromium) and `axe-core@4.14.1` resolvable (`package.json` pins both: `npm install` here, or point `NODE_PATH` at an existing install). The check script takes about 8 minutes. Built and checked with Python 3.13, Pillow 13.0.0, fontTools 4.69.1, Brotli 1.2.1.

**Settings** (flag or environment variable): `SITE_MODE` (`staging` default, or `production`), `SITE_URL` (default `https://staging.example.invalid`), `FORM_ENDPOINT` (unset in the repository), `OUT_DIR`. Details and host examples are in `DEPLOY.md`.

**Reproducible.** The same inputs give the same bytes (checked: two cold builds, `diff -r` identical). Fonts are built with a fixed hash seed and no timestamp; images are cached in `.cache/` (git-ignored) but a cold build gives identical files. `dist/build-manifest.json` records the copy source and its sha256, tool versions, settings, and the sha256 of every file. `dist/` is committed so the owner can look at exactly what was checked.

## Layout of this folder

| Path | What |
|---|---|
| `build.py` | the generator: assets, pages, metadata, sitemap, robots, headers, manifest |
| `src/components.py` | the reusable pieces: header, footer, hero, product stage, product card, capability group, second band, closing band, enquiry form, privacy section, 404 |
| `src/content.json` | **the single source of copy**, generated verbatim from `docs/proposed/CRD-WEB-002_Website_Copy.md` by `src/parse_copy.py`; the build fails if it is stale |
| `src/proto.json` | the only place for text that is **not** approved copy (field errors, privacy placeholders, 404, skip link, aria labels, no-JavaScript form note) |
| `src/slots.json` | plate ids, focal points and alt text (from the reference) |
| `src/plates/` | the baked plates extracted unchanged from the reference (WebP) and the grain tile |
| `src/styles.css`, `src/app.js`, `src/page.html` | styles and the enhancement script (from the reference, adapted) |
| `tests/` | `check.js` (whole-site checks), `lib.js`, `server.js` (plain static server and a mock enquiry endpoint) |
| `dist/` | the build output; `checks.md` and `checks.json` are the last run |

No copy is typed in a template: components read `content.json` and `proto.json`.

## What each page is

`/`, `/products/{people,accord,connect,trade,procurement}/`, `/contact/`, `/privacy/` and `/404.html`, each `folder/index.html`, so no rewrite rules are needed and a missing page is a real 404. Home carries the headline, lead, five product summaries with real links (each with its plate as a real image) and About Cardinal. `Products` and `Company` are `/#products` and `/#company` from every page. The contact page is a real labelled `<form>`.

Metadata per page: the title and description exactly as the reference builds them (the product's full lead paragraph; shorter descriptions are a pending Strategy decision), canonical from `SITE_URL`, Open Graph and Twitter tags, and a 1200x630 preview image made from an existing plate and the wordmark (no new words). `sitemap.xml` and `robots.txt` are generated. **Staging:** `noindex, nofollow` in a meta tag and in `X-Robots-Tag` (`_headers`), `robots.txt` disallows all with no Sitemap line, the demonstration notice stays. **Production** (not for deployment yet): indexable, robots allows with a Sitemap line, no notice, no review layer, and the build refuses to run without a real `SITE_URL` and an endpoint. `noindex` does not make a site private: staging also needs host-level access control (`DEPLOY.md`).

## How it works without and with JavaScript

* **Without JavaScript** the page is the reduced-motion layout of the design: plates sit inside their product cards, the selector bar is not shown (the "Our products" list and each product name are links), content is fully visible, the header scrolls with the page. The contact form needs script to send (see below).
* **With JavaScript** (`assets/app.js`, 10 KB compressed, deferred) the page switches to the full layout before first paint (a tiny inline script sets a class), moves the plates to the sticky stage and restores the motion: load choreography, plate dissolves, the Mist band rising, the persistent selector, reduced-motion stills when the visitor prefers them. Internal links to known pages are fetched, added to the document and swapped with the reference's transitions (including the symbol travelling from the Home card to the product page); the URL, title, canonical, focus-to-heading, Back/Forward, scroll restoration and the selected product on Home all follow. Links are real `href`s (new tab, copy link, middle click work); if the fetch fails the browser just loads the page. Links to unknown addresses are not intercepted, so the server's 404 is shown.
* **The form.** With script: the simulator by default (`?sim=ok|fail|uncertain|offline`, no network request), or one request to the endpoint when the build has one (one request, double submit blocked, retry with the same idempotency key, "confirmed" only on `{"accepted": true}`; `DEPLOY.md` section 6). Without script: with an endpoint, a native form post; without one (staging) the button is off and a declared note says why.

## Performance (measured in the lab, compressed transfer; see `checks.md`)

| Page, viewport | Critical (HTML, CSS, JS, fonts, first plate) | Everything fetched in the first 4.5 s without scrolling |
|---|---|---|
| Home, 390 px | 109 KB | 208 KB, 8 requests (JS 10 KB; includes the grain tile and the alternate hero) |
| Accord, 390 px | 93 KB | 207 KB, 8 requests |
| Home, 1440 px | 133 KB | 283 KB, 8 requests |
| Accord, 1440 px | 93 KB | 282 KB, 8 requests |

Budgets (DESIGN_SPEC section 7): critical at most 350 KB, mobile first view at most 700 KB; both met. At 390 px only the phone plates are fetched (the first plate, then the alternate hero, and for a product page its second plate when it is near); the other plates load as the visitor nears them. Layout shift was not instrumented (images have explicit dimensions). Whole `dist/`: 6.4 MB on disk, 5.2 MB of it plate variants, of which one visitor fetches a small part.

Fonts: Sora (300 to 700) and Inter (400 to 700) variable fonts limited to those weights and subset to the glyphs the site uses (Latin, about 30 KB and 40 KB), preloaded, `font-display: swap` with metric-matched Arial fallbacks. Images: AVIF (WebP fallback) in three widths per art-directed plate (desktop 960/1440/1920, phone 420/640/840), `srcset`/`sizes`, explicit width and height, `loading="lazy"` except the first plate (`fetchpriority="high"` and a preload hint). CSS: the critical part (tokens, base, header, buttons, slots, hero) is inlined, the rest is a hashed file. Everything under `assets/` has a content hash and is cached for a year; HTML is `no-cache`.

## Differences from the reference (and why)

1. **Hash routes became real paths** (`/products/accord/`, not `#/products/accord`), as specified. `/products` and `/company` alone are not routes (they are `/#products`, `/#company`).
2. **Back from a page you reached by a direct link is an ordinary page load.** The reference swaps views inside one document, so Back plays the reverse transition. Here the Home document is not there when the visitor landed directly on a product page, so there is no reverse transition and no tile travel in that case. Scroll and the selected product are still restored (they live in the history entry). When the visitor started on Home, every transition and Back behave as in the reference.
3. **A transition waits for the next page to arrive** (a few KB). Links are warmed on hover, focus and touch (not on data-saver), so on a normal connection there is no visible wait; on a slow connection the transition starts when the page is there.
4. **Pre-JavaScript layout.** Until the script runs the page shows the reduced-motion layout; with motion allowed the script switches it before first paint. If the script is slow there can be a flash of the static layout.
5. **No selector bar and no sticky stage without JavaScript.** Navigation is the list and the product names.
6. **The skip link now focuses `main`.** In the reference `#main` was read as a route and showed the 404 view (a reference bug found while porting).
7. **Plates are re-encoded.** AVIF (quality 52) and the smaller WebP widths are made from the reference's baked WebP files (lossy to lossy), not from the original renders. The largest WebP is the reference file unchanged. Not compared pixel by pixel: Design should look at the plates in a review.
8. **The alternate Home hero** loads after the first has settled (WebP, never on data-saver), as the reference's hero cycle needs it.
9. **The grain overlay** (73 KB) is fetched 1.5 s after load by script and is not part of the static page (the static layout hides it, as the reduced-motion layout does).
10. **The runtime plate-swap API** (`CardinalSlots.set`) is gone; plates are swapped in `src/plates/`. Focal points are CSS variables per slot.
11. **The demonstration notice** is rendered only in staging with no endpoint, because it says nothing will be sent. If an endpoint is set in a staging build the notice is not rendered.
12. **Contact topic is not preselected without JavaScript** (a static page cannot read `?topic=`); the Topic field is visible and editable.
13. **Not changed on purpose:** the Procurement heading at 320 px with 200% text still breaks mid-word (pending the owner's review), colours, type, copy, motion values.

## Declared text that is not approved copy (open for Strategy)

Everything in `src/proto.json`; new in this build: **"Sending needs JavaScript in this demonstration, so nothing can be sent from this page without it."** (shown only without JavaScript, only when no endpoint is configured), the aria labels `Primary`, `Footer`, `Products`, and the site name `Cardinal` in Open Graph. Earlier items (field errors, five privacy placeholders, "Page not found", "Go to the home page", "Skip to content") are unchanged.

## Deliberately not done

Photography; the Privacy notice; any real enquiry destination; a favicon (an empty one is declared so browsers do not request one); a Content-Security-Policy (inline JSON and style attributes are used); analytics; cookie banner; a runtime config file (the endpoint is a build setting); an nginx or CDN rule set tested against a live server (the plain server in `tests/server.js` is what is tested); critical CSS extracted automatically (the split is by file section).

## What the lab does not prove

Headless Chromium only, software rendered, no GPU: no real phones, no Safari or Firefox, no screen reader (axe is automated and does not replace VoiceOver or NVDA), no slow or lossy network (transfer sizes are real, timings are not), no person has used the site. Motion, frame rate and the transitions between separately loaded pages need a device review. Page weights are measured on a local server with compression on; a host that does not compress text will send more.
