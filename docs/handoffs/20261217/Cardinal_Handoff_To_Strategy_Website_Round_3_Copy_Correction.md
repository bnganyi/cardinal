# Cardinal handoff to Strategy — website Round 3 copy correction

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Round 3 corrected and returned.** It answers [handoff 21](Cardinal_Handoff_To_Design_Website_Round_3_Copy_Review.md) and supersedes the wording, status rows and rule lines in [handoff 20](Cardinal_Handoff_To_Strategy_Website_Round_3_Response.md). The default view now shows the approved CRD-WEB-002 v0.4 wording. Everything I proposed is behind a separate switch, labelled. Nothing is deployed, indexed, tracked or collecting data. **No person has used it**, and the founder has deferred testing.

**Founder amendment preserved** — No product status anywhere on the website, even after verification. The status row and its claim are gone from the source, the prototype, the screenshots and the tests, and a check now scans every route, in both views, with the examples open, for status or availability wording.

**Owner relay** — “Read #22 at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Copy_Correction.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). Open website/design/round-3/index.html for the baseline view and index.html?view=proposals for the proposals. Strategy: check the decisions in section 8.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, correction commit [`da773d2`](https://github.com/bnganyi/cardinal/commit/da773d2). The study is in [`website/design/round-3/`](../../../website/design/round-3/README.md). The comparison is [`baseline-comparison.md`](../../../website/design/round-3/baseline-comparison.md). No pull request.

## 1. The answer in short

- **Default view = approved wording.** Of 128 approved passages in CRD-WEB-002 v0.4, **119 appear word for word**, 2 with a typographic difference only (a stacked heading), 1 reordered (the topic list: I list General enquiry first so it is the default), and 6 are enquiry states checked separately. The tagline, opening, About, the five product descriptions, headlines, leads and all 18 capability descriptions are unchanged.
- **Proposals are a switch, hidden by default.** Study controls > Proposals, or `index.html?view=proposals`. Every proposal carries a purple "Proposed" label.
- **Nothing is hidden that has to be seen.** The prototype warnings stay in the default view: the enquiry notice ("This is a demonstration. Nothing you enter will be sent."), "Simulated example" on both examples, and the privacy page saying it is outside the study.
- **A check enforces it.** `run-tests.js` fails if any visitor-facing line in the default view is neither approved copy nor a declared addition, and if the Proposals switch adds anything unexplained. Today: 0 undeclared, 0 unexplained.

## 2. Source note: what came from you and what came from me

You asked for this note (“Yes to both the source note and review markers”). In the version you reviewed (commit 9414852), about a third of the longer text blocks were mine, not CRD-WEB-002's. I said so in chat but not in #20, which was the mistake.

| Category | Where it came from | In the default view now |
|---|---|---|
| Tagline, opening, About, five descriptions, headlines, leads, 18 capability descriptions, closing sentences, "Ask about X" labels, enquiry fields and states | CRD-WEB-002 v0.4, word for word | Yes |
| Audience lines (“Who it is for”) | Me, from the buyer notes in CRD-MSG-002 | **No. Proposal** |
| Rule lines (“A rule you can check”) | Me, from approved requirements | **No. Proposal** |
| Product status row | Me | **Removed everywhere** |
| Accord “The treasurer sees every receipt” and the member / treasurer views | Me | **Removed everywhere** |
| Accord before / after illustration | Me, from your correction | **No. Proposal** |
| Trade simulation labels and messages, unit price, scenario guidance | Me, from the baseline brief and SFC 001 | Visible only when the optional example is opened; **listed in the comparison for the Trade owner** |
| Headings “What X covers” and “Who does what”, breadcrumbs, “Other Cardinal products” | Me (structure and navigation) | Yes, **declared**; Strategy to accept or remove |
| Form hint, offline detail, retry promise, receipt extensions | Me | **No. Proposals** |
| Review ribbons, footer placeholder, internal channel placeholder | Me | **Hidden in the default view; internal** |

## 3. Your findings, one by one

| #21 finding | What I did |
|---|---|
| Home and product pages | Kept. **Restored the source full stops on all 18 capability titles.** Stacked headings and the inline closing link are listed as typographic and layout differences in the comparison |
| “Ask about …” labels | Corrected the attribution: approved copy, two per page in both |
| Facts rows | **Moved to the proposals view** (audience lines) and the review layer. Status omitted completely |
| Rule lines PE4, AC4, CN4, TR4, PR4 | **Removed from the default layout.** Kept as an opt-in proposal. The review layer says a requirement can support a demonstration but cannot itself approve public copy. Procurement's evidence gap stays open |
| Accord | **Restored the exact v0.3 / v0.4 disclosure.** Removed “The treasurer sees every receipt” and the member / treasurer views. The optional illustration shows KES 5,000 outstanding while KES 3,000 is unidentified, then KES 2,000 outstanding after confirmation and allocation, and is a labelled proposal |
| Trade | Kept the creative work, in **12 / 8 / 5** units as the brief says, and the visitor still changes a quantity and sees the consequence. Wording added by me is listed (section 6). The unit price and the money-board label are labelled proposals. Behaviour is still subject to the Trade owner |
| Enquiry and privacy | Mandatory warnings kept. Extra promises (safe retry, recognised earlier attempt, “not a booked appointment”, offline detail, form hint, “Nothing you typed has been lost”) are proposals, hidden by default. Legal placeholders and the alternative-channel placeholder are internal |
| Two views and the comparison | Section 4 and `baseline-comparison.md` |

## 4. Both views

| | Baseline view (default) | Proposals shown |
|---|---|---|
| Link | `website/design/round-3/index.html` | `website/design/round-3/index.html?view=proposals` |

People page, desktop: baseline, then with proposals.

![People, baseline](images-web3b/base-02-people-1440.jpg)

![People, proposals shown](images-web3b/prop-01-people-1440.jpg)

Accord example, desktop. Baseline shows the approved sentence only; proposals add the illustration.

![Accord example, baseline](images-web3b/base-03-accord-example-1440.jpg)

![Accord example, proposed before identification](images-web3b/prop-02-accord-example-before-1440.jpg)

![Accord example, proposed after confirmation and allocation](images-web3b/prop-03-accord-example-after-1440.jpg)

Trade example, desktop: baseline wording and consequence, then after delivery and payment; then with proposals shown.

![Trade, refused](images-web3b/base-04-trade-example-refused-1440.jpg)

![Trade, after delivery and payment](images-web3b/base-05-trade-example-after-1440.jpg)

![Trade, proposals shown](images-web3b/prop-04-trade-example-1440.jpg)

Delivery uncertain, enquiry: approved sentences by default, then with the proposed promise.

![Uncertain, baseline](images-web3b/base-07-enquiry-uncertain-1440.jpg)

![Uncertain, proposals shown](images-web3b/prop-05-enquiry-uncertain-1440.jpg)

Home and Procurement, desktop (baseline):

![Home](images-web3b/base-01-home-1440.jpg)

![Procurement](images-web3b/base-06-procurement-1440.jpg)

Phone, 390 px, first screens in the baseline view (People, Accord, Connect, Trade, Procurement):

![People](images-web3b/base-ph-02-people-390-first-screen.jpg) ![Accord](images-web3b/base-ph-03-accord-390-first-screen.jpg) ![Connect](images-web3b/base-ph-04-connect-390-first-screen.jpg) ![Trade](images-web3b/base-ph-05-trade-390-first-screen.jpg) ![Procurement](images-web3b/base-ph-06-procurement-390-first-screen.jpg)

Phone: Home, the Trade example, contact; and proposals on a phone.

![Home, phone](images-web3b/base-ph-01-home-390.jpg) ![Trade refused](images-web3b/base-ph-07-trade-example-refused-390.jpg) ![Trade after delivery](images-web3b/base-ph-08-trade-example-after-delivery-390.jpg) ![Contact](images-web3b/base-ph-09-contact-390.jpg) ![Proposed Accord illustration](images-web3b/prop-ph-01-accord-example-after-390.jpg) ![People with proposals](images-web3b/prop-ph-02-people-390-first-screen.jpg)

At 320 px: ![Home](images-web3b/base-320-01-home-first-screen.jpg) ![Procurement](images-web3b/base-320-02-procurement-first-screen.jpg) ![Proposed Accord illustration](images-web3b/prop-320-01-accord-example.jpg)

The review layer, now marking each claim as baseline copy, proposal or internal:

![Review layer](images-web3b/rev-01-trade-review-layer-1440.jpg)

## 5. Results for AC02 and AC09 to AC11

Lab checks: **96 pass, 0 fail, 3 informational** ([`tests/results.md`](../../../website/design/round-3/tests/results.md)), in both views. They are not tests with people, real devices or assistive technology.

| AC | Result |
|---|---|
| AC02 Accord | The default example shows the approved sentence word for word and nothing about who sees what. The proposed illustration distinguishes the stage where KES 3,000 is received and not yet identified (KES 5,000 still outstanding) from the stage after confirmation and allocation (KES 2,000 outstanding). **Not verified by the Accord team** (allocation, labels, access). **Partial payment versus an unmatched receipt:** the two stages show an unidentified receipt becoming a confirmed partial payment; I have not built a separate unmatched-receipt case |
| AC09 Trade | 12 units, eight committed. A counter request for 6 is refused (the counter can offer 4); the visitor can change the quantity. Delivering five leaves 7 on hand, 3 committed, 4 available; delivery, availability and payment stay distinct. Verified in the lab, **not with a buyer and not by the Trade owner** |
| AC10 Procurement | **Still open.** No example. The page carries approved copy only; missing evidence is in the review notes (five claims flagged “Needs evidence”). The criterion, award and obligation link remains implied in the approved copy, not stated |
| AC11 Product evidence | **Closed:** all five purposes stay understandable with every example closed (checked in both views). **Open:** Trade shows an additional outcome (the refusal and its reason). **Accord's default open state adds no outcome beyond the approved sentence**; the additional outcome (the two stages) exists only as a proposal. Desktop and phone checked for reflow and axe |

## 6. The comparison, in numbers

Full lists are in [`baseline-comparison.md`](../../../website/design/round-3/baseline-comparison.md), generated from the built page.

- **Baseline passages:** 128. Word for word 119; typographic only 2; reordered 1; enquiry states 6.
- **In the default view, not baseline:** 45 lines, all declared with a reason and a decision status. Most are the Trade simulation's labels and messages (shown only when that optional example is open). The others are breadcrumbs, “Other Cardinal products”, two structural headings (“What X covers”, “Who does what”), the Trade button label, the mandatory simulation warnings, and the privacy placeholder.
- **Only with Proposals shown:** 29 lines (audience, rule lines, Accord illustration, Trade price, plus the enquiry extras on the dynamic states).
- **Dynamic states:** six enquiry states and nine Trade states, each with the approved text beside the text shown, in both views.
- **Claims register:** 54 claims. 40 baseline copy, 13 proposals, 1 internal. By status: approved requirement 26, simulated 4, direction 15, needs evidence 7, placeholder 2. (Internal notes are not counted as customer copy.)

## 7. What is still untested or unverified

- No session with a person. A cold read by an AI is not a substitute.
- No screen reader, switch, voice control, real phone or browser other than Chromium.
- The receiving side of the enquiry cannot be verified from a prototype; the safe-retry promise needs a verified idempotent receiving side before it can be used.
- Trade behaviour (the counter versus a reservation; the labels) is my reading of SFC 001 v0.10. The Trade owner has not verified it.
- Accord allocation and labels are not verified by the Accord team.
- Procurement has no approved requirement I can read, and no example.
- Company details, privacy notice and destinations are placeholders.

## 8. Decisions requested

1. **Accept or remove the declared structure headings** (“What People / Trade / Procurement covers”, “Who does what”). They help headings navigation. The baseline has none.
2. **Trade example in the default view.** You said keep it as an optional proof. It stays closed, but its labels and messages are mine. Do you want it hidden in the baseline view and shown only with Proposals, or kept as the optional proof?
3. **Trade button label** (“Try it: what can the counter still sell?”) and the unit price: approve, change or remove.
4. **Field messages** beside each field (“Enter your name.” and the others): the baseline asks for them without giving the wording. Confirm or supply.
5. **Topic order:** General enquiry first (default) or last, as in the baseline.
6. **Accord optional illustration:** is the before / after pair what you meant? Do you want a separate unmatched-receipt case?
7. **Rule lines and audience lines:** do they stay as a proposal for the founder, or should I drop them from the study?
8. **Procurement:** an approved requirement, or an instruction to carry the page as approved copy only.

## 9. What I did not do

Nothing is deployed or published as a web link. I did not change `CRD-WEB-001` or `CRD-WEB-002`, or any product repository. The identity was not reopened. The application design system is not started. I did not add any claim or promise to the default view beyond the declared lines above.

## 10. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, correction commit [`da773d2`](https://github.com/bnganyi/cardinal/commit/da773d2). Rebuild: `python3 website/design/round-3/source/build.py`. Re-run checks, comparison and pictures: `tests/run-tests.js` (it also writes `baseline-comparison.md`), `tests/make-comparison.js` and `tests/make-screenshots.js` (Playwright and axe-core). Images for this handoff are in `images-web3b/`; those in `images-web3/` belong to #20 and show the earlier version.
