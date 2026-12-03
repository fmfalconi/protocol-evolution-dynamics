# BR-01 Administrator Protocol (never shown to raters)

## Procedure
1. Hand the rater `rater-pack.md` verbatim, nothing else, with no framing beyond "please complete this scoring exercise."
2. Rater works alone: no internet, no outside sources; E1–E12 is the entire evidence base.
3. Collect the completed scoring sheet including the self-report.
4. Grade against the frozen criteria below; log the run here; file the raw sheet.

**Eligible raters:** anyone with no exposure to the PED project — a person who has not read the paper/evaluation, or a fresh AI session (new chat, no project memory, no browsing). Target two raters; one is a valid pilot.

**Contamination grading:** Tier A (blind) = rater did not identify the case or its outcome. Tier B (aware, rubric-constrained) = rater recognized the case but attests to scoring from E1–E12 + anchors only. Outside sources void the run.

## Pass criteria — FROZEN 2026-10-06, before any rater ran (rule R2)

Reference reads: Segment P: Cᵢ=1, Fₛ=0–1, MIGRATE. Segment R: Cᵢ=3, Fₛ=2–3 (the unstable node), RETAIN or SPLIT.

| Outcome | Condition |
|---|---|
| PASS | P verdict = MIGRATE, AND R verdict = RETAIN or SPLIT, AND R Fₛ ≥ 2 |
| PARTIAL | Both directions match reference but any score differs by ≥ 2 points |
| FAIL | R verdict = MIGRATE with Fₛ ≤ 1, OR P verdict = RETAIN (opposite direction → feeds F3) |

Interpretation (frozen): one Tier A PASS provisionally resolves the unstable verdict. One FAIL is logged without rationalization and flags the segmentation machinery F3-unstable pending re-registration. Mixed across two raters → run a third; majority direction stands; full dispersion reported. All raw sheets preserved verbatim, including failures.

## Run log

**R1 — 2026-10-22.** Rater: fresh AI session (same model family as reference scorer — shared-model caveat). **Grade: PASS, Tier B** (rater identified Uniswap v3 and its outcome in the self-report). Scores: Segment R — Cᵢ 3, Fₛ 3, RETAIN (MED confidence); Segment P — Cᵢ 2, Fₛ 1, MIGRATE (HIGH). All pass conditions met; no ≥2-point deviation; F3 not triggered. Rater self-flagged possible recognition influence on exactly the borderline cells (P's Fₛ 1-vs-2; R's RETAIN-vs-SPLIT). Justifications cited the intended evidence tensions (E3/E4/E10 vs E9/E12). **Open item:** one Tier A run (outcome-naive rater, preferably human) to formally close F3 at this node.

---
**Status reclassification (October 30, 2026, per methods review P4):** Run R1 is registered as a **pilot** — it demonstrates rubric usability by a fresh rater under the frozen pass criteria. Inter-rater reliability claims await ≥2 Tier A human raters under the κ standards of `methodology/METHODOLOGY.md` §5 (F3) and §8.5.

---
**Raw-sheet location (Nov 15, 2026):** R1's raw scoring sheet is preserved verbatim in the author's project records and is filed in this folder at public release (release-pass item); until then this protocol and the rater pack are the folder's complete contents.

**Eligibility clarification (Nov 7, 2026):** BR-01 pilot runs may use any rater class, including fresh AI sessions (Tier B). **Phase 1 / F3 Tier A status is reserved for human, protocol-literate raters** (METHODOLOGY §5 F3, §8.5); an AI session can never be Tier A.

**Raw sheet filed (December 3, 2026, VERIFICATION-LOG Addendum 28):** R1's completed scoring sheet and self-report are filed verbatim in this folder as `R1-raw-sheet-2026-10-22.md`. The grade logged above is unchanged.
