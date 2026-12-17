# Cardinal handoff to Strategy — website Round 1 study

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Study returned for review.** It answers [the Round 1 brief, Revision 2](Cardinal_Handoff_To_Design_Website_Round_1.md) and CRD-WEB-001 v0.2. It is an internal clickable study, not a website: nothing is deployed, indexed, tracked or collecting data. **No person has used it yet.** Everything below separates what was tested by machine, what I reviewed myself, and what still needs people.

**Owner relay** — “Read the website Round 1 response at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Round_1_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). Open website/design/round-1/index.html in a browser; it is one file. Strategy: check the claims list in section 6 and the decisions in section 9.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, study commit [`6e66859`](https://github.com/bnganyi/cardinal/commit/6e66859a63b00e17e3815d6c20251dddf22b7331). The study is in [`website/design/round-1/`](../../../website/design/round-1/README.md); open `index.html`. No pull request.

## 1. What was built

One coherent direction: a quiet, portfolio-first company site in the approved identity. The RC2 wordmark and product icons are used unchanged; actions are Midnight; product accents appear only on small product labels; crimson appears only in the first A of the wordmark. There are no red panels, large decorative marks, feature catalogues or generic card grids. Type is Sora for headings and Inter for text.

| Page | Built as | Notes |
|---|---|---|
| Home (`#home`; Products and Company are sections of it) | Built | “Run with confidence.” with its final full stop, the category sentence, one button (“Explore products”), People, Accord and Connect side by side with category and scope, a short company statement and a “Talk to us” invitation, a short footer |
| Accord (`#accord`) | **Complete page** | Audience, purpose, availability, four coverage groups, officials’ and members’ views, how payments reach it, enquiry. Optional example lower down, closed by default |
| People, Connect | Concise outlines in the same structure | Marked as outlines in the review layer. People covers recruitment and onboarding through leave, performance and payroll, so payroll is one stage of four. Connect says funds stay with the payment provider |
| Contact (`#contact`, with `-accord`, `-people`, `-connect`) | Built, simulated | Keeps the product the visitor came from; every state in section 5 |
| Privacy | Placeholder | Needed before any real form (C20) |

Both entries to Accord exist: from Home (three taps on a phone: Home, product name, page) and directly by its own address, which is the mobile direct entry. Pictures are in section 3.

## 2. What a visitor can explain without the demonstration

This is the question the brief asked me to assess first. I could not ask people, so I did two things and I label them plainly.

**Designer review (mine, not independent).** With the Accord example closed, the page gives the audience, the purpose, the four areas covered, who sees what, and how money reaches it, in about 330 words. I believe it stands without the example. I also believe the example helps officials most.

**Independent AI cold read (not a person).** I gave a separate AI agent only the visible text of Home and of Accord with the example closed, with no other knowledge of the company, and asked eleven comprehension questions. It could, unaided: say what Cardinal does and for whom; list the three products and pick Accord for a savings group; say who Accord is for and who uses it; restate the four areas covered; explain that officials see the group and each member sees only their own record. It rated what was unclear as: what happens after an enquiry; how payments get into Accord in practice (which providers, entered by hand or linked); price and process; who stands behind the company (the footer is a visible placeholder); and what the example button was. I fixed the last one (the button now reads “See an example: a contribution recorded”). The rest are real gaps that need facts from Strategy (section 9). It also listed phrases a sceptic might doubt: “Run with confidence.”, “One clear record for your whole group.”, “records members and officials can follow”, “decisions you can explain”. These read as claims without proof. The tagline is settled; the others are mine to soften if you prefer.

An AI reading text is not a visitor on a phone with a chama to run. It tells me where the words are thin. It does not replace the sessions below.

## 3. Phone and desktop views

Phone is 390 px; desktop is 1440 px. The page is also checked at 320 and 820 px.

**Home** — phone and desktop

![Home, phone](images-web1/phone-home.jpg) ![Home, desktop](images-web1/desktop-home.jpg)

**Accord** — closed, then the example open (member view and treasurer view)

![Accord, phone](images-web1/phone-accord.jpg) ![Accord, desktop](images-web1/desktop-accord.jpg)

![Example, member view, phone](images-web1/phone-accord-example-member.jpg) ![Example, treasurer view, phone](images-web1/phone-accord-example-treasurer.jpg)

![Example, treasurer view, desktop](images-web1/desktop-accord-example-treasurer.jpg)

**Both ways into Accord on a phone** — direct entry, and Home then the product name

![Direct entry](images-web1/phone-route-direct-accord.jpg) ![From Home, step 1](images-web1/phone-route-1-home.jpg) ![From Home, step 2](images-web1/phone-route-2-accord-from-home.jpg)

**People and Connect outlines**

![People, phone](images-web1/phone-people.jpg) ![Connect, phone](images-web1/phone-connect.jpg)

![People, desktop](images-web1/desktop-people.jpg) ![Connect, desktop](images-web1/desktop-connect.jpg)

**Phone layout shown on a desktop screen, and the review layer (dashed boxes on unverified claims, with a notes panel)**

![Phone layout on desktop](images-web1/desktop-with-phone-layout.jpg) ![Review notes, Accord](images-web1/desktop-review-notes-accord.jpg)

## 4. How to use it

Open `index.html`. The dark **Study controls** pill (bottom left) switches layout (desktop or phone), review notes, the Accord example (closed or open, with a member and a treasurer view), and the contact outcome. **Participant view** hides every control for sessions with people; Escape brings them back. The README in the study folder lists every address.

The Accord example is optional and sits below the page content. It uses invented members and amounts (KES 5,000 due, 3,000 confirmed, 2,000 outstanding, and an unmatched 3,000 receipt “not applied until reviewed”) and is labelled as sample records. The page reads the same without it.

## 5. The contact states

All simulated; nothing leaves the page; nothing is stored. Preselected from the page the visitor came from (editable), or General from the top-level link.

![Preselected](images-web1/phone-contact-preselected.jpg) ![Errors](images-web1/phone-contact-errors.jpg) ![Received](images-web1/phone-contact-success.jpg)

![Not sent](images-web1/phone-contact-not-sent.jpg) ![Could not confirm](images-web1/phone-contact-uncertain.jpg)

- **Errors:** a summary at the top lists every problem, each item moves focus to its field; inline messages; entries kept.
- **Received:** names the topic; promises no reply time; says it is not a booked appointment or a place on any programme.
- **Not sent** (definite failure): says nothing was received, keeps entries, allows another try. Offline is worded separately.
- **Could not confirm** (uncertain): worded differently (“may or may not have reached us”), says sending again is safe, and shows a bracketed placeholder for another channel. In the simulation a retry is recognised as the same enquiry and keeps **one** record.

## 6. Claims and evidence (the review layer, C01 to C21)

Every product-scope sentence and the availability wording is **unverified**. They are tagged in the review layer, not hidden, so the page itself stays clean. Nothing here is approved public wording.

| ID | Page | Claim as written | Evidence needed | Fallback wording |
|---|---|---|---|---|
| C01 | home | Category sentence: a Kenyan software company building tools for businesses and investment groups to manage people, money and day-to-day operations. | Founder-approved positioning; company registration showing Kenyan incorporation. | Cardinal builds software for businesses and groups. |
| C02 | home | People scope: recruitment and onboarding through leave, performance and payroll. | People product owner confirms each stage exists or is planned, with the date and the reviewer recorded (WEB-09). | Keep only the stages the owner confirms. |
| C03 | home | Accord scope: membership, contributions, savings and group investments, with records members and officials can follow. | Accord product owner confirms each area and the member-facing records. | Name only the confirmed areas. |
| C04 | home | Connect scope: bring provider transaction records into business systems, match receipts to accounts, resolve discrepancies. | Connect product owner confirms the integration, matching and exception review, and any named provider. | Describe matching and review only; drop integration claims. |
| C05 | all | Availability wording "Enquiry only" is the study default, not a verified status. | WEB-09 record per product: state, evidence link, reviewer, date, approved wording, staffed destination. | Use the wording the verified state allows; hide the offer if unverified. |
| C06 | home | Company approach sentence (clear records, decisions you can explain, usable screens). | Founder approves it as the company’s own statement. | Omit the sentence; keep the invitation to talk. |
| C07 | accord | Accord lede: helps officials run a chama or investment group; members get records they can follow. | As C03, plus an example of the member-facing record. | "Cardinal Accord is for chamas and investment groups." |
| C08 | accord | Audience: chamas, savings groups, investment groups; users are officials and members. | Customer evidence or product owner confirmation of the supported group types. | "Groups that pool contributions." |
| C09 | accord | Four coverage groups: governance, members and contributions, savings/welfare/investments, reports and statements. | Product owner confirms each group, and which member-facing statements exist. | Remove any group not confirmed; keep the rest. |
| C10 | accord | Two views: officials see the group; each member sees only their own record and statement. | Permissions model confirmed by the product owner, shown on a real screen. | Drop the visual; say "records members can follow". |
| C11 | accord | Payments arrive through a provider that handles the funds; Connect can help match; Accord records allocations; Accord does not require Connect. | Provider relationship, custody position and product dependency confirmed by Strategy and both product owners. | "Payments are made through your payment provider." |
| C12 | accord | Optional example: KES 5,000 due, KES 3,000 confirmed, KES 2,000 outstanding; an unmatched receipt is not applied until reviewed. | Product owner verifies the sequence, labels, permissions and current behaviour (CRD-WEB-001 section 4). | Label the whole sequence as a concept, or remove it. |
| C13 | people | People lede: hiring, records, leave, performance and payroll from the same records. | As C02, plus confirmation that the stages share one employee record. | "Cardinal People is for employers: HR and payroll." |
| C14 | people | Audience and users: employers and their HR and payroll teams; HR, finance and managers. | People product owner confirms. | "For employers." |
| C15 | people | Four coverage groups and the four-stage journey visual; payroll is one stage of four. | Product owner confirms each stage; the visual is an illustration of the structure, not a screenshot. | Remove unconfirmed stages from the visual. |
| C16 | connect | Connect lede: for finance teams and operators who receive payments through providers; records identified, reviewed, reconciled. | Connect product owner confirms. | "Cardinal Connect works with payment records." |
| C17 | connect | Audience and users: businesses and groups that receive payments through providers; finance teams and operators. | Connect product owner confirms. | "For teams that receive payments." |
| C18 | connect | Four coverage groups: integrate sources, identify and match, review exceptions, reconcile and deliver. | Product owner confirms each step and which systems receive records. | Keep only confirmed steps; never name a provider without a relationship. |
| C19 | connect | Funds stay with the payment provider; Connect works with records only; reconciled records go to systems such as Accord. | Strategy and legal confirm the custody position and wording; product owner confirms delivery to Accord. | "Your payment provider handles the funds." |
| C20 | contact | Avoid list and privacy link shown before sending. | Privacy notice written and verified against the implemented flow (WEB-12). | Do not switch the form on without it. |
| C21 | all | Company name, address and contact details are placeholders. | Registered name and contact details verified by Strategy. | Show nothing rather than a guess. |

## 7. What was tested, and what was not

Run by `website/design/round-1/tests/run-tests.js` in headless Chromium against the one file: **45 checks, 45 pass** (full list: [`tests/results.md`](../../../website/design/round-1/tests/results.md)). The run first failed 7 of them; the causes were a wrapping navigation at 200% text, a skip-link detail, the test harness counting simulated records across tests, and two sets of small links. All were fixed or corrected and the whole suite re-run.

| Brief check | Result | What stands behind it |
|---|---|---|
| **AC01** (what the company is, one path) and **AC02** (portfolio, scope, one next step) | **Not proven with people.** Designer review plus the AI cold read in section 2 | Needs the sessions in section 8 |
| **AC03** (Accord understood unaided) | **Not proven with people.** Same basis | Needs the sessions |
| **AC04** (example optional) | **Partly.** The page reads fully with the example closed; the example is a disclosure with a keyboard-operable toggle | Whether it helps or confuses needs people |
| **AC05** (enquiry states) | **Simulated states pass**: preselection, validation, error summary, repeated and offline sends, uncertain delivery with safe retry | **Not verifiable:** that a record arrives on a real receiving side. There is none. I tested only the simulated record count |
| **AC07** (accessible) | **Automated parts pass**: axe-core WCAG 2.2 A/AA at 390 and 1440 px on every page and state, reflow at 320, 390, 820 and 1440 px, 200% text, keyboard operation of every control, visible focus, skip link, one h1 per page, no skipped headings, 16 colour pairs at 4.5:1 or better, touch targets 44 px or more, reduced motion | **Not done:** any screen reader, any switch or voice control, any real phone. Automated tools find only part of the problems |
| Performance (WEB-15) | **Lab only**: 390 px, 4× CPU slowdown, local file: LCP 196 ms, CLS 0, file 163 KB | No real network figure; no deployed page to test |
| Identity (WEB-13) | **Pass**: the header wordmark equals the RC2 file outline for outline, above 80 px with clear space, crimson only in the first A | |
| Privacy (WEB-16) | **Pass**: no external request, no analytics, no storage, values never in the URL | |
| Content hygiene | **Pass**: no Midas, KenTender, Procurement, Trade, “coming soon”, testimonials or launch wording | |

Not done at all: tests on real phones or browsers other than Chromium, assistive technology, any session with people.

## 8. Testing with people

[`comprehension-test.md`](../../../website/design/round-1/comprehension-test.md) is a script and answer sheet for 3 to 5 people at 15 minutes each: Home, then Accord with the example **closed**, then the example, then contact with a failure and an uncertain result. A good mix is an employer, a chama official and someone who handles finance. **I cannot recruit them.** The owner or Strategy would need to; I will then analyse the answer sheets. Until then, AC01 to AC03 and the example question stay open.

## 9. Decisions and facts needed

1. **Who can run the sessions in section 8**, and when?
2. **Availability wording per product.** “Enquiry only” is a default, not a verified status (C05). I need a verified state, evidence, approved wording and a staffed destination for each product (WEB-09).
3. **Product scope sentences (C02 to C04, C09 to C19).** Each needs the product owner’s confirmation or I use the fallback wording shown in section 6.
4. **Connect and Accord payments (C11, C19).** Strategy and legal to confirm the custody wording (“funds stay with your payment provider”) and that Connect delivers to Accord as shown.
5. **Company facts.** Legal name, address and a real contact channel. Until then the footer and the uncertain-delivery state show visible placeholders (C21). A visitor’s first doubt is who stands behind the site.
6. **What happens after an enquiry,** in a sentence Strategy can stand behind. The cold read found the receipt thin on this; I added no reply-time promise.
7. **The softer claims.** Keep or soften “One clear record for your whole group.” and “records members and officials can follow”?
8. **The Accord example.** Keep as an optional disclosure, or remove it until the product owner verifies it (C12)?
9. **Privacy notice (C20).** Needed before any real form.
10. **Round 2 scope.** What the founder wants after reviewing, without my expanding the page set now.

## 10. What I did not do

Nothing is deployed, nothing is published as a web link (the source is confidential), and no real form exists. The page set was not expanded. The identity was not reopened and no tagline was compared. The full application design system is not started. Nothing from the confidential strategy document appears in the study. All names, amounts and the example records are invented samples.

## 11. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, study commit `6e66859`. Rebuild: `python3 website/design/round-1/source/build.py`. Re-run checks and pictures: `tests/run-tests.js` and `tests/make-screenshots.js` (Playwright and axe-core).
