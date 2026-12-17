# CRD-WEB-001 · Cardinal corporate website requirements

**Version 0.1 · 17 December 2026 · Proposed by Strategy for founder review**

The identity is approved. The positioning, copy, page priorities and commercial offers below are proposals. This document governs the first design exercise only. It gives no permission to launch, collect real enquiries or announce a product.

## 1. Purpose and positioning

A prospective customer should be able to tell what Cardinal builds, recognise a problem they have, see how a product handles it and start a relevant conversation. The website must also help a person who receives a product link in a WhatsApp group evaluate it without first visiting the homepage.

**Working positioning** — Cardinal is a Kenyan software company building tools for employers, investment groups and businesses to keep accurate records, resolve discrepancies and explain decisions. Start in Kenya. Describe wider African ambitions only where relevant and avoid implying availability in other countries.

**Core editorial test** — After reading a page, can the customer explain what they can do differently tomorrow? Show a decision, the records behind it and the outcome. Remove unsupported adjectives. Keep implementation terminology, internal roadmaps and private financial material out of public copy.

**First commercial objective** — Generate relevant product conversations. For each enquiry the receiving team should know the product, intended use and contact channel. No invented conversion targets. Establish a baseline before setting targets.

## 2. Proposed first-release structure

| Route | Visitor question | Required destination |
|---|---|---|
| / | Does Cardinal solve my problem? | Product journey or general enquiry |
| /products | Which product fits my work? | Direct links by task, with audience and actual availability |
| /products/accord | How do we account for a member’s payment? | Accord enquiry |
| /products/people | How do I explain a payroll change? | People enquiry |
| /products/connect | How do we reconcile money received with what is owed? | Connect enquiry or Accord example |
| /company | Who builds this software and how can I reach them? | Verified company details and contact |
| /contact | Can I discuss my situation? | Verified receipt or recoverable failure |
| /privacy | What happens to my enquiry? | Accurate data-use notice and contact route |

**WEB-01** — Header links to Products, Company and Contact. Logo returns home. Product navigation exposes plain tasks alongside names. A visitor can reach a product from the homepage in one selection. Provide equivalent keyboard and touch navigation. Footer includes privacy and verified contact information. Offer support and sign-in only when real destinations exist. Never expose staging links.

**WEB-02** — Prototype all three products. For public release include only pages with a confirmed audience, evidence, status and staffed next step. Where only one qualifies, link Products straight to it and omit a redundant catalogue. Do not show a row of empty “coming soon” cards.

**WEB-03** — Reserve space in the content model for Trade and procurement. Keep them out of initial public navigation pending evidence and naming decisions. Do not publish KenTender and Cardinal Procurement as separate products. Later additions may include industry pages, pricing, customer stories, resources, careers and partner pages once each has a specific audience and useful content.

## 3. Homepage brief

**WEB-04** — On first view name the category, market and next action. Start from this copy and test alternatives without changing the audience.

> **Business software for Kenyan employers and investment groups**
>
> Cardinal is building tools to help teams explain payroll changes, track member contributions and match payments to the right records.
>
> **Explore products** · **Talk to Cardinal**

The heading prioritises the first two customer audiences. Compare it with a broader, outcome-led opening that can accommodate Trade. “Run with confidence” remains a possible brand line. The earlier “Business software, built to last” was an identity example.

**WEB-05** — Follow the opening with a real customer question and a legible product sequence. Start with “I paid. Why does my statement still show a balance?” Show one payment, its matching status and the resulting statement. Allow a visitor to switch directly to the payroll example. No auto-rotating carousel or compulsory video. Keep the main copy available without animation.

**WEB-06** — Explain the relationship between the products through one transaction. Connect identifies the incoming payment and supports reconciliation. Accord records the member allocation and resulting balance. The financial provider handles the funds. Never present Cardinal as holding money, operating a wallet or processing settlement. Do not imply customers must buy both products.

**WEB-07** — Add a concise company section with verified facts, a relevant contact invitation and clear availability. Use sample records, annotated screens and a short walkthrough as evidence. Do not use invented customer logos, reviews, performance metrics, partner endorsements, compliance badges or stock imagery presented as Cardinal staff.

## 4. Product pages and proof

**WEB-08** — Each stand-alone page gives the product name, plain-language category, audience, availability, one complete worked example, what happens when something goes wrong, what the customer needs to start, frequently asked questions and a relevant next action. Explain codes and amounts in words. Include a shareable link, meaningful title, description and preview image. Use no genuine customer data.

| Journey | Proposed demonstration using fictional records | Required exception or boundary |
|---|---|---|
| Accord · treasurer and member | A member owes KES 5,000. A confirmed KES 3,000 is allocated to that due. The member sees KES 2,000 outstanding and can trace the payment. | An unidentified receipt cannot automatically reduce this member’s balance. Distinguish the group view from the member’s private statement. |
| People · HR or payroll lead | Compare two payroll summaries. Show a KES 20,000 increase in gross pay explained by a KES 15,000 new starter amount and KES 5,000 overtime. Link each item to its supporting record. | Surface a missing approval before payroll is finalised. Keep gross payroll distinct from employee take-home pay. |
| Connect · finance operator | Follow the same KES 3,000 provider transaction through receipt, identification, confirmation and delivery to Accord. | A missing member reference remains unresolved until appropriately reviewed. Show how a duplicate notification avoids a second credit. Do not imply custody or automatic release. |

These scripts illustrate proposed explanations. Product owners must verify the sequence, labels, permissions and current implementation before any public demonstration. If a step cannot be demonstrated, remove the claim or clearly label the whole sequence as a concept in the internal prototype. Do not invent a live integration, automatic intelligence or a provider relationship.

**WEB-09** — For every product record the evidence link, reviewer, review date, allowed public wording, readiness and destination. Check status consistently across catalogue, detail, contact and metadata.

| Verified state | Visitor wording and next step |
|---|---|
| Development with approved public description | “In development” and “Ask about [product]” only where a team can answer |
| Pilot intake open | “Apply for a pilot” with eligibility and what happens after applying |
| Demonstration available | “Request a demo” when a representative can deliver it |
| Available to customers | State actual onboarding process and verified pricing or quotation route |
| Unverified or withdrawn | Hide offer, remove promotional links and supply an appropriate alternative for old links |

Use only the offers actually supported. Default prototype to enquiry only. A request is not a confirmed appointment or pilot place.

## 5. Enquiry journey

**WEB-10** — Preserve product and enquiry intent from the originating page in a visible, editable field. Include “General enquiry”. Ask for name, email and a short message. Organisation or group name is optional. No required account, telephone, payroll files, member lists, payment references or attachments. State what details to avoid and link to privacy information before submission.

**WEB-11** — Show inline errors next to the field, retain valid entries and move focus to the error summary. Disable duplicate submission while sending. A confirmed receipt requires durable acceptance by the receiving system. On timeout distinguish uncertain delivery from a definite failure. Allow safe retry without duplicate leads. Provide an independently verified alternative channel when available. Never claim a reply time without an agreed service commitment.

**WEB-12** — Before launch assign a monitored destination, backup owner and escalation route. Include product, intent and source page in the record. Test delivery through to a human reply. Prevent spam and validate inputs server-side. Limit access, define removal and retention arrangements and verify the privacy notice against the implemented flow. Keep personal details and free text out of URLs and analytics. Separate any future marketing subscription from the enquiry.

## 6. Identity, content and quality

**WEB-13** — Follow the [approved identity](../handoffs/20261217/Cardinal_Handoff_To_Design_Identity_Approval_and_Production_v1_0.md) and [RC1 review](../handoffs/20261217/Cardinal_Handoff_To_Design_Identity_v1_0_RC1_Review.md). Use Midnight, white and light surfaces, with restrained crimson on the first A only. Midnight actions. Product accents identify the product. No red hero or large decorative A in place of product evidence. Preserve the approved lockup and accurate asset paths. Use Cardinal publicly. Confirm legal details before inserting them. No Midas naming on the public site.

**WEB-14** — Design for a phone first. Check 320, 390, 820 and 1440 px, keyboard-only navigation, visible focus, readable contrast, text enlargement, reduced motion, semantic headings, labelled controls, accessible errors and text equivalents for product visuals. Target WCAG 2.2 AA. Never require zooming a desktop screenshot to read the proof. Replace complex tables on a phone with a legible sequence.

**WEB-15** — Make core content and navigation usable on a slow connection and when rich media fails. Optimise fonts and responsive images. Defer secondary media. Target LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1 at the 75th percentile once field data exists. Before launch report device and network conditions for lab checks separately.

**WEB-16** — Provide unique titles, canonical URLs, social previews, a sitemap for public pages and a useful 404. Keep prototypes private and excluded from indexing. Track product selection, example opened, enquiry started, accepted and failed by product without visitor-entered values. Review qualified enquiries and common unanswered questions alongside traffic. Do not activate analytics in prototypes.

## 7. Acceptance and sequencing

| Check | Pass condition |
|---|---|
| AC01 · First impression | A first-time visitor can describe Cardinal’s work and choose the relevant product without knowing the names. |
| AC02 · Shared Accord link | A mobile visitor can reconcile KES 5,000, KES 3,000 and KES 2,000, explain an unmatched payment and reach an Accord enquiry without going home. |
| AC03 · Employer | An HR lead can explain the KES 20,000 gross difference, identify the outstanding approval and ask about People. |
| AC04 · Finance | A visitor distinguishes provider custody, transaction reconciliation and member allocation. A duplicate never appears as extra money. |
| AC05 · Contact | Test product preselection, correction, keyboard validation, repeated submit, confirmed receipt, offline failure, uncertain delivery and retry. Verify a single record on the receiving side before launch. |
| AC06 · Availability | Remove one offer. No obsolete CTA, shared page, search preview under our control or form option continues to promise it. |
| AC07 · Access and performance | Record viewport, keyboard, contrast, text enlargement, assistive technology and performance checks, including any gaps. |
| AC08 · Truthfulness | Every public product claim has evidence. Legal identity, contact, privacy, real destinations and the receiving owner are verified. No sample or private material appears as a live fact. |

**First design review** — Homepage, Accord, contextual Connect explanation and simulated enquiry. Show People as an alternate entry. Use representative copy and synthetic data. Separate this review from further page production.

**Next** — Extend the chosen direction to the other journeys and shared pages. Strategy coordinates product evidence and public wording. Design owns presentation and interaction. Engineering owns implementation, delivery reliability and technical checks. Founder approves positioning and public release. No hosting provider, CMS, domain, analytics vendor or application architecture is selected here.
