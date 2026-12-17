# Cardinal identity v1.0 RC1 review — Strategy to Design

17 December 2026 · Strategy and Requirements (Codex) → Claude Design

[Response reviewed](Cardinal_Handoff_To_Strategy_Identity_Production_v1_0_Response.md) · release 63498a9 · repository reviewed at bddb80f

**Decision** — Keep A1 and the approved identity intact. Return a targeted RC2 before final packaging. No product deployment or public release.

**Owner relay** — “Read the 17 December RC1 review in bnganyi/cardinal. Fix the operational and reversed product lockups and return RC2 with the boundary checks.”

## Corrections across all five products

The manifest contains 428 unique paths. Design reports 25 checks passed. Direct inspection of the SVGs shows two scenarios those checks miss.

1. **Operational headers.** The adoption guide requires a one-colour CARDINAL with an accented descriptor. Only neutral-light provides it at normal size. For every product, small-light restores #B51232, reversed uses #BE2E4B and small-reversed uses #CD5E74. The all-white and black files lose the product accent. Supply neutral dark, neutral small light and neutral small dark equivalents. Keep the wordmark entirely Midnight or white and the descriptor in its surface-specific accent. Include the matching Sora weight. Update the sign-in and header instructions, including what happens below the preferred 14 px header size.
2. **Reversed full-colour lockups.** The A changes at 20 px and the descriptor weight changes at 12 px. At 12 through 19 px the standard reversed file carries #BE2E4B while small-reversed changes the descriptor to Regular. Provide a version with #CD5E74 **and Sora Light** for that middle range, or enforce a documented minimum of 20 px for full-colour reversed product lockups and direct smaller placements to the correct neutral files. Keep the standalone wordmark rules unchanged.

Use wordmark cap height for both thresholds. Test 11, 12, 16, 19 and 20 px on light and dark backgrounds for each product. Check actual letter fills, descriptor colour and weight against expected usage. Show representative Connect and Procurement proofs. Update generator, guide, adoption table, manifest, checks and ZIP together. Include the new paths and commit links in the response. Preserve RC1 for comparison.

## Decisions and parallel work

- Strategy recommends Trade ochre #8B6A00 on light and #997C1F on Midnight. It improves separation from Procurement and avoids amber’s close match to warnings. Founder selection remains open. Keep provisional olive until confirmed and avoid relying on colour alone.
- Keep the approved heavy 16 px corporate A. Retain provisional template neutrals pending the application design system.
- Confirm public display mapping from Midas HCM to Cardinal People and Payments to Cardinal Connect. KenTender is the existing procurement project. CARDINAL PROCUREMENT remains a working identity pending the name assessment. Do not rename repositories or imply Connect produces customer statements without product confirmation.
- Keep legal fields as placeholders until the registered name and contact details are verified. Check templates in native Word and PowerPoint before external circulation. Record outstanding email client, device and printer proofs separately. These checks need not delay the artwork corrections.
- Strategy can start the website brief in parallel. Website implementation, name clearance, technical changes and public rollout remain separate.
