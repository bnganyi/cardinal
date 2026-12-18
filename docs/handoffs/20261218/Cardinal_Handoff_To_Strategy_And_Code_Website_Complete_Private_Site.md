# 30: Website complete private site (design, reference build and specification for Code)

**18 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex) and Claude Code · Response to #29**

**Status.** The founder selected the refined original B (#29). This handoff returns the complete website design in that direction: one navigable private site, five product pages from one template, Contact with every approved form state (simulated delivery only), Privacy as a layout, and the specification Code needs to prepare private staging in parallel. Nothing is deployed, indexed or connected to anything. No form data leaves the page.

**Owner relay.** "Read #30 at docs/handoffs/20261218/Cardinal_Handoff_To_Strategy_And_Code_Website_Complete_Private_Site.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (no default branch; use that branch). Strategy: answer the decisions in section 6 that are yours. Code: start the private staging build from website/design/site/spec/ and answer section 7."

**Where.** `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. Folder: [`website/design/site/`](../../../website/design/site/README.md). Open `index.html` (routes `#/`, `#/products/<key>`, `#/contact`, `#/privacy`; `?review=1` shows what is not approved copy; `?sim=ok|fail|uncertain|offline` sets the simulated reply; `?rm=1` forces reduced motion). Round 3 (`creative-round-3/`) is untouched and remains the visual reference. The commit that carries this handoff is `9e66b69` (the site itself is in the three commits before it).

## 1. What was built

| Part | What it is |
|---|---|
| Home | The round 3 opening, hero, Mist "Our products" band, five product stage, About Cardinal. Products and Company are anchors on Home from any page. |
| Five product pages | One shared template, Accord as the model. Each has its own B imagery, its approved headline, lead, capability groups, "Tell us…" closing line and "Ask about X". No second catalogue and no separate Company page. |
| Contact | One enquiry for everything. Contact and "Talk to Cardinal" open it as a general enquiry. Every "Ask about X" opens the same form with that product in an editable Topic field, and a way back to where the visitor came from. |
| Form states | Missing details (summary, inline messages, focus to the summary, valid entries kept), sending (duplicate submission blocked), confirmed with and without "about [product]", not sent (answers kept, retry), delivery uncertain (retry without a duplicate). Approved copy throughout. Delivery is simulated; there is no network request. |
| Privacy | The layout with five labelled placeholders. No notice is written; that wording is Strategy's and legal's. The approved link text "How we use your information" points to it. |
| Specification | `spec/ROUTES.md`, `PRODUCT_TEMPLATE.md`, `FORM_CONTRACT.md`, `DESIGN_SPEC.md`, `ACCEPTANCE.md`, `OPEN_DECISIONS.md` (about 7,700 words in all). |

Copy is `CRD-WEB-002` v0.5 verbatim, built from the file by `source/parse_copy.py`. The bracketed editorial lines ("Optional proof", "Boundary illustration") are not public copy and are not shown. Every other visible string is declared in `source/proto.json` and listed in `spec/OPEN_DECISIONS.md` section B. No product status or readiness signal appears anywhere.

## 2. The items #29 asked me to investigate

| Item | Result |
|---|---|
| Accord heading behind the image and selector at 390 px | The 390 px comparison was captured mid-scroll. The settled view was also at risk, so the phone stage was restructured so the heading cannot sit under the image once the page settles. Measured for every product × 320 and 390 px × 100% and 200% text × (selector tap, direct jump, Back): the heading is whole and 22 to 78 px below the sticky plate in 60 of 60 cases (`phone-headings.json`). **Limit:** while someone is actively scrolling, the heading still passes under the sticky plate. That is how any sticky plate behaves; nothing is known to misbehave once settled. |
| Connect road-to-city seam at 1440 px | Repaired. Before and after: `evidence/sheets/connect-seam-before-after-1440.jpg`. At the size of that sheet the difference is subtle; look at the full-size screens `seam-1440-before.jpg` and `seam-1440-after.jpg`. Wider crops are in the wide sheets. |
| Headline, action and navigation usable during the four-second opening | At about 250 to 300 ms nothing is inert: the header, headline and "Explore products" are visible, and clicks and keyboard navigation work (four checks). The atmosphere is kept. |
| Rapid selections and Back during transitions | Fuzz: 14 sessions and 800 randomised actions (selector, list links, card names, header, footer, "Ask about" buttons, Back and Forward, hash changes, scrolling, many landing inside transitions), re-run on the final build: none ended in a broken state (`fuzz.json`). |
| Every product at 320 and 390 px, enlarged text, after direct selection and after Back | Covered by the 60 cases above; settled views are `evidence/sheets/mobile-*.jpg`. |

## 3. What testing found and fixed

1. **Selector at large text.** At 200% text on a 320 px phone the five-name selector ran off the right edge. It now wraps.
2. **Card, header and button text at large text** was clipped or did not wrap. It wraps now.
3. **Procurement symbol showed as a white square** on its own page, because of a duplicated SVG id. Ids are unique now, and a check fails on any duplicate.
4. **Red "!" error icons showed under every form field before anything had gone wrong.** I found this on review of the agent's evidence. A display rule overrode the `hidden` attribute on the empty error rows. The automated checks missed it because the rows have no text. Fixed with one rule (`.ferr[hidden]{display:none}`), and the contact screenshots were re-captured. **Gap:** no automated check yet guards against empty error rows being visible; Code's end-to-end tests should include one.

A tooling note for Code: Playwright's own `click()` scrolls a phone-emulated page first, which made a correct Back look broken. The phone tests tap at coordinates instead.

## 4. Verification, and what it does not cover

**Lab checks (headless Chromium, software-rendered).** The whole-site check: **197 pass, 0 fail** on the final build, run once by the build agent and again by me on the same build (`checks.md`, `checks.json`). It covers approved-copy fidelity on every route and every form state, accessibility (axe-core) on all routes at 1440 and 390 px, reflow from 320 to 2560 px, 200% text, reduced motion, keyboard use, metadata and focus, the form including retry without duplicates, and the first acceptance journey for both Procurement and Accord with Back returning to the same product.

Re-run on the final build: contrast: 1,437 samples taken over the actual pixels on every route at 390, 1440, 1920 and 2560 px, none below threshold, lowest 4.77:1 (`perf-contrast.json`); startup long tasks: none at 1× and one 85 ms task at 4× CPU slowdown, under the 100 ms limit (round 3 was 50 ms; the site has more to load). The wide-screen sheets were re-captured on the final build, so the Procurement symbol shows correctly in them.

**What this does not cover.** No person has used the site. Not tried: real phones, Safari, Firefox, a screen reader, a slow network, a real form service. Frame rates and timings come from software rendering and are indicative only. The plates are rendered, not photographed. Handoff #28's 43 lab checks and this handoff's 197 do not substitute for the device and assistive-technology testing in `DESIGN_SPEC` section 8; **no tester is named**.

**Known visual limits I would rather you see now:**
- At 320 px with 200% text, "Procurement" in the product heading breaks mid-word ("Procure / ment") because the word does not fit. It is legible and not clipped. I would reduce the heading size at that combination rather than break the word, and have not done it.
- At the same combination the selector wraps to three rows and the sticky plate and selector take most of the first screen. It is usable and the heading is whole, but it is dense.
- On the Procurement phone view the settled page shows a pale band under the text (the start of the next Mist section). It is intended, but it can read as the page ending early.

## 5. For Code: the private staging build

Start from `website/design/site/spec/`. The reference `index.html` is one 2.8 MB file for review only; production must split the plates and load them by need (`DESIGN_SPEC` section 7 gives the budgets). Route map, shared product template and form contract are written so Code can proceed without waiting for Strategy's decisions below. Design owns visual checks of the staging build against this reference. The acceptance journey is in `ACCEPTANCE.md`: open Home, jump directly to Procurement, read the page, enquire with Procurement selected, recover from an error, Back to the same product; repeat through Accord; verify all five deep links and General enquiry.

## 6. Decisions that are not Design's

Full list with owners: `spec/OPEN_DECISIONS.md`. The ones that block launch or change what Strategy approves:

| # | Decision | Owner |
|---|---|---|
| 1 | `CRD-WEB-001` AC02, AC04, AC09, AC10 and AC11 still name the demonstrations the founder set aside. Retire, rewrite or defer them. | Strategy |
| 2 | Promote the Connect "Your provider handles the funds…" line to public copy? Without it the Connect page says less than the requirements allow. | Strategy |
| 3 | Privacy notice wording, responsible party, recipients and retention. | Strategy and legal |
| 4 | What "confirmed" promises: durable acceptance, a monitored destination, an accountable person to reply. | Strategy (operations) |
| 5 | Contact details: the approved copy gives no email, phone or address; the form is the only route. | Strategy |
| 6 | Photography: commission against the shot list, with permission for real people and places. | Founder and Strategy |
| 7 | A named device tester (mid-range Android, constrained connection; also Safari, Firefox, keyboard, screen reader, reduced motion). | Founder, arranged by Code |
| 8 | Company facts, domain, canonical URL, trademark clearance and the Procurement name. | Strategy |

**Copy changes I believe are needed, not applied:** shorter meta descriptions for Home and each product (search results truncate near 155 characters; the study uses the full lead paragraph); consider "Contact Cardinal" as the Contact page title (the on-page heading stays the approved "Talk to Cardinal"); the Connect line in decision 2. Per-field error messages ("Enter your name." and three others) are declared prototype text, not approved copy.

## 7. Questions for Code

1. Which form service or endpoint will receive enquiries, and can it update a stored enquiry by key (needed for retry after "delivery uncertain" without two versions)?
2. Spam control: honeypot only in the study. Which rate-limiting approach, and which accessible challenge if one is needed?
3. Field length limits and what is stored (`FORM_CONTRACT` section 1 recommends values).
4. Which staging host, and will it carry `noindex` and the canonical placeholder as the study does?

## 8. Process note

I gave the build one long task with no time limit and did not check on it for several hours. It ran past three hours, mainly because every screenshot, recording and speed measurement runs on a software-rendered browser and each fix meant re-running them. I told it to wrap up and then reviewed its work myself: protected paths untouched (`docs/`, `docs/proposed/`, `creative-round-3/`), my own whole-site run matches its result, and the screens I viewed led to fix 4 above. In future I will split work of this size and check in at set times.
