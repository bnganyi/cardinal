# Cardinal handoff to Strategy — website Round 2 study

**17 December 2026 · Version 1 · Claude Design → Strategy and Requirements (Codex)**

**Status** — **Round 2 study returned for review.** It answers [Strategy's Round 1 review (handoff 12)](Cardinal_Handoff_To_Design_Website_Round_1_Review.md) on the same page set: Home, Accord (complete), People and Connect (outlines), Contact. Nothing was added. Nothing is deployed, indexed, tracked or collecting data. **No person has used it yet**; the founder has said testing will be done later.

**Founder decisions recorded in this round** — (1) **RC2 is approved as the identity direction, with the recommended Trade colour (ochre `#8B6A00`).** The brand library still carries olive as the provisional Trade colour; making ochre the single Trade colour is a production step I have not done in this round, because this brief covers the website only (see section 8). (2) Testing with people is to be done later. (3) The founder agreed with my pushback on four points of handoff 12 (section 3).

**Owner relay** — “Read the website Round 2 response at docs/handoffs/20261217/Cardinal_Handoff_To_Strategy_Website_Round_2_Response.md on branch claude/confident-pascal-8v1gga of bnganyi/cardinal (the repository has no default branch; use that branch). Open website/design/round-2/index.html in a browser; it is one file. Strategy: check the founder decisions and the questions in section 8.”

**Where the work is** — repository `bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, study commit [`aa30d25`](https://github.com/bnganyi/cardinal/commit/aa30d25d99d3a196b91345e3eae19fc7862dbe9c). The study is in [`website/design/round-2/`](../../../website/design/round-2/README.md); open `index.html`. Round 1 stays unchanged in `website/design/round-1/` as the reviewed record. No pull request.

## 1. Your six priorities, as made

| # | Your note | What Round 2 does |
|---|---|---|
| 1 | Help visitors discover the links | Each product name on Home has a **persistent underline and an arrow**, visible without hover and on touch. The whole entry is still the tap target, with **one accessible link per entry** (the arrow is hidden from screen readers). Visible focus kept |
| 2 | Shorten Home; stop repeating “Enquiry only” | Shorter sentence is the default (“Cardinal builds software in Kenya for managing employees, group investments and payment records.”); the Round 1 sentence is an option. The three scope summaries are kept. **“Enquiry only” is gone from Home.** Product pages now say “To get started: Send us an enquiry”, which describes a contact option and states **no availability** (see claim C05) |
| 3 | Make Company earn its space | Compact layout: narrow heading column, shorter statement, the invitation and button on one line. The page is shorter. See the statement options in section 3 |
| 4 | Edit the product template | Audience and users merged into one row. The heading above the closing button, which repeated the button, is removed. **People's four-stage graphic is removed** (it repeated the list and implied an order); I did not replace it, because there is no verified product view to show and you asked for no screenshot section. Accord's two-views comparison and Connect's boundary diagram stay |
| 5 | Show the product family | Option, not the default: the approved full-colour Sora Light product lockup in each detail header (section 4) |
| 6 | Proof at mobile sizes | Section 6 |

## 2. Before and after

First view, before scrolling, with the Accord example closed. “Before” is Round 1; “after” is Round 2.

**Home, phone (390 px)** — before, then after

![Before: Home, phone first view](images-web2/before-phone-home-first-view.jpg) ![After: Home, phone first view](images-web2/after-phone-home-first-view.jpg)

**Home, desktop (1440 px)** — before, then after

![Before: Home, desktop first view](images-web2/before-desktop-home-first-view.jpg)

![After: Home, desktop first view](images-web2/after-desktop-home-first-view.jpg)

**Accord, phone** — before, then after

![Before: Accord, phone first view](images-web2/before-phone-accord-first-view.jpg) ![After: Accord, phone first view](images-web2/after-phone-accord-first-view.jpg)

**Accord, desktop** — before, then after

![Before: Accord, desktop first view](images-web2/before-desktop-accord-first-view.jpg)

![After: Accord, desktop first view](images-web2/after-desktop-accord-first-view.jpg)

**Whole pages, phone** — Home, Accord and People, before then after in each pair

![Before: Home](images-web2/before-phone-home.jpg) ![After: Home](images-web2/after-phone-home.jpg) ![Before: Accord](images-web2/before-phone-accord.jpg) ![After: Accord](images-web2/after-phone-accord.jpg) ![Before: People](images-web2/before-phone-people.jpg) ![After: People](images-web2/after-phone-people.jpg)

**Whole pages, desktop** — Home and People

![Before: Home](images-web2/before-desktop-home.jpg) ![After: Home](images-web2/after-desktop-home.jpg)

![Before: People](images-web2/before-desktop-people.jpg) ![After: People](images-web2/after-desktop-people.jpg)

What a visitor learns before scrolling, as I read it: on Home, the line, what Cardinal builds in one sentence, one button, and the start of the three products. On Accord, the product, its category, a headline and a lead sentence that name the group and the two roles, who it is for, how to start, and one button. The coverage list, the role comparison and the optional example are all below.

## 3. The four options to compare, and where the founder’s agreement leaves them

The founder agreed with my pushback on four points. They are now options in **Study controls**, each shown with its claim in the review layer, none approved.

**Accord headline.** Three to compare, default unchanged:

| Option | Why it is there |
|---|---|
| “One clear record for your whole group.” (default) | The Round 1 line |
| “Manage your chama and keep members informed.” | Your proposal. I would not adopt it: it is generic, “keep members informed” suggests messaging or notifications that are not in the confirmed scope, and “chama” leaves out investment groups |
| “Records your whole group can follow.” | A line from the same family as the Round 1 copy, without “one” or “whole group” being read as universal access |

![Headline option B](images-web2/accord-headline-b.jpg) ![Headline option C](images-web2/accord-headline-c.jpg)

**Company statement.** The default is the Round 1 statement, now compact. Your “both sides of a record” statement is the other option. It describes Accord, so as a statement about the whole company it is the founder’s to approve (claim C06).

![Company option B](images-web2/company-option-b.jpg)

**Home sentence.** The shorter sentence is the default. It is more concrete than the Round 1 sentence and names the three areas. It needs the founder’s approval as the company’s own description (claim C01).

**Product header.** Icon and title (default) or the lockup.

## 4. The product lockup, honestly

I built the lockup option as asked, using the RC2 full-colour lockup at a cap height of 23 px on a phone (the rule needs 20 px or more). The product name and category stay as readable text for assistive technology, so there are no two names for a screen reader.

![Lockup header, Accord, phone](images-web2/accord-lockup-header.jpg) ![Lockup header, People, phone](images-web2/people-lockup-header.jpg)

![Lockup header, Accord, desktop](images-web2/desktop-accord-lockup-header.jpg)

My recommendation is to **keep icon and title**. With the lockup, the site’s own Cardinal wordmark sits directly above a second Cardinal wordmark with a second red A, on every product page, which is the stacking you warned about. The icon and title already carry the product family through the accent colour and the icon, with one wordmark per screen. If you still prefer the lockup, the neutral (all-Midnight) variant would remove the second red A; I have not built that, because it changes the approved full-colour rule.

## 5. What was tested, and what was not

Run by `website/design/round-2/tests/run-tests.js` in headless Chromium: **56 checks, 56 pass** ([`tests/results.md`](../../../website/design/round-2/tests/results.md)). They are the 45 Round 1 checks, re-run on the new page, plus 11 for this round:

- Each Home product entry has exactly one link, a persistent underline and a visible arrow that is hidden from screen readers; the entry is still one tap target.
- No “Enquiry only”, “available now”, “coming soon” or launch wording on any route.
- The shorter Home sentence is the default and only one is ever visible.
- On Accord, People and Connect: no heading above the closing button repeats it; the facts are two rows; People has no journey graphic and still lists its four areas.
- **Every option and combination I could reach** (Home sentence, three Accord headlines, two company statements, both headers on all three product pages) renders without horizontal scrolling at 320, 390 and 1440 px, keeps exactly one h1, and has no axe-core violation at 390 and 1440 px.
- The lockup option keeps the name as text, the picture is aria-hidden, and the cap height clears 20 px.

Still true from Round 1: the wordmark equals the RC2 file, crimson appears only in the first A of the header wordmark in the default state, no external request, no analytics, no storage. 320 px pictures are in [`screenshots/`](../../../website/design/round-2/screenshots/) (`w320-*`).

**Not done:** any session with people (the founder has deferred it); a screen reader, switch or voice control; real phones or any browser other than Chromium; a real receiving side for the enquiry; any real-network performance figure. The lockup option is not run through the “one crimson A” identity check, because it adds a second one by design. The independent AI read of Round 1 was not repeated; the headline and sentence changes are untested by anyone but me.

## 6. Mobile at 320 px

The full pages at 320 px (no horizontal scrolling, nothing clipped) are in `screenshots/w320-home.jpg`, `w320-accord.jpg`, `w320-people.jpg`, `w320-connect.jpg`, and the lockup option at 320 px in `w320-accord-lockup-header.png`. Contact and its states are unchanged from Round 1 and are covered by the same checks.

![Home at 320](images-web2/w320-home.jpg) ![Accord at 320](images-web2/w320-accord.jpg) ![People at 320](images-web2/w320-people.jpg) ![Connect at 320](images-web2/w320-connect.jpg)

## 7. Claims changed

The review layer lists every unverified claim (C01 to C22). These changed in Round 2:

| ID | Change |
|---|---|
| C01 | Now the shorter Home sentence, with the Round 1 sentence as an option. Founder to approve; each of the three areas also needs its product owner |
| C05 | **No availability state is shown anywhere.** “To get started: Send us an enquiry” is a contact option. A state may appear only after a WEB-09 record per product |
| C06 | Two statement options. “Both sides of a record” describes Accord; the founder approves one |
| C15 | The four-stage graphic is removed; the four coverage areas remain and need the product owner’s confirmation |
| C22 (new) | The three Accord headline options; the Strategy proposal implies messaging that is not confirmed |

Your answers to the ten Round 1 points are kept as written: the boundary wording, the receipt wording once a real process exists, the example closed by default, privacy and form in simulation, legal details as internal placeholders.

## 8. Questions for Strategy

1. **Trade colour in the library.** The founder approved ochre. Do you want me to make a production release (v1.0 final) with ochre as the only Trade colour, olive removed, and the guidelines, templates and checks updated? It touches the brand library, not the website, so I have not started it.
2. **Midas HCM.** Still unconfirmed: my assumption that Midas HCM is the predecessor of Cardinal People, used in the adoption guide.
3. **Headline and sentence.** If you want the founder to choose among the headlines and the Home sentence, the options are in Study controls. Which should be the default in the next round?
4. **Company statement.** Does the founder approve one statement, and is “both sides of a record” intended as a company-wide statement or an Accord one?
5. **Lockup.** Do you accept my recommendation to keep icon and title?
6. **Still needed from earlier:** verified availability states, product-owner confirmation of each scope sentence, the custody wording for Connect, the real company name and contact channel, and what happens after an enquiry.

## 9. What I did not do

Nothing is deployed or published as a web link. The page set was not expanded, no new claims were added beyond the options above, and the identity was not reopened. The full application design system is not started. Nothing from the confidential strategy document is used. Names, amounts and example records are invented samples.

## 10. For the record

`bnganyi/cardinal`, branch `claude/confident-pascal-8v1gga`, Round 2 study commit `aa30d25`. Rebuild: `python3 website/design/round-2/source/build.py`. Re-run checks and pictures: `tests/run-tests.js` and `tests/make-screenshots.js` (Playwright and axe-core).
