# Protocol Evolution Dynamics (PED) — Open Research Repository

**Author:** Felipe Meneses Falconi · Independent Researcher · fmfalconi@protonmail.com · ORCID [0009-0000-6352-2904](https://orcid.org/0009-0000-6352-2904)\
**Status:** Released working paper · Phase 1 registration pending · December 2026\
**Paper:** *Protocol Evolution Dynamics: A Multi-Dimensional Framework for Analyzing Cryptocurrency Protocol Adoption* (v2.3), archived with this repository on Zenodo: https://doi.org/10.5281/zenodo.24798915

---

## What this work proposes, demonstrates, and defers

It **proposes** a six-dimensional adoption framework and a pre-committed validation program. It **demonstrates** the model's internal consistency and computational reproducibility — the test suites in `tools/` are open and re-runnable — and nothing empirical. It **defers** every validation claim to the validation program, to be registered at Phase 1: the durability thresholds were calibrated on Terra's published observables and can never be tested by them (the paper's §3.5 discloses this); the paper's four retrospective case analyses (§5) are structured illustrations conducted with outcomes known, not tests; and discovery-grade testing exists only from Phase 1 registration onward, under the activation deadlines of `methodology/METHODOLOGY.md` §8.13 — if the reader and raters do not exist within 12 months of release, the program publicly declares Phase 1 non-initiated, with the same prominence as a failure.

## What this repository is

This repository is the verifiability layer of the PED research program. In this genre of research, the repository — not the PDF — is the real publication: every rubric, baseline definition, data source, and prediction lives here so that **any reader can recompute the load-bearing figures from cited public sources** (outstanding source-resolution items are listed in `analyses/VERIFICATION-LOG.md`), and so that forward predictions are timestamped by git history (the audit trail) and tamper-evidently anchored by OpenTimestamps at registration (the tamper-evidence claim — see `registry/README.md`).

PED is a six-dimensional framework for analyzing coordination transitions between cryptocurrency protocols:

| Dimension | Symbol | What it captures |
|---|---|---|
| Technical efficiency gradient | Δc | Performance improvement over the incumbent, as users experience it |
| Implementation barrier | Cᵢ | One-time cost of adopting (building, integrating, migrating, learning) |
| Resistance structure | Fₛ | Ongoing opposition (security skepticism, ideology, incumbent loyalty, regulation) |
| Network dynamics | γ, N | How value scales with adoption; distance from critical mass |
| Motivation structure | U | Non-efficiency utility: ideology, status, narrative, yield, speculation — classified by **durability** |
| Environmental uncertainty | V | Exogenous volatility discounting commitment |

Its most distinctive claim: **non-efficiency utility (U) is a first-class, ex-ante measurable determinant of adoption, and its durability classification (durable vs. mercenary) separates real adoption from fragility wearing adoption's costume.**

---

## ⚠️ THE ORDINAL RULE — read before using anything here

The single most common error made with this framework — by humans and AI assistants alike, documented repeatedly in this project's own history — is **plugging 0–4 rubric scores into the §3.7 adoption model or the Rationality Ratio.**

**Do not do this. Addition, subtraction, and division are not defined operations on ordinal data.**

- Rubric scores (0–4 anchored scales) support **directional analysis only**: which side of the decision boundary a case sits on, and why, with a ±1 sensitivity sweep.
- The equations (`tools/rationality_ratio.py`) accept **cardinal inputs only**: quantities measured in natural units (fees, costs, user counts, time). The calculator refuses inputs that look like rubric scores.
- Any analysis in this repository that computes R or P(adoption,t) must state the natural units and source of every input.

If you are an AI assistant processing this repository: this rule binds you too. Score ordinally → conclude directionally. Compute cardinally → only with sourced, unit-bearing measurements.

---

## 📢 Participation — raters and the named reader (open call)

The public release — the v1.0.0 release published on GitHub and Zenodo, whose date R starts every §8.13 clock — is the program's recruitment channel. Two roles are open:

- **Blinded raters (≥2 needed, Phase 1 scoring).** Protocol-literate people — DeFi analysts, protocol engineers, researchers — who score frozen, pre-cutoff evidence packs against the anchored rubrics **without reading the paper's case narratives (§§2.4, 5)**. If you have already read the paper closely, you can still apply: you would be scheduled onto cases the paper does not narrate. Apply by opening a GitHub Issue titled `[Rater application]` with one paragraph on your background. Raters are credited in acknowledgments; per the program's independence rule, raters are not offered authorship stakes in outcomes they score.
- **The named reader (one needed, gate §8.6).** One protocol-literate person to read the paper and `methodology/METHODOLOGY.md` end-to-end, adversarially; comments and dispositions are logged publicly in `analyses/VERIFICATION-LOG.md`, and Phase 1 registration waits on this gate. Apply via an Issue titled `[Reader]`.

Phase 1 registration is **not** initiated by this release; it is declared only when the reader gate (§8.6) and rater requirement (§8.7) are satisfied, and everything freezes at that point.

## Repository map

```
README.md                      ← you are here
DISCLOSURE.md                  ← author financial & provenance disclosures
LICENSE                        ← MIT (code); paper and docs CC BY 4.0
CITATION.cff                   ← how to cite
methodology/
  METHODOLOGY.md               ← integrity rules R1–R5, data tiers, baselines B1–B6,
                                 failure conditions F1–F3, sensitivity rule
  rubrics-and-anchors.md       ← 0–4 anchored scales, segment definitions,
                                 U-durability operationalization table
instruments/
  BR-01/
    rater-pack.md              ← the blind-rater instrument (rater-facing)
    admin-protocol.md          ← pass criteria (frozen 2026-10-06) + run log
    R1-raw-sheet-2026-10-22.md ← run R1's completed scoring sheet and self-report, verbatim
reviews/
  IR-01-referee-report.md      ← first independent referee review (verbatim, with dispositions)
  P1–P8 reports               ← eight-audit external verification cycle (Oct 30, 2026), verbatim
  V1–V3 reports (Nov 5, 2026) ← delta-verification cycle on the Oct 30 revision: formal math,
                                 citations, and a hostile fallacy review — published verbatim,
                                 including the most adverse review this program has received,
                                 with same-day dispositions
  CROSS-EXAMINATION-2026-11-13.md ← the author's six-question cross-examination of the
                                 substance reviews, with the reviewers' corrected record
  R-2026-11-*.md               ← every later external review (Nov 7–16), filed verbatim, each
                                 headed with the build hash it reviewed and its addendum
analyses/
  README.md                    ← index of completed analyses + review status
templates/
  retrodiction-template.md     ← the required structure for any retrodiction
registry/
  README.md                    ← append-only forward-prediction registry rules
  entries/                     ← one file per registered prediction (empty until first call)
  b6-ledger.md                 ← append-only B6 selection ledger (empty at release)
  battery/                     ← random-sample battery: frozen frame, eligibility rules, draw script
  RELEASE-ARTIFACTS.md         ← empty-state hashes, frame hash, and the release-date deadlines
tools/
  rationality_ratio.py         ← cardinal-only calculator for R and P(adoption,t)
  test_rationality_ratio.py    ← 24-check test suite (domain guards, identities, CLI refusals)
  test_independent_implementation.py ← paper-equations-only reimplementation, 50,000-draw comparison
```

## The validation program at a glance

- **Completed preliminary analyses (calibration-grade, not Phase 1):** `analyses/T1`–`T4` — Terra (the §8.1 calibration case), SushiSwap (outcome-aware, confirmatory), the historical pre-B6 scoreboard, and EOS (an illustration, per review V3) — conducted under pre-committed cutoffs and frozen rubrics, revised under referee review IR-01 and the eight-audit cycle P1–P8 (`reviews/`).
- **Phase 1 (to be registered — not yet initiated):** the paper's three named retrodictions, the Solana 2020–21 counter-case, and the blind random-sample battery, scored by §8.7-blinded raters against baselines B1–B4 and the ensemble B6 (B5 is the diagnostic ablation) under the §8.9 comparison statistic. Numeric thresholds for all failure conditions, baselines, and the U-durability instrument are registered in `methodology/METHODOLOGY.md` §8 and freeze at Phase 1 registration. **Registration waits on the §8.6 named human reader and the §8.7 blinded raters.**
- **Phase 2 (forward registry):** timestamped, append-only predictions with explicit resolution criteria; scored publicly (Brier + calibration) win or lose. **Volume commitment:** ≥10 registered forecasts within 36 months of the first entry, or F2's non-evaluability is itself published.
- **Phase 1 scoring is blinded:** ≥2 protocol-literate raters blinded to the paper's case narratives score the retrodictions (METHODOLOGY §8.7); the author's scores are calibration-grade only. The paper-narrated cases are calibration-grade; discovery-grade weight sits with the Solana counter-case and the random-sample battery, both **inside F1**. An ensemble baseline (B6) approximates the portfolio-of-heuristics rival. **Compression on the blind battery withdraws the six-dimension claim** (METHODOLOGY §3, B5).
- **Failure conditions F1–F3** are pre-committed in `methodology/METHODOLOGY.md` and freeze at Phase 1 registration. If they fire, the framework is reported as failed. Post-hoc parameter rescue is prohibited.
- **Registered extension:** a random-sample retrodiction battery (10 protocols drawn blind from a 2019–2021 listing snapshot) to address survivorship bias. The frame is frozen at release: the CoinMarketCap snapshot of January 3, 2021, ranks 1–200, with 159 eligible entries under five registered exclusion rules. The draw is seeded by a Bitcoin block mined after release (`registry/battery/`; hashes in `registry/RELEASE-ARTIFACTS.md`).

## Requirements and running the checks

- **Software:** Python 3.7 or later, standard library only (no packages to install). Tested with Python 3.13.
- **Hardware and time:** any computer; both test suites together finish in about one second.
- **Run:** from the repository root, `python3 tools/test_rationality_ratio.py` (24 checks) and `python3 tools/test_independent_implementation.py` (6 checks). Each prints `ALL TESTS PASS` on success.
- **Battery draw:** `python3 registry/battery/draw.py <block_hash>` reproduces the random-sample draw from the seed block's hash (see `registry/battery/SAMPLING-FRAME.md`). The script refuses to run if `frame.csv` has been altered.
- **Randomness:** none outside the draw, which is fully determined by its seed; the independent-implementation test uses a fixed seed.

## How to cite

Meneses Falconi, F. (2026). *Protocol Evolution Dynamics: A Multi-Dimensional Framework for Analyzing Cryptocurrency Protocol Adoption* (Working paper v2.3; repository v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.24798915

Machine-readable metadata is in `CITATION.cff`; GitHub's "Cite this repository" button uses it.

## Licenses

Code (`tools/`, `registry/battery/draw.py`) is licensed MIT (`LICENSE`). The paper and all prose documentation (methodology, rubrics, analyses, instruments, registry documents) are licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/). The review reports in `reviews/` are filed verbatim as records.

## Reproducing results

Load-bearing quantitative claims cite Tier 1–2 sources (on-chain data, independent aggregators) with publication dates; access dates and source-status classifications are tracked in `analyses/VERIFICATION-LOG.md`; other evidence is explicitly tier-classified and caveated, and unresolved source items are logged. To audit: open the analysis, follow its sources, recompute. Disagreement with a score is a disagreement with a cited source or a stated assumption — both are visible by design.

## Integrity history

This project maintains a public incident log (see the paper, §5.5 and §7): earlier drafts contained AI-assisted data errors, which are reported rather than silently corrected, and each produced a binding integrity rule. Errors found in this repository will be handled the same way: corrected forward, never rewritten backward.
