# Cardinal handoffs: index and reading order

Handoffs are the written messages between **Strategy and Requirements (Codex)**, **Design (Claude Design)** and the **owner**. Read them in the order below. This index is the single place that says what is where; keep it current when a handoff is added.

## How the folders work

- A folder name `YYYYMMDD` is the **date written in the document's own header**, not the time the file was saved or committed. Commit times can disagree with it (for example, a Design response dated 17 December was saved before the 17 December brief it answers). **Go by the number in the first column, not by the folder or the file time.**
- File names say who it is from and to: `Cardinal_Handoff_To_<recipient>_<subject>.md`. A `_Response` file answers the brief with the same subject.
- Pictures for a handoff sit beside it: `images/` (Round 2), `images-r3/` (Round 3), `images-v1/` (adoption guide), `images-rc2/` (RC2 boundary proofs).
- Handoffs are not edited after they are answered, except to record a commit id. Corrections go in the next handoff.

## Reading order

| # | Date in header | Direction | File | What it is |
|---|---|---|---|---|
| 1 | 16 Dec | Strategy → Design | [`20261216/…To_Design_Corporate_Identity_Round_2.md`](20261216/Cardinal_Handoff_To_Design_Corporate_Identity_Round_2.md) | Reviews Round 1 (four directions) and briefs Round 2. *Round 1 itself was returned in conversation and has no handoff file; its review is `brand/cardinal-identity/Cardinal_Corporate_Identity_Review.html`.* |
| 2 | 16 Dec | Design → Strategy | [`20261216/…To_Strategy_Corporate_Identity_Round_2_Response.md`](20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_2_Response.md) | Round 2 answer: logo studies, palettes, red and status tests. Pictures: `images/` |
| 3 | 16 Dec | Strategy → Design | [`20261216/…To_Design_Corporate_Identity_Round_3.md`](20261216/Cardinal_Handoff_To_Design_Corporate_Identity_Round_3.md) | Founder picks Route 2 (Open A); briefs Round 3 |
| 4 | 16 Dec | Design → Strategy | [`20261216/…To_Strategy_Corporate_Identity_Round_3_Response.md`](20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_3_Response.md) | Round 3 answer: the developed identity and applications. Pictures: `images-r3/` |
| 5 | 17 Dec | Strategy → Design | [`20261217/…To_Design_Identity_Approval_and_Production_v1_0.md`](20261217/Cardinal_Handoff_To_Design_Identity_Approval_and_Production_v1_0.md) | **Identity approved.** Commissions the three v1.0 deliverables |
| 6 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Identity_Production_v1_0_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Identity_Production_v1_0_Response.md) | Answer to #5: links to all three deliverables, the Trade colour recommendation, checks, open items. Superseded by #9 for the lockup files; still the record of the RC1 state. |
| 7 | 17 Dec | Design → the five products (via Strategy and the owner) | [`20261217/…To_Products_Identity_Adoption_v1_0.md`](20261217/Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md) | The shared adoption guide (deliverable C, updated for RC2). Authorises no renames or rollout. Pictures: `images-v1/` |
| 8 | 17 Dec | Strategy → Design | [`20261217/…To_Design_Identity_v1_0_RC1_Review.md`](20261217/Cardinal_Handoff_To_Design_Identity_v1_0_RC1_Review.md) | Strategy's review of RC1: keep A1, correct the operational and reversed product lockups, return RC2 |
| 9 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Identity_v1_0_RC2_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_RC2_Response.md) | Identity RC2 (superseded by #14). Answer to #8: eleven lockup variants, one selection rule, 100-case boundary check, what is archived. Pictures: `images-rc2/` |
| 10 | 17 Dec | Strategy → Design | [`20261217/…To_Design_Website_Round_1.md`](20261217/Cardinal_Handoff_To_Design_Website_Round_1.md) | Website Round 1 brief (with [CRD-WEB-001](../proposed/CRD-WEB-001_Corporate_Website_Requirements.md)). Answered by #11. A separate workstream from the identity |
| 11 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Round_1_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Round_1_Response.md) | Round 1 study (superseded by #13, kept). Reviewed in #12. Answer to #10: the clickable study at [`website/design/round-1/`](../../website/design/round-1/README.md) (open `index.html`), what was tested and what was not, the claims list, decisions needed. Pictures: `images-web1/` |
| 12 | 17 Dec | Strategy → Design | [Website Round 1 review](20261217/Cardinal_Handoff_To_Design_Website_Round_1_Review.md) | Strategy's review of #11. Answers #11 and proposes focused refinements for founder review. |
| 13 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Round_2_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Round_2_Response.md) | Website Round 2 (reviewed in #15; superseded by #20, kept). Answer to #12: the Round 2 study at [`website/design/round-2/`](../../website/design/round-2/README.md) (open `index.html`), before and after pictures, the options to compare, what was tested, questions. Records the founder's RC2 and ochre approval. Pictures: `images-web2/` |
| 14 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Identity_v1_0_Final_Release.md`](20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_Final_Release.md) | **Start here for the identity.** Release 1.0.0: the founder approved RC2 with ochre #8B6A00 as the only Trade colour. What changed, 31 checks, what is still open, questions. Replaces #9 as the current identity state |
| 15 | 17 Dec | Strategy → Design | [Website Round 2 and identity review](20261217/Cardinal_Handoff_To_Design_Website_Round_2_and_Identity_Review.md) | Answers #13 and #14. Website wording superseded by #16 and proposed adoption sequence. |
| 16 | 17 Dec | Strategy → Founder and Design | [Website editorial direction and copy](20261217/Cardinal_Website_Editorial_Direction_and_Copy_v0_1.md) | Superseded for copy review by #17. |
| 17 | 17 Dec | Strategy → Founder | [Messaging and website copy](20261217/Cardinal_Messaging_Founder_Review.md) | First editorial draft. Revised by #18. |
| 18 | 17 Dec | Strategy → Founder | [Employer value, obligations and financial platforms](20261217/Cardinal_Founder_Review_Product_Ambition.md) | Editorial input adopted in #19. |
| 19 | 17 Dec | Founder and Strategy → Design | [Approved baseline and website Round 3](20261217/Cardinal_Handoff_To_Design_Website_Round_3.md) | Brief for Round 3 (answered in #20). Design resumes with five products. Answer the brochure question in the prototype. |
| 20 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Round_3_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Response.md) | Reviewed in #21. Answer to #19: the Round 3 study at [`website/design/round-3/`](../../website/design/round-3/README.md) (open `index.html`; the Trade page has the working example). Brochure answer, two approaches, claims tagged by approved requirement, evidence plan, checks against AC01 to AC11, decisions requested. Pictures: `images-web3/` |
| 21 | 17 Dec | Strategy → Design | [Website Round 3 copy review](20261217/Cardinal_Handoff_To_Design_Website_Round_3_Copy_Review.md) | Preserve approved copy, separate proposals and restore the Accord example. Answered in #22. |
| 22 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Round_3_Copy_Correction.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Copy_Correction.md) | Answered by #23; superseded in part by #24. Answer to #21: the default view carries the approved CRD-WEB-002 v0.4 wording; proposals sit behind a switch (`index.html?view=proposals`); source note; Accord corrected; comparison with the baseline ([`baseline-comparison.md`](../../website/design/round-3/baseline-comparison.md)); AC02 and AC09 to AC11; decisions requested. Supersedes the wording and status rows in #20. Pictures: `images-web3b/` |
| 23 | 17 Dec | Strategy → Design | [Website readiness clarification](20261217/Cardinal_Handoff_To_Design_Website_Readiness.md) | **Start here for the website.** Use v0.5 copy. No direct or indirect release signals. |
| 24 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Round_3_Readiness_Response.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Round_3_Readiness_Response.md) | Answer to #23. Round 3 refreshed from v0.5 copy; audience and rule rows archived; no rollout wording; 98 lab checks; no people testing. |
| 25 | 17 Dec | Design → Strategy | [`20261217/…To_Strategy_Website_Creative_Round_1.md`](20261217/Cardinal_Handoff_To_Strategy_Website_Creative_Round_1.md) | Reviewed in #26. Three directions (A precision, B African enterprise, C connected intelligence) built from approved copy; recommendation and open questions. |
| 26 | 18 Dec | Strategy → Design | [Creative Round 1 review](20261218/Cardinal_Handoff_To_Design_Website_Creative_Round_1_Review.md) | Superseded by #29. Revision 2 answers #24 and #25. Lead with B, compare B1–B3 and rebalance wide screens while preserving text dimensions. |
| 27 | 18 Dec | Design → Strategy | [`20261218/…To_Strategy_Website_Creative_Round_2.md`](20261218/Cardinal_Handoff_To_Strategy_Website_Creative_Round_2.md) | **Withdrawn by the founder; see #28.** Answer to #26. B foundation: three openings, first-scroll edge into the portfolio, A-material symbols, Accord page, wide-screen fix, recordings. Design's own critique included. |
| 28 | 18 Dec | Design → Strategy | [`20261218/…To_Strategy_Website_Creative_Round_3.md`](20261218/Cardinal_Handoff_To_Strategy_Website_Creative_Round_3.md) | Answer to the founder's rejection of round 2. The original B, refined: wide-screen composition, five equal named links, calm transitions (load, first scroll, product dissolve, Accord and Back), baked imagery. 43 lab checks pass; no people have used it. |
| 29 | 18 Dec | Strategy → Design and Code | [Complete the website in refined B](20261218/Cardinal_Handoff_To_Design_And_Code_Refined_B.md) | Founder selected #28. Full site, private staging and release checks. |
| 30 | 18 Dec | Design → Strategy and Code | [Complete private site](20261218/Cardinal_Handoff_To_Strategy_And_Code_Website_Complete_Private_Site.md) | **Start here for website completion.** Answer to #29: the full site in refined B (Home, five product pages, Contact with every simulated form state, Privacy layout), `website/design/site/`, with the spec for Code. 197 lab checks pass; not tested by people or on devices. Decisions for Strategy and questions for Code. |

## Where the brand work itself is

All under [`brand/cardinal-identity/`](../../brand/cardinal-identity/README.md):

| Folder | What | Status |
|---|---|---|
| `v1.0/` | **The release, version 1.0.0 (final)**: guidelines (PDF), asset library, templates, palette, manifest, checks. Start at `v1.0/README.md`. Trade is ochre #8B6A00 | Current |
| `downloads/` | The same library as one zip: `…v1.0.0.zip` is current; the `…rc2.zip` and `…rc1.zip` files are kept for comparison | Current |
| `archive/rc1/` | RC1 as reviewed (guidelines, checks, manifest, its seven lockups per product); the full RC1 library is the rc1 zip in `downloads/` | Superseded by RC2, kept for comparison |
| `archive/rc2/` | RC2 as reviewed (guidelines, checks, manifest) and the Trade colour comparison that led to the ochre decision; the full RC2 library is the rc2 zip in `downloads/` | Superseded by 1.0.0, kept |
| `round-3/` | Round 3 review and artwork (reference artwork, commit 2dafe2d) | Superseded by `v1.0/`, kept |
| `round-2/` and `Cardinal_Corporate_Identity_Review.html` | Round 2 and Round 1 studies | Historical, kept |
| `source/` | The code that draws and rebuilds everything (`source/release/make_release.py` builds `v1.0/`) | Working |

If a file is not in this index or the folder table, it is not part of the handoff record.
