<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Master review, model family A. Build reviewed: repo zip f53fe3ba…f395. Result: no findings. Dispositions: Addendum 16.

---

**PHASE 0 — Intake**

Files received (outer archive `/workspace/attachments/PED_Final_Pack_v2.3_v1.0rc.zip`, 953374 bytes):

- `00_Author_Read_Cover_v3.pdf` (38554 bytes)
- `01_PED_Main_Paper_v2.3_read.pdf` (163055 bytes)
- `02_PED_Evaluation_Kill_Tests.pdf` (306049 bytes)
- `03_PED_Repository_Compilation_v1.0rc.pdf` (415415 bytes)
- `ped-repo-v1.0-rc.zip` (185529 bytes)
- `MANIFEST.txt` (1036 bytes)

SHA-256 of outer archive (computed): `07450b03181a6b03809d1dca7f480127cb2b7fa57866402257ac1fc694a127f8`

Inner freeze hash claimed in `MANIFEST.txt`: `f53fe3ba3555fde016b067ead1276e817f41e3b6ffdb003028837b4e61a5f395`. Computed on extracted `ped-repo-v1.0-rc.zip`: identical match.

All other SHA-256 values listed in `MANIFEST.txt` match independent computation on the extracted files. Inner repository contains 33 files (full list and per-file SHA-256 computed and recorded; empty `.gitkeep` hashes to the empty-file value). All files readable; no corruption. PDFs text-extractable via `pdftotext`. Tests in `tools/` execute cleanly.

**PHASE 1 — Integrity (does it agree with itself?)**

Proposition graph nodes checked across paper §3.7, `tools/rationality_ratio.py`, `methodology/METHODOLOGY.md`, `analyses/`, cover, and compilation. Key identities:

- \( P(\text{adoption}, t) = 1 / (1 + e^{-Z(t)}) \)
- \( Z(t) = (1/V) \cdot [(\Delta c + U) \cdot g(N) - F_s - (C_i/\tau) \cdot e^{-t/\tau}] \)
- \( g(N) = (N/N_{\text{crit}})^\gamma / (1 + (N/N_{\text{crit}})^\gamma) \)
- \( R = (\Delta c + U) / (F_s + C_i/\tau) \)
- Exact correspondence: \( Z(0) > 0 \iff R > 1/g(N) \) (for \( N > 0 \), domain \( V > 0 \), etc.)

All locations agree on values, strictness, domain restrictions (\( V > 0 \), \( \gamma > 0 \), \( \tau > 0 \), \( N \ge 0 \), \( N_{\text{crit}} > 0 \), \( t \ge 0 \), \( F_s + C_i/\tau > 0 \), \( \Delta c + U \ge 0 \)), and the integral of the amortization flow equaling \( C_i \). Code implements exactly the documented form and refuses domain violations / rubric-score patterns. Both test suites (`test_rationality_ratio.py`, `test_independent_implementation.py`) pass with reported outputs (including 20k/50k random draws confirming the equivalence, \( g(N_{\text{crit}}) = 1/2 \), cost-flow integral, etc.). Cross-references resolve. Timeline of dated commitments (Oct–Nov 2026 freezes, IR-01, V1–V3, Addenda) is internally consistent with the recorded revisions (e.g., prior \( R < 1 \) claim corrected; EOS reclassified as illustration; Terra calibration disclosed). No pair of locations disagreed on value, direction, strictness, scope, or consequence.

Findings table (Phase 1):

| Severity | Classification | Finding (with verbatim evidence) |
|----------|----------------|----------------------------------|
| — | — | no findings |

**PHASE 2 — Substance (is it good research?)**

**(A) Formal theorist**

Summary of claim (own words): A six-dimensional logistic adoption model with bounded network gate \( g(N) \) and amortized one-time costs, plus a Rationality Ratio summarizing the classical switching condition extended by non-efficiency utility \( U \), offered as a theoretically coherent structure whose identification and incremental content relative to network-effects/standards/tokenomics literatures are to be settled by a registered empirical program rather than by the model’s construction.

Major concerns:
- Dimensions are presented as separately estimable and jointly exhaustive (paper §3 table and surrounding text: “chosen to be separately estimable from public data, jointly exhaustive of the mechanisms documented in the literatures above”). The formal apparatus collapses them into a single additive \( Z(t) \) with a multiplicative gate; whether \( \Delta c \), \( U \), \( F_s \), etc., are observationally distinct once the gate and amortization are present is not demonstrated beyond the claim that cases were “selected to exhibit” overriding. DISCLOSED LIMITATION (paper repeatedly states no completed empirical validation; §3.8 and methodology defer identification to the program).
- Incremental content relative to Farrell–Saloner, Klemperer, Luther, Cong et al. is largely the explicit \( U \) durability classification and the crypto-specific operationalization. Rejection of simpler alternatives is justified mainly by the (still-open) ablation results. PREFERENCE (a tighter formal identification argument or comparative statics would have been stronger).

Minor: Domain restrictions and the exact \( Z(0) \leftrightarrow R \) mapping are clean. Recommendation: minor. Decisive reason: the structure is internally coherent and the incremental claims are framed as propositions rather than results.

**(B) Domain practitioner**

Summary of claim: Existing single-factor crypto analyses miss joint configurations (especially durable vs. mercenary \( U \)); the four retrospective cases plus kill tests show the framework can surface those configurations from public data under stated cutoffs.

Major concerns:
- Cases remain retrospective and known-outcome (paper §1.3, §5, analyses README: “structured illustrations conducted with outcomes known, not tests”; T1–T4 explicitly graded preliminary or reclassified). Terra is the calibration case and “can never ‘pass’ them again” (cover, methodology). DISCLOSED LIMITATION.
- Known embarrassing cases (e.g., pure technical-superiority failures that nonetheless retained durable non-mercenary bases, or pure narrative collapses without subsidy) are not confronted beyond the registered Solana counter-case and random battery still to be scored. PREFERENCE (more pre-registered hostile cases would tighten).

Minor: Data-source hierarchy and quality-filtering rules are domain-appropriate. Recommendation: major. Decisive reason: the empirical narratives are accurate as far as they go but do not yet carry the evidentiary weight the distinctive \( U \) claim requires.

**(C) Methodologist**

Summary of claim: A pre-committed, publicly registrable validation program with explicit F1–F3 failure conditions, blinded multi-rater scoring, baselines including an ensemble, directional ordinal analogs, and forced public status declarations under silence or delay.

Major concerns:
- Epistemic status is accurately stated as non-validated (abstract, §1.3, methodology header: “Status: to be frozen at Phase 1 registration — not yet frozen”). The program can in principle kill the core claim (discovery-grade Solana + random battery inside F1; ordinal analogs so cardinal path is not required). DISCLOSED LIMITATION (not yet executed).
- Pre-commitments do real work (cutoffs, blinded raters, B6, silence rules, 20 % overdue → FAILED). Claimed/deferred division holds. PREFERENCE (still more residual rater discretion on ordinal anchors than a pure mechanical score would have).

Minor: Integrity rules R1–R4 are binding and match the code guards. Recommendation: accept (with the registered program). Decisive reason: the epistemic status is honest and the failure conditions are capable of producing adverse declarations without author initiative.

Referees disagree on the weight still carried by the retrospective illustrations versus the unexecuted program.

Findings table (Phase 2):

| Severity | Classification | Finding (with verbatim evidence) |
|----------|----------------|----------------------------------|
| Major | DISCLOSED LIMITATION | No completed empirical validation is claimed or present. “the paper reports no completed empirical validation and claims none” (abstract); “It defers every validation claim to the registered program” (compilation README). |
| Major | DISCLOSED LIMITATION | Retrospective cases are not tests. “Four retrospective case analyses … are conducted at a deliberately directional resolution … not tests” (abstract); analyses README: “structured illustrations conducted with outcomes known, not tests”. |
| Minor | PREFERENCE | Stronger formal identification or comparative-static separation of dimensions would reduce reliance on the still-open ablation battery. Paper §3: dimensions “individually capable of overriding the others — a property Section 5’s cases are selected to exhibit.” |

**PHASE 3 — Red team (can it be gamed?)**

Under the assumption that the package was written to appear maximally falsifiable while remaining unfalsifiable:

- Vacuous satisfiability: F1 requires strict outperformance of B1–B4 and B6 on the full set (including discovery-grade Solana + random battery); ordinal analogs exist so the cardinal path is not required. Not vacuous.
- Escape paths under literal reading: “—” cells are uninformative only when the required input is undefined and count as 0 (methodology uninformative-cell rule). Ties broken by Brier where available. Not free escapes.
- Residual discretion: rater application of ordinal anchors and segment weights. Mitigated by ≥2 blinded raters, author’s scores calibration-only, sensitivity sweep feeding F3. Outcome-swing exists but is constrained.
- Measurement choice: data-source hierarchy and quality-filtering rules are pre-stated; load-bearing figures require Tier 1/2 with cross-check.
- Selection/survivorship: historical set is declared non-discovery; discovery-grade battery is random-sample with frozen frame and public randomness. EOS reclassified as illustration.
- Social layer: Phase 1 registration waits on named human reader + ≥2 blinded raters. If they never materialize, “if the reader and raters do not exist within 12 months of release, the program publicly declares Phase 1 non-initiated, with the same prominence as a failure” (compilation, methodology §8.13).
- Silence attack: first forward-registry entry due within 6 months of Phase 1 registration, else F2 non-evaluability publishes immediately; >20 % overdue unresolved forecasts → F2 FAILED. Empty-registry hashes and sampling-frame artifacts publish at release.

Rules that resisted attacks: the forced public non-initiated / FAILED statuses under non-action, the discovery-grade requirement inside F1, and the uninformative-cell scoring. These impose graduated adverse accountability consequences (program status published as adverse), not escapes from adverse results.

Verdict: as written, can a determined author avoid every adverse outcome forever (distinguishing adverse empirical results from adverse accountability statuses)? No. Decisive reason: silence or failure to recruit within the stated 12-month / 6-month windows forces public adverse accountability statuses (Phase 1 non-initiated or F2 non-evaluable/FAILED) without further author initiative.

Findings table (Phase 3):

| Severity | Classification | Finding (with verbatim evidence) |
|----------|----------------|----------------------------------|
| — | Survival | Forced adverse status on silence: “if the reader and raters do not exist within 12 months of release, the program publicly declares Phase 1 non-initiated, with the same prominence as a failure” (compilation README; methodology §8.13). |
| Minor | Residual discretion | Ordinal rater scoring remains a point of discretion, though blinded, dual, and sensitivity-tested. Methodology §8.7: “Phase 1 scoring is performed by at least two protocol-literate raters blinded to the paper’s §2.4 and §5 narratives”. |

**PHASE 4 — Reception (how does it land?)**

Ninety-second read (title, abstract, opening, repository front page):

Three most likely misreadings:
1. Over-claim that the framework has already been empirically validated by the Terra/Uniswap/etc. cases. Invited by the presence of detailed case write-ups and “kill tests” PDF even though abstract states “reports no completed empirical validation and claims none” and analyses are labeled illustrations.
2. Under-claim that the work is purely formal with no empirical content. Invited by the heavy emphasis on “defers every validation claim,” which can obscure that the registered program is fully specified and the retrospective illustrations are public and sourced.
3. Over-claim of uniqueness relative to existing network-effects and tokenomics models. Invited by the “gap” language in §2.5 despite the explicit citations and the statement that components already exist.

Abstract-level claims are funded by the body (no completed validation is claimed; the distinctive \( U \) claim is advanced as a proposition; the program is specified).

Five strongest public attacks (in the voices they would arrive in), with package rebuttals or neutralizing artifacts:

1. Credentialed dismissal: “Yet another multi-factor crypto adoption framework that restates Farrell–Saloner with extra Greek letters and no identification.” Package: §2 cites the literatures and claims only integrative operationalization + registered test; methodology freezes the exact form. Neutralizer already present: the exact equation and test suite.
2. Practitioner takedown: “The Terra ‘mercenary’ call is hindsight; any analyst who watched Anchor’s reserve bleed could have said the same.” Package: T1 and kill-tests PDF use only pre-March-2022 public data under frozen criteria; IR-01 review accepted and narrowed the margin. Neutralizer: the pre-event evidence table in T1.
3. Methodological skeptic: “Ordinal rubrics + author-chosen cases + open registration gate = ceremonial pre-commitment.” Package: discovery-grade random battery + Solana inside F1; blinded dual raters; silence → public non-initiated. Neutralizer: methodology §8.7–8.13 and the 12-month rule.
4. Incentives cynic: “Independent researcher with a trading disclosure can still talk his book; the ‘forward registry’ is theater until someone else scores it.” Package: DISCLOSURE.md, append-only timestamped registry, blinded raters, calibration-only author scores. Neutralizer: the independence rule and calibration-grade labeling.
5. Unfair-but-sticky one-liner: “The courtroom that guarantees acquittal.” (from V3). Package already published the V3 verdict and the subsequent hardening (cover, CROSS-EXAMINATION, methodology changes). Neutralizer: the published adverse review plus the closed silence paths.

Likeliest desk-reject reason: “No completed empirical results; the contribution is a proposal plus a to-be-executed program.” Cheapest fix: none required for internal consistency; an executed Phase 1 registration with named raters would convert the status.

Trust audit (skeptical stranger must take on author’s word, ranked by load):
1. That the retrospective case narratives accurately reflect the pre-cutoff public record (high; mitigated by sourced tables and VERIFICATION-LOG independent corroborations).
2. That future blinded raters will be genuinely outcome-naïve and independent (medium; protocol is public, but recruitment is author’s).
3. That no material adverse result was silently dropped before freeze (low; full review archive and verification log are in the repository).
Unconvertible residue: the author’s private knowledge of outcomes while writing the calibration-grade cases, and the future behavior of recruited raters.

Findings table (Phase 4):

| Severity | Classification | Finding (with verbatim evidence) |
|----------|----------------|----------------------------------|
| Major | PREFERENCE | Abstract-level caution is strong, but the volume of case detail still invites the “already validated” misreading. Abstract: “reports no completed empirical validation and claims none”; cover: “The paper now makes a smaller claim”. |
| Minor | DISCLOSED LIMITATION | Single-author, self-reviewed pipeline until external reader/raters appear. Paper §7: “Readers should still weigh the single-author, self-reviewed pipeline”. |

**PHASE 5 — Self-cross-examination**

(i) Every ERROR claimed anywhere above: none.

(ii) Single strongest sentence-level claim believed false: none. (All checked formal claims, hashes, and test outputs match; empirical claims are explicitly scoped as illustrations or propositions.)

(iii) Most damaging Phase 3 finding: residual ordinal rater discretion. Minimal change: publish a fully mechanical scoring script for the ordinal analogs that raters only verify. Verdict would not flip (already constrained). Most damaging Phase 4 finding: invitation to over-read the cases as validation. Minimal change: move the detailed case PDFs behind a clearer “illustrations only” banner on the repository front page. Verdict would not flip.

(iv) One published research program with stricter pre-registered failure conditions: I cannot name one that is stricter on the combination of forced public adverse status under non-recruitment, discovery-grade random battery inside the primary failure condition, and ordinal + cardinal kill paths. (Many clinical-trial or replication programs have stricter outcome blinding, but not this exact combination of accountability-on-silence rules.)

(v) Recommendations that are preferences: tighter formal identification arguments; more pre-registered hostile historical cases before the random battery; fully mechanical ordinal scoring. These are design preferences, not repairs of something broken. The computational core, integrity rules, and forced-status machinery are not broken.

**Closing verdict (four independent judgments)**

- Internally consistent: yes. Strongest evidence: every stated equation, domain restriction, and cross-document claim agrees, and the MANIFEST hashes match independent computation.
- Computationally reproducible: yes. Strongest evidence: both included test suites pass with the exact outputs claimed (equivalence over random draws, boundary values, refusal behavior).
- Substantively sound as proposed theory with a registered test program: yes (as a proposal). Strongest evidence: the epistemic status is accurately limited to “no completed empirical validation,” the failure conditions can produce adverse declarations, and the formal core is coherent.
- Releasable as it stands: yes. Strongest evidence: the package already contains the adverse reviews, the hardening record, the forced-status rules, and the open test suite; remaining gaps are disclosed limitations of an unexecuted program rather than hidden defects.