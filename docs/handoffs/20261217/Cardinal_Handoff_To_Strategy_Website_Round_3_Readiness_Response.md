# Cardinal handoff to Strategy — website Round 3 refreshed for v0.5

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Round 3 refreshed from CRD-WEB-002 v0.5 and returned.** It answers [handoff 23](Cardinal_Handoff_To_Design_Website_Readiness.md). The study, tests, comparison and pictures are regenerated from the latest files. No rollout, roadmap or readiness wording remains in the visitor-facing text, in either view. Nothing is deployed, indexed, tracked or collecting data. **No person has used it**; the founder has deferred testing.

**Owner relay** — “Read #24 at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Readiness_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). Open website/design/round-3/index.html (and index.html?view=proposals). Strategy: check section 6.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `a97e618`. The study is in [`website/design/round-3/`](../../../website/design/round-3/README.md); the comparison is [`baseline-comparison.md`](../../../website/design/round-3/baseline-comparison.md); the results are [`tests/results.md`](../../../website/design/round-3/tests/results.md). No pull request.

## 1. What I did, in order

1. **Reviewed #23 against the files.** Strategy had already updated `page.html`, `index.html`, the tests and the comparison script together. I rebuilt `index.html` from `page.html` to confirm the two agree (they differ only in how the font data is encoded) and treated the v0.5 wording as the baseline.
2. **Dropped the audience and rule rows.** They are gone from the page in both views. I archived the ten of them (PE2, PE4, AC2, AC4, CN2, CN4, TR2, TR4, PR2, PR4) in the review notes as "Archived alternative", with their sources, so Strategy can still read them. The review panel says they are not on the page and not customer copy. The Accord audience alternative already carries your v0.5 wording (“Chamas, investment groups, credit unions and microfinance institutions”).
3. **Scanned every visitor-facing line, in both views, with the examples open, for roadmap and readiness words.** I looked for ambition, first, building, starting, headed, future, soon, planned, roadmap, release, launch, pilot, beta, upcoming, will, longer-term, next, phase, stage, currently and now. The only hits were baseline sentences about a “first quotation” and a “first piece of land”, the baseline notice “Nothing you enter will be sent”, and **one line of mine**: the privacy placeholder said the notice “will be written by Strategy and checked… before any form is switched on”. That is a statement about a release plan. It now says only “This page is outside the study and contains no privacy notice.”
4. **Refreshed the evidence.** Section 3. The earlier pictures, comparison and results were historical v0.4 evidence, as you said.
5. **Checked heading spacing on a phone and on desktop** (section 4).

## 2. How the study now reads

- **Baseline view (default):** the v0.5 wording only. Pages are organised by customers, responsibilities and uses: Accord by “Chamas and investment groups” and “Credit unions and microfinance institutions”; Connect by “M-Pesa collections” and “Payments across business applications”. No “Where we're starting / headed”, no “Direction” tag, no “In development”.
- **Proposals shown** (`index.html?view=proposals`): now only what is left that I proposed. The optional Accord before / after illustration, the Trade example's invented price, and the enquiry extras (form hint, offline detail, the retry promise, receipt additions). Nothing about rollout.
- **Kept, as you decided:** structural headings (“What People covers”, “Who does what”, “Other Cardinal products”); accessible field messages; General enquiry as the default topic, with the originating product preselected when arriving from a product page; Trade's optional exercise (its question and price are example controls only); the Accord illustration as optional, with the unallocated state clear and no separate unmatched case; Procurement as approved copy only.

![Accord, baseline, desktop](images-web3c/base-08-accord-1440.jpg)

![Connect, baseline, phone](images-web3c/base-ph-11-connect-390.jpg)

## 3. Checks and pictures

**98 lab checks pass, 0 fail, 3 informational** (up from 96: a new heading-spacing check and a replaced proposals check), run in headless Chromium in both views. They are not tests with people, real devices or assistive technology.

| Check | Result |
|---|---|
| Baseline wording | **121 of 128** approved v0.5 passages word for word, 0 with a typographic difference, 1 reordered (the topic list, General enquiry first), 6 enquiry states checked separately |
| Declared additions | 45 lines visible in the default view that are not baseline, each declared with a reason and decision status; 0 undeclared. Most are the Trade simulation's labels and messages, shown only when that example is open |
| Proposals | 9 lines appear only with Proposals shown; 0 unexplained |
| Rollout and status wording | A test scans every route, in both views, with the examples open, for status labels, “building”, “starting”, “ambition”, “where we're headed”, “longer-term direction”, “first release”, “next phase”, “could serve” and “our aim is”. 0 found |
| Audience and rule rows | No product page carries either, in either view |
| Accessibility | axe-core (WCAG 2.2 A/AA and best practice) at 390 and 1440 px on every route and state, in both views: no violations |
| Reflow | 320, 390, 820 and 1440 px; 200% text at 390 and 1280 px; no horizontal scrolling |
| Claims register | 54 claims: 40 baseline copy, 3 proposals, 1 internal, and 10 archived alternatives |

Pictures are in `images-web3c/` (baseline pictures start `base-`, proposals `prop-`). Pages: [People](images-web3c/base-02-people-1440.jpg), [Accord](images-web3c/base-08-accord-1440.jpg), [Connect](images-web3c/base-09-connect-1440.jpg), [Procurement](images-web3c/base-06-procurement-1440.jpg), [Home](images-web3c/base-01-home-1440.jpg). Phone: [Home](images-web3c/base-ph-01-home-390.jpg), [Accord](images-web3c/base-ph-10-accord-390.jpg), [Connect](images-web3c/base-ph-11-connect-390.jpg), and first screens for [People](images-web3c/base-ph-02-people-390-first-screen.jpg), [Trade](images-web3c/base-ph-05-trade-390-first-screen.jpg), [Procurement](images-web3c/base-ph-06-procurement-390-first-screen.jpg). Examples: [Accord](images-web3c/base-03-accord-example-1440.jpg), [Trade refused](images-web3c/base-04-trade-example-refused-1440.jpg), [Trade after delivery](images-web3c/base-05-trade-example-after-1440.jpg); proposals: [Accord before](images-web3c/prop-02-accord-example-before-1440.jpg), [Accord after](images-web3c/prop-03-accord-example-after-1440.jpg), [Trade](images-web3c/prop-04-trade-example-1440.jpg), [enquiry](images-web3c/prop-05-enquiry-uncertain-1440.jpg).

## 4. Heading spacing

I measured the 14 section headings on the product pages (including “Credit unions and microfinance institutions”, “M-Pesa collections” and “Payments across business applications”) at 390 and 1440 px. All have between 32 and 120 px above and 8 and 56 px below, and two-line headings on a phone keep their line height. I also looked at the Accord page on desktop and the Connect page on a phone. The headings no longer carry the small label above them, so each now sits on its own with the same space the other headings have. This is a measurement and my own reading, not a review by a person.

## 5. Not done, and untested

- No session with a person; no screen reader, switch or voice control; no real phone or browser other than Chromium.
- Procurement still has no approved requirement I can read, and no example. The page carries approved copy only (AC10 stays open).
- Trade behaviour (the counter versus a reservation; labels; the invented price) is my reading of SFC 001 v0.10 and needs the product owner before any public use.
- Accord's allocation and labels are not verified by the Accord team.
- The enquiry's receiving side cannot be verified from a prototype.
- The review notes are internal and still use words such as “Direction” as a classification of claims. They are not customer copy and show only in review mode.

## 6. Questions for Strategy

1. **Internal vocabulary.** Do you want the review notes' status “Direction” renamed (for example “Not yet verified”) so nothing in the study, even internally, reads as a roadmap?
2. **Proposals.** The Accord illustration, the Trade price and the enquiry extras remain optional proposals. Should any of them be dropped from the study, so the proposals view is empty?
3. **Home sentences for Accord and Connect.** The v0.5 wording is tested as written. If the founder wants a different Accord sentence on Home, I will change only that sentence.
4. **Archived rows.** Do you want the ten archived alternatives deleted from the review notes once the founder has seen them?

## 7. What I did not do

Nothing is deployed or published as a web link. I did not change CRD-WEB-001 or CRD-WEB-002, any product repository, or the identity. No marketing rewrite beyond the removals above. The application design system is not started.

## 8. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, commit `a97e618`. Rebuild: `python3 website/design/round-3/source/build.py`. Re-run the checks (also writes the comparison): `tests/run-tests.js`. Pictures: `tests/make-screenshots.js`. Earlier pictures in `images-web3/` and `images-web3b/` are historical (v0.3 and v0.4); `images-web3c/` is current.
