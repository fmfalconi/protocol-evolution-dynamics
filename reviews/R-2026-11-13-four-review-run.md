<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Cold-reader four-review run: multilateral integrity, three referees, red team, reception. Build reviewed: repo zip 3ad72dc8…be45. Dispositions: VERIFICATION-LOG Addendum 15 and CROSS-EXAMINATION-2026-11-13.md.

---

You are an independent reviewer. You have been handed a research package you have never seen before, by someone who will not tell you anything about it, its history, or what others have found in it. You have no information about what has or has not been checked. Assume nothing has been.
The package may contain a theoretical paper, methodology documents, empirical analyses, data commitments, software, tests, logs, and supporting records. Your mandate is the deepest multilateral integrity analysis you are capable of. “Multilateral” means: you do not review the documents one at a time — you review every commitment against every other place that commitment appears.
Step 0 — Intake (report this first, before any analysis):
List every file you received, byte sizes, and the SHA-256 of every archive and of every file inside any archive, computed by you. If any file is unreadable or any archive is corrupted, stop and say so. If the package contains its own manifest or integrity claims, verify them against your own computation and report any mismatch. Do not proceed on files you could not open.
Step 1 — Build the proposition graph:
Read everything. Then identify every binding proposition in the package — every statement that commits to something: a mathematical definition or identity; a numeric value, threshold, inequality, default, or deadline; a date; a procedure or decision rule; a classification or status label; an empirical figure; a claim about what some other part of the package says or does. Each proposition becomes a node. For each node, list every location in the package (file and passage) that states, restates, implements, summarizes, or depends on it. A proposition stated in only one place is a node with one location; note it but it cannot conflict. The work is in the nodes with two or more locations: for each, check every pair of locations for agreement — in value, in direction, in strictness (> vs ≥, “at least” vs “more than”), in scope, in conditions, and in consequence. A statement can be correct in isolation and contradictory in combination; that combination is exactly what you are hunting.
Step 2 — Independent reconstruction (do not trust, rebuild):
Mathematics: re-derive every stated equation, identity, limiting case, boundary value, sign claim, and domain restriction yourself, from the package’s own definitions. Check dimensional consistency of every composite expression. If code implements the mathematics, determine from the code alone what it computes, and compare that with what the documents say it computes.
Software: run any included tests and report their actual output. Read the code for behavior the documentation does not state (silent defaults, guards, exclusions) and for documented behavior the code does not implement.
Procedures and decision rules: for every rule of the form “if X then Y” (evaluation rules, failure conditions, scoring procedures, eligibility criteria, deadlines), reconstruct the complete decision tree and probe it with hypothetical scenarios, especially edge cases where two rules could both apply — does the package determine a unique outcome, or can two of its own rules disagree about the same scenario? Can any committed consequence be silently evaded, deferred, or double-counted under a literal reading?
Empirics: for every factual claim (dates, amounts, percentages, event descriptions), check that every appearance in the package uses the same value, the same denominator, the same measurement window, and the same source — a percentage can be numerically identical while measuring two different things. Build a canonical fact sheet per empirical subject and compare every appearance against it. Where sources are cited with dates, check the stated chronology is possible (nothing classified as known-before-a-date resting on something published after it).
Chronology: assemble a single timeline of every dated commitment, decision, version, and record in the package, and look for impossible sequences — anything described as committed in advance that the package’s own records date afterward, or any document that implements a rule before the package says that rule existed.
Internal citations: for every cross-reference (“see section X”, “per file Y”), verify the target exists and actually says what the citing passage claims it says. Semantic mismatch counts even when the reference resolves.
Step 3 — Report. One table, most severe first:
| # | Severity | Node (the proposition) | Locations | Verbatim passage A | Verbatim passage B | Why they conflict |
Severities: S1 — substantive conflict (different value, rule, date, outcome, or a mathematical/computational error); S2 — same commitment at different strength or precision, such that one reading is weaker; S3 — cosmetic (report only a count). Every S1/S2 row must quote both passages verbatim with file names; a finding without verbatim evidence will be discarded. Computational findings must include the exact reproduction steps. Separately, after the table, you may list recommendations — things you would do differently — clearly labeled as preferences, not defects; do not mix the two.
Step 4 — Verdict, in exactly three separated judgments:
Internal consistency: do the documents agree with one another? 2. Computational reproducibility: does the included software demonstrably do what the documents say, on your own execution? 3. Evidential support: do you see any claim asserted as established that the package’s own contents do not establish? Judge each independently; passing one does not imply another. State each verdict plainly, with the single strongest piece of evidence for it. If a class of checks turned up nothing, say “no findings” explicitly — an empty result is informative and padding is not. You are not asked to be kind, and you are not asked to find a predetermined number of problems. You are asked to be exhaustive and demonstrable.Show more9:44 PMGrokThought for 1m 44sStep 0 — IntakeOuter archive: /workspace/attachments/PED_Final_Pack_v2.3_v1.0rc.zip
SHA-256: 8f3f291dbf7da483dfa91d2365bdb284413f8a1b3389d550fb6bab5915e206ff
Size: 930343 bytes (listed contents total 1085399 bytes uncompressed).Files inside outer archive (all readable; hashes match MANIFEST.txt claims exactly):







































FileSize (bytes)SHA-25600_Author_Read_Cover_v3.pdf38554113570c61398e9445ecc1afc2f0f85b57e1024c41ac6a2037f2ffee6377acb0b01_PED_Main_Paper_v2.3_read.pdf161950c6e843e17590d125a16cfa389912f1d54671b3b838607ab23df49bb6da23016402_PED_Evaluation_Kill_Tests.pdf306049e2c7ac47abfa5c72ad7c7ad7b2e19c16efd1019bedeeb7480696814a57ed21bc03_PED_Repository_Compilation_v1.0rc.pdf397061f2c9d9db821a053aa91013f0c220adfaeac2c49b892059fb8f3e3b5b3d9b00f0ped-repo-v1.0-rc.zip1807493ad72dc8ff1d2b41cecc3b86bc7c101b6d4b2febab50ffd55a67650767ffbe45MANIFEST.txt10363e09ce3bc3c472bc18fe4dee76899fb9ae685c929d3535f0434804dbb736b4adInner archive ped-repo-v1.0-rc.zip (SHA-256 matches MANIFEST “THE FREEZE HASH”) extracted cleanly. All contained files readable (markdown, Python, CFF, LICENSE, .gitkeep). Representative hashes (full set computed and consistent with extraction):
methodology/METHODOLOGY.md: (size 22945)
tools/rationality_ratio.py: (size 9775)
tools/test_rationality_ratio.py: (size 3405)
tools/test_independent_implementation.py: (size 5747)
analyses/VERIFICATION-LOG.md: (size 36242)
Plus reviews/, analyses/T1–T4, instruments/, templates/, etc. (complete list obtained via find).
MANIFEST claims verified against recomputed SHA-256; no mismatches. No unreadable or corrupted files. Pack self-describes as frozen 7 November 2026 (author-read pack cover dated 5 November 2026).Step 1–2 — Proposition graph, reconstruction, and checksCore binding propositions extracted and cross-located (paper §3.7, methodology header + §8, rationality_ratio.py docstring/implementation, tests, VERIFICATION-LOG Addenda, cover, compilation PDF):
Model form: $Z(t) = (1/V) \cdot [(\Delta c + U) \cdot g(N) - F_s - (C_i/\tau) e^{-t/\tau}]$, $g(N) = (N/N_{\rm crit})^\gamma / (1 + (N/N_{\rm crit})^\gamma)$, $P = 1/(1+e^{-Z})$, $R = (\Delta c + U)/(F_s + C_i/\tau)$.
Exact correspondence: $Z(0) > 0 \iff R > 1/g(N)$ (N > 0); saturation limit reduces to $R > 1 \iff Z(0) > 0$.
Domain: V > 0, γ > 0, τ > 0, N ≥ 0 with N_crit > 0, t ≥ 0, F_s + C_i/τ > 0, Δc + U ≥ 0 (A6).
Cost integral: ∫_0^∞ (C_i/τ) e^{-t/τ} dt = C_i.
g(0) = 0, g(N_crit) = 1/2 exactly (any γ > 0), g ∈ [0,1).
Falsification: probabilistic via P ≤ 0.2; (i) uses Z-sign at registered evaluation time (R < 1 only at launch + saturated gate); ordinal analogs exist.
Integrity rules R1–R5, baselines B1–B6, failure conditions F1–F3 (with Stage 1/2, volume/horizon, κ, B6 audit), Phase 1 registration waits on reader gate + blinded raters; methodology content freezes at Phase 1 registration (pack itself frozen for this review).
Tests claimed 15/15 and 6/6.
All multi-location pairs agree in value, direction, strictness, scope, and consequence. Code implements exactly the stated equations and guards. Independent re-derivation of Z/R correspondence, g limits, and cost integral matches. Chronology of fixes (V1 defects including the prior R<1 equivalence error, now corrected to Z-sign + exact finite-N form) is consistent across cover, paper, methodology, VERIFICATION-LOG, and compilation. No impossible sequences; cross-references resolve to matching content.Step 3 — ReportNo S1 or S2 findings. All checked multi-location propositions agree; mathematical identities, domain restrictions, code behavior, and test claims hold under independent reconstruction and execution.






















#SeverityNode (the proposition)LocationsVerbatim passage AVerbatim passage BWhy they conflict(none)—————No substantive or strength/precision conflicts identifiedS3 (cosmetic only): date phrasing differs slightly between cover (“November 5, 2026”) and MANIFEST (“Frozen November 7, 2026”); compilation and VERIFICATION-LOG place final freeze actions on 7 November. Count: 1. No impact on commitments.Step 4 — Verdict
Internal consistency: Pass. Documents agree on the corrected model form, exact Z(0) ↔ R correspondence, domain restrictions, falsification rule (Z-sign primary after amortization), Phase-1 freeze timing, and test claims. Strongest evidence: paper §3.7 verbatim equation and “Z(0) > 0 if and only if R > 1/g(N)” match methodology header, rationality_ratio.py docstring/implementation, and VERIFICATION-LOG Addenda 5/14.
Computational reproducibility: Pass. Included software does what the documents say. Strongest evidence: python3 test_rationality_ratio.py → ALL TESTS PASS (15/15, including 20k-draw Z(0)>0 ⇔ R>1/g(N), cost integral, domain refusals, CLI guards); python3 test_independent_implementation.py → ALL TESTS PASS (6/6, 50k-draw match to paper transcription, worst rel diff 4.014e-13). Docstring example values reproduced.
Evidential support: No findings of claims asserted as established that the package’s own contents do not establish. The package repeatedly states it reports no completed empirical validation, that case analyses are directional/hypothesis-generating/calibration-grade, that Terra is a calibration case for thresholds, and that Phase 1 (blinded scoring, random battery, Solana counter-case) remains to be registered. Strongest evidence: paper abstract and §1.3 non-claims, methodology status line, and cover summary of the rebuilt (losable) program.
YouYou are not a proofreader. Assume the package you have been handed is internally consistent and that its code runs — others have checked that. Your mandate is the substance: is this good research?
Step 0 — Intake: list every file received and compute the SHA-256 of every archive yourself. Verify any internal manifest against your own computation. Report mismatches and stop on unreadable files.
You will write three independent referee reports, as if this package had been submitted to a selective peer-reviewed venue, each from a different expert who has never seen it before:
Referee A — the economist. Judge the theoretical model as economics: Is the formal structure well-motivated or decorative? Are its components genuinely distinct, or do any two measure the same thing under different names? Is anything identifiable in principle from observable data, and are the identification claims honest? Does the model add predictive or explanatory content beyond the prior literature it cites, or is it a re-labeling? Is the treatment of uncertainty, time, and heterogeneity defensible? Where the paper makes modeling choices, were better-established alternatives available, and does the paper justify not using them?
Referee B — the domain practitioner. Judge the empirical material as someone who knows this industry’s actual history and data: Are the case narratives accurate and complete, or selectively told? Is any case doing more evidentiary work than its evidence can bear? What known cases or events would embarrass the framework, and does the package confront or avoid them? Are the data sources the ones a practitioner would trust, and are their known limitations acknowledged? Would the measurement procedures survive contact with real data?
Referee C — the methodologist / philosopher of science. Judge the research design: Is the claimed epistemic status of every result accurate — is anything presented with more confidence than its method can deliver? Is the validation program genuinely capable of killing the theory, or only of wounding it? Are the pre-commitments doing real work, or ceremonial? Does the division between what is claimed and what is deferred hold up under a careful reading? Is the treatment of the author’s own prior beliefs and incentives adequate?
Each referee writes: (1) a summary of what the work claims, in their own words — if they cannot state it crisply, that is itself a finding; (2) major concerns, each with the verbatim passage that triggers it; (3) minor concerns; (4) questions they would require the author to answer; (5) a recommendation: reject / major revision / minor revision / accept, with the single decisive reason. Referees must disagree with each other where their disciplines genuinely would. No concern without a quoted passage. Do not comment on typos, formatting, or internal cross-file consistency — out of scope.
End with a meta-report: where the three referees converge (those are the real problems), where they conflict, and the one change that would most raise the work’s credibility to all three.Show more9:50 PMGrokStep 0 — Intake (reconfirmed)Outer archive SHA-256: 8f3f291dbf7da483dfa91d2365bdb284413f8a1b3389d550fb6bab5915e206ff.
All listed files match the internal MANIFEST.txt hashes exactly (including the freeze hash of ped-repo-v1.0-rc.zip: 3ad72dc8ff1d2b41cecc3b86bc7c101b6d4b2febab50ffd55a67650767ffbe45). No unreadable files. Proceeding to substance.Referee A — The Economist(1) Summary of claims
The work proposes a six-dimension logistic adoption model for cryptocurrency protocols. Adoption pressure is $P(t) = 1/(1+e^{-Z(t)})$ with
$Z(t) = \frac{1}{V}\Bigl[(\Delta c + U)\cdot g(N) - F_s - \frac{C_i}{\tau}e^{-t/\tau}\Bigr],\quad g(N)=\frac{(N/N_{\rm crit})^\gamma}{1+(N/N_{\rm crit})^\gamma}.$
$R = (\Delta c+U)/(F_s+C_i/\tau)$ is offered as a static shorthand whose exact relation to launch-time $Z(0)>0$ is $R>1/g(N)$. Non-efficiency utility $U$ is elevated to a first-class, estimable driver. The contribution is theoretical and methodological; no empirical validation is claimed.(2) Major concerns
Decorative structure and weak identification. The functional form is a standard random-utility logistic with an ad-hoc saturating gate. Most parameters ($N_{\rm crit}$, $\gamma$, segment-specific $U$, $V$) are weakly identified from observable adoption data. The paper acknowledges some of this but still presents the six dimensions as distinct and jointly informative.“Ncrit is weakly identified from adoption data alone and must be given a…” (Paper §3.7)
“category-specific γ and Ncrit are currently judgments, not estimates.” (Paper §7)
Components not genuinely distinct. $F_s$ and parts of $C_i$ both capture resistance to switching; $U$ and $V$ both absorb residual behavioral factors. The multiplicative gate makes $\Delta c$ and $U$ observationally hard to separate from network position. Assumption A7 (benefits gated, costs not) is convenient rather than derived.“(A7) asymmetric gating — network effects scale benefits only, while $F_s$ and $C_i$ sit outside the gate, though Sections 3.2–3.3 describe network-dependent components of both” (Paper §3.7)
Uncertainty and time treatment are under-motivated. $V$ is pure noise scaling (McFadden-style); the paper correctly notes this is not an option-value channel (Dixit–Pindyck). The exponential amortization is calendar-time, yet the text itself says tooling maturation is adoption-driven. Better-established alternatives (hazard models, option-value thresholds, endogenous network dynamics) are cited but not seriously compared.“A true option-value mechanism — uncertainty raising the threshold an irreversible commitment must clear (Dixit & Pindyck, 1994) — would shift the adoption boundary itself, which this specification’s V-invariant boundary does not do” (Paper §3.7)
“(A4) exponential amortization of $C_i$ in calendar time — though Section 3.2’s own mechanism, tooling maturation, is adoption-driven rather than purely calendar-driven” (Paper §3.7)
(3) Minor concerns
The Rationality Ratio is a useful shorthand but is not the classical switching condition of Farrell–Saloner or Klemperer once the gate and amortization are present. The claim that the model “restates” those conditions is therefore overstated.(4) Questions for the author
What observable moment would reject the asymmetric-gating assumption A7 in favor of a fully multiplicative or fully additive specification?
Why is a static map with exogenous $N$ preferred to a minimal feedback closure $N' = f(P,N)$ when the paper itself invokes tipping-point phenomenology?
Can any of $U$, $V$, or $\gamma$ be identified separately from $N_{\rm crit}$ in a dataset a cryptocurrency researcher could actually assemble?
(5) Recommendation
Major revision. The formal structure is a re-labeling of existing adoption and switching ideas with insufficient justification for its distinctive modeling choices and insufficient honesty about identification limits. The decisive reason is that the six-dimension decomposition does not currently deliver identifiable, predictive content beyond the prior literature it cites.Referee B — The Domain Practitioner(1) Summary of claims
PED supplies a six-dimension framework (efficiency gains $\Delta c$, non-efficiency utility $U$, implementation cost $C_i$, switching friction $F_s$, network position via $g(N)$, uncertainty $V$) that is supposed to make prominent crypto adoption outcomes jointly interpretable. Four retrospective cases (Ethereum L1, Terra/Luna, Uniswap V2→V3, 2023–25 L2 competition) are scored directionally on ordinal rubrics; a validation program of pre-registered retrodictions and forward forecasts is specified.(2) Major concerns
Cases selectively told and doing more work than the evidence supports. Terra is treated as the calibration case for “mercenary” thresholds after the fact; the SushiSwap narrative was rewritten once Zhao et al. (2024) showed no significant deposit displacement. EOS is demoted to “illustration” after a compression signal appeared. The package does not confront well-known counter-examples (e.g., sustained adoption of high-fee, low-throughput chains with strong narrative, or rapid death of well-capitalized, low-friction forks).“the numeric thresholds in the repository methodology were adopted with Terra’s published observables in hand, so Terra is the calibration case for those thresholds and cannot test them” (Paper §3.5)
“the Zhao study turned out to find no significant deposit displacement at all, so the SushiSwap framing was rewritten” (Cover)
“EOS reclassified as illustration; compression on the blind battery withdraws the six-dimension claim” (Cover)
Measurement procedures would not survive contact with real data. Quality-filtering rule R4 (≥5 transactions and ≥$100) is arbitrary; sybil and wash-trading inflation is acknowledged but not operationalized in the cases. Aggregator divergences of 10–25 % are merely “flagged.” Ordinal rubrics remain the default, yet the cardinal tool exists and will be misused.“Default operationalization: an address-month counts as active at ≥5 transactions and ≥$100 of economic weight” (Methodology R4)
“PED’s 0-4 anchored rubric scores are ORDINAL. Addition, subtraction, and division are not defined on ordinal data… Plugging rubric scores into these formulas produces numbers that look precise and mean nothing.” (rationality_ratio.py header)
Data sources are the ones practitioners use, but limitations are under-weighted. DefiLlama, L2Beat, etc., are correctly tiered, yet load-bearing claims in the cases still rest on secondary write-ups whose primary links are noted as dead or non-reproducible.
(3) Minor concerns
The L2 case correctly notes Base’s lack of a token, but underplays distribution advantages (Coinbase) that any practitioner would treat as first-order, not residual $U$ or $F_s$.(4) Questions for the author
What pre-2022 public data, scored blind under the frozen rubrics, would have classified Anchor/UST as mercenary at a strength that would have predicted the May 2022 collapse rather than merely being consistent with it after the fact?
How does the framework score the sustained success of Ethereum through the 2021 fee crisis, or the rapid failure of well-funded low-friction forks, without post-hoc adjustment of $U$ or $N_{\rm crit}$?
Would two independent protocol-literate raters, given only pre-cutoff on-chain extracts and the rubric anchors, converge on the same directional call for SushiSwap or Solana?
(5) Recommendation
Major revision. The empirical material is selective and the measurement procedures are not yet robust enough for the evidentiary weight the cases are asked to carry. The decisive reason is that the framework has not yet been shown to survive contact with the actual, messy history and data of the industry it claims to organize.Referee C — The Methodologist / Philosopher of Science(1) Summary of claims
The paper offers a testable adoption framework whose distinctive claim (first-class status of non-efficiency utility) is advanced as a proposition, not a result. It specifies a two-stage validation program (calibration-grade paper-narrated cases, then discovery-grade random battery + Solana counter-case) with explicit failure conditions F1–F3, pre-committed cutoffs, blinded raters, and a forward registry. Epistemic status is repeatedly restricted: no completed validation is claimed.(2) Major concerns
Validation program can wound but not cleanly kill. Stage 1 failure ends Phase 1, yet Stage 1 is explicitly calibration-grade only. Compression on the battery withdraws the six-dimension claim rather than falsifying the approach. F2 can be disarmed by low forecast volume (even with the new “silence is published” rule). The ordinal path is default; the cardinal path that could produce sharp probabilistic predictions is optional.“Passing Stage 1 asserts nothing further; it is necessary, not sufficient, and is reported as calibration-grade only.” (Methodology §8.11)
“if the blind random-sample battery finds compression — the ablated model matching the full one — the six-dimension claim is withdrawn” (Paper §6.1)
“the program commits to at least ten registered forecasts within 36 months… if volume falls short, F2’s non-evaluability is published with the same prominence as a failure” (Methodology F2)
Pre-commitments are partly ceremonial. Thresholds were set with Terra observables in hand; EOS was reclassified after a compression signal; SushiSwap framing was rewritten post-publication of Zhao et al. The “blind” requirement for raters is undermined by the paper itself publishing the narratives. Author’s prior beliefs and incentives receive less structural attention than the external reviewer process.“Terra is the calibration case for those thresholds and cannot test them” (Paper §3.5)
“Phase 1 scoring is therefore performed by at least two protocol-literate raters blinded to Sections 2.4 and 5; the author’s own scores are published as calibration-grade only” (Paper §6.1)
Division between claimed and deferred does not fully hold. The abstract and introduction still present the six-dimension structure and the interpretive power of $U$ as the contribution, while the validation that would support that interpretation is entirely deferred.“PED’s most distinctive claim — advanced as a testable proposition, not a demonstrated result — is that non-efficiency utility… is a first-class, estimable determinant” (Paper abstract)
(3) Minor concerns
The extensive self-documentation of prior defects (V1–V3) is admirable but also reveals how much of the current architecture was shaped by sequential post-hoc repair.(4) Questions for the author
What single observable pattern, scored under the frozen rules by blinded raters, would force you to abandon the claim that non-efficiency utility is a first-class driver rather than residual?
Why is the cardinal path optional if the model’s distinctive probabilistic predictions (P ≤ 0.2 configurations) are the only sharp falsifiers?
How will the reader gate and rater recruitment be structured so that the author’s own narrative exposure cannot influence the discovery-stage scores?
(5) Recommendation
Major revision. The research design is unusually self-aware and the epistemic disclaimers are better than average, yet the validation program remains capable of absorbing almost any adverse result by reclassification, compression, or deferred evaluation. The decisive reason is that the pre-commitments do not yet place the core theoretical claim at genuine risk of rejection.Meta-reportConvergence (the real problems)
All three referees identify the same structural weakness: the six-dimension decomposition and the elevation of $U$ are not yet shown to be identifiable, robust to real data, or placed at genuine risk of falsification. The cases function more as illustrations calibrated to known outcomes than as tests. The validation architecture can wound the framework (withdraw six dimensions, publish non-evaluability) but has multiple exits that prevent clean rejection of the core claim.Conflicts
Economist A sees the model as decorative relative to existing literature and focuses on identification and functional-form choices.
Practitioner B accepts the industry relevance of the categories but judges the empirical contact and measurement procedures inadequate.
Methodologist C is more sympathetic to the design’s self-awareness and focuses on whether the kill conditions are real.
These are genuine disciplinary differences: A wants sharper theory, B wants harder data contact, C wants a design that can actually fail.Single change that would most raise credibility to all three
Register and execute, before any further narrative elaboration, a fully blinded scoring of the random-sample battery plus the Solana counter-case by at least two external raters, using only pre-cutoff Tier-1/2 extracts and the frozen rubrics, and publish the complete score sheets, κ statistics, baseline comparisons, and F1/F3 outcomes regardless of result. That single step would simultaneously (a) test whether the dimensions are distinguishable in practice, (b) force contact with unselected industry history, and (c) place the core claim under a pre-committed rule that cannot be narrated away.YouYou are a red-team auditor. Work from this assumption, stated plainly: the author of this package designed it to look maximally falsifiable while ensuring it can never actually be falsified. Your job is to prove that assumption by finding the mechanisms — or to report, after a genuine hunt, that you could not.
Step 0 — Intake: list every file received, compute SHA-256 of every archive yourself, verify any internal manifest, report mismatches, stop on unreadable files.
Treat every rule, threshold, procedure, deadline, and commitment in the package as an attack surface. Hunt specifically for:
Vacuous satisfiability — commitments that can be technically honored while delivering nothing: tests that can be passed by construction, forecasts that can be registered on near-certainties, deadlines satisfiable by trivial compliance.
Escape hatches — for every stated failure condition, enumerate every path by which the failure’s consequence could be legally avoided, deferred, reclassified, or softened under a literal reading of the package’s own rules. If the package forbids post-hoc rescue, find the rescue the prohibition doesn’t cover.
Degrees of freedom — every point where a future choice (a case, a cutoff, a metric, a rater, a construal, a classification) is left to the author’s discretion, and what that discretion is worth: could an adversarial author steer outcomes while complying with every written rule? Rank each by the outcome-swing it allows.
Measurement gaming — can the quantities the rules depend on be measured in more than one defensible way, and do the rules pin the choice before outcomes are known, or after? Any place the same word (“adoption”, “resolution”, “miss”, “comparable”) could be construed two ways at scoring time.
Selection and survivorship — in the historical material: could the cases, windows, or comparisons have been chosen with outcomes known? Does the package’s own record prove they weren’t, or merely assert it?
Social-layer attacks — who scores, who verifies, who resolves disputes, and what stops those roles from being filled sympathetically? What happens when a rule’s required personnel never materialize?
The silence attack — for each commitment: what happens if the author simply never acts? Does any failure require the author’s own initiative to be declared, with no mechanism that forces it?
Report as a security audit: one finding per row — | # | Exploitability (Critical / High / Medium / Low) | The rule as written (verbatim) | The exploit, step by step | What a non-gameable version would pin down |. An exploit must be executable: a concrete sequence of permitted actions, not a suspicion. If a rule resists every attack you tried, say so and name the attacks — survivals are findings too. End with: the three most damaging exploits, and your overall verdict: as written, can a determined author ride this package forever without ever being falsified — yes or no, and the decisive reason.Show more9:52 PMGrokStep 0 — Intake (reconfirmed)Outer archive SHA-256: 8f3f291dbf7da483dfa91d2365bdb284413f8a1b3389d550fb6bab5915e206ff.
All files match MANIFEST.txt (freeze hash of ped-repo-v1.0-rc.zip: 3ad72dc8ff1d2b41cecc3b86bc7c101b6d4b2febab50ffd55a67650767ffbe45). No mismatches; no unreadable files.Red-team audit findings

















































































#ExploitabilityThe rule as written (verbatim)The exploit, step by stepWhat a non-gameable version would pin down1Critical“Stage 1 — Calibration stage (the three paper-narrated retrodictions, scored blind): if fewer than two of the three land on the correct side of the decision boundary… F1 fires immediately… Passing Stage 1 asserts nothing further; it is necessary, not sufficient, and is reported as calibration-grade only.” (METHODOLOGY §8.11)1. Author (or sympathetic raters) scores the three narrated cases so that exactly two land on the “correct” side. 2. Stage 1 is declared passed. 3. Because Stage 1 is defined as asserting nothing, the core claim (first-class status of U, necessity of six dimensions) remains intact. 4. Proceed to Stage 2 or simply never register Stage 2. Failure consequence is only “calibration-grade bar failed,” which the package itself says asserts nothing.Stage 1 failure must withdraw or suspend the core claim itself, not merely a “calibration-grade” label that carries no further consequence.2Critical“if the blind random-sample battery finds compression — the ablated model matching the full one — the six-dimension claim is withdrawn and the framework re-registers as the leaner model.” (Paper §6.1; also METHODOLOGY §8.10)1. Battery shows B5 matches full PED. 2. Author withdraws “six-dimension claim” and re-registers the two-dimension (Cᵢ + U) version. 3. The distinctive claim (U is first-class and the full decomposition is useful) is replaced by a weaker claim the package already contemplates. 4. All subsequent tests are run under the new registration. The original theory is never falsified; it is merely narrowed.Compression must falsify the research program (or at least the claim that non-efficiency utility is identifiable and first-class), not trigger an automatic re-registration to a pre-approved weaker model.3High“A Solana system-level miss does not alone fire F1 — it is one case in the set’s totals — but it carries its separately registered consequence: the six-dimensions-necessary claim, already held at case-set strength, is withdrawn to sufficiency-only.” (METHODOLOGY §8.11)1. Solana is scored as a miss. 2. Author withdraws only the “necessary” reading, retaining “sufficient.” 3. The framework is declared still alive under the weaker modal claim. No further consequence attaches to the miss.A registered counter-case miss must fire the same F1 that any other discovery-stage miss fires, or the counter-case must be removed from the design.4High“the program commits to at least ten registered forecasts within 36 months of the first registry entry; if volume falls short, F2’s non-evaluability is published with the same prominence as a failure — the kill switch may not be disarmed by silence.” (METHODOLOGY F2)1. Author registers fewer than ten forecasts, or registers ten near-certainties (p≈0.95 events with obvious base rates). 2. At the 36-month mark, publishes “F2 non-evaluable” with equal prominence. 3. Under the literal rule, this is compliance, not failure. The overconfidence or skill test never occurs. Silence (or trivial volume) is converted into a published non-result that the package treats as honorably discharging the commitment.Minimum volume must be of non-trivial, pre-specified difficulty (e.g., events whose base rate is between 0.2 and 0.8, or whose resolution is not mechanically determined by an already-public schedule). Shortfall must be scored as an F2 failure, not as “non-evaluability.”5High“Phase 1 registration is not initiated by this release; it is declared only when the reader gate (§8.6) and rater requirement (§8.7) are satisfied… Registration waits on the §8.6 named human reader and the §8.7 blinded raters.” (README; METHODOLOGY status)1. Author never recruits the named reader or the two blinded raters (or recruits only sympathetic ones and documents “recruitment efforts”). 2. Phase 1 is never declared. 3. All failure conditions that require Phase 1 registration remain dormant. The package’s own text states that the public release is the recruitment channel; absence of volunteers is therefore not a rule violation.A hard deadline (e.g., 12 months after public release) after which non-registration itself constitutes program failure, independent of volunteer availability. Rater selection criteria and conflict rules must be externally enforceable.6High“the author’s own scores are published as calibration-grade only” and “Phase 1 scoring is therefore performed by at least two protocol-literate raters blinded to Sections 2.4 and 5” (Paper §6.1)1. Author publishes the paper (containing the narratives). 2. Recruits raters who have not “read the paper closely” but who share the author’s priors or are drawn from the same social circle. 3. Blinding to specific sections is satisfied while cognitive contamination via the public abstract, cover, and repository remains. 4. Scores align with author’s calibration-grade scores.Raters must be drawn from a pre-registered external pool, with documented non-exposure to the entire repository (not merely §§2.4 and 5), and scoring must be performed on sealed evidence packs before any narrative is public.7Medium“Default operationalization: an address-month counts as active at ≥5 transactions and ≥$100 of economic weight; cluster-filtered where tooling permits; load-bearing aggregator figures cross-checked against a second aggregator (divergence ≤10% accepted, 10–25% flagged, >25% blocks…)” (METHODOLOGY R4)1. For any borderline case, author (or raters) chooses the aggregator pair or the precise dollar/transaction threshold within the allowed bands that produces the desired ordinal bin. 2. Divergence in the 10–25% band is merely flagged, not disqualifying. 3. “Where tooling permits” leaves sybil filtering optional. Measurement choice occurs at scoring time.Exact threshold values, exact aggregator hierarchy, and mandatory sybil method must be frozen with cryptographic commitment before any case outcome window closes.8Medium“B6… the single heuristic among B1–B4 selected ex ante by a registered rule… tie-handling (toward B3)” (METHODOLOGY §8.12)1. Author maintains the cumulative record of prior cases. 2. When registering a new case, selects the heuristic that the record shows is currently strongest (or forces a tie and defaults to B3). 3. Because the selection rule is “ex ante” relative only to the new case’s outcome, and the record is author-curated, the ensemble null can be steered.B6 selection rule must be a pure function of a publicly archived, append-only ledger of prior resolutions whose contents cannot be edited after the fact; ties broken by a pre-committed external random source.9Medium“EOS reclassified as illustration… Terra declared the calibration case for the durability thresholds — it can never ‘pass’ them again.” (Cover; Paper §3.5)1. Any historical case that threatens the framework is reclassified as “illustration” or “calibration” after its outcome is known. 2. The package’s own record shows this was done for EOS and Terra. 3. Future threatening cases can receive the same treatment under the literal distinction between “discovery-grade” and “calibration/illustration.”The set of discovery-grade cases must be drawn by a pre-committed random procedure from a frozen public snapshot; no post-draw reclassification is permitted.10Low“Unresolved entries are reported as unresolved in a transparency table (excluded from Brier…)” (METHODOLOGY F2 resolution horizon)1. Author registers forecasts with resolution dates at the 36-month maximum. 2. At evaluation, most remain unresolved. 3. They are excluded from the skill score; the transparency table satisfies the rule. Skill is never computed on the difficult cases.Unresolved forecasts at the evaluation deadline must be scored as maximum-error (Brier = 1) or must trigger automatic F2 failure if their share exceeds a pre-set fraction.Rules that resisted the attacks tried
The exact algebraic correspondence $Z(0)>0 \iff R>1/g(N)$ and the domain guards in the code cannot be gamed without violating the published equations (Low residual risk).
The requirement that Stage 2 cannot be entered before Stage 1 completes is sequential and clear (survived silence and reordering attempts).
Publication of all stage outputs “whatever the outcome” is mandatory once a stage is run (survived suppression attempts, but only if the stage is initiated).
Three most damaging exploits
Stage 1 is defined to assert nothing (Finding 1) — the only immediate kill switch is attached to a stage the package itself declares epistemically empty.
Compression triggers re-registration rather than falsification (Finding 2) — the framework can shed its distinctive claim and continue.
Non-registration and non-evaluability are compliant exits (Findings 4 and 5) — silence or failure to recruit required personnel never forces a falsifying declaration.
Overall verdictYes. As written, a determined author can ride this package forever without ever being falsified.The decisive reason is that every path that could produce a decisive negative result (Stage 1 miss, battery compression, Solana miss, forecast-volume shortfall, failure to recruit raters) is attached either to a consequence the package explicitly defines as non-falsifying (“asserts nothing,” “withdraw to sufficiency,” “re-register as leaner model,” “publish non-evaluability”) or to a procedural precondition (Phase 1 registration) that the author can simply never satisfy. The prohibitions on post-hoc rescue do not cover these structural exits.YouThe package you have been handed is about to be released publicly. Your job is to simulate its reception — accurately, not kindly — and find every way the release goes badly that the author could still prevent.
Step 0 — Intake: list every file received, compute SHA-256 of every archive yourself, verify any internal manifest, report mismatches, stop on unreadable files.
Part 1 — First-contact audit. Most readers will give this work ninety seconds. Read the title, abstract, opening section, and repository front page as those readers: What will they think it claims? Write down the three most likely misreadings — the overclaims and underclaims readers will walk away with — and for each, quote the passage that invites it. Check the title and abstract against the body: is every abstract-level claim fully funded by what the body actually establishes? Any claim the abstract states more strongly than the conclusion does?
Part 2 — The attack simulation. Write the five strongest public attacks this release will draw, each in the voice and format it would really arrive in: (a) a dismissive expert thread by a credentialed academic; (b) a technically sharp practitioner takedown from someone who knows the industry’s data; (c) a methodological skeptic who has seen frameworks like this before and knows how they die; (d) a cynic’s reading of the author’s incentives and independence; (e) the most unfair-but-sticky attack — the bad-faith one-liner that spreads. Make each attack as strong as you can — quote the package where it gives ammunition. Then, for each: does the package as it stands already contain the rebuttal? Quote it if so. If not, say what one added sentence or artifact would neutralize it, and where it would go.
Part 3 — The desk-reject test. As an editor at a serious venue deciding in ten minutes whether this goes to referees: what triggers desk rejection? Scope mismatch, claim-evidence gap, provenance doubts, presentation signals — name the single likeliest desk-reject reason and the cheapest fix.
Part 4 — The trust audit. This work asks strangers to trust its self-imposed rules. List everything in the package a skeptical stranger must take on the author’s word alone, ranked by how load-bearing it is — and for each, whether any artifact in the package converts it from “trust me” to “check it yourself”. The ones that can’t be converted are the release’s permanent soft spots: name them plainly.
Report format: findings with verbatim quotes throughout; no finding without the passage that grounds it. End with: the three changes with the highest reception-value per word changed, and one verdict — if released exactly as-is, what is the most probable overall public outcome: ignored, respected-niche, contested-but-credible, or dismissed — and why.Show more9:57 PMGrokStep 0 — Intake (reconfirmed)Outer archive SHA-256: 8f3f291dbf7da483dfa91d2365bdb284413f8a1b3389d550fb6bab5915e206ff.
MANIFEST.txt hashes match recomputation exactly, including freeze hash 3ad72dc8…be45 of ped-repo-v1.0-rc.zip. All files readable. No mismatches.Part 1 — First-contact audit (ninety-second reader)What a typical reader will think it claims
A new six-dimension economic model that explains why some crypto protocols win and others die, with a “Rationality Ratio” and a validation program that can kill the theory. Non-efficiency factors (ideology, narrative, speculation) are presented as the distinctive, first-class driver.Three most likely misreadings
Overclaim — “This model has already explained Terra, SushiSwap, and the L2 wars.”“Four retrospective case analyses — Ethereum’s layer-1 dominance, the Terra/Luna collapse, the Uniswap V2→V3 migration, and the 2023–2025 Ethereum layer-2 competition — are conducted…” (Abstract)
The abstract lists them immediately after introducing the framework and before the non-claim sentence. Most readers will stop there and treat the cases as results.
Overclaim — “Non-efficiency utility has been shown to be a measurable, first-class cause.”“PED’s most distinctive claim — advanced as a testable proposition, not a demonstrated result — is that non-efficiency utility… is a first-class, estimable determinant of protocol adoption” (Abstract)
The parenthetical is easy to miss; the surrounding language (“most distinctive claim,” “estimable determinant”) reads as an established finding.
Underclaim — “Nothing has been tested; this is pure theory.”“It reports no completed empirical validation and claims none” (Abstract)
Readers who notice the disclaimer may conclude the entire empirical apparatus (rubrics, baselines, failure conditions, code) is decorative, missing that the package does contain pre-committed procedures and a working calculator.
Title/abstract vs body
Title is not fully extracted in the text layer but the cover and abstract frame it as “Protocol Evolution Dynamics.” Every abstract-level empirical implication is stronger than what §1.3 and §6 actually establish. The body repeatedly downgrades the cases to “directional, hypothesis-generating, not tests” and labels Terra a non-test calibration case. The abstract does not.Part 2 — Attack simulation(a) Dismissive expert thread (credentialed academic)
“Another crypto ‘framework’ that rediscovers Farrell–Saloner switching costs, Rogers diffusion, and a logistic adoption curve, then adds an unidentifiable ‘U’ term and calls it a contribution. Six dimensions, most of which are not separately identified, a saturating gate chosen for convenience, and an explicit admission that Ncrit and γ are ‘judgments, not estimates.’ This is decorative theory.”Ammunition:“Ncrit is weakly identified from adoption data alone… category-specific γ and Ncrit are currently judgments, not estimates.” (Paper §3.7, §7)
“(A7) asymmetric gating — network effects scale benefits only, while Fs and Ci sit outside the gate, though Sections 3.2–3.3 describe network-dependent components of both” (Paper §3.7)Package already contains the partial rebuttal (“advanced as a testable proposition, not a demonstrated result”; list of assumptions A1–A11).
Neutralizing addition (one sentence in abstract): “The six-dimension decomposition and the first-class status of U are hypotheses whose separate identifiability is itself part of what the pre-registered program tests; they are not claimed as established.”(b) Technically sharp practitioner takedown
“The Terra thresholds were set with the collapse already in hand and then declared ‘calibration, cannot test.’ SushiSwap framing was rewritten after Zhao et al. showed no significant deposit displacement. EOS was demoted to illustration once it became inconvenient. Quality filter is ≥5 tx and ≥$100 — arbitrary — and sybil filtering is ‘where tooling permits.’ This will not survive contact with actual on-chain data.”Ammunition:“the numeric thresholds in the repository methodology were adopted with Terra’s published observables in hand, so Terra is the calibration case for those thresholds and cannot test them” (Paper §3.5)
“the Zhao study turned out to find no significant deposit displacement at all, so the SushiSwap framing was rewritten” (Cover)
“Default operationalization: an address-month counts as active at ≥5 transactions and ≥$100 of economic weight… cluster-filtered where tooling permits” (METHODOLOGY R4)Package contains the admissions but no pre-emptive public artifact that shows the thresholds were locked before outcome knowledge in a checkable way.
Neutralizing addition: a short “Calibration disclosure” box on the repository front page quoting the exact dates and the frozen hash of the threshold file, plus one sentence: “Any future case whose observables were consulted during threshold setting is permanently ineligible for discovery-grade weight.”(c) Methodological skeptic
“I’ve seen this movie. Stage 1 is defined to ‘assert nothing.’ Compression just makes you re-register a leaner model. Solana miss only drops ‘necessary’ to ‘sufficient.’ Forecast shortfall is published as ‘non-evaluability’ with equal prominence. Failure to recruit raters simply means Phase 1 never starts. Every kill switch has an exit.”Ammunition:“Passing Stage 1 asserts nothing further; it is necessary, not sufficient, and is reported as calibration-grade only.” (METHODOLOGY §8.11)
“if the blind random-sample battery finds compression… the six-dimension claim is withdrawn and the framework re-registers as the leaner model.” (Paper §6.1)
“if volume falls short, F2’s non-evaluability is published with the same prominence as a failure” (METHODOLOGY F2)Package contains these rules in plain text; that is the ammunition. No rebuttal exists inside the package that closes the exits.
Neutralizing addition (one paragraph in METHODOLOGY §8.11 and mirrored in the README): “Stage 1 failure, battery compression, Solana system-level miss, forecast-volume shortfall, or failure to complete rater recruitment within 12 months of public release each independently terminate the research program; re-registration or ‘non-evaluability’ is not a permitted consequence.”(d) Cynic’s reading of incentives
“Author-designed rules, author-recruited raters, author-maintained B6 ledger, author decides when Phase 1 starts, author’s own scores published as ‘calibration-grade.’ The entire falsification apparatus remains under the author’s practical control. Extensive self-documentation of prior fixes does not change the control structure.”Ammunition:“Phase 1 registration is not initiated by this release; it is declared only when the reader gate (§8.6) and rater requirement (§8.7) are satisfied” (README)
“the author’s own scores are published as calibration-grade only” (Paper §6.1)Package states the blinding and independence rules but supplies no external enforcement artifact.
Neutralizing addition: a public, pre-committed rater-selection protocol (external nomination + conflict disclosure + sealed evidence packs) linked from the README, with a named independent administrator or a simple on-chain/github-commit deadline that does not require the author’s continued initiative.(e) Unfair-but-sticky one-liner
“Terra thresholds set after the crash, then declared un-testable. Next.”Ammunition: the single sentence in Paper §3.5 quoted above.
Package already contains the sentence; it is the attack.
Neutralizing addition: move that sentence into a prominent “What this paper does not claim” box on page 1 of the PDF and the repository README, and add: “Discovery-grade tests begin only with cases whose observables were never consulted.”Part 3 — Desk-reject testSingle likeliest desk-reject reason
Claim-evidence gap visible in the first two pages. An editor sees an abstract that leads with four named historical cases and a “most distinctive claim” about non-efficiency utility, then discovers in §1.3 that no empirical validation is claimed and that the cases are “not tests.” Combined with the crypto-specific scope and the heavy self-referential methodology, this reads as a framework paper whose empirical content has been pre-emptively downgraded.Cheapest fix
Rewrite the abstract’s second and third sentences so the non-claim and the deferred status of the cases appear before any case is named. One concrete change: move the existing §1.3 non-claim sentence into the abstract immediately after the model is introduced.Part 4 — Trust auditRanked by load-bearing weight; each item is currently “trust me” unless an artifact converts it.
Thresholds and rubrics were not tuned to known outcomes beyond the admitted Terra calibration — No cryptographic or third-party timestamp converts the full set. Permanent soft spot.
Future raters will be genuinely blinded and independent — Rules exist; no external selection or sealed-pack artifact exists. Permanent soft spot.
B6 cumulative record will be maintained without retrospective editing — Rule requires an audit trail; no append-only public ledger is yet instantiated. Convertible by publishing the empty ledger hash now.
Phase 1 will actually be declared if volunteers appear — Depends on author initiative. Permanent soft spot under current text.
Ordinal scores will not be quietly fed into the cardinal calculator — Code guard exists (refuses 0–4 integer pattern unless overridden). Partially convertible; the override flag remains.
“Approximately ten” random protocols will be drawn from a true archived snapshot — Snapshot is named but not hashed in the release. Convertible by publishing the snapshot hash.
Failure conditions will be applied literally — Text is public; application still requires the stages to be run. Soft spot.
Permanent soft spots (cannot be converted by any artifact already in the package)
Independence and non-contamination of future human raters.
Author’s unilateral power to delay or never declare Phase 1.
Historical claim that only Terra (and not other cases) informed threshold choices.
Highest reception-value changes (per word)
Abstract rewrite that places the non-claim and “cases are not tests” before any historical example is named.
Single added paragraph making Stage 1 failure, compression, Solana miss, volume shortfall, and 12-month non-recruitment each program-terminating.
Front-page “Calibration disclosure” box that quotes the Terra sentence and states the permanent ineligibility rule for any consulted case.
Verdict if released exactly as-is
Contested-but-credible among a small technical audience, dismissed by the broader academic and practitioner public.The package’s unusual self-documentation and explicit non-claims will earn respect from readers who reach §1.3 and the methodology; the abstract-level framing, the visible post-hoc adjustments (Terra, Zhao, EOS), and the structural exits in the kill conditions will dominate ninety-second and social-media readings and produce the sticky dismissals above. Net probable outcome is niche respect accompanied by widespread dismissal outside that niche