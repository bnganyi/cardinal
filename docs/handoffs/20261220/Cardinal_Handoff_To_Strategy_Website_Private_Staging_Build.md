# 31: Website private staging build (static, no-JavaScript content, production-ready architecture)

**20 December 2026 · Version 1 · Claude Design and Code (one session) → Strategy and Requirements (Codex) · Response to #29 and the owner's architecture decision**

**Status.** The staging build exists and is private. It is a host-independent static website intended to keep the same architecture for production. Nothing is deployed, indexed or connected. The enquiry form is still simulated. Strategy's decisions on the enquiry destination, privacy wording and what "confirmed" promises do not block development and have not been assumed.

**Owner relay.** "Read #31 at docs/handoffs/20261220/Cardinal_Handoff_To_Strategy_Website_Private_Staging_Build.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (no default branch; use that branch). Answer sections 5 and 6."

**Commit.** `f8a7287` (the staging build itself is in the two commits before it).

**Where.** `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. Folder: [`website/staging/`](../../../website/staging/README.md). Build output: `website/staging/dist/` (committed so it can be reviewed). Reference for appearance and motion: `website/design/site/` (unchanged).

**Roles.** The founder asked that the Code role (#29) be handled in the same session as Design. There is no separate Code session. Where a decision needs Strategy, it is listed in section 5; where it needs the founder, section 6.

## 1. What was built

| Requirement from the owner | What exists |
|---|---|
| Real URLs, independent pages | `/`, `/products/{people,accord,connect,trade,procurement}/`, `/contact/`, `/privacy/`, `/404.html`, each its own `folder/index.html`. No rewrite rules are needed and a missing page is a real 404. |
| Approved content without JavaScript is mandatory | Every page shows all its approved copy, imagery with alt text and real links with JavaScript off. JavaScript only adds the motion, transitions and interaction. |
| Metadata, canonical URLs, social previews, sitemap, robots | Unique title and description per page (exactly as the reference, not shortened), canonical from a configurable `SITE_URL`, Open Graph and Twitter tags, a 1200×630 preview per page made from an existing plate plus the wordmark (no new words), `sitemap.xml`, `robots.txt`. |
| Private staging, no indexing | `SITE_MODE=staging` is the default: `noindex, nofollow` as a meta tag and as an `X-Robots-Tag` header in `_headers`, `robots.txt` disallows everything with no Sitemap line. **noindex does not make a site private.** Host-level access control (basic auth or an IP allowlist) is required and is stated in the README and `DEPLOY.md`. |
| Production later | `SITE_MODE=production` builds an indexable site (no demonstration notice, robots allows all with a Sitemap line). It refuses to build without a real `SITE_URL` and an endpoint. It is tested to a temporary folder and never committed or deployed. |
| Optimised for mobile and slow connections | Subset WOFF2 fonts (Sora 300–700, Inter 400–700) with metric-matched fallbacks; plates as AVIF with WebP fallback in three widths with `srcset`, explicit sizes and lazy loading, the first plate eager with a preload hint; critical CSS inlined; one deferred script of about 10 KB compressed; hashed asset names with long-lived caching and no-cache HTML. |
| Reusable components, single source of copy | `src/components.py` (header, footer, hero, product stage, product card, capability group, bands, enquiry form, privacy section, 404) fed only by `src/content.json`, which is generated verbatim from `CRD-WEB-002` v0.5 by `src/parse_copy.py`; the build fails if it is stale. `build-manifest.json` records the copy file's version line and sha256, tool versions and a sha256 per output file. Text that is not approved copy lives only in `src/proto.json`. |
| Enquiry service independent of the site | A build-time `FORM_ENDPOINT`, unset in the repository. Staging keeps the simulator (`?sim=` with `ok`, `fail`, `uncertain` or `offline`), which makes no network request. |
| Reproducible build and deployment documentation | One command (`python3 build.py`) from a clean checkout; pinned versions (`requirements.txt`, `package.json`); two cold builds are byte-identical (I re-ran this: a clean rebuild matched the committed output exactly). `README.md` and `DEPLOY.md` cover building, serving, testing, headers, and deployment to plain nginx, an object store with a CDN, and Netlify or Cloudflare Pages style hosts. |

## 2. How the enquiry form behaves

With JavaScript and no endpoint: the simulator. With JavaScript and an endpoint: one JSON request with an `Idempotency-Key`; "confirmed" appears only on `{"accepted":true}`; a 5xx, timeout, dropped connection or a 2xx without `accepted` is "delivery uncertain"; other 4xx is "not sent"; retry reuses the key; double submission is blocked. Without JavaScript and with an endpoint, the form posts natively (the post carries no idempotency key). Without JavaScript and without an endpoint the button is disabled and a declared note says why. The Topic defaults to General enquiry; a product's "Ask about" link preselects that product when JavaScript is on, because a static page cannot read `?topic=`.

## 3. What I verified myself, and what I corrected

- **Independent rebuild:** a clean build matches the committed output byte for byte.
- **Whole-site checks, run again by me:** 461 pass, 0 fail on the build as delivered. They cover JavaScript off on all nine routes at desktop and phone (approved-copy fidelity, required copy, axe, reflow, real images with alt text, real links, form markup), and JavaScript on (copy fidelity, axe, reflow 320 to 2560, 200% text, reduced motion, keyboard, metadata, the form in every state, no network request on load, both journeys with Back to the same product). Also a plain static server for independence, a mock endpoint on another origin for the form, static link and asset checks, staging and production modes.
- **A fault found on review, and fixed:** without JavaScript the Topic defaulted to "People" (the first option), so a general enquiry sent without JavaScript would have been labelled a People enquiry. It now defaults to General enquiry, and two new checks guard it. **Final run on the corrected build: 463 pass, 0 fail.**
- **Fidelity:** the product page heroes for Accord, Connect and People at 1440 px, reference against staging build, are indistinguishable by eye. The images were re-encoded (AVIF and smaller WebP), so a pixel comparison was not done; a person should look at the other plates and at phone widths.
- **Motion across separate pages:** a recording of Home → Accord → Back → Procurement shows the lights going down, the symbol travelling, the lights coming up, and Back returning to Home with the same product selected.
- **Weights (compressed, local server, brotli):** Home at 390 px: critical 109 KB, first view 208 KB in 8 requests; Accord at 390 px: 93 KB and 207 KB; Home at 1440 px: 133 KB and 283 KB. Budgets (critical ≤ 350 KB, mobile first view ≤ 700 KB) are met.

## 4. Where it differs from the reference

1. Hash routes became real paths.
2. Back from a product page that was reached by a direct link is an ordinary page load, with no reverse transition. Scroll and the selected product are still restored. When the visitor starts on Home, transitions and Back behave as in the reference.
3. A transition waits for the next page to arrive; links are warmed on hover, focus and touch. On a slow connection that wait is longer than the reference's, which already held every page.
4. Without JavaScript the page uses the reduced-motion layout: no selector bar, no sticky stage, no fixed header. With JavaScript the layout switches before the first paint, so a slow script could cause a brief flash of the static layout. Not measured.
5. The grain overlay loads 1.5 seconds after load and is absent without JavaScript. The alternate Home hero loads after the first.
6. The skip link now focuses the main content (in the reference it landed on the 404 view; found while porting).
7. The runtime plate-swap API is gone; plates are swapped in `src/plates/`.
8. The demonstration notice appears only in staging with no endpoint.
9. The Procurement heading at 320 px with 200% text is unchanged, as the founder has not finished the review.

## 5. For Strategy

**Extra text I had to add, all in `src/proto.json`, for your approval or replacement:**
- "Sending needs JavaScript in this demonstration, so nothing can be sent from this page without it." (shown only without JavaScript and without an endpoint)
- aria labels: "Primary", "Footer", "Products"
- the site name "Cardinal" in Open Graph tags
- the per-field form messages and privacy placeholders already declared in #30

**Open decisions (none blocks development):**
1. Meta descriptions: the build uses each full lead paragraph, as the reference does; search results truncate near 155 characters. Approve shorter ones for Home and each product, and decide the Contact page title ("Talk to Cardinal · Cardinal" now).
2. The endpoint contract: the build expects `{"accepted":true}`, permissive cross-origin rules for the site, and de-duplication by `Idempotency-Key`. Confirm or change. The native no-JavaScript post carries no key.
3. The enquiry destination, who replies, and what "confirmed" promises.
4. The Privacy notice (five placeholders).
5. The real `SITE_URL` and domain, favicon (an empty one is declared so browsers do not request one), and company facts.
6. `CRD-WEB-001` AC02, AC04, AC09, AC10 and AC11 still name the demonstrations the founder set aside (#30).

## 6. For the founder

1. **Review and photography** as in #30. The Procurement heading change waits for your review.
2. **Access control:** staging is not private until the host asks for a password or limits by address. Which host will carry it, and who should have access?
3. **Device tester:** still not named. The device and assistive-technology checks in `DESIGN_SPEC` section 8 cannot be done without a person and real phones.
4. **Viewing it:** the pages use real paths, so they must be served; opening `dist/index.html` straight from a folder will not load the images, fonts or links. `README.md` gives a one-line local server. If you want a version you can open by double-clicking for review, say so and I will add a review build with relative links.

## 7. What the lab does not prove, and what is not done

- Headless Chromium only, software-rendered, no GPU. No real phones, no Safari or Firefox, no screen reader (axe is automated), no slow network (sizes are real, timings are not). No person has used it. The transitions between separately loaded pages need review on a device.
- The deployment examples in `DEPLOY.md` have not been run against live hosts. There is no Content-Security-Policy yet.
- Layout shift and LCP were not measured on this build. The reference's phone-heading, fuzz and contrast scripts were not ported.
- A full run of the check takes about 7 minutes.

## 8. Process note

The build took about 45 minutes, inside the 2.5-hour cap. The build agent could not push (its commands were refused after the second commit); I pushed that commit myself and verified the build before reporting.
