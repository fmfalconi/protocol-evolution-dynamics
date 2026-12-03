# P4 — Methodology Audit: Protocol Evolution Dynamics (PED)

**Auditor role:** social-science methodologist (measurement theory, case-study methods, pre-registration norms)
**Documents audited:** `PED_Main_Paper_v2.1.md` (§4, §6, §7); `methodology/METHODOLOGY.md`; `methodology/rubrics-and-anchors.md`; `registry/README.md`; `instruments/BR-01/admin-protocol.md`
**Date:** 2026-10-30

**Severity scale:** CRITICAL = the program's headline claims (falsifiability, pre-registration, reliability) are not currently true as stated; MAJOR = a reviewer at a decent journal would require it before acceptance; MINOR = fix before Phase 1 locks.

**Overall verdict.** The program's *stated* epistemic posture — anchored ordinals, frozen rubrics, failure conditions, append-only registry — is well above the norm for this literature and above much of social science. But the posture is currently a promissory note: nearly every failure condition and several load-bearing rules depend on quantities that are **named but never defined numerically**. As written, F1–F3 cannot fire mechanically; a motivated author could always argue them away, which is exactly what pre-registration exists to prevent. The reliability evidence (one AI rater, Tier B, same model family, graded against the author's own answer key) is far below any field minimum and should not be described as inter-rater evidence at all. None of this is unfixable; all of it must be fixed **before** Phase 1 registration, because fixing it after is prohibited by the program's own rule R2.

---

## Part 1 — Measurement

### Gap 1. No content-validity procedure for the rubrics (anchors asserted, not validated)

**Standard violated:** Content-validity norms for new instruments — Lawshe (1975) content-validity ratio; Lynn (1986) / Polit & Beck (2006) content-validity index: independent expert panel (5–10 judges), item-level I-CVI ≥ 0.78, scale-level S-CVI/Ave ≥ 0.90; AERA/APA/NCME *Standards for Educational and Psychological Testing* (2014), Standard 1.11 (evidence based on test content).
**Severity:** MAJOR.
**Finding:** The Cᵢ and Fₛ anchors are well-constructed on their face (behaviorally described, monotone, segment-relative), but they were written by the instrument's author, frozen, and used — with no independent judgment that the anchors (a) cover the construct domain, (b) are mutually exclusive, (c) are equally spaced enough for ±1 perturbation sweeps to mean anything. "Anchoring reduces subjectivity but cannot remove it" (§7) concedes the problem without addressing it. Note also that Cᵢ level 3 is a conjunction ("new mental model AND material costs AND loss of compatibility") while level 2 is a disjunction ("new mental model OR material costs") — a case with two of the three level-3 conditions has no home, which is a classic anchor-construction defect that a panel would catch.
**Fix:** Before Phase 1: recruit 5–8 judges with no PED exposure (mix of crypto-domain practitioners and measurement-literate social scientists); have each rate every anchor level of every rubric for relevance and clarity (4-point relevance scale); compute I-CVI per anchor and S-CVI/Ave per rubric; retain anchors at I-CVI ≥ 0.78, revise and re-rate below that; publish the panel composition, ratings, and revisions in the repo. Repair the Cᵢ 2/3 conjunction gap with an explicit rule (e.g., "any two of the three level-3 conditions → 3"). This is roughly two weeks of work and converts "published anchors" from a rhetorical asset into a defensible one.

### Gap 2. Three of six dimensions have incomplete or absent anchor sets

**Standard violated:** The program's own R3 ("anchored ordinal scales, defined below") and basic scale-construction practice: every scale point that can be assigned must be anchored (Krosnick & Presser 2010 on verbal labeling of all points).
**Severity:** MAJOR.
**Finding:** `rubrics-and-anchors.md` fully anchors Cᵢ and Fₛ only. Δc-ordinal defines endpoints only (0 and 4; 1–3 undefined). V defines endpoints only (0 = stable regime, 4 = acute crisis; 1–3 undefined). **U magnitude is "scored 0–4" with no anchors at all** — for the framework's self-declared most distinctive dimension. The ±1 sensitivity sweep and the F3 inter-rater condition are meaningless on scale points that do not exist: two raters cannot disagree "within rubric" on an unanchored point.
**Fix:** Write and freeze full five-point anchor sets for Δc-ordinal, V, and U magnitude before any further scoring run, and put them through the Gap 1 panel. Illustrative U anchors to adapt: 0 = no identifiable non-efficiency motive in any segment; 1 = minor narrative/community interest, no capital or behavior visibly moved by it; 2 = identifiable token-incentive or ideological flows material in one segment; 3 = non-efficiency motives are a primary stated/observed adoption driver in ≥2 segments (Tier 1–2 evidence of incentive-driven flows); 4 = adoption is predominantly non-efficiency-driven system-wide (incentive/ideological flows exceed organically motivated usage on R4-filtered measures). Analogous intermediate anchors for V (1 = normal regulatory ambiguity; 2 = active uncertainty in one major jurisdiction or adverse market regime; 3 = enforcement actions or contagion affecting the category) and Δc.

### Gap 3. Inter-rater reliability plan is categorically below field minimum, and what exists is not inter-rater reliability

**Standard violated:** (a) ≥2 independent raters, double-coding the corpus or ≥20–30% of it (content-analysis norm; Krippendorff 2004); (b) chance-corrected agreement statistics — quadratic-weighted Cohen's κ for ordinal scales or ICC(2,k) — with pre-declared thresholds (κ ≥ 0.61 "substantial," Landis & Koch 1977; ICC ≥ 0.75, Cicchetti 1994); (c) sample size adequate for a stable estimate — Koo & Li (2016) recommend ≥30 heterogeneous rating units and ≥3 raters for ICC studies; Bujang & Baharum (2017) give similar minima for κ; (d) rater independence from the instrument's author and from each other.
**Severity:** CRITICAL.
**Finding:** The entire reliability evidence base is BR-01/R1: **one** rater, which was (i) an AI session from **the same model family as the reference scorer** — correlated errors by construction, not an independent observation; (ii) **Tier B, not blind** — the rater identified Uniswap V3 *and its outcome*, and itself flagged recognition influence on exactly the borderline cells; (iii) graded PASS against "reference reads" that are the author's own scores — this is criterion agreement with the author's answer key, i.e., a **calibration-to-author check, not inter-rater reliability**; (iv) one case, two segments, two dimensions ≈ 4–6 ordinal cells — roughly an order of magnitude below the ≥30-unit minimum for any κ/ICC estimate; and no reliability statistic is named anywhere in the protocol (pass/fail verdict matching is not a chance-corrected statistic). "Target two raters; one is a valid pilot" concedes that even the *target* is below field minimum. The admin protocol's eligible-rater clause permits "a fresh AI session," which cannot satisfy independence when the reference scores are produced by the same or a related model.
**Field minimum to state plainly:** ≥2 human raters (3 preferred), independent of the author, Tier A (outcome-naive — which for Uniswap V3 and the other famous cases may require constructed/anonymized evidence packs), each double-coding all cells of all Phase 1 cases (3 cases × 3 segments × ~5 scored dimensions ≈ 45 cells, clearing the 30-unit floor), reported as quadratic-weighted κ (or ICC(2,k)) with 95% CI, pre-declared pass threshold κ ≥ 0.61 per dimension-set and ≥ 0.75 program-wide target.
**Fix:** (1) Re-label R1 in all documents as a *pilot calibration run*, not reliability evidence. (2) Amend the BR-01 protocol: raters must be human for the confirmatory runs; an AI rater is admissible only as a supplementary third rater and only from a different model family than the reference scorer, with family disclosed. (3) Anonymize evidence packs (strip protocol names, dates, identifying figures) so Tier A is achievable on famous cases — otherwise Tier A will never occur and the "open item" stays open forever. (4) Write the κ/ICC plan above into the protocol and freeze it. (5) Grade reliability on rater-vs-rater agreement, with author-reference agreement reported separately as validity-against-developer, clearly labeled as the weaker claim.

### Gap 4. U-durability classification rests on undefined magnitudes ("by multiples," "sharply," "decisive")

**Standard violated:** Operationalization standards for coding schemes (every classification criterion decidable by an independent coder from the written rule — Krippendorff 2004); the program's own R3 and the claim that durability is "ex ante, falsifiable."
**Severity:** MAJOR.
**Finding:** The four durability observables are the right kind of observables, but every one hides an unquantified threshold: emissions exceeding revenue "by multiples" (which multiple?); usage "concentrated" in one pool (what share?); liquidity exiting "sharply" on "marginal" APR reductions (what % exit, what % cut, what window?); "short-tenure" wallets (how short?). "Classification requires at least two decisive criteria" — *decisive* is undefined. As written, the Terra retrodiction the paper flags as registrable could be argued either way after the fact.
**Fix (freeze these or justified alternatives before Phase 1):** Mercenary signature thresholds — (1) trailing-90-day incentive outflows > **3×** organic fee revenue; (2) > **60%** of R4-filtered usage (or TVL) in a single subsidized contract/pool; (3) > **30%** of R4-filtered TVL exits within **30 days** of a ≥ **25%** relative cut in APR/emissions (scored on natural experiments or program-announced cuts); (4) median R4-filtered wallet tenure < **90 days** with > **50%** of exiting value held < 30 days. "Decisive" = the criterion's measured value clears its threshold with Tier 1–2 data; classification = mercenary if ≥2 criteria decisive mercenary and ≤1 decisive durable; symmetric for durable; otherwise "mixed, lean stated."

---

## Part 2 — Case-study methodology

### Gap 5. Case selection logic is diverse-case in name but confirmation-selected in practice

**Standard violated:** Yin (2018): multiple-case designs follow *replication logic* — literal replications (same result predicted) plus theoretical replications (contrasting results for theoretically anticipated reasons) — with rival explanations addressed per case; Seawright & Gerring (2008): the selection rationale must be stated in the typology's terms and its bias properties acknowledged.
**Severity:** MAJOR.
**Finding:** "Selected for outcome diversity" is a legitimate diverse-case rationale, and the inclusion of failure/partial cases (Terra, SushiSwap) is genuinely better than the field norm. But §2.5 admits the four §5 cases were "selected partly because each is unintelligible without U" — i.e., selected on the dependent construct the framework most wants to showcase. That is confirmation-biased sampling: cases where U is *not* needed are structurally excluded, so §5 cannot even in principle generate evidence about U's necessity. All cases are also maximally famous, which maximizes hindsight contamination that cutoff rules only partially control (the paper concedes this in §7 but does not adjust the design). The Solana counter-case registration and the random-sample battery are the correct remedies and should be promoted from "extensions" to Phase 1 obligations, not post-publication options.
**Fix:** (1) Re-describe §5 selection honestly as "illustrative cases chosen to exhibit each dimension's capacity to dominate" — hypothesis-generating exemplars, not a diverse-case sample. (2) Make the random-sample battery (n≈10 from the archived 2019–2021 snapshot) a *pre-condition* of Phase 2, not a post-publication extension, since it is the only selection procedure in the program that is not outcome-aware. (3) For each Phase 1 case, add a Yin-style rival-explanations section: state the strongest single-factor rival ex ante and what evidence would favor it (this is partially done via B1–B4, but per-case, in the write-up).

### Gap 6. "Hostile selection" is not a recognized design; rename and specify it

**Standard violated:** Established case-selection vocabulary: Eckstein (1975) crucial-case / least-likely case method; Gerring (2007) and Seawright & Gerring (2008) typology (deviant, most-similar, most-different, influential cases); George & Bennett (2005).
**Severity:** MINOR (terminology) / MAJOR (specification).
**Finding:** `METHODOLOGY.md` §3 references "the Oct 2026 EOS hostile-selection retrodiction" as though it were a standard design. No methodologist will recognize the term, and an unrecognized term invites the suspicion that it means "case picked informally to look tough." What the program is actually doing — choosing a case expected to *break* a hypothesis (here, the B5 compression claim) — is Eckstein's **least-likely case for the rival** / **crucial case** logic; the EOS–Solana pairing (similar adverse profiles, opposite outcomes) is a **most-similar-systems comparison** (Mill's method of difference) and is the strongest design element in the program. Specification problem: nothing in the audited documents states *how* EOS was selected (by what rule, from what candidate pool, chosen before or after the author knew how the compression test would land), so the "hostility" is unverifiable.
**Fix:** (1) Rename: "least-likely / crucial-case retrodiction" (cite Eckstein 1975; Gerring 2007), and describe EOS+Solana explicitly as a most-similar pair. (2) Add a frozen case-selection rule for any future "hostile" case: the candidate pool, the selection criterion (e.g., "the case in the pool whose cutoff-date profile maximally favors the reduced model B5"), and a timestamp showing selection preceded analysis. (3) In `analyses/T4` and the status note, state who selected EOS and when relative to the compression finding.

### Gap 7. No process-tracing evidentiary standards behind the "stated reasons" and mechanism claims

**Standard violated:** Process-tracing best practice: Van Evera (1997) test typology (hoop, smoking-gun, straw-in-the-wind, doubly decisive); Bennett & Checkel (2015) checklist — specify ex ante what evidence would count for and against each causal mechanism, and cast the evidence net to include disconfirming sources.
**Severity:** MAJOR.
**Finding:** The retrodictions are scored partly "in the stated reasons" (paper §6.1) — i.e., on mechanism, not just classification — but no document specifies what evidentiary test any mechanism claim must pass. Without ex ante evidence tests, mechanism narratives are freely constructible in either direction, and "the stated reasons" cannot be adjudicated (see also Gap 12).
**Fix:** For each Phase 1 case, register alongside the scores a short mechanism table: predicted mechanism → observable implications if true → observable implications if false → test type (hoop/smoking-gun). Example for the SushiSwap case: "mercenary-U mechanism predicts (hoop test) ≥X% of migrated LP capital returns to Uniswap within 90 days of SUSHI emission decline; observing durable retention above that fails the hoop and counts against the mechanism." Three to five rows per case is sufficient and makes the reasons scoreable.

---

## Part 3 — Pre-registration and failure conditions

### Gap 8. F2 is unfalsifiable as written: "pre-stated tolerances" are stated nowhere (the registry can therefore never fail on calibration)

**Standard violated:** Core pre-registration norm (OSF Preregistration template; AsPredicted Q5–Q7): the analysis plan must specify the statistic, the threshold, and the sample before data arrive. A failure condition referencing tolerances that do not exist is a null commitment — the program's central falsifiability claim rests on it.
**Severity:** CRITICAL.
**Finding:** Paper §6.3 and `METHODOLOGY.md` §5 both define F2 as overconfidence "beyond pre-stated tolerances." No tolerance, no reference forecast, no minimum sample, and no definition of "the registry's first cycle" appears in any audited document. Three choices are required and absent: (a) Brier score compared to *what*? (a Brier score is uninterpretable without a reference); (b) what calibration deviation counts as overconfidence, given tiny n; (c) how many resolved forecasts before F2 can be evaluated at all — with n = 1–5, any calibration verdict is noise, and Phase 2 currently commits to "at least one" forecast.
**Proposed concrete values (freeze these, or justified alternatives, before the first registry entry):**
- **Reference forecast for the Brier comparison.** Two frozen references, both scored on every entry: **(Ref-1, climatological)** the base rate of the entry's outcome class, estimated once from the archived 2019–2021 random-sample snapshot (e.g., "challenger flips incumbent on the registered metric within 18 months" base rate); where no base rate is estimable, Ref-1 defaults to **p = 0.5**. **(Ref-2, strongest-heuristic)** the B3 incumbent-persistence heuristic stated probabilistically at **p = 0.75** for "no flip" (or the B1–B4 heuristic pre-declared per entry as most applicable, at the same fixed 0.75). Primary comparison: **Brier Skill Score, BSS = 1 − BS_PED / BS_Ref-1**.
- **F2 firing rule.** F2 fires if, over the first cycle, **either** (i) **BSS < 0 against Ref-1** (PED is worse than the frozen base rate), **or** (ii) the **overconfidence gap** — mean stated probability of the predicted outcome minus the observed frequency of that outcome, pooled across entries with stated p ≥ 0.6 — exceeds **+0.20** when 10 ≤ n < 20 resolved entries, or **+0.15** when n ≥ 20. (Rationale: at p ≈ 0.75 and n = 10, the one-sided binomial standard error is ≈ 0.14, so a 0.20 tolerance is roughly a 1.5-SE exceedance — detectable signal, not noise; tightening to 0.15 at n = 20 tracks the shrinking SE. These are defensible, not sacred; the point is they must be *some* frozen numbers.)
- **Minimum sample and cycle definition.** "First cycle" = **the first 24 months of the registry or the first 10 resolved entries, whichever comes later**; F2 is *evaluable only at n ≥ 10 resolved entries* and the registry must therefore commit to registering **≥ 10 entries** (Phase 2's "at least one" is not a calibration program; per-segment or per-milestone sub-forecasts within an entry may count as separate scored forecasts if registered with their own numeric thresholds and resolution dates, which is the realistic way to reach n ≥ 10 in crypto's event rate). Before n = 10, Brier scores are published per entry but no calibration verdict — in either direction — may be claimed.

### Gap 9. F1 depends on an undefined "decision boundary," undefined success thresholds, and an unscoreable "outperform the baselines" clause

**Standard violated:** OSF/AsPredicted requirement to pre-specify the dependent variable's operationalization and the exact comparison that counts as success; also the program's own R2.
**Severity:** CRITICAL.
**Finding:** F1 requires "at least two of the three cases on the correct side of the decision boundary," but no document defines the decision boundary for an output vocabulary that is ordinal and directional (MIGRATE/SPLIT/RETAIN per segment). What system-level outcome counts as the case having "migrated"? Over what horizon? §4.5's "pre-defined success thresholds" are likewise never defined. The second F1 clause — "fail to outperform baselines B1–B5" — specifies no metric, no scoring unit, and no tie rule; with only 3 cases, ties with a lucky heuristic are the *expected* outcome, and "outperforms… in the stated reasons" (paper §6.1) is not scoreable by anyone but the author. Note also an asymmetry: B5 is declared "diagnostic, not adversarial" in §6.1/METHODOLOGY §3, but F1's bolded clause says failing to outperform **B1–B5** fires F1 — the two documents contradict each other on whether losing to B5 is failure or "compression."
**Proposed concrete values:**
- **Outcome mapping (freeze per case at registration):** a case resolves MIGRATE if the challenger's registered metric (R4-filtered) reaches ≥ **100%** of the incumbent's (a sustained flip, held ≥ **90 consecutive days**) within the registered horizon; RETAIN if the challenger never sustains ≥ **25%** of the incumbent's level; SPLIT otherwise. Horizon: **12 months** post-event for the SushiSwap case (already implied), **18 months** otherwise unless registered differently.
- **Scoring unit and baseline comparison:** primary unit = **segment-level directional verdicts** (3 cases × 3 segments = 9 units), not 3 case verdicts — this is the only way "strictly outperform" is statistically meaningful. PED must score **strictly more correct units than each of B1–B4** (each baseline applied mechanically to all 9 units under its own frozen operationalization — see Gap 15); a tie with any baseline on units is broken by Brier score on probabilistic restatements of each verdict (verdicts restated as registered probabilities at scoring time, before resolution data is consulted). **B5 is removed from the F1 failure clause** and handled solely under the re-registration-as-leaner-model rule, resolving the contradiction.
- **Drop or operationalize "in the stated reasons":** either delete the clause from the F1-adjacent claim, or implement Gap 7's mechanism tables and have a blinded third party (not the author) adjudicate each registered mechanism test as pass/fail from the resolved evidence.

### Gap 10. F3 names no rater count, no scoring unit, no disagreement threshold, and no statistic

**Standard violated:** Reliability-study pre-specification (as in Gap 3): raters, units, statistic, threshold, all ex ante.
**Severity:** CRITICAL.
**Finding:** F3 fires when "independent raters reach opposite directional conclusions from the same evidence" — but: how many raters? Opposite at which level (one cell? one segment? the system verdict)? Does one disagreeing pair on one case fire it, or is there a proportion? Is SPLIT "opposite" to anything? The BR-01 pass criteria partially operationalize one node, but BR-01 is an instrument-level check on one case, not the program-level F3 rule — and its own interpretation clause ("one Tier A PASS provisionally resolves the unstable verdict") lets a single rater extinguish the condition, which is the mirror image of the same under-specification.
**Proposed concrete values:** Directional scale is ordered MIGRATE > SPLIT > RETAIN; **"opposite" = MIGRATE vs RETAIN** (SPLIT is adjacent to both). Raters: ≥ **2 Tier A human raters** per Phase 1 case (Gap 3's protocol). **F3 fires if either:** (i) on **any** Phase 1 case, the independent raters' modal **system-level** verdict is opposite to the registered reference verdict, or two independent raters reach mutually opposite system-level verdicts; or (ii) quadratic-weighted κ across all ordinal cells of the Phase 1 battery (≥ 30 cells) is **< 0.40** (below "moderate"), with κ ≥ 0.61 the declared target. Segment-level opposite verdicts (not system-level) are logged and reported but fire F3 only if they occur on ≥ **1/3 of segment units** across the battery. Replace BR-01's "one Tier A PASS provisionally resolves" with "two concordant Tier A runs resolve; one run reduces but does not close the open item."

### Gap 11. The registry's timestamp authority is the author's own git history — not an independent registration

**Standard violated:** The defining property of OSF/AsPredicted/ClinicalTrials.gov registration: the timestamp and the frozen content are held by a **third party** the registrant cannot alter. TOP Guidelines Level 2+ (preregistration verified by an independent registry).
**Severity:** MAJOR.
**Finding:** `registry/README.md` is thoughtful (append-only, registered-before-publicized, conflict rule, scored-whatever-happens — rule 2's registry-grade entry checklist is genuinely better than most OSF preregs). But "Git history is the audit trail; a force-push voids the registry's credibility by definition" makes detection depend on someone else happening to hold an old clone. A self-hosted git repo is self-registration; for a single-author program with no institutional oversight (§7 Provenance), the independence of the timestamp is the whole game.
**Fix:** Dual-anchor every registration: (a) mirror each registry entry and each frozen methodology file as a time-stamped **OSF registration** (or Zenodo DOI deposit — both are free and third-party), linked from the repo; and/or (b) anchor each registration commit hash with **OpenTimestamps** (Bitcoin-anchored, fitting the domain) so any tampering is cryptographically detectable without relying on third-party clones. State in the README that the OSF/OTS anchor, not the git log, is the authoritative timestamp.

### Gap 12. Self-adjudication throughout: the author scores, grades, and adjudicates every test of the author's framework

**Standard violated:** Registered-report and clinical-trial norms separate the roles of investigator and outcome adjudicator (blinded endpoint adjudication); at minimum, pre-registration norms require adjudication rules mechanical enough that a third party reaches the same verdict.
**Severity:** MAJOR.
**Finding:** The BR-01 administrator grades raters against the author's reference reads; Phase 1 retrodictions will be scored by the author against boundaries the author sets; F1–F3 verdicts are declared by the author; the paper itself concedes "the single-author, self-reviewed pipeline" (§7). Several rules currently require judgment calls ("stated reasons," "decisive criteria," "unstable") that only the author can make — which, combined with the undefined quantities above, means every failure condition passes through the author's discretion.
**Fix:** (1) Close the undefined quantities (Gaps 8–10, 4, 13–16) so adjudication is mechanical — this is the primary mitigation. (2) Name one or two external adjudicators (identified at registration, no stake in the framework) who independently apply the frozen F1–F3 rules to the resolved evidence and whose verdicts are published alongside the author's; disagreements are reported, not reconciled silently. (3) BR-01 grading should be performable by anyone from the frozen criteria; have an external party re-grade R1 and all future runs as a check.

---

## Part 4 — Other named-but-undefined quantities and procedures

### Gap 13. τ (amortization time) — load-bearing, never valued

**Standard violated:** Model falsifiability (a forbidden outcome defined over an unspecified parameter forbids nothing); prereg specification of analysis-relevant constants.
**Severity:** MAJOR.
**Finding:** τ appears in the core model, in the Rationality Ratio denominator, and in forbidden outcome (iii) ("persistent non-migration across a full amortization horizon τ") — yet no document gives τ a value, a range, or an estimation procedure. Forbidden outcome (iii) therefore cannot be observed.
**Fix:** Freeze per-segment defaults with a stated estimation rationale, e.g., τ = **6 months** (retail; costs are mostly cognitive/one-off), **12 months** (professional; integration and strategy amortization), **24 months** (builders; audit and toolchain amortization), overridable per case only at registration time with Tier 1–3 justification.

### Gap 14. N_crit and γ — "category-specific judgments" with no procedure, no values, no judge

**Standard violated:** Operationalization completeness; the ratio bands (≪1, <1, ≈1, >1) that feed the model's gating term are entirely determined by an undefined denominator.
**Severity:** MAJOR.
**Finding:** Rubrics file: N is scored "relative to a category-specific critical-mass judgment N_crit" — whose judgment, made when, recorded where? A post-hoc N_crit converts the network term into a free parameter that can rationalize any case (exactly the degree of freedom R2 exists to kill). γ is likewise "to be estimated" with no estimator.
**Fix:** For each Phase 1 case, register N_crit as a numeric band **before** outcome-side data is consulted, with its Tier 1–2 basis (e.g., for a DEX category: N_crit band = TVL/liquidity depth at which median slippage on a reference trade size falls below the CEX benchmark). Record the band-assignment rule ("≈1" = within ±25% of band center) in the rubrics file. For Phase 1, γ may be declared qualitative (steep/moderate/flat, anchored) — but then remove cardinal-γ language from the model-testing claims until Phase 2 estimates it.

### Gap 15. Baselines B1–B4 are not mechanically applicable as written (undefined operationalizations invite hindsight fitting)

**Standard violated:** Comparative-forecast methodology (a baseline must be computable by algorithm from cutoff-date data alone — Tetlock/GJP practice; also R2).
**Severity:** MAJOR.
**Finding:** B2 "the protocol with the strongest distribution channel wins" has no metric for "strongest" — and since the known L2 outcome is that the distribution-rich entrant won, an unoperationalized B2 can be tuned after the fact to be as strong or weak a competitor as desired. B4 "pre-cutoff momentum trend continues" names no metric, window, or extrapolation rule. B1's "liquidity leader" metric (TVL? depth? which source?) and B3's incumbent definition are also unpinned.
**Fix:** Freeze: **B1** = leader in DefiLlama TVL (R4 caveats noted) at cutoff date retains #1 at horizon. **B2** = rank protocols by parent-platform verified MAU or exchange account count at cutoff (named source); top-ranked wins. **B3** = the protocol with ≥ 12 months' incumbency in category share at cutoff retains plurality share at horizon. **B4** = fit the cutoff-trailing **180-day** linear trend in log(share of registered metric); predicted leader at horizon = extrapolated leader. All four published with their cutoff-date inputs at registration.

### Gap 16. R4 quality filters: "activity thresholds" and "economic-weight filters" with no thresholds

**Standard violated:** Pre-specified exclusion criteria (AsPredicted Q6; OSF exclusion-criteria section). Filter choice is a researcher degree of freedom that directly moves N, the model's gating variable.
**Severity:** MAJOR.
**Finding:** R4 mandates filtering and dual reporting (good) but defines no filter. Different defensible filters produce N estimates differing by multiples; choosing the filter after seeing the case is silent p-hacking even with both figures reported.
**Fix:** Freeze a default filter set in METHODOLOGY.md: active address = ≥ **1 transaction in trailing 30 days** AND lifetime gas/fees paid ≥ **$1**; economic weight = addresses holding/moving ≥ **$100** equivalent; TVL filtering = exclude capital receiving incentive APR > **2×** the category's unincentivized median (counted separately as incentive-TVL); sybil clustering per a named published heuristic where feasible. Per-case deviations allowed only at registration with rationale.

### Gap 17. Tier 2 cross-check rule has no discrepancy tolerance or resolution rule

**Standard violated:** Data-quality procedure completeness (what happens when the two aggregators disagree?).
**Severity:** MINOR.
**Finding:** "Cross-check two aggregators for load-bearing figures" — no tolerance, no rule for disagreement.
**Fix:** Freeze: agreement within **±10%** → use primary source; divergence > 10% → report both, use the more conservative for the analysis's direction, and flag the figure; divergence > **25%** → the figure is not load-bearing-eligible without Tier 1 recomputation.

### Gap 18. Undefined program terms: "Gate A," "first cycle," Phase 2's conditionality

**Standard violated:** Prereg completeness; internal consistency of the registered documents.
**Severity:** MINOR.
**Finding:** `registry/README.md` says "the registry is empty at Gate A by design" — Gate A is defined in none of the audited documents. "The registry's first cycle" (F2) is undefined (addressed in Gap 8). "Conditional on Phase 1" (paper §6.2) never states which Phase 1 result unlocks Phase 2 — presumably "F1 did not fire," but it should say so.
**Fix:** Add a one-paragraph program glossary to METHODOLOGY.md defining Gate A (and any other gates), first cycle (per Gap 8), and the explicit Phase 1 → Phase 2 gate condition ("Phase 2 opens iff F1 and F3 did not fire on the Phase 1 battery").

### Gap 19. Sensitivity rule covers only single-point perturbations

**Standard violated:** Robustness-analysis practice for composite indicators (OECD/JRC Handbook on Composite Indicators): perturb jointly, not only one-at-a-time, because errors in correlated judgments co-occur.
**Severity:** MINOR.
**Finding:** The ±1 one-at-a-time sweep is good and unusually honest, but ordinal scoring errors are correlated across dimensions (a rater pessimistic about a protocol is pessimistic on Cᵢ and Fₛ together); one-at-a-time sweeps understate instability.
**Fix:** Add a registered joint perturbation: all 2-cell combinations of ±1 within a segment (tractable at this scale), or 1,000 random draws perturbing each cell ±1 with probability 1/3; report the fraction of draws that flip the directional verdict, with a frozen instability threshold (flip fraction > **25%** → unstable, feeds F3).

### Gap 20. Paper/file version inconsistency

**Standard violated:** Registration hygiene (the frozen artifact must be identifiable).
**Severity:** MINOR.
**Finding:** The file is named `PED_Main_Paper_v2.1.md` but its byline says "Draft v2.0," and METHODOLOGY.md declares itself "frozen as registered in Paper v2" — which v2? For a program whose credibility rests on frozen artifacts, version identity must be exact.
**Fix:** Reconcile version labels; have METHODOLOGY.md cite the specific commit hash (and, per Gap 11, OSF/OTS anchor) of the paper version it freezes against.

---

## Summary table

| # | Gap | Standard | Severity |
|---|---|---|---|
| 1 | No content-validity procedure for rubrics | Lawshe/Lynn CVI; AERA/APA/NCME | MAJOR |
| 2 | Missing anchors for U, V, Δc intermediate points | Scale-construction norms; own R3 | MAJOR |
| 3 | IRR evidence: 1 AI rater, same model family, non-blind, no statistic | Krippendorff; Koo & Li; Landis & Koch | CRITICAL |
| 4 | U-durability thresholds undefined ("multiples," "sharply," "decisive") | Krippendorff; own falsifiability claim | MAJOR |
| 5 | Confirmation-selected illustrative cases described as diverse-case | Yin replication logic; Seawright & Gerring | MAJOR |
| 6 | "Hostile selection" unrecognized; rename least-likely/crucial case; selection rule unstated | Eckstein; Gerring | MINOR/MAJOR |
| 7 | No process-tracing evidence tests behind mechanism scoring | Van Evera; Bennett & Checkel | MAJOR |
| 8 | F2 tolerances, reference forecast, min-n, cycle all undefined | OSF/AsPredicted specificity | CRITICAL |
| 9 | F1 decision boundary, success thresholds, baseline metric/tie rule undefined; B5 contradiction | OSF/AsPredicted; own R2 | CRITICAL |
| 10 | F3 rater count, unit, threshold, statistic undefined | Reliability prespecification | CRITICAL |
| 11 | Self-hosted git as sole timestamp authority | TOP/OSF third-party registration | MAJOR |
| 12 | Self-adjudication of all pass/fail verdicts | Blinded endpoint adjudication norms | MAJOR |
| 13 | τ never valued; forbidden outcome (iii) unobservable | Falsifiability; prereg constants | MAJOR |
| 14 | N_crit/γ are unrecorded judgments — free parameters | Operationalization; own R2 | MAJOR |
| 15 | Baselines B1–B4 not mechanically computable | GJP comparative-forecast practice | MAJOR |
| 16 | R4 filter thresholds unspecified | Pre-specified exclusion criteria | MAJOR |
| 17 | Aggregator cross-check tolerance undefined | Data-quality procedure completeness | MINOR |
| 18 | "Gate A," "first cycle," Phase-2 gate undefined | Prereg completeness | MINOR |
| 19 | Sensitivity sweep one-at-a-time only | OECD/JRC robustness practice | MINOR |
| 20 | Version-label inconsistency (v2.0 vs v2.1) | Registration hygiene | MINOR |

**Priority order:** fix Gaps 8–10 (the failure conditions) and Gap 3 (reliability) before anything else is registered — as written, the program's falsifiability is a claim about documents that do not yet contain the numbers that would make it true. Gaps 4, 13–16 are the remaining free parameters that must be frozen before Phase 1 under the program's own R2. Everything in this audit is fixable within the program's existing architecture; nothing here requires abandoning the design, only completing it.
