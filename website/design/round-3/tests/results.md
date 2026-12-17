# Website study, Round 3: test results

98 pass, 0 fail, 3 info. Lab checks run by `run-tests.js` in headless Chromium against `../index.html`. No people, no real devices, no assistive technology.

| ID | Area | Check | Result | Detail |
|---|---|---|---|---|
| T01 | Network | Eight routes load with no script errors and no request to any host (everything is in one file) | pass |  |
| T02 | Reflow | No horizontal scrolling at 320 px on any route, including the open Trade example | pass |  |
| T02 | Reflow | No horizontal scrolling at 390 px on any route, including the open Trade example | pass |  |
| T02 | Reflow | No horizontal scrolling at 820 px on any route, including the open Trade example | pass |  |
| T02 | Reflow | No horizontal scrolling at 1440 px on any route, including the open Trade example | pass |  |
| T03 | Text size | Text enlarged to 200% at 390 px: no horizontal scrolling on any route or in the open Trade example | pass |  |
| T03 | Text size | Text enlarged to 200% at 1280 px: no horizontal scrolling on any route or in the open Trade example | pass |  |
| T03 | Text size | A 1280 px window at 200% browser zoom (640 css px) shows every route without horizontal scrolling | pass |  |
| T04 | Structure | Every route has exactly one h1 and no skipped heading level | pass |  |
| T05 | Structure | Header, main navigation, main, footer and footer navigation landmarks exist; skip link present | pass |  |
| T05 | Structure | Each route has a unique page title | pass | Cardinal: Run with confidence. / Cardinal People: make the investment in your workforce count / Cardinal / Cardinal Accord: from pooled savings to shared financial infrastructure / Cardinal / Cardinal Connect: one place to manage the work behind every payment  |
| T05 | Structure (WEB-01) | The header keeps exactly three choices: Products, Company, Contact | pass | Products,Company,Contact |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 390 px, baseline view, on eight routes, both open examples, the Trade refusal and result states, form errors and the receipt: no violations | pass |  |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 1440 px, baseline view, on eight routes, both open examples, the Trade refusal and result states, form errors and the receipt: no violations | pass |  |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 390 px, proposals shown, on eight routes, both open examples, the Trade refusal and result states, form errors and the receipt: no violations | pass |  |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 1440 px, proposals shown, on eight routes, both open examples, the Trade refusal and result states, form errors and the receipt: no violations | pass |  |
| T07 | Contrast | 20 designed colour pairs meet 4.5:1 (3:1 for the field border), including Trade ochre and Procurement green as labels | pass | Body text 18.11; Body text on Mist 16.71; Muted text 7.69; Muted text on Mist 7.09; People label 5.15; Accord label 7.10; Connect label 6.71; Trade label (ochre) 4.66; Procurement label 4.83; People label on white 5.59; Accord label on white 7.69; Connect labe |
| T08 | Keyboard | Tab order on Home follows reading order (skip link, logo, three header links, Explore products, then the five products in order) and every stop shows a visible focus ring | pass | Skip to main content > Cardinal, home > Products > Company > Contact > Explore products > Cardinal People→ > Cardinal Accord→ > Cardinal Connect→ > Cardinal Trade→ > Cardinal Procurement→ > Talk to Cardinal > Cardinal, home |
| T08 | Keyboard | The skip link moves focus to the main content | pass | main |
| T08 | Keyboard | Enter on the fourth product name (Trade) opens its page and moves focus to its heading | pass |  |
| T08 | Keyboard | The Accord example opens with Enter and closes with Space (aria-expanded follows) | pass | true,false |
| T08 | Keyboard | The proposed before / after stage switch works from the keyboard | pass |  |
| T08 | Keyboard | The Trade example can be used from the keyboard alone: a refused sale, then a delivery of five leaves 7 on hand, 3 committed, 4 available, 5 delivered, KES 5,000 invoiced | pass | The counter can offer 4 units, not 6. The other 8 are commit / 7/3/4/5/5,000 |
| T08 | Keyboard | Submitting an empty form by keyboard moves focus to an error summary listing every problem; Tab then Enter on an item moves focus to that field | pass | summary, 3 items, then f-name |
| T08 | Keyboard | A whole enquiry can be completed and sent without a pointer | pass |  |
| T09 | Enquiry (AC05) | The topic field offers General enquiry and all five products | pass | General enquiry,People,Accord,Connect,Trade,Procurement |
| T09 | Enquiry (AC05) | Arriving from each of the five product pages preselects that product in a visible, editable field | pass | people,accord,connect,trade,procurement |
| T09 | Enquiry (AC05) | The topic can be changed | pass |  |
| T09 | Enquiry (AC05) | Arriving from Contact preselects General enquiry | pass |  |
| T09 | Enquiry (AC05) | Every "Ask about" link on a product page carries that product to the form (two per page: button and closing link) | pass | people:2 accord:2 connect:2 trade:2 procurement:2 |
| T09 | Enquiry (AC05) | An invalid email shows an inline error tied to the field, keeps the other entries and sets aria-invalid | pass | Enter an email address in the form name@example.com. |
| T09 | Enquiry (AC05) | The error summary uses the specified wording ("Complete the highlighted fields so we can reply") | pass |  |
| T09 | Enquiry (AC05) | Correcting the field clears its error as the person types | pass |  |
| T09 | Enquiry (AC05) | Three rapid submits produce one simulated record (duplicate submission is blocked while sending) | pass | records: 1 |
| T09 | Enquiry (AC05) | The receipt names the topic, makes no reply-time promise and says it is not an appointment or place | pass | We’ve received your enquiry about ConnectProposedTopic: Cardinal Connect.Our team will review your message and reply by email. ProposedThis is a received enquiry, not a b |
| T09 | Enquiry (AC05) | A definite failure says the message wasn’t sent, keeps every entry and allows another try | pass | Your message wasn’t sentYour answers are still here. Please try again. |
| T09 | Enquiry (AC05) | Retrying after a definite failure succeeds with one record | pass |  |
| T09 | Enquiry (AC05) | Offline: the page says it appears to be offline, that nothing was sent, and keeps the entries | pass | Your message wasn’t sentYour answers are still here. Please try again.Proposed: offline detailYou appear to be offline.  |
| T09 | Enquiry (AC05) | Nothing was recorded while offline | pass | records: 0 |
| T09 | Enquiry (AC05) | Back online, sending again succeeds with one record | pass |  |
| T09 | Enquiry (AC05) | Uncertain delivery is worded differently from a failure ("couldn’t confirm whether your enquiry arrived"), says a retry is safe and shows a placeholder for another channel | pass | We couldn’t confirm whether your enquiry arrivedYour answers are still here.Proposed: retry promiseSending again is safe: if the first one arrived, we will recognise it a |
| T09 | Enquiry (AC05) | Retrying after an uncertain result is recognised as the same enquiry: one record on the simulated receiving side, not two | pass | records after first attempt 1, after retry 1 |
| T09 | Enquiry (AC05) | Entered values never appear in the URL, local or session storage, or cookies | pass |  |
| T09 | Enquiry (AC05) | No request left the page during any submission | pass |  |
| T10 | Motion | With reduced motion requested, no element transitions, animates or smooth-scrolls | pass |  |
| T11 | Resilience | With scripts off, the homepage, all five product pages and the contact page content are present in the page | pass |  |
| T12 | Performance (lab) | Lab only: 390 px, 4x CPU slowdown, local file. LCP 204 ms, CLS 0.000, file 205 KB with fonts, wordmark and five product icons inlined (no network, so no real-network figure) | pass | {"cls":0,"lcp":204} |
| T12 | Performance (lab) | Lab only: opening the Trade example and pressing "Try to sell" paints the answer in 26 ms at 4x CPU slowdown (target for interaction: 200 ms) | pass | 26 |
| T14 | Touch | Standalone links, buttons and fields on Home, Trade (example open), Procurement and Contact are at least 44 px tall at 390 px (inline links in sentences excepted; product names on Home are stretched across the whole entry) | pass |  |
| T15 | Identity | The header wordmark is the v1.0.0 full-colour file, outline for outline and fill for fill (first A #B51232, other letters #0B1628) | pass | 2 paths |
| T15 | Identity | Wordmark is above the 80 px minimum and has clear space of one cap height or more above it (header padding) | pass | {"w":136.203125,"h":15,"pad":14} |
| T15 | Identity | Each product page header carries that product’s v1.0.0 icon with the same number of shapes as the library file, and the product header is icon and title (no second wordmark) | pass |  |
| T15 | Identity | No product page shows a second red A besides the header wordmark | pass | 0,0,0,0,0 |
| T15 | Identity | No crimson anywhere except the first A of the wordmark: no red panels, buttons, links or borders | pass |  |
| T15 | Identity | Trade is ochre #8B6A00 and olive #68760F appears nowhere on the page | pass | #0B1628,#B51232,#0B7285,#FFFFFF,#8E2B70,#4F3FC9,#8B6A00,#3C7A2A,#000,#FFF |
| T16 | Content | No Midas, KenTender, "coming soon", testimonial, "Enquiry only", "intelligent", guarantee, certified, compliant, automatic, real-time or AI wording in any route | pass |  |
| T16 | Content | All five product names are used exactly as approved, and the tagline "Run with confidence." appears with its final full stop | pass |  |
| T16 | Content | Company name, address and contact details are bracketed placeholders, not invented facts | pass |  |
| T18 | Five peers | Home lists exactly five products in the approved order, each with one link, a persistent underline, an arrow hidden from screen readers and a category line | pass | [["Cardinal People",1,"Workforce management and payroll"],["Cardinal Accord",1,"Financial services software"],["Cardinal Connect",1,"Payments hub"],["Cardinal Trade",1,"Commerce and distribution management"],["Cardinal Procurement",1,"Enterprise procurement an |
| T18 | Five peers | The five entries have the same structure and icon size, and the tallest entry is no more than 25% taller than the shortest, so the last two do not read as an afterthought (desktop) | pass | 159/134/134/159/159 px; 44x44 |
| T18 | Five peers | On a phone the five entries follow each other in the same order with no entry more than 30% taller than the mean | pass | 284/243/269/284/284 px |
| T18 | Routes | Every product page links to the other four products, so all five routes are reachable from each other and from Home | pass |  |
| T18 | Page anatomy (baseline view) | Each product page in the baseline view: one h1, a lede, no product status anywhere, no audience or rule line, one button at the top and one inline link at the close (no duplicate closing button), 3 or 4 capability groups, no "To get started" row | pass |  |
| T18 | Archived rows | No product page carries an audience line or a rule line, in either view: the rows are archived in the review notes only | pass |  |
| T18 | Proposals switch | With Proposals shown the Trade example carries its "Proposed" label; with Proposals hidden (the default) no label is visible | pass | on=1 off=0 |
| T18 | AC11 (closed) | With every example closed, each of the five pages still shows its audience, purpose and full scope: heading, lede and all capability groups visible, no example panel open | pass |  |
| T18 | Labelling | Both examples say "Simulated example", that the records are invented, and that they are not a product screen | pass |  |
| T18 | Trade (AC09) | Start: 12 on hand, 8 committed, 4 available to the counter; 8 ordered, none delivered; nothing invoiced | pass | {"on":12,"res":8,"av":4,"ord":8,"del":0,"open":8,"inv":0,"paid":0,"due":0,"msg":"Start here. Try to sell 6 units at the counter and see what happens."} |
| T18 | Trade (AC09) | A counter request for 6 is refused: the counter can offer 4, the other 8 are committed, and no number changes | pass | The counter can offer 4 units, not 6. The other 8 are committed to the wholesale order, so they are not offered to a sec |
| T18 | Trade (AC09) | A request for more than is on the shelf says so and changes nothing | pass |  |
| T18 | Trade (AC09) | Selling the 4 available works and leaves 8 on hand, 8 committed, 0 available | pass | [8,8,0] |
| T18 | Trade (AC09) | Delivering 5 of the 8 leaves 7 on hand, 3 committed, 4 available; 5 delivered, 3 still to deliver; KES 5,000 invoiced and nothing paid | pass | {"on":7,"res":3,"av":4,"ord":8,"del":5,"open":3,"inv":5000,"paid":0,"due":5000,"msg":"Delivered 5 units. 7 on hand, 3 still committed, 4 available to the counte |
| T18 | Trade (AC09) | Paying KES 2,500 leaves KES 2,500 to collect and changes no stock or delivery figure (delivery is not payment, payment is not delivery) | pass | [7,3,4,5,2500] |
| T18 | Trade (AC09) | A payment larger than the balance is refused and changes nothing | pass |  |
| T18 | Trade (AC09) | A delivery larger than what is still to deliver is refused and changes nothing | pass |  |
| T18 | Trade (AC09) | Delivering the last 3 clears the commitment (0 committed, 7−3=4 on hand, all 4 available); another delivery says the order is complete | pass | [4,0,4] The order is fully delivered. Nothing is committed |
| T18 | Trade (AC09) | "Start again" restores the starting position | pass |  |
| T18 | Trade (AC09) | Payment before any delivery is refused: there is nothing to collect yet | pass |  |
| T18 | Trade (AC09) | Over 400 random actions (including refused ones and resets) the figures stay consistent: available = on hand − committed, committed = still to deliver, invoiced = delivered × KES 1,000, to collect = invoiced − paid, nothing negative | pass |  |
| T18 | Trade (AC09) | Every result is announced to screen readers through a polite status region | pass |  |
| T22 | Baseline wording | Default view: 121 of 128 approved CRD-WEB-002 passages appear word for word, 0 with a typographic difference only (stacked heading), 1 altered or reordered (the topic list, General enquiry first), 6 enquiry states checked separately | pass | [{"sec":"contact","text":"People · Accord · Connect · Trade · Procurement · General enquiry","status":"not shown or altered"}] |
| T22 | Baseline wording | Every line of visitor-facing text in the default view is approved copy or a declared addition (45 declared lines; navigation, mandatory warnings and simulated-control labels); none is undeclared | pass | [] |
| T22 | Proposals | Every line the Proposals switch adds (9 lines) is explained with a reason and a decision status; none is unexplained | pass | [] |
| T22 | Baseline view | In the default view no proposal label, proposal block, internal note or review ribbon is displayed on any route | pass |  |
| T22 | Proposals | Opening index.html?view=proposals shows the proposals, each with a "Proposed" label, and the study control says so | pass | ["on",1,"true"] |
| T22 | No product status (founder amendment) | No explicit status or indirect rollout wording appears on any route, in the page text, in either view, with the examples open | pass |  |
| T22 | Accord (AC02) | The Accord example shows the approved disclosure word for word, makes no claim about who sees what, and keeps the before / after illustration as a hidden proposal | pass | off:true,illustration hidden by default:true,on:true |
| T22 | Accord (AC02) | Proposed illustration: before identification KES 5,000 is outstanding while KES 3,000 is received and unidentified and stays separate; after confirmation and allocation KES 2,000 is outstanding | pass | Contribution due KES 5,000 Received, not yet identified KES 3,000 Outstanding on the member’s balance KES 5,000 The KES  / Contribution due KES 5,000 Confirmed and allocated KES 3,000 Outstanding on the member’s balance KES 2,000 |
| T22 | Warnings | The prototype warnings stay visible in the default view: the enquiry demonstration notice, "Simulated example" on both examples, and the privacy page saying it is outside the study | pass | [1,[1,1],true] |
| T22 | Enquiry | Delivery uncertain, default view: only the approved sentences ("We couldn’t confirm whether your enquiry arrived. Your answers are still here."), no promise that retrying is safe; the retry promise appears only with Proposals shown | pass | We couldn’t confirm whether your enquiry arrived Your answers are still here. |
| T23 | Heading spacing | Section headings on the product pages (including the credit union, M-Pesa and business application headings) have 32 to 120 px above and 8 to 56 px below them, on a phone (390 px) and on desktop (1440 px) | pass | 14 headings measured |
| T19 | Evidence | Every claim marked on the page (39 marks) has an entry in the claims register, and each entry has a status, a source, what is still needed and a fallback | pass |  |
| T19 | Evidence | Register totals: 54 claims. Approved requirement 26, Simulated 4, Direction 15, Needs evidence 7, Placeholder 2 | info | {"A":26,"S":4,"D":15,"U":7,"P":2} |
| T19 | Evidence | Every claim marked "Approved requirement" names an approved requirements document | pass |  |
| T19 | Evidence | The review layer on each of the five product pages shows an evidence plan (strongest proof, what exists, what is needed from the team) and outlines the claims | pass |  |
| T19 | Evidence | Procurement shows its true state: its claims are flagged "Needs evidence" because only a README was available | pass | {"u":6} |
| T19 | Evidence | Participant view hides the controls and the review layer; Escape brings the controls back | pass |  |
| T20 | Options | The proposals option, shown and hidden, renders on all five product pages without horizontal scrolling at 320, 390 and 1440 px, keeps one h1, and axe finds no violation at 390 and 1440 px | pass |  |
| T20 | Phone layout | The "Phone, 390 px" study layout frames the site at 390 px on a desktop window and no route overflows inside it | pass | {"fw":390,"ov":0} |
| T20 | Cost | Page length at 390 px (px): home 2823, people 2463, accord 2672, connect 2947, trade 2492, trade_open 4021, procurement 2371. The Trade example adds 1529 px only when opened | info | {"home":2823,"people":2463,"accord":2672,"connect":2947,"trade":2492,"trade_open":4021,"procurement":2371} |
| T20 | First view | Phone, 390 px, first screen is 844 px tall. Position of the first "Ask about" button on each page: people 649, accord 613, connect 671, trade 649, procurement 713 px (the button follows the lede directly) | info | {"people":{"leadBottom":621,"ctaTop":649},"accord":{"leadBottom":585,"ctaTop":613},"connect":{"leadBottom":643,"ctaTop":671},"trade":{"leadBottom":621,"ctaTop":649},"procurement":{"leadBottom":685,"ctaTop":713}} |
