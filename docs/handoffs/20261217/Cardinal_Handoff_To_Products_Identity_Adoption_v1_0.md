# Cardinal identity adoption guide for the five products — Design and Code

**17 December 2026 · Version 1, release 1.0.0 (final) · Claude Design → Design and Code for Accord, People, Connect, Trade and Procurement, via Strategy and Requirements (Codex) and the owner**

**Status** — **Release 1.0.0 (final).** The founder approved RC2 as the identity direction with ochre as the only Trade colour on 17 December 2026. It keeps RC2's lockup file choice for operational headers and for reversed lockups at 12 to 19 px (section 3) and changes one thing: Trade is ochre #8B6A00, not the provisional olive. RC1 and RC2 are preserved in `brand/cardinal-identity/archive/rc1/` and `archive/rc2/`. This is the one authoritative guide for how a product takes on the approved Cardinal identity. Each product repository should link to it and to the versioned assets, not copy it.

> **No technical renames or cross-repository rollout are authorised here.** This guide says what the public identity is and how to adopt it when the owner assigns the work. It does not rename repositories, packages, APIs or data, and it does not start any product's rollout.

**Owner relay** — “Cardinal has an identity adoption guide for the five products. Read docs/handoffs/20261217/Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal when you are assigned identity work; it links the v1.0 assets, and nothing in it authorises a rename or a rollout.”

**Where things are** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. Paths below are relative to this file.

- Assets, palette, templates, manifest: [`brand/cardinal-identity/v1.0/`](../../../brand/cardinal-identity/v1.0/) (read its [README](../../../brand/cardinal-identity/v1.0/README.md); every file is in the [manifest](../../../brand/cardinal-identity/v1.0/MANIFEST.csv) with its purpose, background, size, version and status)
- Rules and drawings: [Brand Guidelines v1.0 (PDF)](../../../brand/cardinal-identity/v1.0/guidelines/Cardinal_Brand_Guidelines_v1.0.pdf)
- Colours for code: [`palette/cardinal-tokens.css`](../../../brand/cardinal-identity/v1.0/palette/cardinal-tokens.css) and [`cardinal-palette.json`](../../../brand/cardinal-identity/v1.0/palette/cardinal-palette.json)
- Pictures below: [`images-v1/`](images-v1/)

## 1. What every product adopts

1. **Name.** The public name is *Cardinal* plus the product: Cardinal Accord, Cardinal People, Cardinal Connect, Cardinal Trade, Cardinal Procurement (provisional). *Cardinal ICT* is for legal contexts only. *Midas* is retired. Payments is Cardinal Connect.
2. **One corporate wordmark.** CARDINAL is the same drawing in every product. The product is carried by an uppercase descriptor in its accent colour, a distinct app icon, and the surfaces in section 4. Never recolour the corporate mark per product.
3. **Crimson is a signature.** Signature Crimson #B51232 is the first A of the wordmark and nothing else. It is not a button, panel, hero or error colour.
4. **Midnight carries the product.** Ordinary actions, selection and chart emphasis stay Midnight #0B1628. Operational red (#D92D20) is only for errors and destructive actions, and a destructive action is labelled in words. Every status pairs an icon with text.
5. **Product accents are brand surfaces only**: descriptors, app icons, switchers, sign-in identity, headers, product cards, collateral and document covers. Not status, not ordinary controls.
6. **Dark surfaces use the lifted values.** Reversed first A #BE2E4B at a wordmark cap height of 20 px or more, #CD5E74 below 20 px; each accent has a lifted value in the palette file. Use the file table in section 3 rather than choosing a colour by hand.

## 2. The five products

| Product | Public name | Descriptor | Accent (light) | Accent (on Midnight) | Status | Legacy name |
|---|---|---|---|---|---|---|
| Accord | Cardinal Accord | ACCORD | #8E2B70 | #B26F9E | Approved | Midas Accord (repository `bnganyi/chama`) |
| People | Cardinal People | PEOPLE | #0B7285 | #3C8E9D | Approved | Midas HCM (Strategy to confirm this is People's predecessor) |
| Connect | Cardinal Connect | CONNECT | #4F3FC9 | #8075D8 | Approved | Midas Payments |
| Trade | Cardinal Trade | TRADE | **#8B6A00 (ochre)** | #997C1F | **Approved colour** (founder, 17 December 2026). It is the closest accent to the warning status colour (18° on the colour wheel): never use it for a warning, and keep the warning's own orange, icon and words inside Trade screens | Midas Trading |
| Procurement | Cardinal Procurement | PROCUREMENT | #3C7A2A | #5B8F4C | Colour approved; **name provisional** (working identity; Strategy is assessing KenTender recognition) | KenTender (to be confirmed by Strategy) |

Trade is ochre #8B6A00 in every file of release 1.0.0. If you took the olive files from RC1 or RC2, replace them with the Trade exports and palette from the release; nothing else in this guide moves.

## 3. Which file for which job

Link to the versioned path; do not copy a variant into your repository and edit it. If a variant you need is missing, ask the owner for a Design change rather than drawing one.

| Need | File (under `brand/cardinal-identity/v1.0/`) |
|---|---|
| **Choose the lockup file** | By surface, use and **wordmark cap height** (the capital letters of CARDINAL, in px, not the whole lockup): table below and `products/lockups/lockup-rules.json` |
| One colour (print, stamps) | `products/lockups/svg/cardinal-<product>-lockup-black.svg`, `...-lockup-white.svg` (no accent; never on screens where the accent is available) |
| Corporate wordmark | `wordmark/svg/cardinal-wordmark-{full-colour,reversed,reversed-small,midnight,black,white}.svg` |
| Product icon | `app-icons/<product>/cardinal-<product>-icon.svg`, PNG ladder in `png/` |
| Browser-tab icon | `app-icons/<product>/favicon/` (`favicon.svg`, 16, 32, 48 px PNG, `favicon.ico`) |
| iOS icon | `app-icons/<product>/ios/cardinal-<product>-ios-1024.png` (opaque; the system rounds it) |
| Android | `app-icons/<product>/android/` (adaptive foreground and monochrome layers, background colour file, Play 512) |
| Installable web app | `app-icons/<product>/pwa/` (any and maskable, 192 and 512) and `app-icons/web-app-manifest-icons-snippet.json` |
| Avatar | `avatars/cardinal-<product>-avatar-512.png` |
| Product glyph alone (switcher, header) | `products/icons/svg/cardinal-<product>-glyph-white.svg` |
| Colours | `palette/cardinal-tokens.css` (CSS) or `palette/cardinal-palette.json` |
| Email signature | `email/` |
| Document templates | `templates/` and `print/` |

**Lockup files** (`products/lockups/svg/cardinal-<product>-lockup-<variant>.svg`; every product has all eleven variants)

| Use | Surface | Under 12 px | 12 to 19 px | 20 px and over |
|---|---|---|---|---|
| Full colour (documents, covers, marketing) | Light | `small-light` | `light` | `light` |
| Full colour | Midnight or dark | `small-reversed` | `reversed-lifted` | `reversed` |
| Operational (sign-in, header, switcher, working screens) | Light | `neutral-small-light` | `neutral-light` | `neutral-light` |
| Operational | Midnight or dark | `neutral-small-dark` | `neutral-dark` | `neutral-dark` |

Below 10 px cap height there is no lockup: use the product icon and the product name as text in Inter. The first A is #B51232 on light at every size; on dark it is #BE2E4B at 20 px and over and #CD5E74 below 20 px. The descriptor is Sora Light from 12 px, Sora Regular below. Operational files keep the wordmark entirely Midnight (light) or white (dark) and put the accent in the descriptor only (lifted to 4.5:1 on dark).


The corporate set (`app-icons/corporate`, `favicons/`) is for the Cardinal website and the corporate app, not for a product.

## 4. Where it goes: surface by surface

| Surface | What to use | Rules and acceptance |
|---|---|---|
| **Sign-in** | Operational lockup at cap height 16 px or more (`neutral-light`; `neutral-dark` in dark mode); the product name as text beneath or in the title | No crimson control. Primary button Midnight. Dark mode uses `neutral-dark`, not `reversed`, so the wordmark stays all white. |
| **Application header** | Operational lockup at the preferred cap height of 14 px (`neutral-light` or `neutral-dark`); avatar on the right | The accent appears only in the descriptor and icon. At 390 px wide PEOPLE and PROCUREMENT both fit at 14 px. If space is short, step down to 12 px with the same file; below 12 px use `neutral-small-light` or `neutral-small-dark`; below 10 px drop the lockup for the product icon and the product name as text. |
| **Product switcher** | Icon tile (or white glyph on the accent) plus the product name; current product marked by text weight and a Midnight indicator | Do not rely on colour to show which is current. Provisional products keep the same treatment. |
| **Browser tab** | `<title>Cardinal <Product></title>`; the product favicon set | Check the glyph at 16 px in Chrome, Safari and Firefox. Set `theme-color` to Midnight unless the product chooses its accent. |
| **Phone home screen** | Platform icon exports; label “<Product>” or “Cardinal <Product>” per platform length limits | Check at 60, 40, 29 and 20 pt beside the other four. Shapes, not only colours, tell the products apart. |
| **Reports, statements, exports (PDF and print)** | Light lockup at the top left; a short accent rule under it; title in Sora Medium or Inter Medium; footer carrying the verified registered legal name | The footer text in the templates is a placeholder; replace it with the exact registered name Strategy confirms. Cardinal ICT is legal use only. |
| **Email** | Plain-text first; if branded, the light lockup at 150 px wide (2x image; cap height 10 px or more) in a table layout, with alt text | Test with images off. Use the signature files for people; system notifications use the product lockup. |
| **Product cards and marketing** | Icon tile, descriptor, category line; Midnight and light surfaces | No red panels or heroes. Website work follows a separate brief. |
| **Error and empty states, system messages** | Wordmark in one colour; status colours with icon and text | Product accents are not status colours. |
| **Documents and templates** | The Word and PowerPoint templates; install `fonts/static` first | All bracketed items are placeholders. |

The Connect operations screen is the reference for status. It shows **Review matched**, **Failed** and **Reverse payment** together; the primary action is Midnight, the failure pairs an icon with the word, and the destructive action is labelled in words:

![Review matched, Failed and Reverse payment together](images-v1/05-connect-review-matched-failed-reverse-payment.png)

Accord shows every placement of one product (lockup, icon, switcher, sign-in, header, product card, document cover). The same rules apply to the other four:

![Accord across its placements](images-v1/04-accord-across-its-placements.png)

![Installed apps beside the corporate A](images-v1/06-installed-apps-beside-the-corporate-a.png)

## 5. Before and after

These are illustrative reconstructions of Connect, not screenshots. The “before” side redraws the retired Midas Payments logo from the Payments repository (read only); the “after” side uses the v1.0 files. Names, amounts and addresses are placeholders.

**Browser tab and header**

![Browser tab and header, before and after](images-v1/01-browser-tab-and-header-before-after.png)

**Sign-in**

![Sign-in, before and after](images-v1/02-sign-in-before-after.png)

**Outbound documents and email.** Which documents or messages Cardinal Connect sends is for the Connect team to confirm; in the Payments repository “statements” are inbound bank and provider statements, so this guide does not say that Connect produces statements or any particular notification. The specimen uses placeholder titles and text to show how any outbound document or notification carries the identity.

![Outbound document and email, before and after](images-v1/03-document-and-email-before-after.png)

## 6. Legacy names

Public text changes; internal identifiers do not, until a separate technical rename is authorised.

| Legacy | Say instead | Notes |
|---|---|---|
| Midas Payments | Cardinal Connect | Also “Payments” as a product name |
| Midas Accord | Cardinal Accord | |
| Midas Trading | Cardinal Trade | |
| Midas HCM | Cardinal People | Strategy to confirm the succession |
| KenTender | Cardinal Procurement | Provisional; see Strategy's assessment |
| Midas, the Midas suite | Cardinal | The family. Do not write “Cardinal suite” or invent a family name. |
| Chama (repository name) | no public use | Internal name of the Accord repository |
| Cardinal ICT | Only in legal contexts | Contracts, registration, statutory notices; verify the exact registered name |

**Public branding (change when the owner assigns your product)**

- Visible product names: page titles, headers, sign-in text, navigation, button and help copy, error pages, emails, SMS and push text, PDF and export headers and footers, store listings, `aria-label` and alt text.
- Logos and icons: wordmark, favicon, app icons, avatars, social images, document covers and templates.
- Colour of the identity strip, descriptor and icon, using the tokens.
- Marketing and documentation copy that a customer reads.

**Internal and out of scope here (do not rename as part of adoption)**

- Repository names (`midas_payments`, `chama`, and the like), package and app IDs (`midas_payments`, `midas-payments-client`), module and namespace names.
- API and method paths (for example `midas_payments.api.*` called by the client), event and message names, webhook paths, queue names.
- Data: DocType and table names, field names, enumerations and the shared Accord–Payments interface contract, stored values, logs and audit records (never rewrite history).
- Environment variables and configuration keys (for example `MIDAS_*`), database and site names, internal asset URLs such as `/assets/midas_payments/...`.
- Past handoffs, reviews, specifications and commit history: leave them as they are; add a one-line note in the product's `READ_FIRST` if helpful.
- Legacy design-system tokens, for example the Payments client's `--brand` family. How product colour and Midnight map onto operational controls is a question for the application design system, which has not started. Until then, do not recolour operational controls from brand accents.

**What a Code session will find in Connect.** Read-only inspection of the Payments repository on 17 December showed visible legacy branding in the client's `index.html` (page title and favicon path), the `PayShell` group label, and the design-system bundle (the logo function, an `aria-label`, sign-in and unlock copy, and status text that names Midas Accord), plus the legacy lockups and icons under the app's `public/images/brand`. Nothing was changed. Internal identifiers appear throughout the package, tests, docs and API names and stay as they are.

Retire legacy artwork by replacing the files under their existing paths when your adoption work is assigned; do not keep both identities live.

## 7. Acceptance checklists

**Design team (per product)**

- [ ] Wordmark and lockups come from the v1.0 files, unmodified, with clear space X and above the minimum sizes
- [ ] Sign-in, header and switcher use the operational lockup for the surface (`neutral-light` or `neutral-dark`, small variants below 12 px) and the accent only for descriptor and icon; no red panels or buttons
- [ ] Status screens use icon plus text; Midnight primary actions; destructive actions labelled in words; the Connect example is reproduced where the product has the same states
- [ ] App icon checked at 60, 40, 29 and 20 pt beside the other four and in greyscale
- [ ] Dark surfaces use the file the table in section 3 gives for the cap height, which carries the lifted accent and, below 20 px, the lifted first A
- [ ] Reports, documents and templates carry the lockup and a verified legal footer; placeholders replaced
- [ ] The provisional item is marked (the Procurement name) and nothing depends on it; Trade uses ochre #8B6A00 and warnings in Trade screens keep their own orange, icon and words
- [ ] Hausa, Yoruba and Akan text, where shown, is set in Inter

**Code team (per product)**

- [ ] Assets consumed from the versioned release path (record the version, `1.0.0`); no hand-edited or redrawn copies
- [ ] Colours from the tokens file or JSON, not hard-coded hex; corporate, product and status groups kept separate
- [ ] Page title, favicon set, `theme-color`, web manifest and store or platform icons updated
- [ ] Every public string checked: titles, headings, emails, exports, `aria-label`, alt text, error pages; a search for the legacy names finds only internal identifiers and history
- [ ] No rename of repositories, packages, API paths, DocTypes, environment variables or data contracts
- [ ] Light and dark screenshots reviewed; no 404 for brand assets; email renders with images off
- [ ] Contrast checked for any accent used as text (4.5:1) and for the lifted values on Midnight

**Shared release gate** — the owner approves public rollout; Strategy has completed trademark, domain and social-handle clearance and confirmed the registered legal name; the Trade hue and Procurement name are decided or still flagged.

## 8. Not covered, and who owns it

- Full website design and the application design system: separate workstreams, not started.
- Trademark, domain and social clearance, and the KenTender assessment: Strategy. Similarity flags carried forward: Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, and Adobe's white A on a red tile. No clearance is established.
- Real-device and print proofs, accessibility audit of live screens, Office and email-client checks: pending (see the release `CHECKS.md`).
- Changes to this guide or the assets: through the owner to Design.
