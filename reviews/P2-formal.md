# P2 — Formal audit of PED v2.1 (Sections 3.7, 3.8, 6; tools/rationality_ratio.py)

Referee scope: formal content only. Files audited: `/home/claude/paper-export/PED_Main_Paper_v2.1.md`, `/home/claude/ped-repo/tools/rationality_ratio.py` (executed; numerical checks reproduced below where load-bearing).

Model as stated: P = 1/(1+e^(−Z)), Z(t) = (1/V)[(Δc+U)(N/N_crit)^γ − Fs − Ci·e^(−t/τ)]; R = (Δc+U)/(Fs + Ci/τ).

---

## Defect 1 — The 1/V "option-value discount" is not an option-value discount (FATAL)

**Quoted passage (§3.7):** "The 1/V scaling implements an option-value discount rather than a fixed risk premium: rising uncertainty compresses Z toward zero and P toward one half — maximal indeterminacy, the deferral of commitment — rather than toward rejection, matching the behavior of adopters who wait out ambiguity they expect to resolve rather than refusing it outright; this reading follows the real-options analysis of irreversible investment under uncertainty (Dixit & Pindyck, 1994)."
**Quoted passage (§3.6):** "High V rationally delays commitment even when expected gains are positive — an option-value effect".

**Analysis.** Dividing a net-benefit index by a scale parameter inside a logistic is the textbook *noise/temperature* scaling of a random-utility (logit) model: V is the dispersion of an unmodeled utility shock, and V→∞ is choice-at-chance. It is not the Dixit–Pindyck mechanism, and three provable properties of the model contradict the claimed reading:

1. **The decision boundary is V-invariant.** sign(Z) = sign[(Δc+U)(N/N_crit)^γ − Fs − Ci e^(−t/τ)] for every V > 0, so the locus P = 1/2 does not move with V at all. The defining Dixit–Pindyck result is that uncertainty *moves the investment trigger*: the optimal threshold strictly exceeds the NPV = 0 (Marshallian) threshold and is strictly increasing in volatility. A specification in which no amount of uncertainty ever changes which side of the adoption boundary a case sits on implements no option value whatsoever.
2. **Uncertainty raises P for bad protocols.** For any configuration with Z < 0, ∂P/∂V > 0: increasing V pushes the adoption probability of a protocol with negative net fundamentals *up* toward 1/2. Under real-options logic, uncertainty plus irreversibility enlarges the inaction region and (weakly) lowers the probability of committing at any state, in both directions. The model does the opposite on the negative side.
3. **"Delays commitment even when expected gains are positive" is false in the model.** If the bracket is positive, P > 1/2 for every finite V; P is bounded below by 1/2 however large V becomes. The model can never make a positive-net-gain adopter defer (P < 1/2), which is precisely the behavior §3.6 attributes to it and precisely the behavior option-value theory produces. Also, "deferral" is a statement about timing, and V enters Z(t) with no time structure: compression toward P = 1/2 is a statement about *indeterminacy of the analyst's prediction*, not about the adopter waiting.

**Severity: FATAL** (to the claim of equivalence; the functional form itself is a legitimate logit-noise specification if described as such).
**Minimal fix.** Replace "implements an option-value discount" with the correct statement: 1/V is a precision/noise scaling in the random-utility sense (cite McFadden/discrete choice, not Dixit & Pindyck), under which V measures the dispersion of unmodeled utility, and P→1/2 means predictive indeterminacy, not deferral. If an option-value effect is wanted, it must enter as a V-increasing *threshold premium*, e.g. Z = (1/V)[(Δc+U)(·)^γ − Fs − Ci e^(−t/τ) − κ(V)] with κ(0)=0, κ′>0, which does move the boundary. Amend §3.6's sentence or flag it as a property the current form does not capture (it currently reads as a property of the model).

---

## Defect 2 — R is not "a static summary of the same structure"; R and Z embed inconsistent amortization and can give opposite verdicts (FATAL)

**Quoted passage (§3.7):** "A static summary of the same structure, useful as a decision heuristic when the network term is near unity, is the Rationality Ratio: R = (Δc+U)/(Fs + Ci/τ). R > 1 indicates that annualized benefits exceed annualized costs of switching".

**Derivation.** Set the network term to exactly 1. Then

- Z(t) > 0 ⟺ Δc + U > Fs + Ci·e^(−t/τ)
- R > 1 ⟺ Δc + U > Fs + Ci/τ.

These agree for all parameter values iff e^(−t/τ) = 1/τ, i.e. at the single instant **t\* = τ·ln τ** — which exists at positive t only when τ > 1 (for τ ≤ 1 the two criteria never coincide at any t ≥ 0). So R is not a static summary of Z; it is the sign of Z at one particular time. For τ > 1 the thresholds are strictly ordered, Fs < Fs + Ci/τ < Fs + Ci, so R > 1 neither implies adoption pressure at launch (Z(0) > 0 requires clearing the full stock Ci) nor is implied by long-run pressure (Z(∞) > 0 requires only clearing Fs).

The root cause is that the two objects amortize Ci inconsistently: R annualizes Ci into a **flow** Ci/τ, while Z subtracts the **remaining undepreciated stock** Ci·e^(−t/τ). A flow-consistent Z would subtract the instantaneous amortization flow (Ci/τ)·e^(−t/τ) (which integrates to Ci over [0,∞)); with that form, Z(0) > 0 ⟺ R > 1 exactly, and the "same structure" claim would be true at t = 0.

**Limiting contradictions.** τ→0⁺: R→0 ("never switch") while Z(t) → (1/V)[Δc+U−Fs] for any t > 0 (costs vanish instantly) — opposite verdicts. τ→∞: R → (Δc+U)/Fs, ignoring Ci entirely, while Z carries the full undecayed Ci forever — opposite errors.

**Numerical check** (values from the calculator's own docstring example, network term forced to 1, t = 0): Δc=800, U=400, Fs=500, Ci=2000, τ=3 gives R = 1.029 > 1 while the Z-bracket = 1200 − 500 − 2000 = **−1300** < 0. The heuristic and the model disagree on the sign of adoption pressure in the paper's own illustrative configuration, under exactly the "network term near unity" condition the paper states as R's domain of validity.

**Severity: FATAL** (the stated relationship between the paper's two formal objects is incorrect as stated).
**Minimal fix.** Either (a) change Z's cost term to (Ci/τ)e^(−t/τ) so that R > 1 ⟺ Z(0) > 0 when the network term is 1, and say exactly that; or (b) keep Z and restate R's relationship truthfully: "R > 1 ⟺ Z(t) > 0 at t = τ ln τ (τ > 1) when the network term equals 1; R is a long-run-leaning threshold intermediate between the launch criterion (Δc+U > Fs+Ci) and the asymptotic criterion (Δc+U > Fs)." Also mirror the fix in `rationality_ratio.py`, whose docstring presents the two formulas side by side with no warning that they can disagree in sign.

---

## Defect 3 — Dimensional inconsistency inside the Z bracket: flow minus stock (MATERIAL)

**Quoted passage (§3.7):** "Δc, U, and Fₛ are denominated in a common unit of net utility per user-period (cost savings plus monetized non-efficiency value), Cᵢ in that unit's stock equivalent, and V in the same unit as a volatility scale, so that Z is dimensionless as the logistic form requires."

**Analysis.** By the paper's own denominations, (Δc+U)(·)^γ − Fs is a **flow** (utility per user-period) and Ci·e^(−t/τ) is a **stock** (utility). A flow and a stock cannot be subtracted; the bracket has no well-defined unit, so "Z is dimensionless" cannot be secured by dividing by V, whose unit is itself unresolved (a flow's volatility or a stock's?). The inconsistency is the same one driving Defect 2. The only rescue — an implicit period normalization Δt = 1 so that flows and stocks are numerically commensurable — is an additional unstated assumption, and it makes Z depend on the arbitrary choice of period length (quarterly vs. annual accounting changes sign conclusions).

**Severity: MATERIAL.**
**Minimal fix.** State units consistently: either make the cost term a flow, (Ci/τ)e^(−t/τ) (also fixing Defect 2), or declare the period normalization explicitly and note that Z is not invariant to re-choosing the period.

---

## Defect 4 — The network term does not do what §3.7/§3.8 say it does: no gating above N_crit, sign-coupled amplification of disutility, and γ < 0 (which §3.4 contemplates) is explosive (FATAL)

**Quoted passages:**
- (§3.7) "that this benefit is realized only to the degree network effects permit, via the ratio term"
- (§3.4) "congestion makes γ effectively fall — or turn negative — near capacity limits"
- (§3.8) "because the network term compounds (assumption A3), early leads in N convert into durable advantages"
- (§3.4) "the critical-mass threshold N_crit marks where positive feedback becomes self-sustaining (Granovetter, 1978)"

**Analysis.**
1. **"Only to the degree network effects permit" is false for N > N_crit.** (N/N_crit)^γ > 1 there (γ > 0) and is unbounded in N: the term is an unbounded *amplifier*, not a realization fraction. For γ = 1.5 and N = 100·N_crit the gross benefit is multiplied by 1000. Nothing in the form caps realized benefit at the fundamental benefit, and no congestion ceiling exists — directly contradicting §3.4's own congestion claim, which a *constant* γ (the only thing A3 posits) cannot represent under any parameter value.
2. **Sign pathology.** The term multiplies (Δc+U) *including its sign*. If Δc+U < 0 — a configuration the paper itself uses (§5.1: Ethereum challengers' rivals, "Δc against newer layer-1 chains was strongly negative") — then a *smaller* network raises Z (the negative contribution is attenuated toward zero), i.e. the model predicts a protocol with negative gross utility is **more** adoptable the fewer users it has, and a large network drives its adoption probability to 0 faster. The verbal theory presupposes Δc+U ≥ 0; the form does not enforce it and the assumption is unstated (see Defect 6).
3. **γ < 0 is explosive.** §3.4 explicitly contemplates γ turning negative. Then (N/N_crit)^γ → ∞ as N → 0⁺: a protocol with vanishing adoption receives unbounded network benefit. Verified in the calculator: γ = −2, N = 10, N_crit = 200000 yields Z ≈ 1.6×10⁹, P = 1.0 (ten users ⇒ certain adoption); and N = 0 with γ < 0 raises an unhandled `ZeroDivisionError`. With γ = 0 and N = 0, Python evaluates 0.0\*\*0 = 1.0, silently granting the full network term to a protocol with zero users.
4. **"Positive feedback becomes self-sustaining" and "the network term compounds" are not properties of this model.** N(t) is an exogenous input; P feeds back into nothing. A static map from N to P cannot exhibit self-sustaining feedback, tipping, or compounding — those require a closure N′(t) = f(P, N) that is never specified. As written, N_crit is merely a normalizing constant in a power law (see Defect 7: it is not even separately identified), and nothing in the mathematics distinguishes it as a threshold: Z is smooth and has no distinguished behavior at N = N_crit whatsoever (for γ = 1 the term is linear through it).

**Severity: FATAL** for claims (1) and (4) as descriptions of the stated model; MATERIAL for (2) and (3) as unacknowledged pathologies.
**Minimal fix.** (1) Replace the ratio term with a bounded gate, e.g. g(N) = (N/N_crit)^γ / (1 + (N/N_crit)^γ) ∈ (0,1), which makes "realized only to the degree network effects permit" literally true and gives N_crit genuine threshold status (g = 1/2 there); (2) state Δc + U ≥ 0 as a domain restriction or gate costs and benefits symmetrically; (3) restrict γ > 0 and model congestion as a separate term rather than claiming constant-γ A3 covers it; (4) delete "compounds" and "self-sustaining" or add the dynamic closure that would earn them. In the calculator: reject γ ≤ 0 (or N = 0 with γ ≤ 0) explicitly rather than relying on Python's 0\*\*0 and ZeroDivisionError semantics.

---

## Defect 5 — Unacknowledged degenerate and limiting cases (MATERIAL)

The paper acknowledges only the V→∞ limit (and approvingly, see Defect 1). The following are all unflagged:

1. **V → 0⁺:** Z → ±∞, P → 1 or 0. Zero uncertainty makes adoption *certain* on an arbitrarily small net benefit ε > 0 at t = 0 — no coordination friction, no time-to-adopt. (Calculator: V = 10⁻¹², positive bracket ⇒ P = 1.0 exactly; with a negative bracket the same inputs crash with an unhandled `OverflowError` in `math.exp(-z)` for Z < ≈ −709 — a reachable bug for any large-|Z| input.)
2. **Fs + Ci/τ → 0:** R is undefined (division by zero). The paper's own ordinal anchor set includes Fs = 0 ("no organized opposition"), and Ci → 0 is the paper's own description of Base's user-side onboarding ("near-zero Cᵢ", §5.4) — so the heuristic blows up exactly in the frictionless configurations the paper treats as decisive. The calculator refuses denom ≤ 0 but the paper never states the restriction.
3. **t → 0 with the stated reading of P:** §3.7 defines P as "the probability that the coordination transition is under way or completed by t". A "by t" probability of a (partly) absorbing event must start near 0 and the "completed by t" component must be nondecreasing in t; the model's P(0) = 1/(1+e^(−Z(0))) can take any value in (0,1) — in particular > 1/2 at the instant of launch — and P(t) declines whenever N(t) declines. The logistic is in Z, not a distribution over time; the "by t" language is formally unsupported. (Weaker reading "transition under way at t" is coherent but is not what is written.)
4. **τ ≤ 1** makes the R↔Z correspondence time t\* = τ ln τ nonpositive (Defect 2); **τ → 0 / τ → ∞** produce the opposite-verdict limits derived there.
5. **N = 0 / γ ≤ 0** pathologies: Defect 4(3).

**Severity: MATERIAL** (each is a silent domain restriction; none is in §3.7, §7, or the assumptions list).
**Minimal fix.** Add a domain paragraph to §3.7: V > 0 bounded away from 0, γ > 0, τ > 1 (or re-derive for τ ≤ 1), Fs + Ci/τ > 0, Δc+U ≥ 0, and either re-word P as an instantaneous pressure index or impose the monotonicity needed for the "by t" reading. In the calculator: clamp/guard `math.exp(-z)` (e.g. compute P via `math.exp(z)/(1+math.exp(z))` branch or clip |Z|), and validate γ.

---

## Defect 6 — The assumptions list A1–A5 is materially incomplete (MATERIAL)

**Quoted passage (§3.7):** "The model's functional form embodies five assumptions, listed here as assumptions and flagged for testing rather than asserted as facts: (A1) linear additivity of Δc and U … (A2) parameter independence … (A3) a power-law network term … (A4) exponential amortization of Cᵢ; (A5) within-segment homogeneity".

The functional form embeds at least seven further assumptions not on the list:

- **A6 (sign):** Δc + U ≥ 0, required for the network-gating interpretation (Defect 4.2).
- **A7 (asymmetric gating):** network effects scale *benefits only* — Fs and Ci are outside the ratio term. Substantively strong and contradicted by the paper's own mechanisms: §3.3's Lindy effect makes Fs network/tenure-dependent, §3.2 says tooling maturity (an N-driven, not t-driven, process) collapses Cᵢ.
- **A8 (time-invariance):** Δc, U, Fs, V, γ, N_crit are constants in t, though §3.1 calls Δc "a trajectory, not a snapshot," §3.3 says exploits raise Fs, and §3.4 says γ falls near capacity.
- **A9 (calendar amortization):** Cᵢ decays with elapsed time per se, independent of adoption — vs. §3.2's own claim that it decays "as tooling, documentation, and custody infrastructure mature," which is an N-process.
- **A10 (exogenous N / no feedback):** P does not feed back into N; without this the tipping/compounding language of §3.8 is unfounded (Defect 4.4), and with it that language is false.
- **A11 (symmetric logistic, zero status-quo threshold):** P = 1/2 exactly at zero net benefit — no incumbency asymmetry, which the entire cited switching-cost literature argues against; plus the logistic (vs. probit etc.) error-shape choice.
- **A12 (pure scale uncertainty):** V divides the whole bracket — uncertainty affects only decisiveness, never the location of the boundary (Defect 1.1). This is the strongest behavioral assumption in the model and it is nowhere flagged.

Also unstated: the probability's sample space. Under A5 (homogeneous segments), a representative-agent logit yields a deterministic aggregate by the law of large numbers; a *system-level* P requires a common (aggregate) shock, which is never posited.

**Severity: MATERIAL** — the paper's stated epistemic contract is that "every functional-form assumption [is] stated as an assumption" (§1.2); as shown, roughly half are not.
**Minimal fix.** Extend the list with A6–A12 (or restructure: "the form additionally imposes sign, gating-asymmetry, time-invariance, exogeneity, symmetry, and scale-uncertainty restrictions"), and delete or qualify the §1.2/§3.7 claims of completeness.

---

## Defect 7 — The parameters are not jointly identifiable, even in principle, from the named data sources (FATAL)

**Quoted passages:** (§3) "The dimensions are chosen to be separately estimable from public data"; (§4.3) "numeric calibration of the full model is the job of the validation program"; (§4.5/§6) "Brier score and calibration for probabilistic forecasts (70% events should occur about 70% of the time)"; (§6.2) "applied to at least one unresolved protocol competition".

Structural confounds, independent of data quantity:

1. **Global scale:** Z is invariant under (Δc, U, Fs, Ci, V) → (λΔc, λU, λFs, λCi, λV) for any λ > 0. Only ratios to V are identified; the "common unit of net utility" has no observable anchor for U, Fs, or V, so the level normalization is arbitrary.
2. **Δc + U:** the two enter Z and R only as a sum. Within any case, U is identified only as a residual after an independent cardinal measurement of Δc — i.e., U absorbs *all* misspecification of A1–A12 by construction. The paper's "most distinctive claim" (U as a "first-class, estimable determinant") therefore cannot be separated, inside this model, from specification error.
3. **(Δc+U) vs. N_crit:** (Δc+U)(N/N_crit)^γ = [(Δc+U)·N_crit^(−γ)]·N^γ. Only γ (the elasticity in ln N) and the composite level A ≡ (Δc+U)N_crit^(−γ) are identified from any amount of (N, outcome) variation; "high benefit, high threshold" and "low benefit, low threshold" are observationally equivalent along a one-parameter manifold. N_crit — load-bearing in §3.8 and in forbidden outcome (i) ("R < 1 and N well below N_crit") — is not an estimable quantity in this parameterization.
4. **Fs vs. Ci e^(−t/τ):** at any single observation date they enter as one sum; separating level (Fs), scale (Ci), and decay (τ) requires a long panel of outcomes at fixed other parameters — unavailable when each case supplies essentially one resolution event. Forbidden outcome (iii) ("across a full amortization horizon τ") is conditioned on a parameter the data cannot pin down.
5. **V and the link scale:** with binary outcomes, the scale of Z (hence V) is identified only through probabilistic calibration — which requires many scored forecasts. The program commits to **three** retrodictions (§6.1) and "**at least one**" forward forecast (§6.2). The §4.5 calibration metric ("70% events should occur about 70% of the time") is statistically vacuous at n ≤ 4, and F2's "pre-stated tolerances" are never stated.
6. **No cardinal source exists for U, Fs, V in the paper's own hierarchy.** §4.1 Tier 1–2 sources yield N, liquidity, fees (Δc components), and some U-durability observables; Fs, most of U, and V are Tier 3, and §4.3/R3 confine Tier 3 evidence to **ordinal** scales. The project's own calculator then (correctly) declares the formulas "defined ONLY for CARDINAL inputs" and refuses rubric scores. The conjunction is a closed loop: the model's quantitative validation requires cardinal U, Fs, V; the methodology prohibits deriving cardinal U, Fs, V from the only sources that can measure them. As specified, the full model can never legally be run on real data under the paper's own rules.

**Severity: FATAL** for "separately estimable from public data" and for the feasibility of the §6 quantitative program as specified; the directional/ordinal program is unaffected.
**Minimal fix.** (a) Fix a normalization (e.g. V ≡ 1, or Δc in verified cost-savings units with U, Fs, Ci expressed as multiples of measured Δc); (b) reparameterize the network term as A·N^γ and drop N_crit from estimable claims, or define N_crit by an independent operational criterion; (c) state explicitly that U is a residual and what that implies for falsifiability; (d) either name a cardinalization procedure for Tier 3 dimensions or demote §4.5's Brier/calibration machinery to the (currently hypothetical) regime where one exists, and state the minimum forecast count at which calibration becomes assessable; (e) state F2's tolerances and §4.5's "pre-defined success thresholds" or mark both as to-be-registered.

---

## Defect 8 — §3.8's "What the model forbids" is not derivable from the model and contains an unfalsifiability escape (MATERIAL)

**Quoted passage (§3.8):** "(i) sustained mainstream-segment migration to a protocol with R < 1 and N well below N_crit, absent identifiable utility subsidy".

**Analysis.** First, as shown in Defect 2, R < 1 does not imply Z < 0 at any t except t\* = τ ln τ, so the model as stated does not forbid (i): configurations exist with R < 1 and Z(t) > 0 for all t beyond t\* (e.g. Fs small, Ci large, τ > 1). Second, "utility subsidy" is a component of U, which is already inside R; a migration observed under R < 1 can always be attributed post hoc to an "identifiable utility subsidy," i.e. to a mis-measured U — the clause converts the prohibition into a tautology. Third, (i) depends on N_crit and (iii) on τ, neither identifiable (Defect 7.3–7.4), so neither prohibition is operational. Fourth, under the model nothing is strictly "forbidden": P ∈ (0,1) always, so any single outcome has positive likelihood; the prohibitions are at best low-probability events, and no probability threshold is declared.

**Severity: MATERIAL.**
**Minimal fix.** Restate each forbidden outcome as a pre-registered low-probability event with a declared threshold (e.g. "the model assigns P < 0.2 and the event occurs"), define the subsidy clause ex ante as part of the U measurement (not an ex post escape), and replace the R < 1 criterion with the Z-sign criterion it is meant to proxy.

---

## Defect 9 — Calculator defects (MATERIAL, as the repository's only executable embodiment of the model)

File: `/home/claude/ped-repo/tools/rationality_ratio.py`. The ordinal-rule guard, the v ≤ 0 and denom ≤ 0 checks, and the R1/R3 reminders are sound and commendable. Remaining defects, all verified by execution:

1. `adoption_pressure`: `math.exp(-z)` raises an unhandled `OverflowError` for Z < ≈ −709 (reachable: small V, negative bracket). Fix: branch on sign of z or clip.
2. No validation of `gamma`: γ < 0 with N > 0 silently produces the explosive values of Defect 4.3 (P = 1.0 for N = 10); γ < 0 with N = 0 raises `ZeroDivisionError`; γ = 0 with N = 0 silently returns network term 1.0 via Python's 0.0\*\*0 = 1.0. Fix: require γ > 0 (or document and handle N = 0 / γ ≤ 0 explicitly).
3. `tau` accepts 0 and negatives (τ = 0: `ZeroDivisionError` in both functions; τ < 0: Ci *grows* without bound in Z and R's denominator can flip sign, silently inverting the verdict). Fix: require τ > 0, and warn for τ ≤ 1 where the R↔Z correspondence time is nonpositive (Defect 2).
4. The docstring presents R and Z/P as two views of one structure with no warning that they can disagree in sign; indeed the docstring's own example prints "R = 1.029 (benefits exceed annualized switching costs)" directly above "P(adoption) = 0.003" with no comment. Fix: one docstring line: "R and the sign of Z can disagree except at t = τ ln τ with network term 1; see paper §3.7 erratum."

---

## Defect 10 — Cosmetic inconsistencies (COSMETIC)

1. **Quoted passage (byline):** "Draft v2.0 — prepared for preprint submission" in a file named `PED_Main_Paper_v2.1.md`. Fix: reconcile version labels.
2. **Quoted passage (§3.7):** "R > 1 indicates that annualized benefits exceed annualized costs" — the model's time unit is the unnamed "user-period" (calculator default τ = 3 "periods"); "annualized" is correct only if the period is declared to be a year. Fix: "per-period" or fix the period.
3. **Quoted passage (§3.7):** "τ is the characteristic amortization time over which one-time implementation costs are effectively written off" — under exponential decay only 63% is written off at t = τ; "characteristic time" is fine, "written off" overstates. Fix: "written down by a factor 1/e."
4. Ci is claimed to "typically decay over time" in §3.2 *and* is multiplied by its own decay factor in Z — if the Ci parameter is itself estimated as time-varying, decay is double-counted. Fix: one sentence stating Ci in Z is the launch-date stock.

---

## Summary verdict

The ordinal-honesty methodology (§4) and the calculator's refusal discipline are genuinely above field standard. The formal core is not sound as stated: the two headline interpretive claims of §3.7 — that 1/V "implements an option-value discount" (Defect 1) and that R is "a static summary of the same structure" (Defect 2) — are both provably false of the written equations; the network term does not have the gating, threshold, or feedback properties §3.7–3.8 ascribe to it (Defect 4); the Z bracket is dimensionally inconsistent under the paper's own unit declarations (Defect 3); the assumption list omits about half of the functional form's real content (Defect 6); and the model's parameters are not jointly identifiable from the named data sources even in principle, with the paper's own integrity rules closing the only route to cardinal estimation of U, Fs, and V (Defect 7). None of these is fatal to the *directional* program, which never runs the formulas; all are fatal to presenting the current equations as the quantitative object the §6 validation program will test. The minimal global fix is a revised §3.7 with corrected interpretation, a bounded network gate, a flow-consistent cost term, the extended assumption list, an explicit identification section, and matching guards in the calculator — followed by re-registration, as §6.3's own rules would require for any revised model.
