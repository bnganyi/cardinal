# Website study, Round 2: test results

56 pass, 0 fail, 0 info. Lab checks run by `run-tests.js` in headless Chromium against `../index.html`. No people, no real devices, no assistive technology.

| ID | Area | Check | Result | Detail |
|---|---|---|---|---|
| T01 | Network | Six routes load with no script errors and no request to any host (everything is in one file) | pass |  |
| T02 | Reflow | No horizontal scrolling at 320 px on any route | pass |  |
| T02 | Reflow | No horizontal scrolling at 390 px on any route | pass |  |
| T02 | Reflow | No horizontal scrolling at 820 px on any route | pass |  |
| T02 | Reflow | No horizontal scrolling at 1440 px on any route | pass |  |
| T03 | Text size | Text enlarged to 200% at 390 px: no horizontal scrolling on any route (content reflows) | pass |  |
| T03 | Text size | Text enlarged to 200% at 1280 px: no horizontal scrolling on any route (content reflows) | pass |  |
| T03 | Text size | A 1280 px window at 200% browser zoom (640 css px) shows every route without horizontal scrolling | pass |  |
| T04 | Structure | Every route has exactly one h1 and no skipped heading level | pass |  |
| T05 | Structure | Header, main navigation, main, footer and footer navigation landmarks exist; skip link present | pass |  |
| T05 | Structure | Each route has a unique page title | pass | Cardinal: Run with confidence. / Cardinal Accord: records your whole group can follow / Cardinal / Cardinal People: the employee journey in one place / Cardinal / Cardinal Connect: payment records, matched and ready / Cardinal / Contact Cardinal / Cardinal / P |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 390 px on six routes, the open Accord example, both example views, form errors and the receipt: no violations | pass |  |
| T06 | Accessibility (automated) | axe-core (WCAG 2.2 A/AA and best practice) at 1440 px on six routes, the open Accord example, both example views, form errors and the receipt: no violations | pass |  |
| T07 | Contrast | 16 designed colour pairs meet 4.5:1 (3:1 for the field border) | pass | Body text 18.11; Body text on Mist 16.71; Muted text 7.69; Muted text on Mist 7.09; People label 5.15; Accord label 7.10; Connect label 6.71; People label on white 5.59; Accord label on white 7.69; Connect label on white 7.27; Button text 18.11; Error text 6.5 |
| T08 | Keyboard | Tab order on Home follows reading order and every stop shows a visible focus ring | pass | Skip to main content > Cardinal, home > Products > Company > Contact > Explore products > Cardinal People→ > Cardinal Accord→ > Cardinal Connect→ > Talk to us > Cardinal, home > Products > Company > Contact |
| T08 | Keyboard | The skip link moves focus to the main content | pass | main |
| T08 | Keyboard | Enter on a product name opens that product page, focus moves to its heading | pass |  |
| T08 | Keyboard | The Accord example opens with Enter and closes with Space (aria-expanded follows) | pass | true,false |
| T08 | Keyboard | The member / treasurer switch works from the keyboard | pass |  |
| T08 | Keyboard | Submitting an empty form by keyboard moves focus to an error summary listing every problem; Tab then Enter on an item moves focus to that field | pass | summary, 3 items, then f-name |
| T08 | Keyboard | A whole enquiry can be completed and sent without a pointer | pass |  |
| T09 | Enquiry (AC05) | Arriving from Accord preselects Accord in a visible, editable field | pass |  |
| T09 | Enquiry (AC05) | The topic can be changed to People or General | pass |  |
| T09 | Enquiry (AC05) | Arriving from Contact preselects General enquiry | pass |  |
| T09 | Enquiry (AC05) | An invalid email shows an inline error tied to the field, keeps the other entries and sets aria-invalid | pass | Enter an email address in the form name@example.com. |
| T09 | Enquiry (AC05) | Correcting the field clears its error as the person types | pass |  |
| T09 | Enquiry (AC05) | Three rapid submits produce one simulated record (duplicate submission is blocked while sending) | pass | records: 1 |
| T09 | Enquiry (AC05) | The receipt names the topic, makes no reply-time promise and says it is not an appointment or place | pass | We have your enquiryTopic: Cardinal Connect.We have recorded it. A person will read it. This is a received enquiry, not a booked appointment or a place on any p |
| T09 | Enquiry (AC05) | A definite failure says the enquiry was not sent, keeps every entry and allows another try | pass | Your enquiry was not sentSomething went wrong and nothing was received. Your answers are still here. You can send again. |
| T09 | Enquiry (AC05) | Retrying after a definite failure succeeds with one record | pass |  |
| T09 | Enquiry (AC05) | Offline: the page says it appears to be offline, that nothing was sent, and keeps the entries | pass | Your enquiry was not sentYou appear to be offline. Nothing has reached us. Your answers are still here: reconnect and se |
| T09 | Enquiry (AC05) | Nothing was recorded while offline | pass | records: 0 |
| T09 | Enquiry (AC05) | Back online, sending again succeeds with one record | pass |  |
| T09 | Enquiry (AC05) | Uncertain delivery is worded differently from a failure ("could not confirm… may or may not"), says a retry is safe and shows a placeholder for another channel | pass | We could not confirm that your enquiry arrivedIt may or may not have reached us. Sending again is safe: if it did arrive, we will recognise it and kee |
| T09 | Enquiry (AC05) | Retrying after an uncertain result is recognised as the same enquiry: one record on the simulated receiving side, not two | pass | records after first attempt 1, after retry 1 |
| T09 | Enquiry (AC05) | Entered values never appear in the URL, local or session storage, or cookies | pass |  |
| T09 | Enquiry (AC05) | No request left the page during any submission | pass |  |
| T10 | Motion | With reduced motion requested, no element transitions, animates or smooth-scrolls | pass |  |
| T11 | Resilience | With scripts off, the homepage, product pages and contact page content are all present in the page | pass |  |
| T12 | Performance (lab) | Lab only: 390 px, 4x CPU slowdown, local file. LCP 188 ms, CLS 0.000, file 181 KB with fonts, wordmark and icons inlined (no network, so no real-network figure) | pass | {"cls":0,"lcp":188} |
| T14 | Touch | Standalone links, buttons and fields on Home, Accord and Contact are at least 44 px tall at 390 px (inline links in sentences excepted; product names on Home are stretched across the whole entry) | pass |  |
| T15 | Identity | The header wordmark is the RC2 full-colour file, outline for outline and fill for fill (first A #B51232, other letters #0B1628) | pass | 2 paths |
| T15 | Identity | Wordmark is above the 80 px minimum and has clear space of one cap height or more above it (header padding) | pass | {"w":136.203125,"h":15,"pad":14} |
| T15 | Identity | No crimson anywhere except the first A of the wordmark: no red panels, buttons, links or borders | pass |  |
| T16 | Content | No Midas, KenTender, Procurement, Trade, "coming soon", testimonial or launch wording in any route | pass |  |
| T17 | Refinement 1 | Each product entry on Home has exactly one link, with a persistent underline and an arrow that is visible without hover or a pointer and hidden from screen readers | pass | [["Cardinal People",1,true,true],["Cardinal Accord",1,true,true],["Cardinal Connect",1,true,true]] |
| T17 | Refinement 1 | The whole product entry is still the tap target (the link is stretched over the entry) | pass |  |
| T17 | Refinement 2 | Home no longer shows "Enquiry only" (a contact option is not a readiness state); no availability state appears on any route | pass |  |
| T17 | Refinement 2 | Home sentence: the shorter option shows by default, the Round 1 sentence is available as an option, and only one is ever visible | pass | Cardinal builds software in Kenya for managing employees, group investments and payment records. |
| T17 | Refinement 4 | accord: no heading above the closing button repeats the button, and the facts are combined into two rows ("Who it is for", "To get started") | pass | {"btn":"Ask about Accord","headings":[],"facts":2,"labels":["Who it is for","To get started"],"life":false,"h2":["What Accord covers","Other Cardinal products"]} |
| T17 | Refinement 4 | people: no heading above the closing button repeats the button, and the facts are combined into two rows ("Who it is for", "To get started") | pass | {"btn":"Ask about People","headings":[],"facts":2,"labels":["Who it is for","To get started"],"life":false,"h2":["What People covers","Other Cardinal products"]} |
| T17 | Refinement 4 | People: the four-stage journey graphic is gone (the list of four areas remains) | pass |  |
| T17 | Refinement 4 | connect: no heading above the closing button repeats the button, and the facts are combined into two rows ("Who it is for", "To get started") | pass | {"btn":"Ask about Connect","headings":[],"facts":2,"labels":["Who it is for","To get started"],"life":false,"h2":["What Connect covers","Other Cardinal products"]} |
| T17 | Options | Every study option (Home sentence, three Accord headlines, two company statements, both product headers on all three product pages) renders without horizontal scrolling at 320, 390 and 1440 px and keeps exactly one h1 | pass |  |
| T17 | Options | axe-core (WCAG 2.2 A/AA and best practice) finds no violation in any option at 390 and 1440 px | pass |  |
| T17 | Refinement 5 | Lockup option: product name and category remain as text for assistive technology, the picture is aria-hidden, and at 390 px the wordmark cap height is 20 px or more (full-colour light lockup) | pass | {"w":350,"cap":23.332480172938883,"aria":"true","sr":"Cardinal Accord: Chamas and investment groups"} |
