# OPEN_DECISIONS

Only unresolved items. Everything else in the spec is decided. **Owner** says who can close it. No proposed copy is applied in the study; where wording is needed it is declared in `source/proto.json` and listed in section B.

## A. Decisions needed

| # | Decision | Why it matters | Owner |
|---|---|---|---|
| 1 | **Demonstrations and the acceptance criteria that name them.** The founder set demonstrations aside, so the study has none. `CRD-WEB-001` AC02, AC04, AC09, AC10 and AC11 still refer to them (and `CRD-WEB-002` keeps `[Optional proof]`, `[Optional disclosure]`, `[Boundary illustration]` lines). | The study cannot pass those criteria as written; they should be retired, rewritten, or marked “deferred”. | Strategy |
| 2 | **Connect boundary line.** The approved copy has a bracketed “Boundary illustration” (“Your provider handles the funds. Connect verifies and reconciles transaction records. Your application applies …”). It is not public copy, so the Connect page does not show it. | The line is the clearest statement of what Connect does *not* do; without it the page says less than the requirements allow. | Strategy (can promote it to public copy) |
| 3 | **Privacy notice.** The page exists with five labelled placeholders; no notice is written. Needs: who is responsible for the information, what the form collects, why and how it is used, who receives it and for how long, the visitor’s rights and how to reach the team. | The enquiry form links to it; the site cannot go live without it. | Strategy + legal |
| 4 | **What “confirmed” promises.** The approved sentence says the team “will review your message and reply by email”. Production must (a) show it only after durable acceptance, (b) have a monitored place the enquiry lands, (c) have someone accountable for replying. | If no one is watching, the sentence is untrue. | Strategy (operations) |
| 5 | **Edit after “delivery uncertain”.** If the visitor changes their answers and retries, the service keeps the first stored version unless it supports update by key. | Avoids two different versions of one enquiry. | Code + Strategy |
| 6 | **Field length limits and what is stored.** Recommended in FORM_CONTRACT §1. | Needed for validation messages and storage. | Code |
| 7 | **Spam control.** Honeypot only in the study. Provider/approach for rate limiting and any challenge (must be accessible). | Open forms are attacked within days. | Code |
| 8 | **Contact details.** The approved copy gives no email address, phone number, address or social link; the form is the only route. | Visitors without a form-friendly device have no route. | Strategy |
| 9 | **Photography.** All imagery is rendered placeholder art in swappable slots. Commission a shot list: a city at dusk, an office with people in window light, a plot of land at golden hour with a small group, a road interchange at dusk, a covered warehouse aisle in daylight, a terraced building facade. Real people and places only with permission; no stock Africa clichés. | The art is honest but generic; photography is what will make it Cardinal’s. | Founder + Strategy |
| 10 | **Device tester.** The device checklist (DESIGN_SPEC §8) needs a named person and real phones. | Every motion claim below is lab-rendered only. | Founder |
| 11 | **Company facts, domain and clearance.** Legal entity line, domain, canonical URL, trademark clearance, and the Procurement name are Strategy’s; the study uses placeholders. | Cannot be filled by Design. | Strategy |

## B. Text the study shows that is not in `CRD-WEB-002` (declared; approve or replace)

| Where | Text | Why |
|---|---|---|
| Form errors | “Enter your name.” · “Enter your email address.” · “Check the email address.” · “Write a short message.” | The approved copy has the summary sentence but no per-field messages. |
| Privacy | Five bracketed placeholders (see `proto.json`) | No notice written. |
| 404 | “Page not found” · “Go to the home page” | Needed for any unknown address. |
| Skip link | “Skip to content” | Keyboard users need it; not visible until focused. |
| Back links | Visible text is the approved product name or “Cardinal”, with an arrow; the spoken label is “Back to …” | A way back from the form to where the visitor was. |
| Confirmation | Uses “Cardinal {Product}” in the approved sentence | The approved sentence has `{product}`; the study fills it with the full approved product name. |
| Prototype notice | “This is a demonstration. Nothing you enter will be sent.” | Approved; **remove at build**. |
| Review layer (`?review=1`) | Panel labels and simulator controls | Internal only; never shown by default. |

## C. Copy changes Design believes are needed (listed, **not applied**)

1. **Meta descriptions.** The study uses each product’s full approved lead paragraph (about 200–280 characters). Search results truncate near 155–160. Strategy should approve a shorter description for each product and for Home.
2. **Home meta description** repeats the tagline paragraph; a short sentence is better for sharing. Same approval route.
3. **Connect:** consider promoting the “Your provider handles the funds …” line (decision 2).
4. **Contact page title** is “Talk to Cardinal · Cardinal” (built from the approved heading); Strategy may prefer “Contact Cardinal”. The heading is approved as “Talk to Cardinal”.

## D. Known limits of the evidence (not decisions)

- **Stale wide-screen sheets:** `evidence/sheets/wide-*-product-*.jpg` predate the Procurement symbol fix (white tile there). Re-capture with `make-evidence.js <dir> seam`.
- **Perf, contrast and fuzz** were run before the last three fixes (card-heading wrap, symbol ids, selector grid); the whole-site check (197 pass) and the phone-heading run (60 of 60) were after them.

- No person has used the site. All checks are lab checks in software-rendered Chromium (no GPU); frame rates and timings are indicative only.
- Not tried: real phones, Safari, Firefox, a screen reader, a slow network, a real form service.
- The plates are rendered, not photographed.
- The reference file is one 2.8 MB document; production must split plates and load them by need (DESIGN_SPEC §7).
