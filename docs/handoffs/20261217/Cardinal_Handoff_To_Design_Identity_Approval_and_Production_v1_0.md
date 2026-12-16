# Cardinal identity approval and production brief — Design

**17 December 2026 · Handoff version 1 · Strategy and Requirements (Codex) → Claude Design**

**Founder decision** — Corporate identity approved. Close creative exploration and prepare the v1.0 release for review. Public rollout remains separate.

**Owner relay** — “Read the 17 December identity approval and production handoff in bnganyi/cardinal. Prepare the three v1.0 deliverables and publish a dated response with links to the work.”

This answers [Round 3, section 6](../20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_3_Response.md). Use [artwork commit 2dafe2d](https://github.com/bnganyi/cardinal/tree/2dafe2d4a58970db72d0789279336e81a48fdfb7/brand/cardinal-identity/round-3/artwork) as the reference. Preserve the studies and their source files. This decision supersedes conflicting proposals from earlier rounds.

## 1. Founder decisions

| Round 3 question | Decision | Production instruction |
|---|---|---|
| 1. Master wordmark | Approved · Route 2, W1 Open A, treatment A1 | Colour the first A crimson. Keep both As open and the other letters Midnight on light surfaces. Preserve the approved spacing and proportions. The first A expresses Cardinal’s ambition to lead in business software. |
| 2. Product colours | System approved. People, Accord, Connect and Procurement colours accepted. Trade hue remains open. | Keep teal, berry, violet and green respectively. Use the exact Round 3 palette values and dark-surface variants. Compare Trade olive against richer amber and ochre as described below. |
| 3. Operational screens | Approved | Use the one-colour CARDINAL wordmark in working screens. Keep the product descriptor accent where legible. |
| 4. Compact A | Approved | White A on a Midnight tile for the corporate app icon. Crimson A on white for the light avatar. Keep Accord’s glyph distinct. |
| 5. Small sizes | Approved | Use the heavier compact A at 16 px and Sora Regular for descriptors below 12 px. Use Sora Light capitals at normal sizes. |
| 6. Procurement | Working identity only | Use CARDINAL PROCUREMENT in proofs. Strategy will assess KenTender’s existing name recognition before recommending a public rename. Keep the name provisional in the asset manifest and adoption guidance. |

### Controls that apply across all three deliverables

- Use Cardinal publicly. Reserve Cardinal ICT for legal contexts. Verify the exact registered name before release. Never promote sample legal suffixes, people, domains, addresses or contact details from the proofs into live collateral. Retire Midas branding. Payments is Cardinal Connect.
- Midnight Navy **#0B1628** is primary. Signature Crimson **#B51232** is sparse. For the reversed mark on Midnight use **#BE2E4B**, switching to **#CD5E74** below 20 px. Keep the first-A accent consistent across corporate applications.
- Keep the corporate lettering unchanged across the portfolio. Carry product accents through uppercase descriptors, distinct app icons, switchers, sign-in identity, headers, product cards, collateral and document covers.
- Keep ordinary actions, selection and chart emphasis Midnight. Reserve operational red for errors and destructive actions. Label destructive actions clearly. Pair each status with text and an icon. Include the Connect example showing Review matched, Failed and Reverse payment together.
- Approve the shared icon system. Permit later refinement of individual glyphs, particularly People and Trade, as products approach release. Preserve recognition by shape at phone sizes.

### One focused colour comparison

Show Trade in existing olive, richer amber and ochre in the same light and dark lockups, app tile, header and five-product lineup. Include a warning beside the identity accent and report small-text contrast. Recommend one hue with exact values. Retain olive as the provisional reference pending founder selection. Continue the other production work in parallel.

## 2. Deliverable A — Cardinal Brand Guidelines v1.0

Provide an editable source and a readable PDF in the repository. Make the manual usable without access to the design conversations. Include:

- Master and compact artwork, proportions, measured clear space, minimum sizes, alignment and approved full-colour, reversed, monochrome and small-size variants.
- Digital colour specifications and print guidance. Label provisional conversions and record whether physical proofs have been checked.
- Font families, weights, tracking, fallbacks, sources, licensing and redistribution conditions. Explain when to use outlined artwork and live text.
- Product lockups, descriptor exceptions, long names, app icon construction and how to extend the family. Illustrate the approved placements with Accord.
- Accessibility, status colours and contrast on actual surfaces. Show correct and prohibited uses, including red website panels, decorative pins, recolouring the corporate mark per product and mixing brand accents with errors.
- Digital, signage, stationery and print examples with links to their reusable files.

## 3. Deliverable B — production asset library

Create a versioned release directory under `brand/cardinal-identity/`. Include:

- Editable masters, outlined SVGs, transparent PNGs at documented sizes, monochrome and reversed versions, favicons, avatars and platform-specific app icon exports. Include the compact-size exceptions.
- Product lockups, icons and colour values in a machine-readable palette. Separate corporate identity, product accents and operational status values.
- Vector print artwork, business card, letterhead, editable proposal and presentation templates, and a usable email signature with a high-resolution wordmark and plain-text fallback. Use clearly marked placeholders for unconfirmed details.
- A README and asset manifest mapping each file to its purpose, background, size, version, approval status and source. Identify provisional items. Supply a downloadable bundle and reproducible export instructions.

Check that the files open, embedded assets resolve, transparent backgrounds and dimensions are correct, and exports match the approved artwork. Inspect phone-size icons, long descriptors, light and dark surfaces, print layouts and email rendering. Report actual checks separately from pending device, accessibility or printer tests. Record any limits in the release notes.

## 4. Deliverable C — shared product adoption handoff

Publish one authoritative adoption guide for Accord, People, Connect, Trade and Procurement. Address both Design and Code. Link to the versioned assets and palette rather than copying unofficial variants into each product.

Map the files and styles to sign-in, application header, product switcher, browser tab, phone home screen, reports, statements, email and other branded outputs. Include before-and-after examples, handling of legacy names, and a short acceptance checklist for each team. Separate public branding changes from internal repository names, package IDs, APIs and data contracts. No technical renames or cross-repository rollout are authorised here.

## 5. Parallel work and boundaries

**Strategy** owns trademark, domain and social-handle research and the KenTender assessment. Carry forward the Round 3 similarity flags, including Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce and Adobe’s A. No clearance has been established. Flag relevant concerns without delaying unrelated artwork.

**Website** — The restrained Midnight and light-surface direction is approved. Keep crimson confined to the small signature in the master mark. No red hero, panels or buttons. The homepage proof and “Business software, built to last.” remain examples. A separate website brief will address positioning, product demonstrations, industries, enterprise credibility and conversion journeys.

**Scope** — Produce the manual, assets and adoption guide now. Leave the full website, application design system, public launch and product deployments to their own workstreams.

## 6. Return handoff

Push the deliverables to `bnganyi/cardinal` and publish a Design-to-Strategy response under `docs/handoffs/YYYYMMDD/` dated on the day of return. Include the branch and artwork commit, direct links to all three deliverables and the bundle, the Trade comparison and recommendation, checks completed, outstanding proofs, exceptions and a one-sentence owner relay. Label the package as a release candidate until its contents have been reviewed. Do not reopen the approved corporate identity.
