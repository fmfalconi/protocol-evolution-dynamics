<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Re-review by model family B. Build reviewed: repo zip b7850c33…6dde. Adjudicated in R-2026-11-15-referee-adjudication.md. Dispositions: Addendum 17.

---

# Independent review: PED Final Pack v2.3 / Repository v1.0-rc

**Reviewed repository freeze:** `b7850c333b84118418136ce190ba7a599b96e6a808111e811c1086319ad66dde`  
**Outer archive SHA-256:** `8d40af6e91d41447c47ac1f1bb235e68b2717fee3df5f566483e9c2a48fa3c6a`

I treated the package as unverified on receipt. The repository hash above identifies the exact nested repository version reviewed. I did not accept the package’s own review history, test claims, or prior findings as proof; I checked the relevant source documents, reproduced the included tests, and independently checked several load-bearing empirical claims against external sources.

---

# PHASE 0 — Intake and integrity

## 0.1 Received archive

| Item | Bytes | SHA-256 | Integrity |
|---|---:|---|---|
| `PED_Final_Pack_v2.3_v1.0rc(2).zip` | 897,085 | `8d40af6e91d41447c47ac1f1bb235e68b2717fee3df5f566483e9c2a48fa3c6a` | Readable; ZIP test passed |

The outer archive contains six files. One of those is a nested repository ZIP. I independently computed the SHA-256 of every file in both archives.

## 0.2 Outer archive inventory

| File | Bytes | Independently computed SHA-256 |
|---|---:|---|
| `00_Author_Read_Cover_v3.pdf` | 38,554 | `113570c61398e9445ecc1afc2f0f85b57e1024c41ac6a2037f2ffee6377acb0b` |
| `01_PED_Main_Paper_v2.3_read.pdf` | 163,296 | `d0bd682556a3021fc32c9ea09cc309adda9a32040b8fdeed6d53ca0eda20d806` |
| `02_PED_Evaluation_Kill_Tests.pdf` | 162,927 | `f459e452c5057cc406a6bdb71d74b5f7f05f7d5ceab9deaf3e3ccdac6f309b2d` |
| `03_PED_Repository_Compilation_v1.0rc.pdf` | 424,712 | `1cdfea6f9df9488ce82bb7912a090cd3025e44b8c53013eb8d87e3435c59183b` |
| `ped-repo-v1.0-rc.zip` | 187,910 | `b7850c333b84118418136ce190ba7a599b96e6a808111e811c1086319ad66dde` |
| `MANIFEST.txt` | 1,129 | `be1bc699e2ef4d7f432cf958dc66ac7d2a8a0cffab01f1967c2a54f92db501ee` |

The outer archive’s ZIP integrity test returned `None`: no corrupt member was detected.

## 0.3 Nested repository inventory

The nested repository contains 42 ZIP entries: 33 regular files and 9 directory entries. There are no further nested archives. All 33 regular files were readable, and the nested ZIP integrity test passed.

| File inside `ped-repo-v1.0-rc.zip` | Bytes | SHA-256 |
|---|---:|---|
| `methodology/rubrics-and-anchors.md` | 4,900 | `0a6da10260a05f34849dc07c2b53df95ae33320793925a21fcdc0756955bce71` |
| `methodology/METHODOLOGY.md` | 28,649 | `bc8d0983acd96a3064e448eeaf2fb31c09a147d0f304d6f603b9c974d03786dc` |
| `CITATION.cff` | 641 | `442d3c7b2b8bc4b8453f2b828cc9c8b3e56bef79667943af6f9b598fe9639cfb` |
| `DISCLOSURE.md` | 2,567 | `af136cf7b87d64b8d324eed58ec770e40e0b09fb6bcb46c188dc0507e46c870a` |
| `README.md` | 10,149 | `5879a03f8b2dc3b660c5884ceef7173c20680b58c97f5b3c5d58739444bcbf1e` |
| `reviews/P6-reproduction.md` | 24,559 | `81e3904f83ada55e811ae9fb03bdd47f23bf212c9a2cb95834bb5dfc81b93418` |
| `reviews/P2-formal.md` | 26,703 | `600947b3ec2c0949c46ad4e07c4b80d44fc4a60d4b9d515c4055d140b9fd76ea` |
| `reviews/IR-01-referee-report.md` | 15,845 | `b00298fc0bf902e3287598751d21d8771b993cd4653e72b0b8a5104b0e83fd33` |
| `reviews/P4-methods.md` | 36,935 | `4ba44889d04ff5855c96c2d977c7a83c3f26720e79ffbaab64ce70b12cb982f4` |
| `reviews/P5-legal.md` | 32,262 | `bc2191a25f13d0068f2c0e7bd588d7bf7bf5b05b0f672ae39ad678b1d525d068` |
| `reviews/P1-prior-art.md` | 27,663 | `91f164d19499a504f0d8bc82433be2a2f97482998f6764b15786d41c30c8afb8` |
| `reviews/V3-fallacy-review-2026-11-05.md` | 26,545 | `fb678d4f02276184aad1bad23178856b5304181417e2010be0ff15d7de966b45` |
| `reviews/CROSS-EXAMINATION-2026-11-13.md` | 4,120 | `30758f6299fb16dbc9349d688b069d5ff90b5db1c6372c73b89d83390f506c42` |
| `reviews/P8-claims-tone.md` | 17,201 | `b31d3eb939903b4632a215790ca0f279d6eb4b8c485ef7b3cf24ac4349e10921` |
| `reviews/P3-remaining-cases.md` | 24,028 | `dc8c3f40254d38be9d6f7a0d2cfedf3d34f38fb39f9fb7f551587d185c06fb4f` |
| `reviews/P7-hostile-take.md` | 15,067 | `1127c37429b579bbba1e92e76768ebb9282d1cdd85b12475930b5729e85ed37a` |
| `reviews/V2-citation-verification-2026-11-05.md` | 7,537 | `bc527876d1be3550f6ac06b73a845a38c42fa1c5633137c754a0a4cb273d73bf` |
| `reviews/V1-math-verification-2026-11-05.md` | 11,124 | `d3d64d71ac950af07ebc51716c91e1ce2373fc4bfba4c00a62246e55b8fa6894` |
| `LICENSE` | 1,222 | `a03cbff944d936824f17b73c637973be925f33377bdab64a037b9fea1f32ac76` |
| `templates/retrodiction-template.md` | 1,284 | `c32823fcaf57d63f5005a0539582d82c5fc78c857cfcd0fc1c0a3bab0d4dbf5b` |
| `instruments/BR-01/rater-pack.md` | 8,638 | `5a5a5c86d11a437febbe6ba13681e345634cebe66606a0fc53fa2f3e90232376` |
| `instruments/BR-01/admin-protocol.md` | 3,053 | `481af50e7a7ebb6df74993363dee6f3f78b9b59cd542324653d1dacd161243ff` |
| `registry/README.md` | 1,808 | `84fb654a0dc4d44b578b53b40740d53540fa7b3caba3b6053c5120ab0fe2a1f5` |
| `registry/entries/.gitkeep` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `analyses/T4-eos-hostile-selection-retrodiction.md` | 12,886 | `c52bf0a0b22dc045ad3f466d2563b2ad28802f3d5a4396a36e360d34bfcdcef3` |
| `analyses/README.md` | 3,773 | `73da9fc62246a7d19e3b42d0c478281872a4a0a8240532047abba8898f241bbd` |
| `analyses/T1-terra-u-durability-kill-test.md` | 10,697 | `2f8792ad8ce7aa74800d022feb5e52f1bc77a7150f87d53c99e8b104cb1df571` |
| `analyses/VERIFICATION-LOG.md` | 42,548 | `745190bf01db380b30150820bd7fd15b3e3722adc6898eba337dcecb9f16747a` |
| `analyses/T2-sushiswap-directional-retrodiction.md` | 5,097 | `8b762c91a4d512524ec6c16de44e209d68b68d6ab8ee84e393c9aa5f9ea2b65e` |
| `analyses/T3-baseline-ablation-scoreboard.md` | 6,048 | `ac24e09f9a23f4b061afe563f5dcf2e53687ac5ee3d5c5e62c0683f55c187276` |
| `tools/rationality_ratio.py` | 10,518 | `335fe8ae2e85eeb3111254caaad541c45574798ffde02abcef5f19821a7ec92c` |
| `tools/test_independent_implementation.py` | 5,747 | `132ca931ea1c71fb184b07224ce9c634b657908cb002f4b9044569589325a532` |
| `tools/test_rationality_ratio.py` | 3,990 | `ff763615792973e75f60ca384941176636dd2e9f1afba849a32840ed20190ea3` |

## 0.4 Manifest verification

`MANIFEST.txt` states:

> “Frozen November 14, 2026 · VERIFICATION-LOG Addenda 1–16 complete · Test suites pass (17/17, 6/6)”

It also states:

> “This archive is the PRE-RELEASE pack: public release … has not yet occurred.”

The five payload hashes printed in the manifest—the four PDFs and nested repository ZIP—**all match** my independent computations. The nested repository ZIP hash also matches the stated freeze hash. I computed the manifest’s own SHA-256, although the manifest does not claim to self-hash.

**Phase 0 result: no findings.** No unreadable or corrupted files were encountered. No manifest mismatch was found.

The four PDFs were rendered and visually inspected. They contain 68 pages in total: cover 2, main paper 16, evaluation/kill tests 11, repository compilation 39. I found no page-level clipping, overlap, or unreadable-glyph issue. The evaluation/kill-test PDF carries a historical-snapshot banner; the cover does not, which is addressed below as a version-presentation limitation.

---

# PHASE 1 — Integrity

## 1.1 Proposition graph: binding nodes and cross-location checks

I treated each repeated model definition, threshold, status, decision rule, dated commitment, and empirical figure as a node, then compared the locations that state, restate, implement, or depend on it.

| Proposition family | Principal locations compared | Result |
|---|---|---|
| Six dimensions and symbols | Main paper §§1–3; `README.md` dimensions table; `rubrics-and-anchors.md` | **Agreement.** The same six dimensions and symbols recur. |
| Logistic model and network gate | Main paper §3.7; `METHODOLOGY.md` opening model form; `tools/rationality_ratio.py` docstring and functions | **Form agrees**, with a boundary error in the paper’s reciprocal theorem at N=0. |
| Domain restrictions | Main paper §3.7; `METHODOLOGY.md` opening; Python module docstring and public functions | **Declared domain agrees on paper**, but the importable API does not enforce it uniformly. |
| Rationality Ratio | Main paper §3.7; Python function and docstring; automated tests | **Algebra agrees on N>0.** The theorem’s stated domain is too broad. |
| Dimensional consistency | Main paper §3.7 and cost amortization term | **Pass.** The terms entering Z are dimensionally compatible under the stated units. |
| U durability thresholds | `METHODOLOGY.md` §8.1; `rubrics-and-anchors.md`; T1 analysis; verification log | **Threshold values agree.** Terra is expressly calibration-only for the numeric thresholds. |
| τ defaults, Ncrit, probability threshold | `METHODOLOGY.md` §§8.2–8.3; paper model section | **Agreement.** τ defaults are 6/12/24 months; Ncrit is case-specific; the disfavoured-outcome threshold is P≤0.2. |
| R4 activity definition | `METHODOLOGY.md` §2; `rubrics-and-anchors.md`; case analysis procedures | **Agreement on default threshold.** The exact clustering implementation remains discretionary. |
| B1–B6 baselines and abstention | `METHODOLOGY.md` §§3, 8.9–8.12; `README.md` validation summary; analyses | **Rules substantially agree.** `—` scores zero and PED must call every case. |
| F1–F3 failure rules | `METHODOLOGY.md` §§5, 8.7–8.12; `README.md`; paper §6 | **Rules agree.** No executable F1–F3 scoring engine is included. |
| Forecast volume and deadlines | `METHODOLOGY.md` §8.13; `README.md` Phase 2 summary; registry README | **Agreement.** The first registry entry, forecast volume, and resolution deadlines are stated consistently. |
| Case roles and evidentiary status | `analyses/README.md`; `README.md`; paper §5; T1–T4 | **Agreement.** T1 is the Terra calibration case; T2 is outcome-aware; T3 is a historical pre-B6 scoreboard; T4 is an illustration. |
| Source-status classifications | `analyses/VERIFICATION-LOG.md`; T1; paper §5 | **The open-source issues are disclosed.** Some are expressly declared release-pass blockers. |
| Dated commitments | Cover, verification-log addenda, methodology, README, manifest | **No impossible sequence found.** The cover is a stale, unlabelled snapshot within a later package. |
| Cross-references | Nine explicit relative Markdown links; associated analysis/review targets | **All nine resolve.** No broken relative Markdown link was found. |

### Mathematical reconstruction

Write:

- \(A=\Delta c+U\), with \(A\geq0\);
- \(D=F_s+C_i/\tau\), with \(D>0\);
- \(V>0\);
- \(g(N)\in[0,1)\).

At \(t=0\),

\[
Z(0)=\frac{A g(N)-D}{V}.
\]

Since \(R=A/D\), for **N>0**, where \(g(N)>0\),

\[
Z(0)>0
\iff A g(N)>D
\iff Rg(N)>1
\iff R>\frac{1}{g(N)}.
\]

That derivation is correct on N>0.

At **N=0**, however, the package specifies \(g(0)=0\). Therefore

\[
Z(0)=\frac{-D}{V}<0,
\]

while \(1/g(0)\) is undefined. The reciprocal inequality cannot be a valid equivalence over the whole stated domain N≥0.

The cost term also passes reconstruction:

\[
\int_0^\infty \frac{C_i}{\tau}e^{-t/\tau}\,dt=C_i.
\]

The dimensional definitions are coherent: the recurring benefit/resistance terms and amortized implementation-cost flow share a per-user-period unit; Z is dimensionless after division by V.

## 1.2 Phase 1 findings

| ID | Severity | Classification | Finding and verbatim evidence |
|---|---|---|---|
| P1-01 | **Critical** | **ERROR** | **The launch-condition theorem is undefined at N=0, although N=0 is in the registered domain.** `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, lines 422–423: “g ∈ [0,1) on the registered domain N ≥ 0, with g = 0 only at N = 0”. The same paper, lines 452–453: “Z(0) > 0 if and only if R > 1/g(N).” At N=0, the left side is strictly false because \(D,V>0\), while the right side divides by zero. The repository code’s docstring independently narrows the exact correspondence to “every point of the domain with N > 0” (`tools/rationality_ratio.py`, lines 12–14), confirming that the paper’s theorem statement is overbroad. |
| P1-02 | **High** | **ERROR** | **README misidentifies the source of tamper evidence.** `README.md`, line 15: “forward predictions are tamper-evidently timestamped by git history.” But `registry/README.md`, line 11: “git history alone is not the tamper-evidence claim; the external anchors are.” These statements cannot both be right. Git history is described as the audit trail; OpenTimestamps provides the external anchor. |
| P1-03 | **High** | **ERROR** | **The public Python API does not consistently enforce its own declared domain.** `tools/rationality_ratio.py`, lines 42–44: “Domain restrictions … Fₛ + Cᵢ/τ > 0 … Violations are refused, not silently computed.” `adoption_pressure()` checks V, τ, t, and A6 but does not check \(F_s+C_i/\tau>0\) (lines 94–105). `network_gate()` and `rationality_ratio()` also fail to reject non-finite inputs consistently. Exact reproduction is below. |
| P1-04 | **Moderate** | **ERROR** | **One automated test has a boolean-precedence false-positive path.** `tools/test_rationality_ratio.py`, line 47: `r.returncode == 2 and "ORDINAL" in r.stderr.upper() or "ordinal" in r.stderr`. Python evaluates this as `(returncode == 2 and uppercase_match) or lowercase_match`. Thus the test can pass with the wrong exit code. Exact reproduction is below. |
| P1-05 | **Low** | **DISCLOSED LIMITATION** | **The cover is a dated but unlabelled historical snapshot in the final pack.** `00_Author_Read_Cover_v3.pdf`, line 8: “November 5, 2026 · Paper Draft v2.3 · Repository v1.0-rc”; lines 61–62: “Changes from here come only from your read and the named human reader.” The later `analyses/VERIFICATION-LOG.md`, Addenda 15 and 16 (November 13–14), record further cold-reader/master-review changes. The cover is dated, so this is not an impossible chronology; it should nevertheless be marked historical/superseded, as the separate evaluation PDF already is. |

### Exact reproduction: API domain defect

From the extracted repository:

```bash
cd /mnt/data/ped_audit/extracted/nested_repo/tools

python - <<'PY'
from rationality_ratio import rationality_ratio, network_gate, adoption_pressure

print('ratio_nan=', rationality_ratio(float('nan'), 0.0, 1.0, 0.0, 1.0))
print('ratio_inf=', rationality_ratio(float('inf'), 0.0, 1.0, 0.0, 1.0))
print('gate_nan=', network_gate(float('nan'), 1.0, 1.0))
print('bad_denominator=', adoption_pressure(
    2.0, 0.0, -1.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0
))
PY
```

Actual output:

```text
ratio_nan= nan
ratio_inf= inf
gate_nan= nan
bad_denominator= (2.0, 0.8807970779778823, 0.5)
```

The last call has \(F_s+C_i/\tau=-1\), violating the stated positive-denominator domain, yet `adoption_pressure()` returns a finite Z, probability, and gate. This is a demonstrated API defect, not a hypothetical edge case. The CLI has additional validation, but direct imports do not receive equivalent protection.

### Exact reproduction: test-oracle defect

From the same `tools` directory:

```bash
python - <<'PY'
from types import SimpleNamespace

r = SimpleNamespace(returncode=0, stderr='ordinal')
print(r.returncode == 2 and "ORDINAL" in r.stderr.upper() or "ordinal" in r.stderr)
PY
```

Actual output:

```text
True
```

A simulated command that exits successfully is accepted as “CLI refuses rubric-score pattern” solely because stderr contains `ordinal`. The current CLI does refuse the pattern; this finding is that the **test does not reliably prove it**.

### Test execution results

I ran both included suites:

```bash
cd /mnt/data/ped_audit/extracted/nested_repo/tools
python test_rationality_ratio.py
python test_independent_implementation.py
```

`test_rationality_ratio.py` produced **17 PASS results**, including gate properties, cost integration, the positive-N theorem check over 20,000 random draws, sigmoid behaviour, domain guards, CLI refusals, and the example calculation. It ended with:

```text
ALL TESTS PASS
```

`test_independent_implementation.py` produced:

```text
PASS  independent transcription vs production module: 50000 draws, 0 divergences, worst rel diff 4.014e-13
PASS  g(N_crit) = 1/2 (paper §3.7)
PASS  g(0) = 0 on the registered domain
PASS  docstring example from paper equations: Z(1) = -2.815
PASS  docstring example from paper equations: P = 0.057
PASS  Z(0)>0 <=> R>1/g on the independent implementation (5k draws)

ALL TESTS PASS
```

The two test suites are genuinely reproducible on their tested inputs. Their green result does not cure P1-01, P1-03, or P1-04. In particular, the random-draw equivalence tests use strictly positive N; they do not test the theorem’s N=0 boundary.

**Other Phase 1 results:** no further duplicated numeric-threshold mismatch was found in the proposition families listed above. No other broken relative Markdown link was found. The critical internal inconsistency is the boundary theorem; the other three ERROR findings concern repository wording and code/test contracts.

---

# PHASE 2 — Substance: three independent referee reports

## Referee A — Formal theorist

**Crisp account of the claim**

PED proposes a reduced-form model of protocol adoption in which six dimensions—efficiency, implementation cost, resistance, network position, non-efficiency utility, and uncertainty—combine into an additive index passed through a logistic link. Its distinctive claim is that non-efficiency utility, especially its durability, should be treated as a measurable determinant rather than discarded as noise. The paper does not claim empirical validation; it proposes a test programme.

### Concerns

| Severity | Classification | Concern and verbatim evidence |
|---|---|---|
| Major | **DISCLOSED LIMITATION** | **The formal structure is static, not a model of endogenous adoption dynamics.** `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, lines 473–475: “A9) exogenous N — adoption probability does not feed back into network size, so the model is a static map from conditions to pressure, and genuine tipping dynamics would require a feedback closure N′ = f(P, N) that is not specified here.” The title and terminology may suggest dynamics; the actual formal object is an instantaneous pressure index conditional on N. |
| Major | **DISCLOSED LIMITATION** | **The six dimensions are not all separately identified from adoption observations.** `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, lines 481–489: “Δc and U enter only as a sum, so within any single case U is identified only as a residual after an independent cardinal measurement of Δc”; and “Ncrit is weakly identified from adoption data alone”. This is a material restriction on the paper’s earlier description that dimensions are “separately estimable from public data” (same PDF, §3, lines 260–263). The later identification section narrows that claim, but the practical burden of independent Δc measurement is high. |
| Major | **DISCLOSED LIMITATION** | **The formal contribution is mainly a synthesis and operationalization of existing components, not a new microfoundation.** `01_PED_Main_Paper_v2.3_read.pdf`, §2.1, lines 140–151: “UTAUT2 … is a direct antecedent of PED’s U”; “The Bass diffusion model … supplies the S-curve mathematics that PED’s logistic form inherits”; PED’s stated contribution is “to decompose the adoption pressure inside the curve into separately estimable components.” Section 2.2 also identifies prior network-externality, switching-cost, standards-diffusion, and platform-market literatures (lines 156–167). The paper is unusually candid about its lineage. The remaining question is whether the conjunction yields genuinely new discriminating predictions. |
| Minor | **PREFERENCE** | A formal comparison with more established alternatives would make the contribution easier to assess. The paper itself identifies TAM/UTAUT2, push–pull–mooring, Bass, network externalities, switching-cost economics, and platform theory, but does not run a head-to-head formal or predictive comparison against hazard/survival or discrete-choice alternatives. A comparison table is a design recommendation, not a defect in the equations. |

### Questions for the author

1. Which prediction follows from PED that does not follow from UTAUT2 plus switching costs plus network externalities?
2. How will U be measured independently of Δc, rather than becoming a residual that absorbs misspecification?
3. What empirical evidence would justify moving from the current static index to the “dynamics” implied by the title?
4. Why should the logistic link and asymmetric network gate be preferred to competing functional forms once the first discovery-grade data exist?

**Recommendation: REJECT** as a standalone formal-theory contribution for a selective theory venue.

**Single decisive reason:** the paper presently offers a reduced-form synthesis with a partly underidentified distinctive component, not a newly derived dynamic adoption theory. That is a limitation of the proposed contribution, not a claim that the authors have concealed.

---

## Referee B — Domain practitioner

**Crisp account of the claim**

PED argues that protocol adoption cannot be judged from performance or TVL alone. It must account for segment-specific friction, incumbency, network position, environmental uncertainty, and whether non-efficiency incentives are durable or subsidy-dependent. The practical promise is a repeatable, public-data-based diagnostic and a test of whether it improves on simple heuristics.

### Concerns

| Severity | Classification | Concern and verbatim evidence |
|---|---|---|
| Major | **DISCLOSED LIMITATION** | **The activity proxy is an address-month proxy, not a human-adoption measure.** `methodology/METHODOLOGY.md`, §2, line 25: “an address-month counts as active at ≥5 transactions and ≥$100 of economic weight; cluster-filtered where tooling permits”. This is a useful noise filter, but it does not establish that each counted address represents a distinct human, independent economic actor, or durable user. A 2020 EOSIO measurement study found thousands of bot accounts, exceeding 30% of accounts in its studied platform population. That is not proof of the same rate in every chain; it is a concrete warning that account activity and human adoption are not equivalent. [DOI](https://doi.org/10.1145/3410048.3410096) |
| Major | **DISCLOSED LIMITATION** | **Terra is a strong illustration of the fragility mechanism but not an independent test of the numeric U thresholds.** `analyses/T1-terra-u-durability-kill-test.md`, lines 25–31, calls the concentration criterion “decisive, conditional on the registered cutoff-date recomputation” and the verdict “PASSED” with the concentration result conditional. `methodology/METHODOLOGY.md`, §8.1, line 78, explicitly says Terra is the “calibration case” and “permanently ineligible as a test” of those thresholds. The broader Terra narrative is directionally consistent with independent research: the NBER account describes the three-day May 2022 collapse, Anchor’s high yield, the May 7 moves by large holders, and the run dynamics. But that corroboration does not remove the need to recompute the precise concentration statistic at the registered cutoff. [National Bureau of Economic Research](https://www.nber.org/papers/w31160) |
| Major | **DISCLOSED LIMITATION** | **The Uniswap V3 evidence is accurately qualified but narrow.** `01_PED_Main_Paper_v2.3_read.pdf`, §5.3, lines 681–685, says roughly half of providers in a “17-pool, May–September 2021 sample” underperformed passive holding, then explicitly marks the LP-side efficiency claim as overstated and bases the professional segment’s case on trader-side execution and fee capture. The underlying study reports $199.3m in fees against $260.1m in impermanent loss across 17 pools, covering 43% of TVL; secondary coverage reports 49.5% of providers in that sample had negative returns relative to holding. This is a meaningful sample, not a universal estimate for all Uniswap V3 LPs, time periods, or professional strategies. [arXiv](https://arxiv.org/abs/2111.09192) |
| Minor | **DISCLOSED LIMITATION** | **The SushiSwap narrative correctly acknowledges that the attack did not simply displace the incumbent.** `analyses/T2-sushiswap-directional-retrodiction.md`, lines 17–21, describes the temporary liquidity migration and reversal, rather than claiming a clean permanent takeover. A later Journal of Operations Management study finds no significant effect on Uniswap’s deposit-side liquidity from the vampire attack and a significant increase in incumbent trading volume. This supports the paper’s caution, while underscoring that TVL movement and platform competition are not the same outcome. [Wiley Online Library](https://onlinelibrary.wiley.com/doi/10.1002/joom.1343?af=R) |
| Minor | **DISCLOSED LIMITATION** | **The Base distribution mechanism is correctly presented as a hypothesis, not an established causal explanation.** `01_PED_Main_Paper_v2.3_read.pdf`, §5.4, lines 710–715, calls the mechanism “a hypothesis, not a measurement” and says the distribution figure is Tier 4 and “barred from load-bearing use”. External reporting supports the descriptive Base growth figures, including its TVL lead in October 2024 and its subsequent leadership across several Layer 2 measures in 2025; it does not by itself prove the proposed causal channel. [The Block](https://www.theblock.co/news/ecosystems/2024-10-15-base-becomes-largest-ethereum-rollup-by-total-value-locked-surpassing-arbitrum-321011) |
| Minor | **PREFERENCE** | The U instrument would benefit from a more detailed accounting protocol for “organic protocol revenue”, incentive emissions, and the relevant liquidity denominator. `methodology/METHODOLOGY.md`, §8.1, lines 71–74, fixes the thresholds, but a reader would benefit from explicit treatment of fee rebates, treasury transfers, token valuation conventions, and the denominator used when a case has multiple incentive programmes. That would reduce interpretation variance; the current text does not establish that the resulting classifications are false. |

### Case accuracy and completeness

- **Terra:** The description of Anchor’s high yield, concentration, subsidy dependence, and May 2022 run is broadly consistent with the independent literature. The package correctly distinguishes the fragility classification from a claim that PED predicted the final-week trigger or collapse date. The concentration recomputation and some underlying financial figures remain unresolved in the package.
- **Uniswap V3:** The paper does not hide the LP-return problem. It narrows the professional case to trader-side execution and fee capture. That is more careful than treating capital efficiency as uniformly delivered LP benefit. Its sample remains a historical 17-pool window.
- **SushiSwap:** The account is suitably qualified. The later published study supports the claim that the vampire attack did not significantly displace incumbent liquidity provision and increased incumbent trading volume.
- **Base:** The descriptive TVL/users/activity narrative has external support. The paper properly labels the distribution mechanism as a hypothesis pending the retrodiction’s stronger evidence.
- **EOS:** The repository uses it as an illustration, not an independent discovery test. Its own discussion of bot-heavy activity is especially relevant to the limits of address counts. The published EOSIO bot research supports the general caution, not every specific figure or classification in the package.

### Questions for the author

1. What exact address-clustering algorithm, software version, and data fields will be used for each chain?
2. How will you distinguish users, bots, smart contracts, exchange custody, and incentive-farming addresses?
3. What is the precise, reproducible accounting definition of organic protocol revenue and incentive emissions?
4. Which segment’s data supports the professional-LP interpretation in the Uniswap case?
5. What is the complete inclusion/exclusion rule for failed, delisted, abandoned, or data-poor protocols in the random battery?

**Recommendation: MAJOR REVISION.**

**Single decisive reason:** the constructs are useful for domain analysis, but several key observables are still proxies whose validity depends on implementation choices not yet fully pinned down.

---

## Referee C — Methodologist

**Crisp account of the claim**

PED has not yet validated its framework. Instead, it proposes a staged programme intended to make the framework lose: narrated cases provide calibration, Solana and a random historical sample provide discovery-grade evidence, baselines compete against PED, independent raters assess directional scoring, forecasts are evaluated, and failed claims are withdrawn rather than rescued by post-hoc parameter adjustment.

### Concerns

| Severity | Classification | Concern and verbatim evidence |
|---|---|---|
| Major | **DISCLOSED LIMITATION** | **The methodology is not yet frozen or registered.** `methodology/METHODOLOGY.md`, line 3: “Status: to be frozen at Phase 1 registration — not yet frozen.” `README.md`, line 92: “Phase 1 (to be registered — not yet initiated)”. Therefore the file contains proposed pre-commitments, not yet a completed public preregistration. This is accurately disclosed but material to how much protection they currently provide. |
| Major | **DISCLOSED LIMITATION** | **Raters are blinded to paper narratives, not necessarily to case identity or outcome.** `methodology/METHODOLOGY.md`, §8.7, line 107, requires raters “blinded to the paper’s §2.4 and §5 narratives.” `instruments/BR-01/rater-pack.md`, line 9, explicitly permits a rater who recognizes the protocol or knows how adoption played out to complete the exercise if they disclose it. `admin-protocol.md`, lines 11 and 27, records a Tier B pilot who identified Uniswap V3 and its outcome. That pilot is correctly excluded from reliability claims, but the Phase 1 wording does not require every F1 scorer to be Tier A/outcome-naive. |
| Major | **DISCLOSED LIMITATION** | **The package includes a calculator test suite, not an executable evaluation engine for F1–F3.** `README.md`, line 11, says the package demonstrates computational reproducibility and “nothing empirical,” and that discovery-grade testing exists only from Phase 1 registration onward. The F1 scoring procedure is specified in prose in `METHODOLOGY.md` §§8.9–8.11. That is not inherently wrong—manual research protocols can be valid—but a stranger cannot currently rerun a complete F1–F3 pipeline from supplied code. |
| Major | **DISCLOSED LIMITATION** | **The sampling frame and evidence-pack construction artifacts do not yet exist in the public package.** `methodology/METHODOLOGY.md`, §8.13, line 154, says they will be “Published at release”: the complete battery sampling frame, frozen snapshot hash, random draw procedure, source inventory, inclusion/exclusion log, and sealed evidence-pack hash. The promise is specific, but these artifacts are not available to inspect now. |
| Minor | **PREFERENCE** | **F2 measures calibration, not a positive level of forecast skill.** `methodology/METHODOLOGY.md`, §5, line 48, makes F2 fail if Brier Skill Score is below zero or overconfidence exceeds the specified tolerance. A score of zero is not failure. The verification log’s Addendum 16, line 224, says a positive-skill bar was considered and declined because F2 is registered as a calibration test. This is a defensible design choice; I would prefer a separate positive-skill criterion if the programme wants to claim predictive superiority. |
| Minor | **PREFERENCE** | The F1 comparison uses directional correct/incorrect calls over a small historical sample. `methodology/METHODOLOGY.md`, §8.9, line 121, specifies a 1/0 score and strict totals over the discovery-grade set. A power or uncertainty analysis and a wider sample would improve interpretation. That is a recommendation for stronger inference, not evidence that the current rule is invalid. |

### Can the validation programme genuinely kill the core claim?

**Yes, for some of the programme’s central claims.** The consequences are not cosmetic:

- `METHODOLOGY.md`, §8.10, line 125: if compression is found, “the six-dimension claim is withdrawn”.
- §8.11, line 132: a Solana miss carries the separately registered consequence that “the six-dimensions-necessary claim … is withdrawn to sufficiency-only”.
- §8.11, lines 131–133: F1 can fail at Stage 1 or Stage 2, and “post-hoc rescue … is prohibited”.
- §5, line 51: “Failures are published with the same prominence as successes.”

Those are real claim-level losses. They should not be described as escape hatches merely because the programme permits a weaker revised model to be registered afterward.

The limitation is that the test programme is not yet active, and its evaluation is not fully protected against author non-performance or all forms of scorer outcome awareness. F2 is also a calibration test, not a strong predictive-skill test.

### Questions for the author

1. Will F1 scorers be required to be outcome-naive, or only blind to the paper’s case narratives?
2. Where will original rater sheets be timestamped before the author has access to the scores?
3. What are the fixed deadlines for completing Stage 1, Stage 2, and F3 scoring after Phase 1 registration?
4. What independent check establishes that the random sample frame is complete and includes failed/delisted protocols?
5. Will a reader be able to reproduce the F1 totals and exclusions from published scoring sheets and an executable calculation script?

**Recommendation: MAJOR REVISION.**

**Single decisive reason:** the programme has meaningful failure rules, but the formal preregistration, sample artifacts, and independent score-output controls have not yet been put into operation.

---

# PHASE 3 — Red team: gameability and silence

For this phase I assume an author who wants the appearance of falsifiability while retaining every available escape. I distinguish an escape from an adverse empirical result from a graduated adverse consequence that actually removes or weakens a claim.

## 3.1 Attack findings

| ID | Severity | Classification | Executable attack and verbatim evidence |
|---|---|---|---|
| P3-01 | **Critical** | **DISCLOSED LIMITATION** | **Never make the public release.** `MANIFEST.txt`: “This archive is the PRE-RELEASE pack: public release … has not yet occurred.” It adds that “the §8.13 clocks start only at that release.” `README.md`, line 48, repeats that the public release “has not yet occurred” and that the clocks start only then. No fixed public-release-by date appears in §8.13. **Executable sequence:** retain the pack privately, do not create the public release or its external anchor, and do not publish the release artifacts. The 12-month reader/rater deadline never starts; neither does the 60-day registration deadline or the 6-month first-entry deadline. No non-release declaration is triggered. The programme can remain indefinitely pre-initiation without a failure-level status. |
| P3-02 | **High** | **DISCLOSED LIMITATION** | **Meet activation deadlines, then leave Phase 1 scoring unfinished.** `methodology/METHODOLOGY.md`, §8.11, line 133: “All stage outputs — per-case calls, per-baseline totals, exclusion counts, margins — are published whatever the outcome.” But §8.13, lines 144–146, sets deadlines for recruitment, registration, and the first forward-registry entry—not for completion of Stage 1, Stage 2, F3, or publication of their score sheets. `admin-protocol.md`, lines 6–7, says the administrator collects the sheet, logs the run, and files the raw sheet. **Executable sequence:** publicly release; recruit the named reader and raters; register Phase 1; publish a first forward entry on time; then defer F1 scoring or publication indefinitely. The public can see that no result has appeared, but the methodology provides no corresponding scoring-completion deadline or automatic F1 non-evaluable declaration. |
| P3-03 | **High** | **DISCLOSED LIMITATION** | **Choose eligible but outcome-aware raters for F1 scoring.** `methodology/METHODOLOGY.md`, §8.7, line 107: raters are “blinded to the paper’s §2.4 and §5 narratives”. `instruments/BR-01/rater-pack.md`, line 9: a rater who “recognize[s] this protocol or know[s] how its adoption played out” may still complete the exercise. `admin-protocol.md`, lines 11 and 27, expressly define Tier B as aware and record an Uniswap V3 pilot who recognized the outcome. **Executable sequence:** recruit protocol-literate raters who have not read the PED paper but know the public outcome of a selected historical case; ask them to complete the evidence pack and self-report recognition; include their narrative-blind scores in F1. The wording does not make Tier A/outcome-naive status a universal F1 requirement. That leaves a route for outcome knowledge to influence borderline judgments. |
| P3-04 | **High** | **DISCLOSED LIMITATION** | **Select raters from the open call without an independent allocation or formal conflict screen.** `README.md`, line 50, invites applications by GitHub Issue and describes raters as having no authorship stakes. `admin-protocol.md`, line 9, says eligible raters are those with no exposure to the PED project. No rule requires random assignment from the applicant pool, public conflict declarations, or independent vetting of relationships and substantive commitments. **Executable sequence:** receive multiple qualified applications, select two whose priors appear favourable, and assign them to the relevant cases. The individuals can still be protocol-literate and have no authorship stake. The procedure does not prove that such selection will occur; it permits it. |
| P3-05 | **Moderate** | **DISCLOSED LIMITATION** | **Use measurement discretion in the R4 filtering step.** `methodology/METHODOLOGY.md`, §2, line 25: activity is quality-filtered and “cluster-filtered where tooling permits”. It fixes ≥5 transactions and ≥$100, but not a single mandatory clustering tool, version, or graph method. **Executable sequence:** choose one defensible clustering implementation for a case, report that it was applied where tooling permits, and use the resulting denominator for the load-bearing classification. An alternative clustering method may alter address counts, concentration, tenure, or the two-decisive-criteria rule. The package reduces the discretion by requiring unfiltered figures alongside filtered ones, but it does not remove the methodological choice. |
| P3-06 | **Moderate** | **DISCLOSED LIMITATION** | **Define the sample frame before the public can assess its completeness.** `README.md`, line 96, describes “a random-sample retrodiction battery (~10 protocols drawn blind from a 2019–2021 listing snapshot)”. `methodology/METHODOLOGY.md`, §8.13, line 154, promises the full sampling frame and eligibility rules at release. The precise listing source, snapshot date, and eligibility rules are not yet available. **Executable sequence:** choose a particular historical listing snapshot and define eligibility before release; publish those decisions at release. The subsequent random draw can be genuine and reproducible while still drawing from a frame whose exclusions favour data-rich or surviving projects. The future completeness review is valuable, but the current archive does not let a reader determine the universe. |
| P3-07 | **Moderate** | **PREFERENCE** | **Require more explicit accounting and operational rules for U measurements.** `methodology/METHODOLOGY.md`, §8.1, lines 71–74, fixes revenue, concentration, elasticity, and tenure thresholds. `rubrics-and-anchors.md`, lines 38–45, describes “organic protocol revenue” and “incentive payouts” but does not provide a full accounting specification for every category of fee, subsidy, token emission, treasury transfer, and valuation convention. **Executable sequence:** in a protocol with multiple fees and incentive mechanisms, adopt one defensible accounting treatment for “organic revenue” and another for emissions; if the case is near the threshold, the choice can alter whether the revenue criterion is decisive. The cure is to freeze those details per case. |
| P3-08 | **Moderate** | **DISCLOSED LIMITATION** | **Release without all promised verification artifacts.** `methodology/METHODOLOGY.md`, §8.13, line 154, says the complete sample frame, snapshot hash, random-source procedure, evidence-pack construction log, and sealed-pack hash will be “Published at release”. There is no separate automatic non-initiation or failure declaration specified for omission of any of those artifacts. **Executable sequence:** publish a public repository release but omit one or more of those artifacts. A reader can demonstrate the omission, but the package does not assign a precise failure-level status or a remedy deadline to that omission. |

## 3.2 Silence attack: what resists and what does not

| Commitment | What happens if the author does nothing? | Red-team result |
|---|---|---|
| Public release | Nothing starts. There is no release-by date or non-release declaration. | **Escape.** P3-01. |
| Reader and rater recruitment | Once public release occurs, the 12-month deadline produces a Phase 1 non-initiation declaration if the people do not materialize. | **Resists silence after release.** |
| Phase 1 registration after gates are met | Once reader and rater gates are satisfied, 60 days is allowed; a missed deadline produces non-initiation. | **Resists silence after release.** |
| First registry entry | Due within 6 months of Phase 1 registration; otherwise F2 non-evaluability publishes. | **Resists silence after release.** |
| Forecast volume | At least ten eligible forecasts within 36 months of the first entry; shortage is non-evaluable. | **Resists ordinary delay.** |
| Forecast resolution | Every entry has a maximum 36-month horizon; F2 evaluation is capped at 60 months; more than 20% overdue unresolved forecasts triggers F2 FAILED. | **Resists indefinite extension.** |
| F1 Stage 1 and Stage 2 scoring | Outputs are promised, but there is no completion deadline in §8.13. | **Does not resist indefinite deferral.** |
| F3 scoring and reliability declaration | F3 has scoring thresholds but no completion deadline for gathering admissible Tier A observations or publishing the score result. | **Does not resist indefinite deferral.** |
| Raw rater sheets | The administrator collects and files them; publication and independent timestamping are not separately specified as a timed deposit. | **Trust remains.** |
| Sample frame and evidence packs | Promised at release, but no explicit failure classification is attached to omission. | **Partially resistant; incomplete enforcement.** |

The post-release activation rules are materially better than a simple “we intend to recruit” statement. In particular, `METHODOLOGY.md`, §8.13, line 152, says the deadlines will be timestamped and that the named reader may publish a breach declaration if the author does not. This is a real improvement over mere self-published accountability.

However, the rule does not cure the pre-release loophole: **no public release, no clock**. Nor does it establish a completion deadline for the central F1/F3 evaluations after Phase 1 has been registered.

## 3.3 Graduated consequences are not escape hatches

The following survive the red-team attack and should be treated as genuine adverse empirical or accountability consequences:

| Rule | Verbatim evidence | Assessment |
|---|---|---|
| Stage 1 failure | `METHODOLOGY.md`, §8.11, line 131: “if fewer than two of the three land on the correct side … F1 fires immediately” | Genuine adverse empirical result. |
| Stage 2 baseline failure | `METHODOLOGY.md`, §8.11, line 132: “F1 fires if PED fails … strict-outperformance test against any of B1–B4 or B6” | Genuine adverse empirical result. |
| Solana consequence | `METHODOLOGY.md`, §8.11, line 132: the necessity claim “is withdrawn to sufficiency-only” after the registered Solana miss condition | Genuine loss of a stronger claim, not an escape. |
| B5 compression | `METHODOLOGY.md`, §8.10, line 125: “the six-dimension claim is withdrawn” | Genuine claim withdrawal. |
| F2 overdue forecasts | `METHODOLOGY.md`, §8.13, line 150: more than 20% overdue unresolved entries makes F2 “FAILED” | Genuine adverse accountability/forecast status. |
| Phase 1 non-initiation | `METHODOLOGY.md`, §8.13, line 144: non-recruitment within 12 months of public release triggers a declaration “with the same prominence as a failure” | Genuine adverse accountability status. |

These rules mean the programme is not simply unfalsifiable. It has meaningful ways to lose. The correct criticism is narrower: **the start trigger is unbounded, and the programme has gaps in execution and result-publication deadlines.** Claim withdrawal is not acquittal. A leaner re-registered model is a weaker surviving claim, not the original six-dimensional claim escaping falsification.

## 3.4 Red-team verdict

**Can a determined author avoid every adverse outcome forever as the package is currently written? YES.**

The decisive reason is that **the public-release event has no deadline**. The manifest explicitly states the package is pre-release and the clocks begin only on public release. The author can therefore withhold release indefinitely and prevent every §8.13 clock from starting. That avoids both adverse empirical testing and the adverse accountability declarations that would otherwise follow missed activation deadlines.

Even after public release, an author who satisfies the recruitment and registration gates can leave F1/F3 scoring unfinished indefinitely under the literal deadlines presently stated. That second route is less absolute because some Phase 2 forecast-status deadlines do run. But it leaves the central framework test without a scheduled completion point.

---

# PHASE 4 — Reception

## 4.1 Ninety-second reader: three likely misreadings

| Likely misreading | Passage inviting it | Why the reading is likely |
|---|---|---|
| **1. PED is a dynamic tipping-point model with endogenous network feedback.** | Title: *Protocol Evolution Dynamics*; `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, lines 473–475: the model “is a static map from conditions to pressure” and “genuine tipping dynamics would require a feedback closure … that is not specified here”. | The title and discussion of path dependence invite a stronger dynamical interpretation than the formal model actually supports. A technically informed reader who reaches A9 will correct the impression; a reader who skims may not. |
| **2. U is separately identified and measured as a cardinal determinant.** | `README.md`, line 28: U is “a first-class, ex-ante measurable determinant of adoption”; compare the main paper, §3.7, lines 484–486: “Δc and U enter only as a sum” and U is identified “only as a residual after an independent cardinal measurement of Δc”. | The repository’s headline language is stronger than the actual identification conditions. The paper later narrows the claim, but the quick reader may remember “separately measurable” and miss the residual-identity qualification. |
| **3. The validation programme is already formally registered and its historical case evidence is confirmatory.** | Abstract, `01_PED_Main_Paper_v2.3_read.pdf`, lines 23–24: the programme is “specified in full and built for formal public registration”; lines 19–22 describe four retrospective cases. Compare `METHODOLOGY.md`, line 3: “to be frozen at Phase 1 registration — not yet frozen”; `README.md`, line 92: “to be registered — not yet initiated”. | The abstract is careful in saying “built for” registration, and the opening says there is no empirical validation. But the combination of detailed cases, public failure rules, and pre-commitment language can still produce a first impression of an already-running registered test. |

## 4.2 Abstract-level claim audit

| Abstract claim | Does the body fund it? | Finding |
|---|---|---|
| No completed empirical validation is reported or claimed. | Yes. The opening repeats that the paper demonstrates “nothing empirical” and defers validation to Phase 1. | **No finding.** |
| Four case analyses are retrospective and deliberately directional, with outcomes known. | Yes. The cases are presented as illustrations/retrodictions, not as discovery-grade validation. | **No finding.** |
| The companion validation programme is “specified in full” and built for public registration. | **Partly.** The rule architecture is detailed, with thresholds, failure conditions, baselines, and activation rules. But the sample-frame artifacts and evidence-pack logs are deferred to release; Phase 1 is not yet frozen or initiated. | This is defensible if read as “the proposed protocol is specified”; it is too strong if read as “a complete, executable, independently registered experiment already exists”. |
| U is a “first-class, estimable determinant” and a testable proposition. | The paper correctly labels it a testable proposition, not a demonstrated result. But cardinal identification is conditional on independent Δc measurement; the package’s strongest distinctive empirical instrument is its durability classification, not an unrestricted cardinal estimate of U. | The proposition is fairly represented as testable; the stronger everyday reading of “estimable determinant” needs qualification. |

The abstract does **not** claim that the retrospective cases validate the model. That restraint is important and should be preserved.

## 4.3 Five strongest public attacks

These are deliberately written as the attacks would plausibly arrive, not as straw men.

### 1. Credentialed dismissal

> “This is an additive logit over familiar buckets, not a new theory. Network effects, switching costs, motivations, uncertainty, and adoption inertia are not new. The equation is algebra, and the distinctive pieces are either inherited from Bass/UTAUT2 or underidentified.”

**Existing rebuttal:** The paper acknowledges the lineage. `01_PED_Main_Paper_v2.3_read.pdf`, §2.1, lines 140–151, says UTAUT2 is a “direct antecedent” of U and that Bass “supplies the S-curve mathematics that PED’s logistic form inherits”. The paper describes its contribution as decomposing adoption pressure and classifying U’s durability.

**What would neutralize it:** A concise literature crosswalk showing, proposition by proposition, which testable prediction is absent from the cited alternatives. The strongest answer would be a discovery-grade result in which PED beats those alternatives—not a stronger novelty adjective.

### 2. Practitioner takedown

> “You count addresses, not people. Five transactions and a hundred dollars do not tell you whether an account is a bot, a router, a market-maker, an exchange wallet, or an actual adopter. Your durability classification can move when you change the clustering tool or the revenue denominator.”

**Existing rebuttal:** `methodology/METHODOLOGY.md`, §2, line 25, prescribes quality filtering, graph-based sybil detection where feasible, and reporting of filtered and unfiltered figures. The paper also prevents some lower-tier claims from being load-bearing.

**What would neutralize it:** A versioned, runnable entity-resolution and clustering protocol; pinned data queries; exact revenue and emissions accounting; and sensitivity tables showing whether the classifications survive reasonable alternative filters.

### 3. Methodological skeptic

> “There is no registered discovery result here. Four historical cases were selected with outcomes known; Terra calibrated the numeric thresholds; the blind raters need not be blind to the outcomes; and the random sample does not yet have a public frame.”

**Existing rebuttal:** The abstract states “no completed empirical validation and claims none.” `README.md`, line 11, says the cases are illustrations and discovery-grade testing exists only from Phase 1 registration onward. `METHODOLOGY.md`, §8.1, line 78, excludes Terra from testing the thresholds calibrated on Terra.

**What would neutralize it:** Publish the actual Phase 1 registration, external timestamp, complete frame and public draw procedure, frozen evidence packs, outcome-blind rater rules, and an independent score-sheet deposit before scores are disclosed.

### 4. Incentives cynic

> “One independent author wrote the theory, selected the cases, defined the rubrics, chose the raters, decides when to release, and controls the raw scoring record. A self-authored disclosure is not an independent audit.”

**Existing rebuttal:** `DISCLOSURE.md`, lines 3–9, declares the author’s holdings and past trades, states no positions in the analyzed assets, and makes the author responsible for the research. `METHODOLOGY.md`, §8.13, line 152, attempts to make deadline breaches independently publishable by readers.

**What would neutralize it:** Independent verification of relevant holdings/trades; public rater conflict declarations; independent selection or allocation of raters; and a score-sheet escrow or public hash deposit that does not depend on the author publishing the scores.

### 5. Unfair but sticky one-liner

> “The falsification clock starts when the author decides to publish. Until then, the whole machine is parked.”

**Existing package evidence:** `MANIFEST.txt` says the archive is pre-release and the §8.13 clocks “start only at that release.” No release-by date is stated.

**What would neutralize it:** A fixed public-release-by date and an independently timestampable failure-level declaration if it is missed. This belongs in §8.13 and the manifest’s release-control section.

## 4.4 Likeliest desk-reject reason and cheapest fix

**Likeliest desk-reject reason:**

> “This is a promising operational framework and a proposed validation protocol, but it presents no discovery-grade empirical findings, has not yet been formally registered, and does not establish a distinctive theoretical contribution beyond the literature it synthesizes.”

**Cheapest fix:** Position the present submission explicitly as a framework-and-protocol paper, rather than a completed theory or empirical contribution. State prominently that the programme is not yet registered; narrow the novelty claim to the crypto-specific operationalization and U-durability instrument; and add a compact literature crosswalk.

That would improve fit and reduce avoidable reviewer hostility. It would **not** substitute for Phase 1 evidence if the target venue requires empirical validation.

## 4.5 Trust audit: what a skeptical stranger must still take on the author’s word

Ranked approximately by how much of the programme’s eventual conclusion depends on each item.

| Rank | Trust burden | Checkable artifact already present? | Residual trust |
|---:|---|---|---|
| 1 | Whether the activity, revenue, emissions, concentration, and tenure metrics actually measure the constructs claimed | Some public-source references, thresholds, and source-status log | **Material residue.** R4 clustering and some accounting/denominator conventions are not fully fixed. |
| 2 | Whether the historical sample frame includes the cases it purports to represent, including failures and delisted protocols | A future-release commitment to publish the frame, snapshot hash, eligibility rules, and random draw | **Not yet converted.** The frame is not present in this pre-release pack. |
| 3 | Whether raters are independent, sufficiently qualified, and outcome-naive | Open call; rater pack; administrator protocol; pilot self-report | **Material residue.** No independently administered selection, formal conflict screen, or universally outcome-naive F1 rule. |
| 4 | Whether adverse F1/F3 scoring results will be published | Promise that outputs and failures are published | **Material residue.** No independent score-sheet escrow or scoring-completion deadline. |
| 5 | Whether Terra’s load-bearing concentration and financial figures survive cutoff-date reconstruction | T1 analysis and verification log | **Material residue.** The log says the Anchor concentration is pending registered cutoff recomputation; other U items remain unresolved. |
| 6 | Whether the author’s financial disclosure is complete | `DISCLOSURE.md` | **Unconvertible residue.** It is an author attestation, not a third-party verified holdings/trades record. |
| 7 | Whether the archive, equations, and calculator code are the versions claimed | Manifest; hashes; code; two test suites | **Largely checkable.** This review reproduced the hashes and tests, subject to the errors identified above. |
| 8 | Whether the future release itself will happen | Pre-release manifest and future commitments | **Unconvertible residue today.** There is no release-by date. |

The verification log is unusually candid about current empirical-source limitations. `analyses/VERIFICATION-LOG.md`, lines 177–179, marks Anchor concentration as pending recomputation, the $2.88M/day net-loss computation as single-source/unresolved, the Do Kwon quote as unresolved, and the TFL $70M injection as unresolved. It says: “All U items are release-pass blockers under R5.”

That disclosure is a strength. It also means the paper is not ready to ask a stranger to treat all load-bearing empirical claims as independently reproduced.

---

# PHASE 5 — Self-cross-examination

## 5.1 Every ERROR claimed

I claimed **four ERROR findings**:

| ID | ERROR | Verbatim evidence location |
|---|---|---|
| P1-01 | The paper’s \(Z(0)>0 \iff R>1/g(N)\) theorem is undefined at N=0 on the declared N≥0 domain. | `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, lines 422–423 and 452–453; corroborating domain narrowing in `tools/rationality_ratio.py`, lines 12–14. |
| P1-02 | README incorrectly attributes tamper evidence to git history, contradicting the registry README. | `README.md`, line 15; `registry/README.md`, line 11. |
| P1-03 | Public importable API functions do not uniformly enforce the declared domain. | `tools/rationality_ratio.py`, lines 42–44 and 94–105; reproduced invalid-denominator output above. |
| P1-04 | Test condition at line 47 has a boolean-precedence false-positive path. | `tools/test_rationality_ratio.py`, line 47; reproduced with a simulated successful process and `stderr='ordinal'`. |

The cover’s stale status is classified as a **DISCLOSED LIMITATION**, not an ERROR. I did not find another sentence-level proposition that I can demonstrate to be false rather than overbroad, weakly identified, or insufficiently supported.

## 5.2 Strongest false sentence-level claim

The strongest is:

> “forward predictions are tamper-evidently timestamped by git history.”  
> — `README.md`, line 15.

The repository itself says:

> “git history alone is not the tamper-evidence claim; the external anchors are.”  
> — `registry/README.md`, line 11.

That is a direct contradiction within the package, not merely an issue of tone. The minimum correction is to say that git history supplies the audit trail and external OpenTimestamps proofs supply tamper evidence.

## 5.3 Minimal repairs for the most damaging findings

| Finding | Minimum repair | Would the relevant verdict flip? |
|---|---|---|
| P3-01: no release-by date | Add a fixed public release deadline and a failure-level non-release declaration that an independent reader can publish if the author does not. | **Yes**, this closes the most decisive indefinite pre-release escape. It does not by itself force the empirical evaluation to finish. |
| P3-02: no F1/F3 completion deadline or independent result deposit | Register completion deadlines for Stage 1, Stage 2, and F3. Require signed, timestamped rater sheets to be deposited with an independent custodian or public hash log before the author sees them. Missed deadlines should produce a defined non-evaluable/adverse status. | **Yes**, for the post-registration silence escape. This is necessary alongside P3-01. |
| P3-03/P3-04: outcome-aware or sympathetically selected raters | Require Tier A human, outcome-naive F1 scorers; require conflict declarations; use independent or randomized assignment from eligible applicants. | **Yes**, the rater-bias and selection-discretion findings would be materially reduced. |
| P3-05/P3-07: measurement discretion | Freeze exact tools, versions, queries, cluster rules, revenue accounting, emissions valuation, concentration denominator, tenure definition, and missing-data rules before the relevant case is scored. Include sensitivity outputs. | **Yes**, the affected measurement-discretion findings would be resolved or sharply narrowed. |
| P3-06: undefined sampling frame | Publish the named historical listing source, snapshot date and hash, full eligibility rules, exclusion log, and public randomness source before scoring. Permit an independent completeness audit. | **Yes**, if the published frame is demonstrably complete. A biased universe cannot be cured merely by random sampling within it. |
| P4: “Dynamics” may imply a stronger model than is specified | Either rename the paper to reflect a static adoption-pressure model or put a prominent subtitle/disclosure on the title page that no endogenous network feedback is modeled. | **Yes**, the reception misreading would be substantially reduced. |
| P4: U may appear separately identified | Reword the headline claim to distinguish cardinal U, which is a residual under stated conditions, from the durability classification, which is the distinctive operational test. | **Yes**, the identification misreading would be reduced. |
| P4: programme may appear already registered | Put “Phase 1 not yet registered or frozen” immediately under the title and abstract, and distinguish “protocol specified” from “protocol registered”. | **Yes**, the registration-status misreading would be reduced. |
| P1-01: N=0 theorem | State the reciprocal theorem only for N>0, or replace it with \(R g(N)>1\), which is defined for the full stated domain. Add an explicit N=0 theorem-boundary test. | **Yes**, this mathematical error would be repaired. |
| P1-02: tamper-evidence attribution | Replace the git-history phrase with “git history provides the audit trail; external OpenTimestamps proofs provide tamper evidence.” | **Yes**, this textual contradiction would be repaired. |
| P1-03: API domain enforcement | Implement one shared finite/domain validator for every public function; reject non-finite values and enforce \(F_s+C_i/\tau>0\) in `adoption_pressure()`; add direct API tests for each domain boundary. | **Yes**, the demonstrated API contract defect would be repaired. |
| P1-04: test oracle | Parenthesize the stderr alternatives and add a mock test in which `returncode=0` and stderr contains “ordinal”. | **Yes**, the false-positive path would be closed. |

Would the **overall** verdict flip if those changes were made? Not automatically. They would repair concrete defects and substantially improve the programme’s ability to hold the author accountable. They would not create discovery-grade results, independently verify the outstanding T1 figures, or establish that PED adds explanatory power beyond its best alternatives.

## 5.4 A published research programme with stricter pre-registered failure conditions

**I cannot confidently name a directly comparable programme whose preregistered failure conditions are unambiguously stricter overall than PED’s.**

Many Labs 2 is a relevant comparator: it preregistered 28 replications with protocols peer-reviewed in advance and reported results under both conventional p<.05 and a strict p<.0001 significance criterion. That is a stringent replication standard, but its statistical replication criterion is not directly comparable to PED’s staged, multi-claim programme with separate calibration, discovery, forecast, reliability, and claim-withdrawal rules. I would not honestly claim it is categorically stricter overall. [University of Padua Research](https://www.research.unipd.it/handle/11577/3285802)

## 5.5 Which recommendations are preferences?

These are **PREFERENCE**, not repairs of something broken:

1. Add a positive forecast-skill threshold to F2. The package deliberately frames F2 as a calibration test and explicitly records that a positive-skill bar was considered and declined.
2. Add formal power and uncertainty analysis for the directional F1 comparison.
3. Compare PED quantitatively with more established alternatives, including hazard/survival and discrete-choice specifications.
4. Use a wider discovery sample than approximately ten protocols if the data and cost permit.
5. Consider renaming “Dynamics” or adding a title-page qualification to improve reception. The title is rhetorically stronger than the formal dynamics currently specified, but it is not a mathematical defect.
6. Require every Phase 1 rater to be fully outcome-naive and independently allocated. This is my preferred design; the present wording’s weaker narrative-blind requirement is a disclosed limitation, not proof that the current raters are biased.

By contrast, fixing the N=0 theorem, the README tamper-evidence statement, the Python API validation, and the test-oracle precedence is not a matter of taste. Those are repairs.

---

# Closing verdicts

| Judgment | Verdict | Single strongest piece of evidence |
|---|---|---|
| **Internally consistent** | **NO** | The paper states N≥0 and g(0)=0, but asserts \(Z(0)>0 \iff R>1/g(N)\) over that same specification. The right-hand side is undefined at N=0. The README also contradicts its own registry’s account of tamper evidence. |
| **Computationally reproducible** | **YES, narrowly** | I independently ran both suites: 17/17 and 6/6 checks passed; the independent implementation matched the production module over 50,000 draws with zero divergences and worst relative difference \(4.014\times10^{-13}\). This supports reproducibility of the calculator on tested, valid-domain inputs—not the full empirical scoring programme or the API’s domain safety. |
| **Substantively sound as proposed theory with a registered test programme** | **NOT YET** | The model is a coherent reduced-form proposal, but A9 makes it static, Δc and U are not separately identified without independent measurement, and Phase 1 is explicitly “to be frozen … not yet frozen.” No discovery-grade result exists. |
| **Releasable as it stands** | **NO** | Four demonstrated ERROR findings remain, several empirical source items are explicitly release-pass blockers, and the public-release event has no deadline. The pack itself identifies itself as pre-release. |

**Overall assessment:** PED is more serious than an ordinary unfalsifiable framework pitch. It has meaningful baselines, explicit claim-withdrawal rules, a nontrivial forecast protocol, and a credible attempt to make silence visible after public release. Those are real strengths. But the current archive is not internally clean, the calculator’s public API does not fully honour its declared domain, and the accountability machinery still permits indefinite non-release and indefinite non-completion of the central F1/F3 evaluation. The appropriate status is **substantial revision before public release**, not acceptance as a validated theory and not dismissal as an inherently unfalsifiable programme.