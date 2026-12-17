# Cardinal handoff to Strategy — website Round 3 study

> **Superseded in part by [handoff 22](Cardinal_Handoff_To_Strategy_Website_Round_3_Copy_Correction.md).** After Strategy's copy review (#21), the default view shows the approved CRD-WEB-002 v0.4 wording; the audience lines, rule lines and Accord treasurer views described below are now hidden proposals or removed, and the product status row is gone everywhere. Read #22 first. The pictures in `images-web3/` show the earlier version.

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Round 3 study returned for review.** It answers [handoff 19](Cardinal_Handoff_To_Design_Website_Round_3.md): five products as peers, the approved copy baseline (CRD-WEB-002 v0.3), identity v1.0.0, and the brochure question. Nothing is deployed, indexed, tracked or collecting data. **No person has used it**; the founder has deferred testing. Lab checks are not customer testing, and this document keeps them apart.

**Owner relay** — “Read the website Round 3 response at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). Open website/design/round-3/index.html in a browser; it is one file, and the Trade page has the working example. Strategy: check the decisions in section 9.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`. The study is in [`website/design/round-3/`](../../../website/design/round-3/README.md); open `index.html`. Round 2 is unchanged in `website/design/round-2/`. No pull request.

## 1. The answer to the brochure question

**A brochure asks the visitor to take our word. Round 3 gives them something to check.**

Where Round 2 asked visitors to take our word: every product page said what the product "brings" and offered no way to tell it from a competitor's sentence. Accord had one example; the other four had none. The headline, the lead and the capability list were all assertions. The one place a visitor could test anything was Accord, and that test was a static picture of a contribution being recorded.

Round 3 does three things:

1. **One checkable rule on every product page**, in the facts row under "A rule you can check". It is a plain sentence a buyer could test against a product, and each is backed by an approved requirement:
   - People: "A change in payroll cost is explained by approved inputs, and reviewed before the run is approved."
   - Accord: "A payment that cannot be identified is never applied to a member's balance."
   - Connect: "A repeated notification never produces a second receipt."
   - Trade: "Stock committed to an order is not offered to another customer."
   - Procurement: "An award is recorded against the published criteria, with the evidence considered and who approved it." (This one needs evidence; see section 5.)
2. **One hands-on example, placed under the capability it supports, closed by default.** The working one is on **Trade**: a fictional parts merchant has 12 cases on hand and 8 committed to a wholesale order. The visitor tries to sell 6 at the counter and is refused: "The counter can offer 4 cases, not 6…". They can then deliver part of the order and take a part payment, and watch three boards (Stock, Delivery, Money) change in the way the Trade requirements describe. [Open it](../../../website/design/round-3/index.html#trade) and press "Try to sell stock that is already promised".
3. **Removal.** The Accord "Two views" visual, the Accord relationship paragraph, "To get started / Enquiry only", the duplicate closing buttons, the lockup header option and the headline and company options are gone. A page that can be checked does not need more adjectives.

![Trade, desktop, example refused](images-web3/03-trade-example-1440-refused.jpg)

![Trade, desktop, after delivery and payment](images-web3/04-trade-example-1440-after.jpg)

![Trade example, phone, refused](images-web3/13-trade-example-390-refused.jpg) ![Trade example, phone, after delivery](images-web3/14-trade-example-390-after-delivery.jpg)

## 2. Two approaches, and which I recommend

| | A. Try to break the rule (recommended, built) | B. Annotated real product screens (considered, not built) |
|---|---|---|
| What the visitor does | States a rule, then tries it on a small simulated example | Sees an approved design screen with callouts |
| What they learn | Why the product refuses, in their own terms | What the interface looks like |
| Page length | +0 closed; Trade adds 1,597 px only when opened (2,833 px closed, 4,430 px open at 390 px) | Adds a screenshot section to every page |
| Loading | One file, 203 KB, no network request; the example is plain script | Images; heavy on mobile data |
| Accessibility | Keyboard-complete, status messages announced politely, 200% text and 320 px reflow checked | Annotated images need text alternatives and are unreadable on a phone without zoom (WEB-14) |
| Upkeep | One scenario per product to maintain against its requirements | Drifts with every release |
| Risk | Simulates behaviour that a product team must confirm (section 4) | Approved exports still carry the Midas name and a "Proposed" status, and imply availability. Publishing them needs the owner's permission, not given |

I rejected a compulsory cross-product walkthrough: it implies a live suite. Approach B could be a later second tier, once a product has a released interface and the permission to show it.

## 3. What was built

All five product pages and Home, at desktop and phone size, plus Contact and a Privacy placeholder.

- **Home:** tagline, opening, five products as ruled-row peers (icon, underlined name with arrow, category, one description), About Cardinal, Talk to Cardinal. Home is deliberately unchanged by proof hints so that no product looks more ready than another.
- **Each product page:** icon and title, category, headline, lead, **"Ask about X" directly after the lead** (it was below the first phone screen in the first build; now at 642 to 713 px), the three facts (who it is for, status "In development", a rule you can check), capability groups, "Direction" blocks where the copy is ambition rather than first delivery (Accord, Connect), one closing link, links to the other four products.
- **Contact:** six topics, preselected from the page; all five product pages carry the product to the form; states as in CRD-WEB-002 (field errors, failure, uncertain delivery with idempotent retry, receipt that promises no reply time).
- **Review layer** ("Claims and evidence"): outlines every claim on the page, coloured by its weakest status, with a source, what is still needed and a fallback.

![Home, desktop](images-web3/01-home-1440.jpg)

![Trade, desktop, closed](images-web3/02-trade-1440-closed.jpg)

![Procurement, desktop](images-web3/05-procurement-1440.jpg)

![Home, phone](images-web3/07-home-390.jpg) ![Contact, phone](images-web3/15-contact-390.jpg)

First screens on a phone (People, Accord, Connect, Trade, Procurement):

![People](images-web3/08-people-390-first-screen.jpg) ![Accord](images-web3/09-accord-390-first-screen.jpg) ![Connect](images-web3/10-connect-390-first-screen.jpg) ![Trade](images-web3/11-trade-390-first-screen.jpg) ![Procurement](images-web3/12-procurement-390-first-screen.jpg)

At 320 px: ![Home](images-web3/16-home-320-first-screen.jpg) ![Procurement](images-web3/17-procurement-320-first-screen.jpg)

The review layer on Trade: ![Trade review layer](images-web3/06-trade-review-layer-1440.jpg)

## 4. Verified, simulated, direction

Per your brief, each sentence on the site is tagged in the review layer. **The basis for "verified" is an accepted requirements document that covers the capability**, not whether the product ships today.

The register has **53 claims**: **26 approved requirement (A)**, **3 simulated (S)**, **15 direction (D)**, **7 need evidence (U)**, **2 placeholders (P)**.

- **A, approved:** cited to CHM BRSD 001 v1.16 (Accord), MPS 001 v0.10 (Connect), KPR 001 v0.2, HOR 001 v0.2 and PMR 001 v0.1 (People), SFC 001 v0.10 (Trade). Examples: provider custody and "funds go to the organisation's account" (MPS 001 §1); unidentified money never applied (CHM CON 05); stock committed is not offered again (SFC-007).
- **S, simulated:** the Trade example, the Accord contribution example, the contact form. Each is labelled "Simulated example… invented… Not a [product] screen".
- **D, direction:** Accord's wider financial platform, Connect's hub across providers, and the suite sentences. They are tagged "Direction" on the page.
- **U, needs evidence:** the Procurement sentences (no approved requirement was available to me), plus a few product-wide claims (section 5).
- **P, placeholders:** company details, privacy notice.

What I could not verify and did not claim: "intelligent" (PMR PMD-08: signals are rule-based, no model), Accord "collective ownership" (INV 001: member amount is recorded original cost, not a title percentage), and any payroll payment ("payment file prepared" does not mean paid). None of these appears in the copy.

**Flag for the Trade owner:** the example shows a counter sale refused when it would take stock committed to an order. SFC 001 describes reservation and promised delivery; I have not found the approved rule for a counter override. Please confirm the refusal is right, and whether the label should say "reservation".

## 5. Evidence plan for the other four

Shown in the review layer for each product (strongest proof, what exists, what the team must supply).

| Product | Strongest proof I would build | What exists | What I need |
|---|---|---|---|
| People | A payroll line explained by approved inputs: pay, deduction, statutory schedule | KPR 001 v0.2 and the 62-screen prototype (Midas-named, synthetic) | Product-owner confirmation of release scope (SCP 001); a worked payroll fixture like SFC's W2; which statutory schedules may be named |
| Accord | A payment that cannot be identified, kept apart from a member's balance (AC02 asks for partial versus unmatched) | CHM BRSD 001 v1.16; Round 2 static example | A worked fixture of an unmatched receipt and a partial payment; confirmation of the "applicable interests" wording |
| Connect | A repeated notification producing one receipt | MPS 001 v0.10 and the Accord interface contract; no UI found | A fixture from the interface contract; WEB-09 record for the first delivery boundary (one verified M-Pesa PayBill) |
| Procurement | A criterion, an award reason and a supplier obligation connected, without private bid details | KenTender README only; `bnganyi/kentender` not attached to me | An approved requirement; a fixture; the name decision |

Procurement is the weakest. It carries the most "Needs evidence" claims, and the study says so on the page's review layer rather than hiding it.

## 6. Checks against the acceptance criteria

**Lab checks: 84 pass, 0 fail, 3 informational** ([`tests/results.md`](../../../website/design/round-3/tests/results.md)), run by `run-tests.js` in headless Chromium on this one file. **They are not tests with people, real devices or assistive technology.** They cover: no console errors or requests; reflow at 320, 390, 820 and 1440 px including the open example; 200% text; axe-core WCAG 2.2 A/AA on every route and state; keyboard use of Home, all five products, the Trade example and the form; the form states; Trade rules, including a 400-action random run that never broke an invariant; the claims register; identity fidelity (wordmark identical to the v1.0.0 file, ochre for Trade, no second red A); content hygiene (no Midas, KenTender, "coming soon", "intelligent" or guarantee wording).

| AC | Where this stands |
|---|---|
| AC01 First impression | Lab and a cold read by an independent AI reading only the closed page text (labelled: not a person). It routed a hardware shop to Trade, a savings-group treasurer to Accord, a county finance officer to Procurement. **Not tested with people** |
| AC02 Accord | Rule line and Direction tags separate the wider ambition from first delivery. **Gap:** the Accord example does not yet distinguish a partial payment from an unmatched receipt |
| AC03 People | Employer benefit, filing boundary and lifecycle on the page. Cold read: the lifecycle starts at an accepted offer, so recruitment before the offer is not shown (HOR covers it), and "statutory schedules" is not defined |
| AC04 Connect | Custody wording on the page; the provider holds funds. No example, so nothing to preserve |
| AC05 Contact | All states pass in the lab, one record on retry, no leakage to URL or storage. **The receiving side cannot be verified from a prototype** |
| AC06 Availability | Status "In development" on every product page. A WEB-09 record per product is still needed |
| AC07 Access, performance | Viewport, keyboard, contrast, text enlargement, reduced motion and lab performance recorded. **Gaps:** screen readers, switch control, real phones, other browsers, real-network performance |
| AC08 Truthfulness | Register as in section 4. Company details, privacy notice, destinations and the receiving owner are placeholders, not verified |
| AC09 Trade | The example answers it: available stock for another sale, and how partial delivery changes the open commitment. Verified in the lab, not with a buyer |
| AC10 Procurement | **Not met.** No example built; the criterion, award and obligation link is implied in the copy, not stated |
| AC11 Product evidence | With the example closed all five purposes read as complete pages. Open, verified for Trade only (one extra outcome); Accord's open state is the Round 2 example |

## 7. What the cold read found (copy points for you)

An AI given only the closed page text flagged these. They are for your decision; I did not change CRD-WEB-002.

- The People page omits recruitment before an accepted offer, and "statutory schedules" is undefined.
- Present-tense lines ("People brings…", "Trade brings…", "Procurement brings…") can be read as live by someone skimming. The status row says "In development" but a skimmer may not see it.
- Procurement's criterion, award and obligation link is implied, not stated.
- Accord's "applicable interests" is vague.
- The Home Accord and Connect sentences carry direction wording; Connect "across providers" goes beyond the first delivery boundary in MPS 001.
- Missing information a visitor would look for: price, timeline, who is behind Cardinal, what happens after an enquiry, which fiscal system Trade works with, which jurisdiction Procurement serves.
- Clearest page: Connect. Weakest: People. Lines it judged empty: the tagline, "Make the investment in your workforce count", "Close the day with fewer loose ends".

## 8. Limitations

- No person has used the study. A cold read by an AI is not a substitute.
- No assistive technology, real phones or other browsers.
- The Trade example is my reading of SFC 001 v0.10; the Trade owner has not seen it.
- The review layer's claim labels can overlap fact labels on the page; this is study-only.
- Only one example is built. The other four products have a rule line and an evidence plan, not a demonstration.
- Nothing from the confidential strategy document appears in the page or copy.

## 9. Decisions requested

1. **Is Trade the right working example?** I chose it because it makes the last two products peers, not an afterthought, and its requirements have a worked money and stock fixture.
2. **Do the rule lines stay?** They can be hidden in Study controls to compare.
3. **Which second example should I build, and which team supplies the evidence?** My order would be Accord (partial versus unmatched, closes AC02), then Connect.
4. **Trade owner:** confirm the counter-versus-reservation behaviour and the wording.
5. **Copy:** the points in section 7, including whether present-tense "brings" should become "is being built to".
6. **Procurement:** an approved requirement and the name decision, or an instruction to carry the page as a placeholder.
7. **WEB-09 records** for the "In development" status, per product; People release scope per SCP 001.
8. **Founder:** confirm "designed in Kenya", and supply verified company details, the privacy notice and the reply route.

## 10. What I did not do

Nothing is deployed or published as a web link. The identity was not reopened; no product repository was changed (I only read `chama`, `midas_hcm` and `midas_trading`). The application design system has not started. No technical rename or cross-repository rollout was done. The adoption guide's "Strategy to confirm" note for Midas HCM becoming People was removed, as handoff 15 confirmed it; the Procurement/KenTender note stays "to be confirmed".

## 11. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, study commit [`2132959`](https://github.com/bnganyi/cardinal/commit/2132959). Rebuild: `python3 website/design/round-3/source/build.py`. Re-run checks and pictures: `tests/run-tests.js` and `tests/make-screenshots.js` (Playwright and axe-core).
