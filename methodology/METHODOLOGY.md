# PED Methodology — Integrity Rules, Baselines, and Failure Conditions

Status: **to be frozen at Phase 1 registration** — not yet frozen. The rules were stated in the paper from v2 onward (current: v2.3, §4 and §6); the numeric defaults of §8 were adopted October 30, 2026, and §8.1's calibration disclosure applies to them. Pre-freeze changes to this file are recorded in `analyses/VERIFICATION-LOG.md`; once a study is registered against this file, changes are prohibited for that study, and revisions re-enter the program as new registrations.

**Registered model form (October 30, 2026):** the corrected specification of Paper v2.3 §3.7 — bounded network gate g(N) = (N/N_crit)^γ / (1 + (N/N_crit)^γ) and flow-consistent cost term (Cᵢ/τ)e^(−t/τ) — supersedes the earlier draft form. `tools/rationality_ratio.py` implements this form and its domain restrictions (V > 0, γ > 0, τ > 0, N ≥ 0 with N_crit > 0, t ≥ 0, Fₛ + Cᵢ/τ > 0, Δc + U ≥ 0).

---

## 1. Data-source hierarchy

Every input is classed by verifiability; estimates state the class of each source used.

| Tier | Source class | Examples | Rule |
|---|---|---|---|
| 1 | Raw on-chain data | Contract events, deposit balances, validator sets, gas paid (Etherscan, node queries, Dune) | Preferred for N, liquidity, usage; recomputable by readers |
| 2 | Independent aggregators | DefiLlama, L2Beat, Glassnode, Coin Metrics, Electric Capital | Acceptable with named source and access date; cross-check two aggregators for load-bearing figures |
| 3 | Off-chain observables | GitHub activity, governance forums, documented timelines, media coverage | Usable for Cᵢ, Fₛ, U, V with quality caveats (bot and campaign distortion) |
| 4 | Self-reported / promotional | Team claims, marketing benchmarks, paid research | Never load-bearing; cited only as claims |

## 2. Integrity rules (binding on every PED analysis)

- **R1 — Sourced or flagged.** Every number carries a named source and date, or is explicitly labeled an assumption or illustration. There is no third category.
- **R2 — Pre-commitment.** Weights, scoring rubrics, and data cutoffs are fixed before outcomes are examined. Post-hoc parameter adjustment may generate hypotheses but may never be reported as validation.
- **R3 — Precision ≤ data.** Dimensions estimated from Tier 3 evidence are reported on anchored ordinal scales, never as point values with decimal confidence intervals.
- **R4 — Quality filtering.** Adoption counts are quality-filtered (activity thresholds, economic weight, and where feasible graph-based sybil-cluster detection) and reported alongside unfiltered figures; sybil and wash inflation is pervasive and should be presumed present. Default operationalization: an address-month counts as active at ≥5 transactions **and** ≥$100 of economic weight; cluster-filtered where tooling permits; load-bearing aggregator figures cross-checked against a second aggregator (divergence ≤10% accepted, 10–25% flagged, >25% blocks the figure from load-bearing use).
- **R5 — Live baselines.** Current-state market snapshots are queried from Tier 1–2 sources at the time of writing, with access dates — never drafted from memory or AI generation. (This rule exists because of documented incidents; see the paper, §5.5.)

## 3. Null baselines, ensemble, and ablation (B1–B6)

Every retrodiction is scored against the pre-declared baselines: the four single-heuristic nulls B1–B4, the ensemble null B6 (registered Nov 5, 2026), and the diagnostic ablation B5. Beating chance is not the claim; beating these is.

- **B1** — The liquidity leader at the cutoff retains leadership. *Mechanical rule:* the protocol ranked #1 on the registered liquidity metric (default: DefiLlama TVL for DeFi; market capitalization for L1s) at cutoff still holds #1 at resolution → ✓.
- **B2** — The protocol with the strongest distribution channel wins. *Mechanical rule:* the challenger whose parent platform or channel has the largest Tier 2-verifiable user base at cutoff (registered metric per case: exchange accounts, platform MAU) ends ahead at resolution → ✓; uninformative (—) when channels are not meaningfully distinct.
- **B3** — The incumbent retains share. *Mechanical rule:* the incumbent holds ≥75% of its cutoff share of the registered metric at resolution → ✓. *Construal rule (binding, from the Merge-row incident, T3):* "incumbent" means the protocol or platform holding the registered metric lead at cutoff, applied at the same construal level across all cases in a study; an in-place upgrade with no surviving competing chain scores — (ill-posed), never ✗ by construal switch.
- **B4** — The pre-cutoff momentum trend continues. *Mechanical rule:* the sign of the 90-day trend of the registered metric at cutoff persists to resolution → ✓.
- **B6** — **Ensemble null (registered Nov 5, 2026).** For each case, the single heuristic among B1–B4 selected *ex ante* by a registered rule — default: the heuristic with the best cumulative record on the program's previously resolved cases of the same category at registration time; ties broken toward B3 (incumbent retains), the strongest prior. B6 approximates the portfolio-of-heuristics rival named in the paper's §2.5. Full PED must beat B6, not only B1–B4 individually; outperforming the individual baselines while losing to B6 is reported as a loss.
- **B5** — Ablated two-dimension PED (Cᵢ + U only). *Diagnostic, not adversarial:* if B5 matches full PED, the finding is compression. **Registered consequence (Nov 5, 2026): compression on the blind random-sample battery withdraws the six-dimension claim** — the framework re-registers as the leaner model, and that is published as the program's finding. (Status note, revised Nov 5, 2026 per review V3: the Oct 2026 EOS retrodiction — selected after the compression signal appeared, with its outcome known — is reported as an *illustration* of what the missing dimensions can explain, not a resolution; the compression question is open until the battery. Solana 2020–21 remains the registered counter-case — see `analyses/T4`.)

**Uninformative-cell rule (registered Nov 6, 2026).** A baseline scores "—" (uninformative) on a case **only** when the input its mechanical rule requires is undefined for that case (e.g., B2 where the challengers' distribution channels are not meaningfully distinct; B3 where no incumbent exists under the registered construal) — never because the prediction is merely uncertain or inconvenient. Each "—" is justified in one sentence in the analysis. In F1's §8.9 comparison statistic a "—" cell scores 0 for that baseline (the baseline made no call; totals run over the full discovery-grade set, so every baseline faces the same denominator), and the number of "—" cells per baseline is reported alongside the scoreboard — abstention is therefore visible and costly, never protective.

## 4. Sensitivity rule

Every retrodiction includes a ±1 perturbation sweep: each ordinal score is shifted by one point individually; a directional conclusion that flips under any single-point perturbation is reported as unstable and feeds F3.

## 5. Failure conditions (the framework is judged failed if any fires)

- **F1** — The pre-committed retrodictions, under declared cutoffs and fixed weights, fail to place at least two of three cases on the correct side of the decision boundary (including the partial-failure case's direction), **or fail to strictly outperform each of baselines B1–B4** (B5 is a diagnostic ablation, not a competitor; ties against a B1–B4 baseline are broken by Brier score where probabilistic calls exist). *Scope (registered Nov 5, 2026, per review V3):* F1 is evaluated over the full Phase 1 set — the three paper-narrated cases (**calibration-grade**: the registering document publishes their framework-vocabulary readings, so cutoffs bind data, not analyst cognition), plus the **Solana counter-case retrodiction** and the **random-sample battery** (**discovery-grade**). A discovery-grade failure fires F1 regardless of how the calibration-grade cases score, and calibration-grade successes cannot by themselves satisfy F1's evidentiary bar. PED must also strictly outperform the ensemble baseline B6. *Classification definitions:* MIGRATE = the challenger reaches ≥100% of the incumbent's registered metric and holds it ≥90 days within the registered horizon (12–18 months unless case-registered otherwise); RETAIN = the challenger never reaches 25% of the incumbent's metric in that horizon; SPLIT = outcomes between these, resolved per segment.
- **F2** — Forward forecasts over the registry's first cycle are uncalibrated toward overconfidence beyond tolerance. *Numeric form:* evaluable only at ≥10 resolved forecasts; the first cycle ends at 24 months after the first forecast entry or at 10 resolutions, whichever is later — capped in every case by the 60-month evaluation deadline of the resolution-horizon rule below. *Volume commitment (registered Nov 5, 2026, per review V3):* the program commits to **at least ten registered forecasts within 36 months of the first forecast entry**; if volume falls short, F2's non-evaluability is published with the same prominence as a failure — the kill switch may not be disarmed by silence. *Resolution horizon (registered Nov 7, 2026, per the final external review):* every registry entry must carry a resolution date **no later than 36 months after its registration**, and F2's first evaluation occurs **no later than 60 months after the first entry regardless of resolution count** — unresolved entries are reported as unresolved in a transparency table (excluded from Brier; if resolved entries number fewer than ten at evaluation, non-evaluability is published as above). The cycle cannot be held open by registering slow-resolving forecasts. *Eligibility, overdue-resolution scoring, and activation deadlines are registered in §8.13.* F2 fires if the Brier Skill Score against the frozen reference forecast (the archived base rate of the event class at registration; default p = 0.5 where no base rate is registerable — each entry registers its event class, the base-rate source and sample, and uses p = 0.5 with that stated when the class is novel or the reference sample is under 10 events) is < 0, or if the overconfidence gap (mean stated confidence − realized accuracy) exceeds 0.20 for 10 ≤ n < 20 resolved forecasts, or 0.15 for n ≥ 20.
- **F3** — Outputs are so sensitive to within-rubric scoring disagreement that independent raters reach opposite directional conclusions from the same evidence. *Numeric form:* fires if ≥2 independent Tier A (human, protocol-literate) raters reach an opposite system-level directional verdict on any Phase 1 case from the frozen evidence pack, or if weighted Cohen's κ across ≥30 scored cells falls below 0.40. Target standard for claiming reliability: κ ≥ 0.61 (substantial).

Post-hoc rescue in response to F1–F3 is prohibited by R2. A failed configuration may motivate a revised model, which re-enters from Phase 1 as a new registration. Failures are published with the same prominence as successes.

## 6. Segmentation and weights

Analyses define adopter segments in advance (minimum: professional/institutional, retail, builders) and estimate Cᵢ, Fₛ, U per segment. Composite weights, where used, are declared before any outcome data is consulted and held fixed across all cases in a study.

## 7. Validation metrics (Phase 2+)

Classification accuracy against pre-defined thresholds · Brier score and calibration for probabilistic forecasts · timing error against adoption milestones · robustness under parameter perturbation. Failure analyses are mandatory: a framework validated only on survivors validates nothing.

## 8. Registered numeric defaults (adopted October 30, 2026, from methods review P4; frozen at Phase 1 registration)

These values bind every analysis registered after this date. Changing any of them re-enters the program as a new registration (R2).

### 8.1 U-durability decisive thresholds (operationalizing the Paper §3.5 table)

A criterion is **decisive** only when it clears its threshold on Tier 1–2 data; otherwise it is at most *leaning*. Classification requires ≥2 decisive criteria on the same side (unchanged for the mercenary side; the durable side registered Nov 14, 2026 — see symmetry disclosure below).

| Criterion | Mercenary threshold | Durable threshold |
|---|---|---|
| Revenue-to-emissions | Incentive emissions > 3× organic protocol revenue, sustained over the assessment window | Organic protocol revenue ≥ 1× incentive emissions, sustained over the assessment window |
| Adoption concentration | > 60% of the relevant deposit/liquidity base in a single subsidy- or incentive-bearing contract or program (matching the frozen rubric's qualitative signature) | < 40% of the relevant base in any single contract or incentive program |
| Capital elasticity | > 30% of TVL (or the registered base) exits within 30 days of a ≥25% relative cut in incentive APR | ≤ 15% of the base exits within 30 days of a ≥25% relative incentive cut; absent an observable cut or registered natural experiment in the window, this criterion is **non-evaluable** on the durable side, never decisive |
| Tenure | Median funded-wallet tenure < 90 days on quality-filtered (R4) addresses | Median funded-wallet tenure ≥ 180 days on quality-filtered (R4) addresses |

**Degenerate case (registered Nov 15, 2026):** where both organic revenue and incentive emissions are ≈ 0 over the assessment window, the revenue-to-emissions criterion is non-evaluable on both sides — never decisive for either signature. A **durable** classification, like a mercenary one, requires ≥2 decisive criteria on its side; a case with ≥2 decisive criteria on *both* sides is classified **mixed** and carries neither signature. §8.8(iii-d)'s "U durable" condition is satisfied only by a decisive durable classification under this table. **Symmetry disclosure (binding):** the durable-side thresholds were registered November 14, 2026 — after an external review found the operative table one-sided — as explicit margin-bearing complements of the mercenary column; they were set with no new case's observables consulted, inherit the full Terra calibration disclosure below, and freeze with the rest of this file at Phase 1 registration.

**Calibration disclosure (binding).** The §8.1 thresholds were adopted with the Terra/Anchor case's published observables in hand (the paper §5.2; Liu, Makarov & Schoar, 2023). Terra is therefore the **calibration case** for this table and is permanently ineligible as a test of it. Threshold-based classification is tested only on cases whose observables were not consulted in setting these values — the random-sample battery qualifies; any case narrated in the paper does not.

### 8.2 Model time constants and critical mass

- **τ defaults (amortization, months):** retail 6 · professional/institutional 12 · builders 24. Case-specific overrides must be registered pre-outcome with a stated reason.
- **N_crit:** no universal value exists; each case registers a numeric band (e.g., "N_crit for DEX liquidity in segment X: $300M–$1B TVL equivalent") *before* outcomes are examined. Analyses without a registered band stay on the ordinal-directional path.
- **Disfavored-outcome probability threshold (Paper §3.8):** P ≤ 0.2 assigned ex ante, outcome occurs anyway.

### 8.3 Sensitivity (joint)

In addition to the single-point ±1 sweep (§4): a conclusion is reported **unstable** if more than 25% of paired ±1 perturbations (two scores moved together) flip the directional verdict.

### 8.4 Case-selection terminology

What T4 calls "hostile selection" is, in the comparative-methods vocabulary, a **least-likely-case / crucial-case design** (Eckstein): the case is chosen so that the ablated model is maximally favored and the full model maximally embarrassed. Program documents may use either term; they are registered as synonyms. Where a case was retrieved after the adverse signal was known (T4 — see its status note), the Eckstein label is qualified accordingly: the synonym registration does not override sequence-based qualifications recorded in the analysis.

### 8.5 Rater instrument status

BR-01 Run R1 (October 22, 2026, PASS Tier B) is registered as a **pilot**: it demonstrates that the rubrics are usable by a fresh rater under the frozen pass criteria. Inter-rater *reliability* claims await ≥2 Tier A human raters scored against §5 F3's κ standards.

### 8.6 Anchoring and the human-reader gate

*(Activation deadlines for this gate — 12 months to recruit, 60 days from gate satisfaction to Phase 1 registration — are registered in §8.13.)*

- On release, the repository state is anchored externally: a Zenodo DOI (content-hashed archive) and an OpenTimestamps proof of the released archive (and of the paper PDF), so that "frozen" is verifiable rather than asserted.
- **Human-reader commitment (binding; rescoped Nov 6, 2026 — a pre-freeze change, recorded in `analyses/VERIFICATION-LOG.md`):** before **Phase 1 registration is declared**, the paper and this methodology are read end-to-end by at least one named, protocol-literate human reader; their comments and dispositions are logged in `analyses/VERIFICATION-LOG.md`. The gate was originally bound to preprint submission; it is rescoped because the author publishes independently and uses the public release itself as the recruitment channel for the reader and the §8.7 raters (participation instructions in the repository README). The operative protections are unchanged: no Phase 1 registration, no discovery-grade scoring, and no validation claim of any kind until the reader and raters exist and are named.

### 8.7 Phase 1 scoring procedure (registered Nov 5, 2026, per review V3)

Phase 1 scoring is performed by **at least two protocol-literate raters blinded to the paper's §2.4 and §5 narratives**, using frozen BR-01-style evidence packs with pre-outcome cutoffs. The author's own scores are published as **calibration-grade only** and carry no weight toward F1. Phase 1 registration waits on rater recruitment, however long that takes — subject to the §8.13 activation deadlines, under which non-performance becomes a published adverse status; this is a precondition alongside the human-reader gate (§8.6). Phase 1 raters are human (Tier A per §8.5's reservation); an AI session can never be Tier A.

### 8.8 Directional falsification analogs (registered Nov 5, 2026, per review V3)

Because the program's default analysis mode is ordinal (R3 forbids manufacturing a cardinal P from rubric scores), each §3.8 configuration registers a directional analog that fires from ordinal scores alone:

- **(i-d)** A case scored ex ante with an adverse ordinal profile — Δc ≤ 1 under the claimed-vs-delivered rule, U classified mercenary, Fₛ ≥ 3, N ≪ N_crit on the registered band — where sustained mainstream-segment migration (F1's MIGRATE definition) nonetheless occurs within the registered horizon, counts against the model.
- **(ii-d)** An adoption base classified mercenary ex ante (≥2 decisive §8.1 criteria) that survives a ≥50% relative compression of its subsidizing incentives sustained for ≥180 days, with ≤30% loss of the registered adoption base, counts against the model.
- **(iii-d)** A case scored ex ante with all six dimensions favorable for the relevant segments (Δc ≥ 3 delivered, U durable, Fₛ ≤ 1, Cᵢ ≤ 1, N ≥ N_crit band floor, V ≤ 1) where migration has not begun by the segment's registered τ, counts against the model.

Scoring of these analogs follows §8.7 (blinded raters) on discovery-grade cases. The cardinal form (P ≤ 0.2 assigned ex ante, outcome occurs) remains in force for any case run in cardinal mode. **Cardinal-mode eligibility (defined Nov 7, 2026):** a case qualifies when Δc is measurable in natural units from Tier 1–2 sources covering at least 80% of the analysis window, Cᵢ has a documented cost basis in the same unit's stock equivalent, and N has an R4-filtered adoption series; at least one qualifying Phase 1 case is bound to cardinal mode at registration, and if none qualifies, that fact is published and the commitment rolls to the first qualifying registry case.

### 8.9 Baseline-comparison statistic (registered Nov 7, 2026, per the final external review)

"Strictly outperform" (F1) is computed as follows, frozen at Phase 1 registration. (1) *Unit:* the registered system-level directional verdict per case (segment verdicts aggregate per the case's registered segmentation; a SPLIT is correct only if the registered per-segment directions match). (2) *Scoring:* correct = 1, incorrect = 0; a baseline's uninformative cell (per §3's uninformative-cell rule) scores 0 for that baseline — the baseline made no call — and PED must call every case. (3) *Statistic:* total correct calls over the full discovery-grade case set. PED strictly outperforms a baseline when its total strictly exceeds that baseline's total; this must hold against **each** of B1–B4 and B6. (4) *Tie-break:* where both make probabilistic calls, Brier score on the shared subset; a residual tie is reported as a failure to strictly outperform. (5) *Transparency:* raw totals, informative-cell proportions, and per-baseline exclusion counts are all published with the scoreboard.

### 8.10 Compression test (registered Nov 7, 2026 — the operational form of the B5 consequence)

On the blind random-sample battery, both full PED and the ablated B5 model are scored by the §8.7 raters on every battery case (both must call; no uninformative cells). **Compression is found if full PED's total of correct system-level directional calls exceeds B5's by fewer than two cases.** If compression is found, the six-dimension claim is withdrawn and the framework re-registers as the leaner model, per §3. The margin, the paired per-case calls, and both totals are published regardless of outcome.

### 8.11 F1 as a sequential decision procedure (registered Nov 7, 2026 — the complete algorithm in one place)

F1 is evaluated in two stages, in order, by the §8.7-blinded raters, with the §8.9 statistic. The outcome taxonomy is three-valued: **FAILED** (F1 fired), **NON-EVALUABLE** (a gate unmet — published as such, never silently deferred), **PASSED AT REGISTERED STRENGTH** (neither of the above; never "validated").

- **Stage 1 — Calibration stage** (the three paper-narrated retrodictions, scored blind): if fewer than two of the three land on the correct side of the decision boundary (including the partial-failure case's direction), **F1 fires immediately** — the framework fails even its calibration-grade bar. Passing Stage 1 asserts nothing further; it is necessary, not sufficient, and is reported as calibration-grade only.
- **Stage 2 — Discovery stage** (the Solana counter-case plus the blind random-sample battery, scored together as the discovery-grade set): **F1 fires** if PED fails the §8.9 strict-outperformance test against **any** of B1–B4 or B6 on this set. A Solana system-level miss does not alone fire F1 — it is one case in the set's totals — but it carries its separately registered consequence: the six-dimensions-necessary claim, already held at case-set strength, is withdrawn to sufficiency-only. The §8.10 compression test runs on the same battery scoring and carries its own consequence (withdrawal of the six-dimension claim) independently of F1.
- **Ordering and finality:** Stage 2 cannot be entered before Stage 1 completes; a Stage 1 FAILED ends the program's Phase 1 regardless of Stage 2 prospects; post-hoc rescue at either stage is prohibited by R2. All stage outputs — per-case calls, per-baseline totals, exclusion counts, margins — are published whatever the outcome.

### 8.12 κ computation and B6 audit trail (registered Nov 7, 2026)

**Weighted κ (F3):** cells are dimension×segment ordinal scores per case (system-level verdicts are compared separately as exact agreement, not in κ); weighting is quadratic; cells missing from either rater are excluded pairwise and the exclusion count published. The ≥30-cell minimum is a floor, not an independence claim — cells within a case and rater are correlated, so κ is reported with its cell inventory (cases × dimensions × segments) and read as rubric agreement, not as 30 independent observations.

**B6 audit trail:** at each registration, the B6 selection is published alongside the frozen packs: the list of previously resolved program cases and category assignments, each heuristic's cumulative record on them, the selected heuristic per new case, tie-handling (toward B3), and a statement that selection preceded outcome inspection. Without this record a B6 result is not citable.

### 8.13 Activation deadlines, forecast eligibility, and release verifiability (registered Nov 13, 2026, per the post-freeze reviewer cross-examination)

**Activation deadlines — non-performance is an adverse status, never ordinary progress.**
- If the §8.6 named reader and the §8.7 raters do not both exist within **12 months of public release**, the program publishes a **Phase 1 non-initiation declaration** with the same prominence as a failure. Declaring non-initiation is always preferred to lowering rater qualification or independence standards: the deadline forces the declaration, never the recruitment bar.
- Once the reader gate and rater requirement are both satisfied, **Phase 1 registration must be declared within 60 days**, or the same non-initiation declaration publishes. Recruiting the required people and then postponing registration is thereby closed off.
- The **first forward-registry entry is due within 6 months of Phase 1 registration**; absent it, F2's non-evaluability publishes immediately rather than waiting on a cycle that never started.

**Forecast eligibility — entries must be able to be wrong.** A registry entry counts toward the §5 F2 volume commitment only if, at registration: (a) the forecast event is unresolved and not already achieved; (b) its resolution is not mechanically determined by an already-public schedule; (c) its resolution date is at least 6 months out; and (d) where a base rate is registerable, the registered event-class base rate lies within [0.1, 0.9]. Entries failing these tests may still be registered and are still scored, but they do not count toward the ten-forecast commitment — near-certainties cannot discharge it.

**Overdue unresolved forecasts count against the program.** At F2 evaluation, entries whose registered resolution dates have passed but which remain unresolved are reported in the transparency table as **resolution failures**. If more than 20% of the entries whose registered resolution dates precede the evaluation date are unresolved, F2 is scored **FAILED**, not NON-EVALUABLE. Entries whose registered resolution dates post-date the evaluation are reported as pending and count toward neither side — the threshold is assessed against the registered horizon distribution, so the rule cannot be satisfied by registering only short-horizon forecasts nor evaded by registering only long ones.

**Release date R (registered Dec 2, 2026).** Every §8.13 clock and the battery draw seed run from **R**, the UTC calendar date on which the v1.0.0 release is published on GitHub and its Zenodo record is published (if these fall on different UTC dates, R is the earlier). Both platforms timestamp that event independently, and those publication dates establish R. The OpenTimestamps proof of the released archive establishes something narrower: that the archive existed unchanged no later than the Bitcoin block that attests it. It does not establish when either platform published it. No calendar date is written into these documents in advance, so R is fixed by the release itself and cannot be moved after the fact.

**Deadline provability (registered Nov 14, 2026).** The declarations above are author-published — a single-author program has no custodian who can be compelled to publish them. What is enforced instead is provability: at public release the computed deadline dates themselves (the 12-month recruitment date; later, the 60-day registration date and 6-month first-entry date as their clocks start) are published in the repository and timestamped (dated release record + OpenTimestamps), so that a passed deadline with no declaration is independently demonstrable by any reader from the released artifacts alone. Silence is thereby not invisible but provable, and the breach record is the reader's to make: the §8.6 named reader, once recruited, is explicitly invited and authorized to publish any breach declaration the author has not.

**Scoring deadlines (registered Nov 15, 2026).** Stage 1 and Stage 2 scoring, and F3's κ computation, complete and publish within 6 months of Phase 1 registration; a breach enters the same provability regime as the deadlines above (dates published and timestamped at registration; the named reader authorized to publish any breach declaration the author has not).

**Release verifiability artifacts.** Published at release, so that the registered commitments are checkable by strangers rather than taken on the author's word: (a) the hash of the empty forward registry and of the empty B6 selection ledger (the ledger is append-only thereafter; §8.12's audit trail binds every later entry); (b) the random-sample battery's complete sampling frame — eligibility rules, the frozen snapshot it is drawn from with that snapshot's hash, and the draw procedure with a pre-committed public randomness source; (c) per scored case, an evidence-pack construction log: source inventory, inclusion/exclusion log with one-line justifications, and the sealed pack's hash, open to independent completeness review before scoring. A hash establishes an artifact's identity, not its contents' validity — which is why the frames, rules, and logs publish alongside the hashes.

### 8.14 Phase 1 instrument-completion preconditions (registered Nov 16, 2026)

Phase 1 registration requires, before any discovery-grade scoring: (a) complete 0–4 anchors for Δc, N, V, and U magnitude, extending this file's Cᵢ/Fₛ pilot anchors; (b) the six-dimension rater pack extending BR-01; (c) per-case freezes, recorded in the §8.13 evidence-pack construction logs before the case's outcome window is inspected: revenue/emissions accounting conventions, concentration denominators, and the clustering tool, version, and feasibility rule applied under R4. No discovery-grade scoring occurs on a partial instrument; a registration declared without these artifacts is invalid under this section's own terms.
