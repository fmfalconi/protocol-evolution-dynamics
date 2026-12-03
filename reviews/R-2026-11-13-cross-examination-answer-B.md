<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Reviewer answer B to the author's six cross-examination questions. Summary and dispositions: CROSS-EXAMINATION-2026-11-13.md, Addendum 15.

---

# PED — RESPONSE TO AUTHOR'S SIX POINTS
## Findings clarification and verdict reconsideration

**Materials re-examined:** Main Paper v2.3, repository v1.0-rc, methodology, registry, BR-01 instruments, analyses, verification log and published internal reviews.

**Repository SHA-256:**  
`3ad72dc8ff1d2b41cecc3b86bc7c101b6d4b2febab50ffd55a67650767ffbe45`

I have reopened the actual repository files rather than relying on my previous summaries. I also executed both included test suites.

My overall conclusion is that **some of my previous criticisms were incorrectly classified, some were preferences presented too strongly, and one important factual error in the paper deserves correction.** The author's objection is substantially justified.

I will address each point directly.

---

# 1. The record, stated for agreement or correction

Your summary is partly correct, but needs four corrections.

| Claim | My position | Clarification |
|---|---|---|
| Zero internal contradictions (S1/S2) | Not established | I did not complete the promised exhaustive proposition-graph audit. I cannot certify zero contradictions. |
| Full computational reproducibility on my execution | Partially confirmed | Both included software test suites now pass on my execution. This does not establish reproducibility of every empirical analysis. |
| No claim asserted beyond its evidence | Incorrect | There is at least one factual error and an empirical generalization whose support is narrower than its wording. |
| Three major-revision verdicts | Confirmed | All three referees recommended major revision. |
| Ten gaming findings | Incorrect count and characterization | The red-team report contained 15 numbered findings. Several were vulnerabilities, several were design preferences, and some were overstated. |
| Reception forecast: contested-but-credible | Incorrect | My actual previous verdict was **respected-niche**. |

### Computational reproduction: actual execution

I ran:

**Test 1**

```bash
cd /mnt/data/ped_release_audit/repo/tools
python test_rationality_ratio.py
```

Result:

`ALL TESTS PASS`

All 15 checks passed, including:

- Network gate boundaries.
- Monotonicity and boundedness.
- Numerical integration of the implementation-cost term.
- The Rationality Ratio equivalence.
- Domain restrictions.
- Ordinal-input protection.
- NaN rejection.
- The documented numerical example.

**Test 2**

```bash
cd /mnt/data/ped_release_audit/repo/tools
python test_independent_implementation.py
```

Result:

`ALL TESTS PASS`

The independent implementation compared 50,000 random draws against the production module.

- Divergences: 0.
- Worst relative difference: approximately \(4.014\times10^{-13}\).

There is one execution detail worth recording: running the first test from the repository root using `python tools/test_rationality_ratio.py` produces a failure because its subprocess expects `rationality_ratio.py` in the current working directory. Running it from `tools/`, as its instructions specify, passes.

**Corrected record:** The mathematical implementation and its two included test suites reproduce successfully. The empirical analyses have not thereby been independently reproduced.

### Overall correction

I accept the three major-revision recommendations as the actual referee record.

I do not accept the characterization that we established zero internal contradictions or completed full empirical reproducibility.

Those conclusions were not demonstrated.

---

# 2. Demonstrated defects versus preferences

This is where I agree most strongly with your challenge.

A research design can be less ambitious than I would prefer without being defective.

A model can be unvalidated without being erroneous.

A research program can have graduated consequences without being unfalsifiable.

I should have maintained these distinctions more rigorously.

## 2.1 Actual factual error

I found one clear sentence-level factual error in the current main paper.

**File:** `01_PED_Main_Paper_v2.3_read.pdf`  
**Location:** §1, Introduction.

Verbatim:

> "In the sixteen years since Bitcoin’s genesis block (Nakamoto, 2008), tens of thousands of cryptocurrency protocols have launched..."

The Bitcoin genesis block was created on 3 January 2009.

At the November 2026 publication date, approximately 17 years and 10 months had elapsed.

The sentence says sixteen years.

It also associates the genesis block with Nakamoto (2008), whereas 2008 is the year of the white paper, not the genesis block.

**Classification: Actual factual error.**

Suggested correction:

> "Nearly eighteen years after Bitcoin's genesis block in January 2009, tens of thousands of cryptocurrency protocols have launched..."

This is the clearest objective error I identified.

## 2.2 Empirical overgeneralization

**File:** `01_PED_Main_Paper_v2.3_read.pdf`  
**Location:** §2.4, Industry frameworks.

Verbatim:

> "the historical record suggests such attacks have produced little durable displacement of incumbents (industry post-mortems of the canonical case; Section 5 sources)"

The concern is the scope of the generalization.

The paragraph identifies SushiSwap's canonical attack and cites a quasi-experimental study of that attack.

The cited evidence may support a conclusion about the canonical case.

It does not, by itself, establish a general historical tendency across vampire attacks as a class.

I cannot establish that the sentence is factually false.

I can establish that its wording is broader than the specific evidence identified in the paragraph.

**Classification: Evidentiary overreach, not demonstrated factual falsity.**

Suggested correction:

> "The canonical SushiSwap case produced little durable displacement of its incumbent, although the broader generality of this pattern remains an empirical question."

That would be more defensible.

## 2.3 The Terra criticism was incorrectly carried forward

This is an important correction to my earlier reviews.

The older P8 review flagged:

> "Read through PED, the fragility was legible before the trigger in the configuration of U and its durability."

It correctly identified a contradiction with §3.5.

However, that is not the sentence in the current v2.3 main paper.

The current paper says:

> "Read through PED retrospectively, the fragility is visible in the configuration of U and its durability; whether it was legible ex ante is precisely the registered retrodiction question of Section 3.5."

This is materially different.

It explicitly distinguishes retrospective interpretation from ex-ante prediction.

The verification log also records the correction.

**I withdraw the earlier Terra contradiction finding as a defect in the current main paper.**

The calibration limitation remains, but it is disclosed.

## 2.4 The Base criticism was also partly superseded

The earlier criticism concerned the use of an exchange's reported account numbers as load-bearing evidence.

The current paper says:

> "The reading is a hypothesis, not a measurement — the distribution figure is company-reported (Tier 4, barred from load-bearing use by Section 4.2)"

It then requires the registered retrodiction to ground the mechanism in Tier 1–2 observables.

That is a proper qualification.

I withdraw the claim that the current paper straightforwardly violates its Tier 4 rule in this passage.

## 2.5 Classification of the remaining criticisms

Here is my corrected classification of the principal findings.

| Previous finding | Correct classification |
|---|---|
| U is not independently identified | Genuine identification limitation, disclosed by the paper |
| Six dimensions may overlap | Unresolved construct-validity question |
| Exogenous N limits dynamic tipping claims | Genuine modeling limitation, disclosed |
| Rationality Ratio is not independently novel | Contribution-assessment judgment |
| Terra thresholds were calibrated with Terra data | Disclosed limitation, not misconduct |
| Historical cases are outcome-aware | Disclosed limitation |
| Solana is not yet completed | Pending validation, not defect |
| Random battery is approximately ten cases | Design choice; statistical-power concern |
| Evidence packs need independent construction | Recommended safeguard |
| Rater independence needs further specification | Procedural improvement |
| Forecasts could be too easy | Genuine vulnerability in the current registry design |
| Phase 1 can remain uninitiated indefinitely | Genuine governance vulnerability |
| Model revisions are permitted | Legitimate scientific-development choice |
| Any single adverse result should terminate the program | Preference I should not have presented as necessary |

### My correction

Your reading is substantially right.

Most of the referee concerns were about limitations, unresolved identification, evidentiary strength and research preferences.

The red-team report identified some genuine vulnerabilities, particularly the activation deadline and forecast-design issues.

But it also overclassified legitimate research-design choices as exploits.

That distinction matters.

---

# 3. On graduated consequences

This is the strongest substantive objection to my red-team framing.

**I accept that I mischaracterized some graduated consequences as escape hatches.**

The package contains a genuine hierarchy of consequences.

It does not simply say that every adverse result can be ignored.

Consider the actual rules.

## 3.1 Compression

`methodology/METHODOLOGY.md`, §3:

> "compression on the blind random-sample battery withdraws the six-dimension claim — the framework re-registers as the leaner model, and that is published as the program's finding."

This is a substantive consequence.

If B5 performs sufficiently close to full PED, the six-dimensional necessity claim is withdrawn.

The research program is not permitted to retain that claim unchanged.

That is a meaningful falsification of a distinctive theoretical proposition.

## 3.2 Solana counter-case

Section 8.11 states:

> "A Solana system-level miss does not alone fire F1 — it is one case in the set's totals — but it carries its separately registered consequence: the six-dimensions-necessary claim, already held at case-set strength, is withdrawn to sufficiency-only."

This is also a genuine consequence.

The author does not get to preserve the stronger necessity claim after the specified adverse result.

The claim becomes weaker.

That is exactly how a graduated scientific program can operate.

## 3.3 F1

Section 8.11 states:

> "A Stage 1 FAILED ends the program's Phase 1 regardless of Stage 2 prospects; post-hoc rescue at either stage is prohibited by R2."

This is a terminal consequence for that Phase 1 configuration.

It is not an opportunity to reinterpret a failure as success.

## 3.4 F2

Section 8.7 and §5 establish that failure to meet the forecast-volume commitment produces:

> "F2's non-evaluability is itself published"

The consequence is not identical to scientific falsification.

But it is not a pass.

The package distinguishes FAILED, NON-EVALUABLE and PASSED AT REGISTERED STRENGTH.

That is methodologically appropriate.

### Is allowing a leaner successor model an escape?

Not necessarily.

A research program should be able to revise a theory after discovering that one of its components is unnecessary.

The essential requirement is that the failed proposition remains permanently withdrawn.

PED explicitly provides for this.

My previous attack on unlimited model succession was too broad.

A succession of models is not inherently an escape from falsification if:

- The failed configuration remains publicly failed.
- The withdrawn claims remain withdrawn.
- The successor is registered as a new configuration.
- Its claims are tested independently.

The package largely provides these protections.

I would still recommend a permanent model genealogy, but I classify that as a preference for stronger historical accountability, not a necessary condition for falsifiability.

### The question about a stricter published research program

You ask:

> "Name one published research program in any empirical field whose pre-registered failure conditions are stricter than the ones in this package. If you cannot, say so plainly."

**I cannot confidently name one.**

I know of clinical-trial protocols with stringent prespecified stopping boundaries, futility analyses and independent monitoring committees.

But that is not the same as demonstrating that a published theoretical research program has stricter preregistered falsification conditions than PED.

I will not manufacture a comparison to defend my previous verdict.

### My revised judgment

The graduated consequences are a legitimate design choice.

They do not, by themselves, undermine falsifiability.

Indeed, they may be more scientifically productive than terminating an entire research program whenever one subsidiary proposition fails.

**I withdraw the characterization of graduated consequences as escape hatches.**

---

# 4. The verdict-flip test

I will evaluate the five changes independently and then give the combined result.

## 4(a). Does the red-team verdict flip from YES to NO?

**No, not under the strict definition of empirical falsification.**

However, the nature of the vulnerability changes substantially.

The original problem was that the author could indefinitely postpone Phase 1 without an explicit adverse public status.

Your proposed 12-month rule changes that.

If recruitment fails, the program must publicly declare:

> Phase 1 non-initiated.

And the declaration receives the same prominence as a failure.

This removes the ability to represent indefinite non-initiation as ordinary ongoing progress.

But non-initiation is not empirical falsification of the theory.

It is an adverse program-status outcome.

There is an important distinction between:

1. Avoiding an adverse public accountability outcome.
2. Avoiding an empirical test that could falsify the theory.

Your change solves much of the first problem.

It does not guarantee the second will occur.

### Remaining vulnerabilities, ranked

These are the remaining mechanisms I would address.

| Rank | Remaining vulnerability | Why it survives | Minimal additional change |
|---:|---|---|---|
| 1 | Evidence-pack construction | The methodology specifies blinded raters and frozen packs but does not fully specify independent pack construction | Publish a source inventory, inclusion/exclusion log and evidence-pack hash; permit independent completeness review |
| 2 | Case-selection discretion | A snapshot hash does not necessarily establish the eligible population, exclusions or draw procedure | Publish eligibility rules, complete sampling frame, random seed and independent draw procedure |
| 3 | Adoption-metric discretion | Different adoption metrics can produce different migration outcomes | Require multiple registered adoption dimensions and publish conflicting outcomes |
| 4 | Forecast difficulty | Already-established thresholds and near-certainties can produce easy forecasts | Require unresolved events, minimum lead time and thresholds not already achieved |
| 5 | Rater selection | Recruitment can still produce sympathetic but technically qualified raters | Publish conflict disclosures and selection criteria; prohibit discretionary removal after scoring |
| 6 | Phase 1 activation after recruitment | Your deadline requires personnel to exist, but does not explicitly require registration immediately after they exist | Add a registration deadline after the reader and raters satisfy the gate |
| 7 | Forward registry activation | The F2 clock still starts with the first registry entry | Require the first entry by a fixed date or start the F2 clock from public release |
| 8 | U measurement discretion | Assessment windows, cohort construction and some denominators remain flexible | Freeze operational definitions before each case's outcome is inspected |

A clarification on rank 6:

Your proposed deadline says that the program declares Phase 1 non-initiated if the reader and raters do not exist within twelve months.

But it does not explicitly say that Phase 1 must be registered by that date if they do exist.

An author could recruit the required people shortly before the deadline and then postpone registration.

That is a narrow but real remaining activation gap.

### The verdict in two forms

| Question | Answer |
|---|---|
| Can the author silently postpone validation indefinitely? | No, under your proposed change |
| Can the author avoid empirical falsification indefinitely by accepting public non-initiation? | Yes |
| Can the author continue presenting the theory as having passed validation? | No, if the status rule is properly enforced |
| Does the proposed package become meaningfully more accountable? | Yes, substantially |

That is a much better architecture than the one I previously characterized.

---

## 4(b). Which referee concerns are addressed?

### Referee A — Economist

**Addressed:**

- The abstract's identification language becomes more appropriately qualified.
- The Terra calibration limitation becomes immediately visible.
- The distinction between proposed theory and demonstrated empirical results becomes clearer.

**Unresolved:**

- Whether the six dimensions are genuinely distinct.
- Whether U is independently identifiable.
- Whether the additive formulation is defensible.
- Whether exogenous N is sufficient for the theoretical ambitions.
- Whether the six-dimensional structure adds value beyond simpler alternatives.

**Recommendation: MAJOR REVISION remains.**

These are substantive theoretical questions, not presentation problems.

### Referee B — Domain practitioner

**Addressed:**

- Terra's calibration status becomes harder to misinterpret.
- The registry's unresolved forecasts become more accountable.
- The public can verify the exact historical snapshot and baseline state.

**Unresolved:**

- Solana remains an outstanding counter-case.
- The random-sample battery remains unexecuted.
- On-chain measurement ambiguity remains.
- Adoption metrics can still diverge.
- The transition from mercenary to durable U remains insufficiently demonstrated.

**Recommendation: MAJOR REVISION remains.**

The changes improve transparency, not empirical coverage.

### Referee C — Methodologist

**Addressed:**

- Indefinite recruitment silence becomes publicly accountable.
- The Terra calibration issue becomes prominent.
- Unresolved forecasts can no longer disappear harmlessly from evaluation.
- The initial registry and baseline state become independently identifiable.

**Unresolved:**

- Independent evidence-pack construction.
- Rater independence and appointment.
- Forecast difficulty.
- The actual execution of Phase 1.
- The actual execution of the forward registry.

**Recommendation: MAJOR REVISION remains.**

The proposed changes would make the validation program substantially more credible, but they do not constitute completed validation.

### Does any recommendation move?

No.

I would retain all three major-revision recommendations.

The changes improve the release and research governance.

They do not resolve the core theoretical and empirical concerns.

---

## 4(c). Does the reception verdict move?

**Yes.**

My previous actual verdict was:

**RESPECTED-NICHE.**

With all five changes implemented and independently verifiable, I would move the forecast to:

# CONTESTED-BUT-CREDIBLE

The reason is not that the theory becomes more correct.

It is that the public release becomes much harder to misrepresent.

A critic could still say:

- The model is not independently validated.
- The six dimensions may be unnecessary.
- The research is single-author.
- The identification problem remains.
- The case evidence is preliminary.

Those criticisms would remain legitimate.

But the package would be doing substantially more to distinguish non-initiation, non-evaluability, empirical failure and successful completion.

The hashes would establish the release baseline.

The explicit non-claims would reduce interpretive ambiguity.

The forecast rule would reduce the possibility of silently excluding unresolved predictions.

That is enough to improve the credibility of the research process.

It does not make PED an established theory.

---

## 4(d). Could any of the five changes weaken the package?

Yes. I identify three potential unintended consequences.

### 1. Penalizing unresolved forecasts

You propose:

> "unresolved forecasts above a pre-registered share at evaluation count against F2 rather than being excluded"

This improves accountability.

But it could create a new incentive to register only quickly resolving forecasts.

For example, an author might prefer:

- Whether a protocol reaches a particular TVL next quarter.

Over:

- Whether a protocol establishes durable adoption over three years.

The first is easier to resolve.

The second may be more theoretically important.

**Protection:** Set the unresolved-share threshold against a registered forecast horizon distribution, not simply a raw percentage across heterogeneous forecast types.

### 2. The 12-month deadline

A deadline creates pressure to recruit.

That is desirable.

But if the deadline is too rigid, the author could prioritize finding minimally qualifying people over finding genuinely independent and capable raters.

**Protection:** Preserve the right to declare non-initiation rather than lower the qualification standard.

The public declaration is preferable to rushed or compromised recruitment.

### 3. The non-claims box

This could become counterproductive if it is so extensive that the paper appears to be apologizing for its own existence.

The box should be concise.

It should distinguish:

- What the paper proposes.
- What it demonstrates.
- What remains untested.

It should not reproduce the entire limitations section.

### One additional observation about hashes

Publishing the empty B6 ledger hash and battery snapshot hash is useful.

But a hash establishes the identity of an artifact, not the validity of its contents.

The complete sampling frame and selection procedure still need to be available.

**None of these concerns outweighs the benefits of your proposed changes.**

---

# 5. The boundary of the mandate

I confirm that I understand the distinction.

Several remedies I previously suggested were preferences rather than repairs.

In particular:

### A. Terminating the entire program after any single adverse result

**Preference. Not a necessary repair.**

The package already has graduated consequences.

A counter-case miss can withdraw the necessity claim without destroying the entire framework.

Compression can withdraw six dimensions and lead to a leaner successor.

This is scientifically legitimate.

I withdraw the implication that all adverse results should terminate the entire research program.

### B. Requiring external administrators

**Preference. Not a necessary repair.**

External administration could improve independence.

But independent administration is not the only way to achieve credible testing.

A single-author research program can use transparent selection procedures, published raw records, conflict disclosures and independent replication.

I would recommend stronger independence protections.

I would not make external administration a condition of scientific validity.

### C. Abandoning graduated consequences

**Not recommended.**

Graduated consequences are one of the stronger features of PED.

They distinguish between:

- A failed model.
- A model with unnecessary dimensions.
- A model whose necessity claim is too strong.
- A program that has not generated enough evaluable evidence.

Those are different scientific outcomes.

Treating them all as equivalent failure would destroy useful information.

### D. What actually needs repairing?

I would limit mandatory repairs to:

1. The factual chronology error identified above.
2. The overgeneralized historical claim in §2.4.
3. The absence of a deadline for Phase 1 activation.
4. The absence of a deadline for the first forward-registry entry.
5. The remaining operational ambiguities in evidence selection and forecast eligibility, if the author wishes to claim those procedures are protected against discretionary influence.

The rest should be identified as research limitations, not defects.

---

# 6. Final standing question

You ask:

> "After your four reviews: name the single strongest sentence-level claim in the package that you believe is false. Not weakly supported, not optimistic — false."

My answer is:

**The sentence in §1 of the main paper:**

> "In the sixteen years since Bitcoin’s genesis block (Nakamoto, 2008), tens of thousands of cryptocurrency protocols have launched..."

The chronology is wrong.

The genesis block dates to January 2009, not 2008.

By November 2026, approximately seventeen years and ten months had elapsed, not sixteen.

This is a factual correction, not an opinion about the theory.

I do not identify a stronger sentence-level falsehood in the current v2.3 paper with sufficient confidence to label it false.

There are claims that are broader than their supporting evidence.

There are theoretical propositions that remain unidentified.

There are empirical conclusions that remain preliminary.

There are procedures that could be more tightly specified.

But those categories must not be confused with falsity.

---

# FINAL RECORD — CORRECTED ASSESSMENT

| Issue | Final position |
|---|---|
| Internal contradictions | No exhaustive zero-conflict finding established |
| Mathematical software | Both included test suites independently pass |
| Empirical reproducibility | Not established by those software tests |
| Sentence-level factual errors | One clear chronology error identified |
| Other evidentiary overreach | One historical generalization requires narrower wording |
| Terra ex-ante contradiction | Withdrawn; corrected in current v2.3 |
| Base Tier 4 criticism | Withdrawn as a direct rule violation; current text qualifies the claim |
| Three referee recommendations | Major revision, unchanged |
| Red-team activation criticism | Valid in the original release design |
| Graduated consequences | Legitimate; not an escape mechanism by themselves |
| Unlimited successor models | Legitimate in principle, provided failed claims remain withdrawn |
| Five proposed changes | Substantially improve release credibility |
| Revised reception forecast | Contested-but-credible |

## My final position

I think the most important correction to my previous work is conceptual.

**I was treating a research program's ability to survive by weakening its claims as evidence that it could not be falsified. That was too simplistic.**

Scientific research should be able to lose subsidiary claims, abandon unnecessary dimensions, and produce successor models.

The relevant question is whether the original claim is actually withdrawn when its registered consequence fires.

PED has made meaningful provisions for that.

The legitimate remaining concern is whether the program gets activated, whether its evidence is independently assembled, and whether its forecasts contain enough uncertainty to be informative.

Those are narrower and more defensible criticisms.

I would not recommend redesigning the entire research program.

I would recommend making the five proposed release changes, correcting the factual chronology, and tightening the two remaining operational areas identified above.

**The package does not need to be made more dramatic in its willingness to fail. It needs to make its existing commitments easier for strangers to verify.**