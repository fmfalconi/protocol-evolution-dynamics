<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Master review, model family B. Build reviewed: repo zip f53fe3ba…f395. Seven ERROR claims, all verified and repaired. Dispositions: Addendum 16.

---

# Independent review of Protocol Evolution Dynamics

**Package reviewed:** `PED_Final_Pack_v2.3_v1.0rc(1).zip`  
**Review date:** 14 November 2026  
**Standard:** Independent review; no prior finding presumed correct; every finding grounded in verbatim package evidence.

## Executive verdict

The package is substantially more candid and procedurally developed than an ordinary unvalidated framework paper. It distinguishes retrospective illustrations from discovery-grade tests, discloses important identification limits, and has meaningful consequences for several possible failures.

That does not make the current package internally clean or ready for release.

The principal findings are:

1. The numerical durability procedure can identify mercenary adoption but does not provide corresponding decisive thresholds for durable adoption. That leaves one side of the framework's central classification operationally incomplete.
2. The calculator's importable `rationality_ratio()` function accepts inputs outside the model's declared domain, although the command-line interface blocks them.
3. The main paper violates its own R1 source rule for two load-bearing case figures.
4. One Terra analysis sentence is contradicted by evidence cited in that same analysis.
5. Several artifacts expressly required at release are absent from the archive, despite release metadata indicating that the repository was released.
6. The new silence rules impose adverse consequences on paper, but there is no independent custodian or automatic mechanism to publish those consequences if the author simply does nothing.

The underlying equations, limiting cases, dimensional construction, and the two included computational test suites are substantially sound. I found no equation-level error in the registered model specification.

---

# PHASE 0 — INTAKE AND INTEGRITY

## 0.1 Archive received

| Item | Bytes | SHA-256 |
|---|---:|---|
| `PED_Final_Pack_v2.3_v1.0rc(1).zip` | 953,374 | `07450b03181a6b03809d1dca7f480127cb2b7fa57866402257ac1fc694a127f8` |

The outer ZIP integrity test returned `None`: no corrupted ZIP member was detected.

It contains six files. I recomputed the SHA-256 of each extracted file from the archive bytes.

## 0.2 Outer archive contents and hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| `00_Author_Read_Cover_v3.pdf` | 38,554 | `113570c61398e9445ecc1afc2f0f85b57e1024c41ac6a2037f2ffee6377acb0b` |
| `01_PED_Main_Paper_v2.3_read.pdf` | 163,055 | `d20c31346da29b7b87fc879e13cebbe880656dee536bb7ef4330fd5ec9a740ec` |
| `02_PED_Evaluation_Kill_Tests.pdf` | 306,049 | `e2c7ac47abfa5c72ad7c7ad7b2e19c16efd1019bedeeb7480696814a57ed21bc` |
| `03_PED_Repository_Compilation_v1.0rc.pdf` | 415,415 | `d74904e03f4c143d726ef5dd6b99aba56a7c32935f2dd848d73bd7697e55d04c` |
| `ped-repo-v1.0-rc.zip` | 185,529 | `f53fe3ba3555fde016b067ead1276e817f41e3b6ffdb003028837b4e61a5f395` |
| `MANIFEST.txt` | 1,036 | `e231b703b39e24e4620a7a6598ffb43b6a7f40d5db05b946b5fce681c2a7ef01` |

The nested repository archive's SHA-256 matches the manifest's declared “freeze hash”:

`f53fe3ba3555fde016b067ead1276e817f41e3b6ffdb003028837b4e61a5f395`

## 0.3 Nested repository inventory

The nested ZIP contains 33 files, including one zero-byte `.gitkeep`. I recomputed the SHA-256 and byte size of every file.

| File inside repository ZIP | Bytes | SHA-256 |
|---|---:|---|
| `CITATION.cff` | 669 | `758b0a980bd65176454cb5d62af9b83ddb067cbf4ef18b89d5112268473fd169` |
| `DISCLOSURE.md` | 2,567 | `af136cf7b87d64b8d324eed58ec770e40e0b09fb6bcb46c188dc0507e46c870a` |
| `LICENSE` | 1,222 | `a03cbff944d936824f17b73c637973be925f33377bdab64a037b9fea1f32ac76` |
| `README.md` | 10,011 | `5390639164762412106ff1f811b9deb2224eb925c5c5fc14735583cc28618b58` |
| `analyses/README.md` | 3,773 | `73da9fc62246a7d19e3b42d0c478281872a4a0a8240532047abba8898f241bbd` |
| `analyses/T1-terra-u-durability-kill-test.md` | 10,420 | `157853dd2bd9f47fa8b383858f8aff0def756537520bbee0e1db0e40ad3af06e` |
| `analyses/T2-sushiswap-directional-retrodiction.md` | 5,097 | `8b762c91a4d512524ec6c16de44e209d68b68d6ab8ee84e393c9aa5f9ea2b65e` |
| `analyses/T3-baseline-ablation-scoreboard.md` | 6,048 | `ac24e09f9a23f4b061afe563f5dcf2e53687ac5ee3d5c5e62c0683f55c187276` |
| `analyses/T4-eos-hostile-selection-retrodiction.md` | 12,886 | `c52bf0a0b22dc045ad3f466d2563b2ad28802f3d5a4396a36e360d34bfcdcef3` |
| `analyses/VERIFICATION-LOG.md` | 39,236 | `9f0e689353352c3fe811558b4895df826d655eb93b79ebcc6e48b3343b61bb4a` |
| `instruments/BR-01/admin-protocol.md` | 3,053 | `481af50e7a7ebb6df74993363dee6f3f78b9b59cd542324653d1dacd161243ff` |
| `instruments/BR-01/rater-pack.md` | 8,638 | `5a5a5c86d11a437febbe6ba13681e345634cebe66606a0fc53fa2f3e90232376` |
| `methodology/METHODOLOGY.md` | 26,482 | `daf1e5a26c6a47ae2c9dd019f43d7e474a7284984e7fd1bf64afffe9d008012e` |
| `methodology/rubrics-and-anchors.md` | 4,900 | `0a6da10260a05f34849dc07c2b53df95ae33320793925a21fcdc0756955bce71` |
| `registry/README.md` | 1,808 | `84fb654a0dc4d44b578b53b40740d53540fa7b3caba3b6053c5120ab0fe2a1f5` |
| `registry/entries/.gitkeep` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `reviews/CROSS-EXAMINATION-2026-11-13.md` | 4,120 | `30758f6299fb16dbc9349d688b069d5ff90b5db1c6372c73b89d83390f506c42` |
| `reviews/IR-01-referee-report.md` | 15,845 | `b00298fc0bf902e3287598751d21d8771b993cd4653e72b0b8a5104b0e83fd33` |
| `reviews/P1-prior-art.md` | 27,663 | `91f164d19499a504f0d8bc82433be2a2f97482998f6764b15786d41c30c8afb8` |
| `reviews/P2-formal.md` | 26,703 | `600947b3ec2c0949c46ad4e07c4b80d44fc4a60d4b9d5155c4055d140b9fd76ea` |
| `reviews/P3-remaining-cases.md` | 24,028 | `dc8c3f40254d38be9d6f7a0d2cfedf3d34f38fb39f9fb7f551587d185c06fb4f` |
| `reviews/P4-methods.md` | 36,935 | `4ba44889d04ff5855c96c2d977c7a83c3f26720e79ffbaab64ce70b12cb982f4` |
| `reviews/P5-legal.md` | 32,262 | `bc2191a25f13d0068f2c0e7bd588d7bf7bf5b05b0f672ae39ad678b1d525d068` |
| `reviews/P6-reproduction.md` | 24,559 | `81e3904f83ada55e811ae9fb03bdd47f23bf212c9a2cb95834bb5dfc81b93418` |
| `reviews/P7-hostile-take.md` | 15,067 | `1127c37429b579bbba1e92e76768ebb9282d1cdd85b12475930b5729e85ed37a` |
| `reviews/P8-claims-tone.md` | 17,201 | `b31d3eb939903b4632a215790ca0f279d6eb4b8c485ef7b3cf24ac4349e10921` |
| `reviews/V1-math-verification-2026-11-05.md` | 11,124 | `d3d64d71ac950af07ebc51716c91e1ce2373fc4bfba4c00a62246e55b8fa6894` |
| `reviews/V2-citation-verification-2026-11-05.md` | 7,537 | `bc527876d1be3550f6ac06b73a845a38c42fa1c5633137c754a0a4cb273d73bf` |
| `reviews/V3-fallacy-review-2026-11-05.md` | 26,545 | `fb678d4f02276184aad1bad23178856b5304181417e2010be0ff15d7de966b45` |
| `templates/retrodiction-template.md` | 1,284 | `c32823fcaf57d63f5005a0539582d82c5fc78c857cfcd0fc1c0a3bab0d4dbf5b` |
| `tools/rationality_ratio.py` | 9,775 | `f1fa0b66f27cc1e326de893ae34dbc58407d0323082e5ad5bec07ea4ee59279b` |
| `tools/test_independent_implementation.py` | 5,747 | `132ca931ea1c71fb184b07224ce9c634b657908cb002f4b9044569589325a532` |
| `tools/test_rationality_ratio.py` | 3,405 | `592d1dda5749412c0446344f876feda293f45e8859cb6a59e99f0af8297cdb31` |

## 0.4 Manifest verification and file readability

`MANIFEST.txt` declares hashes for the four PDFs, the nested repository ZIP, and its own packaged contents. All five declared file hashes match my independent computations. The manifest does not attempt to hash itself, and the nested repository has no separate internal manifest.

Both ZIP integrity tests passed. All four PDFs opened, were unencrypted, and rendered without an unreadable or corrupted page:

| PDF | Pages |
|---|---:|
| `00_Author_Read_Cover_v3.pdf` | 2 |
| `01_PED_Main_Paper_v2.3_read.pdf` | 16 |
| `02_PED_Evaluation_Kill_Tests.pdf` | 10 |
| `03_PED_Repository_Compilation_v1.0rc.pdf` | 38 |

**Phase 0 result: no findings.** No file was unreadable or corrupted. No manifest hash mismatch was found. The archive passes the supplied integrity checks.

One provenance qualification matters later: the repository ZIP does not contain a `.git` directory or its commit history. Hashing the archive proves the identity of the bytes reviewed; it does not independently prove when a public repository state was published.

---

# PHASE 1 — INTERNAL INTEGRITY

## 1.1 Proposition graph: principal binding commitments

I reconstructed the load-bearing proposition set across the paper, repository, methodology, code, analyses, and review log. The table below reports the substantive repeated nodes, rather than treating repeated wording as independent confirmation.

| Proposition node | Locations checked | Result |
|---|---|---|
| Model equation and logistic link | Main paper §3.7; `METHODOLOGY.md` §1; `tools/rationality_ratio.py` | Formula agrees. API domain enforcement does not fully agree. |
| Network gate \(g(N)\) | Main paper §3.7; methodology §1; Python implementation and tests | Algebra and limiting cases agree. |
| Rationality Ratio | Main paper §3.7; code; test suites | Formula agrees. Launch-time equivalence is correctly restricted to \(t=0\). |
| A1–A11 assumptions | Main paper §3.7; validation discussion | The assumptions are stated and substantially carried into the limitations. |
| Dimensional units and normalization | Main paper §3.7; code comments; methodology | Dimensionally coherent; \(V\equiv1\) is disclosed as a normalization. |
| Ordinal versus cardinal pathway | README; rubric file; code CLI; tests | CLI behavior agrees. The importable ratio function does not enforce all declared restrictions. |
| R1–R5 data rules | Methodology §§1–2; case analyses; paper §4.2 and §5 | R1 is violated by two load-bearing case figures in the paper. |
| B1–B6 baselines | Methodology §3; paper §6; README; T3 and T4 | Current operational definitions broadly agree. B6 category assignment retains discretion. |
| F1 procedure | Methodology §§5, 8.9–8.11; paper §§6.1 and 6.3; README | Current rules agree. Discovery-grade failure cannot be rescued by calibration-grade success. |
| F2 procedure | Methodology §§5 and 8.13; paper §6.2; registry README | Core deadlines and thresholds broadly agree. The rule tests against overconfidence and negative skill, not positive skill. |
| F3 procedure | Methodology §§5, 8.5, 8.7 and 8.12; BR-01 | Two human Tier A raters are required; κ definition and correlation caveat are disclosed. |
| U-durability classification | Paper §3.5; methodology §8.1; rubric file; T1; README | The qualitative table has two sides; the operative numerical threshold table has only one. |
| Activation deadlines | Methodology §8.13; README; paper §6 | Deadlines agree. The mechanism for publishing the consequences if the author does nothing is not specified. |
| Release and external verification | Methodology §§8.6 and 8.13; README; CFF; registry README | Several artifacts described as required at release are absent. |
| Status of completed cases | README; analyses index; T1–T4; T3 status note | Current repository correctly downgrades T2 to confirmatory and T4 to illustration. The separate preliminary PDF retains superseded claims. |

## 1.2 Reconstruction of the mathematics

The main paper states:

> “\(P(adoption,t) = 1 / (1 + e^{-Z(t)})\)”  
> “\(Z(t) = (1/V) \cdot [(\Delta c + U) \cdot g(N) - F_s - (C_i/\tau) \cdot e^{-t/\tau}]\)”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7

and:

> “\(g(N) = (N/Ncrit)^\gamma / (1 + (N/Ncrit)^\gamma)\)”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7

I re-derived the stated boundaries from these definitions.

- \(g(0)=0\).
- \(g(N_{crit})=1/2\).
- For \(N>0\), \(\gamma>0\), and finite \(N_{crit}>0\), \(g(N)\) is increasing and approaches 1 from below.
- The amortization flow integrates to the implementation-cost stock:
  \[
  \int_0^\infty (C_i/\tau)e^{-t/\tau}\,dt=C_i.
  \]
- With the stated common units, \(Z\) is dimensionless.
- At launch, with \(N>0\) and a positive denominator:
  \[
  Z(0)>0 \iff
  \frac{\Delta c+U}{F_s+C_i/\tau}>\frac{1}{g(N)}
  \iff R>\frac{1}{g(N)}.
  \]
- At \(N=0\), \(g=0\); the launch-time inequality is not a finite threshold and the model gives negative \(Z(0)\) under its stated positive-cost domain.
- The paper does not claim the same \(R\)-equivalence for arbitrary \(t>0\). It correctly uses the decayed implementation-cost term in \(Z(t)\).

**Mathematical reconstruction result: no findings.** I found no false limiting case, algebraic identity, or dimensional inconsistency in the registered equation.

The model's structural limitations are real but disclosed. In particular, the paper states:

> “\(\Delta c\) and \(U\) enter only as a sum, so within any single case \(U\) is identified only as a residual after an independent cardinal measurement of \(\Delta c\)”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7

It also states that \(N_{crit}\) is weakly identified and that \(N\) is exogenous rather than feedback-linked. These are not defects I discovered; they are declared limits on what this specification can identify.

## 1.3 Computational reproduction

### Exact commands

After extracting `ped-repo-v1.0-rc.zip`, I ran:

```bash
cd ped-repo-v1.0-rc/tools
python test_rationality_ratio.py
python test_independent_implementation.py
```

### Actual output: `test_rationality_ratio.py`

```text
PASS  g(0)=0
PASS  g(N_crit)=1/2 exactly, any gamma
PASS  g bounded [0,1) and monotone
PASS  g overflow-safe at 1e300/1e-300
PASS  cost flow integrates to Ci (±0.1%)
PASS  Z(0)>0 <=> R>1/g(N) over 20k random draws
PASS  sigmoid extremes
PASS  sigmoid NaN refused
PASS  refuses V<=0
PASS  refuses t<0
PASS  refuses gamma<=0
PASS  refuses dc+U<0 (A6)
PASS  CLI refuses rubric-score pattern (exit 2)
PASS  CLI refuses NaN (exit 2)
PASS  docstring example: g=0.111, Z=-2.815, P=0.057

ALL TESTS PASS
```

### Actual output: `test_independent_implementation.py`

```text
PASS  independent transcription vs production module: 50000 draws, 0 divergences, worst rel diff 4.014e-13
PASS  g(N_crit) = 1/2 (paper §3.7)
PASS  g(0) = 0 on the registered domain
PASS  docstring example from paper equations: Z(1) = -2.815
PASS  docstring example from paper equations: P = 0.057
PASS  Z(0)>0 <=> R>1/g(N) on the independent implementation (5k draws)

ALL TESTS PASS
```

Both suites pass: 15/15 and 6/6. The independent transcription is a useful addition: it compares the production code with a separately written form of the paper's equations, rather than only testing the production implementation against its own properties.

### Additional direct API test

I then tested the public Python function separately from the command-line wrapper.

From `tools/`:

```bash
python - <<'PY'
from rationality_ratio import rationality_ratio
print(rationality_ratio(-2, 1, 1, 0, 1))
PY
```

Actual output:

```text
-1.0
```

This is outside the methodology's declared domain because \(\Delta c+U=-1<0\).

A second test:

```bash
python - <<'PY'
from rationality_ratio import rationality_ratio
print(rationality_ratio(2, 3, 1, 4, 3))
PY
```

Actual output:

```text
2.142857142857143
```

The latter inputs have the exact 0–4 integer pattern that the CLI rejects as likely ordinal rubric scores. The command-line wrapper has both checks; the importable function does not.

The reason the included suite missed the first defect is specific: the A6 test checks `adoption_pressure()`, not the standalone `rationality_ratio()` function.

## 1.4 Canonical empirical fact sheet

I compared the main paper's empirical descriptions with the repository analyses and verification log. The cases are not all intended as tests; the distinction between illustration, calibration, confirmatory retrodiction, and discovery-grade material is generally made correctly in the current repository.

| Subject | Values or claims in package | Current evidentiary status |
|---|---|---|
| Ethereum L1 dominance | DeFi TVL share falls from above 90% at end-2020 to the mid-50s by 2022; BSC exceeds Ethereum's daily transaction count from February 2021. | Main paper §5.1 uses generic “Tier 2 trackers and contemporaneous reporting,” not a named source and access date for these figures. R1 violation. The broad TVL-share direction is consistent with external historical tracker series, but that does not cure the missing in-text source pinning. |
| Terra / Anchor | Near-20% deposit yield; approximately 70% of UST deposits in Anchor by spring 2022; May 2022 collapse. | Main paper §5.2 uses generic “Tier 2 contemporaneous research.” T1 narrows the numeric classification to two decisive criteria, one conditional on cutoff-date chain recomputation; elasticity is untested and tenure only partial. Verification log marks several important Terra figures X, S/U, or U. |
| SushiSwap / Uniswap | More than $800M liquidity movement at the attack; temporary movement and reversal; no durable displacement. | T2 now explicitly records Zhao et al. as an existing quasi-experimental result and labels this analysis confirmatory, not discovery. This is an appropriate narrowing. |
| Uniswap V2→V3 | Partial migration by segment; concentrated liquidity; mixed realized LP returns. | Paper acknowledges roughly half of liquidity providers underperformed passive holding in the cited 17-pool study. The distinction between capital efficiency and realized LP return should remain explicit. |
| Base / Arbitrum | Base overtakes earlier L2 leaders in the period described; 46.6% L2 DeFi TVL figure. | Verification log classifies the 46.6% figure as single-source (S), attributed to The Block's 2026 outlook. It should not be described as multi-source verified. |
| EOS | Historical failure to displace Ethereum, with large ICO and distribution claims. | T4 is now explicitly reclassified as an illustration selected after the compression signal and with its outcome known. It does not resolve the six-dimension-versus-ablation question. |
| Solana | Counter-case with adverse-looking dimensions and a successful outcome. | Registered for Phase 1; not yet scored. It is an important unresolved test, not a result. |

The Uniswap discussion has a particularly useful external comparator: the published study of 17 Uniswap V3 pools found substantial divergence between fees and losses relative to passive holding. It supports the paper's caution that capital efficiency is not equivalent to realized LP return.

## 1.5 Timeline and version-state check

| Date | Event / commitment | Consistency assessment |
|---|---|---|
| 6 October 2026 | Preliminary evaluation and early case work | Historical snapshot; not the final current operational state. |
| 30 October 2026 | Numeric defaults in methodology adopted | Consistent with methodology's stated adoption date. |
| 5 November 2026 | `CITATION.cff` says `date-released: "2026-11-05"`; README says the release is the recruitment channel. | Creates a release-trigger date, but the archive lacks the mandatory release verification artifacts. |
| 5–7 November 2026 | B6, F1 sequencing, κ computation, and other rules registered in the methodology | The live README, methodology, and current analyses broadly agree. |
| 13 November 2026 | §8.13 activation deadlines, forecast eligibility, overdue resolution, and release-verification artifacts added | Consistent with the manifest's “Frozen November 13, 2026” statement. |
| 14 November 2026 UTC | PDF export metadata | This is 13 November locally in the stated timezone; not an impossible sequence. |

The separate preliminary evaluation PDF is dated 6 October 2026 and retains claims superseded by later repository changes: Terra “3 of 4” decisive, EOS resolving compression, and F3 awaiting only one Tier A run. The live repository later changes these positions. Because the preliminary PDF is clearly titled and dated as a preliminary snapshot, I do not treat those historical statements as false descriptions of what that October document said. I do treat the decision to include it in a final pack without a prominent superseded label as a packaging weakness.

## 1.6 Phase 1 findings table

Severity-ranked. Each row gives a verbatim passage and the file in which it occurs.

| ID / severity | Classification | Finding and verbatim evidence |
|---|---|---|
| **I-1 — Critical** | **ERROR** | **The operative U-durability thresholds are one-sided.** `METHODOLOGY.md` says: “A criterion is **decisive** only when it clears its threshold on Tier 1–2 data; otherwise it is at most *leaning*. Classification requires ≥2 decisive criteria” (§8.1). Its table has only the column “Mercenary threshold.” Yet `rubrics-and-anchors.md` presents both “Mercenary signature” and “Durable signature,” and says: “Classification requires at least two decisive criteria” (§36–45). The rubric can describe positive durable signals, but the operative numerical procedure defines decisive thresholds only for mercenary signals. The positive branch cannot mechanically obtain two decisive durable criteria under the same rule. This also leaves §8.8(iii-d)'s required “U durable” condition without a matching registered decisive-threshold procedure. |
| **I-2 — Critical, conditional on the declared release state** | **ERROR** | **Mandatory release-verification artifacts are absent.** `METHODOLOGY.md` §8.13 states: “Published at release, so that the registered commitments are checkable by strangers rather than taken on the author's word” and requires (a) hashes of the empty registry and empty B6 ledger; (b) the complete random-sample frame, snapshot hash, draw procedure, and pre-committed public randomness; and (c) case evidence-pack construction logs and sealed hashes. None is present in the nested repository. `METHODOLOGY.md` §8.6 also requires a “Zenodo DOI” and “OpenTimestamps proof of the release commit.” Neither appears in the archive. This is a release-gate error if the CFF declaration `date-released: "2026-11-05"` and README statement “This release is the program's recruitment channel” are operative. If this is only a private author-read pack, the release date and recruitment language need to be corrected or explicitly qualified. |
| **I-3 — High** | **ERROR** | **The importable Rationality Ratio function does not enforce the stated A6 domain.** `METHODOLOGY.md` §1 says the code implements the model's domain restrictions, including “Δc + U ≥ 0.” `01_PED_Main_Paper_v2.3_read.pdf` §3.7 also states “Δc + U ≥ 0 (A6).” But `tools/rationality_ratio.py` lines 57–63 check only `tau` and the denominator before returning the ratio. The exact command above returns `-1.0` for an A6-invalid input. The CLI refuses it; the function does not. The 0–4 ordinal-pattern guard is likewise only in the CLI, not the function. |
| **I-4 — High** | **ERROR** | **The main paper's case figures violate the package's own R1 sourcing rule.** `METHODOLOGY.md` says: “Every number carries a named source and date, or is explicitly labeled an assumption or illustration” (§2, R1). `01_PED_Main_Paper_v2.3_read.pdf` §5.1 reports Ethereum's TVL-share decline and the BSC transaction-count crossover, then attributes them to “Tier 2 trackers and contemporaneous reporting,” without naming the specific source and date for either figure. §5.2 reports “roughly 70% of UST deposits sat in Anchor by spring 2022; Tier 2 contemporaneous research,” again without a named source and date for that figure. These are numerical factual claims, not merely general descriptions. |
| **I-5 — High** | **ERROR** | **A Terra circularity sentence is contradicted by the evidence cited immediately above it.** `analyses/T1-terra-u-durability-kill-test.md` §3 cites Xangle, Tokenist, Decrypt, and Coinmonks publications from April 2022 as post-cutoff corroborations. It says: “The convenient secondary publications of the figure post-date the cutoff and are cited as corroboration, not basis.” Yet §7 says: “Every evidence item above was public before March 2022.” That sentence is false as written. The primary on-chain basis may still have been available in-window, but the blanket statement about every evidence item is contradicted by the cited April publications. |
| **I-6 — Moderate** | **ERROR** | **The V-final reference does not resolve to a V-final report.** `analyses/T1-terra-u-durability-kill-test.md` says: “qualified November 7, 2026 per the final external review (V-final)” and then points readers to `reviews/IR-01-referee-report.md`. The latter is the October 30 IR-01 report, not a V-final report. There is no `V-final` report in the 33-file repository inventory. `VERIFICATION-LOG.md` refers to V-final spot-checks, but does not provide the underlying V-final report. The cited file therefore does not substantiate the named review. |
| **I-7 — High accountability consequence** | **ERROR** | **The promised deadline consequences have no independent publication mechanism.** `METHODOLOGY.md` §8.13 says: “If the §8.6 named reader and the §8.7 raters do not both exist within 12 months of public release, the program publishes a Phase 1 non-initiation declaration.” It similarly says the program publishes non-evaluability if the forecast volume commitment is missed. But the package identifies no independent steward, repository custodian, automation, or third party authorized to publish the status if the author does not. The sole publication channel is the author's repository. Under the requested silence test, a commitment that depends on the author choosing to publish is not an enforced trigger. |
| **I-8 — Material but disclosed** | **DISCLOSED LIMITATION** | **The validation program is not yet initiated or frozen.** `METHODOLOGY.md` begins: “Status: to be frozen at Phase 1 registration — not yet frozen.” `README.md` says Phase 1 is “to be registered — not yet initiated,” and the registry is empty. The package is honest about this. It means the program's binding empirical tests have not yet been run. |
| **I-9 — Material but disclosed** | **DISCLOSED LIMITATION** | **Terra source resolution remains open.** `analyses/VERIFICATION-LOG.md` lists “Anchor ~67–72% concentration — X pending the registered cutoff-date chain recomputation,” “Anchor $2.88M/day net-loss computation — S/U,” and “TFL ~$70M July 2021 injection — U,” then states: “All U items are release-pass blockers under R5.” The log is transparent, but these figures are not yet independently reproducible from the supplied materials. |
| **I-10 — Material but disclosed** | **DISCLOSED LIMITATION** | **The rater blinding is not outcome blinding.** `METHODOLOGY.md` §8.7 requires raters “blinded to the paper's §2.4 and §5 narratives.” `instruments/BR-01/rater-pack.md` §1 explicitly says: “If you believe you recognize this protocol or know how its adoption played out, you may still complete the exercise.” That protects against reading the author's narratives; it does not ensure raters lack prior knowledge of the protocol or outcome. |
| **I-11 — Packaging** | **PREFERENCE** | The October preliminary evaluation PDF should carry a prominent “historical / superseded” watermark or be separated from the final state. For example, `02_PED_Evaluation_Kill_Tests.pdf` says Terra was “3 of 4 criteria decisively” and that EOS had resolved compression. The current `T1` says “2 of 4 criteria decisive,” and the current `T4` status note says EOS “is reclassified as an illustration”; compression remains open until the blind random-sample battery. The old PDF is dated and titled preliminary, so this is a packaging preference, not a false historical record. |
| **I-12 — Calculator defaults** | **PREFERENCE** | `tools/rationality_ratio.py` gives `--gamma` a default of `1.0` and `--t` a default of `1.0`. The paper says γ is category-specific, and that evaluation time, horizon, and event definition are registered per case. I would require explicit `--gamma` and `--t` for any claimed case calculation. The defaults are visible in the CLI, so I do not classify their existence alone as a defect. |

### Cross-reference and equation subtests with no findings

- The local Markdown links in the repository resolve; I found no broken local Markdown path.
- The main equation, gate boundaries, cost-flow integral, dimensional units, launch-time Rationality Ratio identity, and paper's explicit distinction between pressure and cumulative migration probability produced **no findings**.
- The current F1 sequence is consistent across the methodology, README, and main paper: calibration success alone cannot rescue a discovery-grade failure.
- The current B5 consequence is consistently stated: compression on the blind battery withdraws the six-dimension claim.
- F2's overdue-resolution rule gives failure priority when more than 20% of due entries remain unresolved. The separate fewer-than-ten-resolved rule does not create an irreconcilable conflict: the overdue threshold is expressly stated to be “FAILED, not NON-EVALUABLE.”
- F3's two-human-rater requirement and κ thresholds are consistent across the relevant current documents.
- The `network_gate()` overflow branch can return exactly `1.0` for extreme finite inputs. This is floating-point saturation near the mathematical limit, not a decision-level error in the ordinary registered domain; I do not count it as a separate finding.

---

# PHASE 2 — THREE INDEPENDENT REFEREE REPORTS

The referees below are independent in disciplinary emphasis. They are not three copies of the same generic review.

## A. Referee report: formal theorist

### Summary of the work's claim

PED proposes that protocol-to-protocol adoption is better understood as a joint configuration of technical advantage, implementation costs, resistance, network position, non-efficiency motivation, and uncertainty than as a single-variable story. It writes those components into an additive utility index, scales the realized benefit through a saturating network gate, amortizes implementation cost, and maps the result through a logistic link. Its distinctive proposed contribution is the pre-outcome classification of non-efficiency utility by durability, coupled to a test program designed to compare the full model with simpler heuristics and an ablation.

### Major and minor concerns

| Concern | Classification | Evidence and assessment |
|---|---|---|
| The durability classifier is not operationally symmetric. | **ERROR** | `METHODOLOGY.md` §8.1: “Classification requires ≥2 decisive criteria,” but the table is headed only “Mercenary threshold.” `rubrics-and-anchors.md` contains both “Mercenary signature” and “Durable signature.” A model whose distinctive proposition depends on distinguishing durable from mercenary U needs registered decision rules on both sides. |
| The mathematical form is an organizing structure, not a derived behavioral theory. | **DISCLOSED LIMITATION** | `01_PED_Main_Paper_v2.3_read.pdf` §3.7 says A1 is “linear additivity,” A3 is a “saturating power-law network gate,” A4 is “exponential amortization,” and A9 says “adoption probability does not feed back into network size.” These assumptions are candidly exposed. But the formalism is not microfounded from agent optimization or a dynamic network process. |
| The components are not all independently identified by the equation. | **DISCLOSED LIMITATION** | The paper states: “Δc and U enter only as a sum” and “U is identified only as a residual after an independent cardinal measurement of Δc” (`01_PED_Main_Paper_v2.3_read.pdf`, §3.7). It also says \(N_{crit}\) is weakly identified. Consequently, “six-dimensional” means six conceptual dimensions, not six independently estimated structural parameters in the current specification. |
| The novelty claim needs a tighter comparative account. | **PREFERENCE** | The paper already acknowledges that the underlying components have established antecedents and narrows its claim to “the conjunction” of all six dimensions with crypto-native operationalization (`01_PED_Main_Paper_v2.3_read.pdf`, §2.5). But there are relevant adjacent models that should be compared explicitly. Nguyen and Nguyen (2024) use fuzzy-set QCA with technological, social, economic, cultural, and political configurations across cryptocurrency and DeFi adoption in 101 and 43 countries. Rzayev, Sakkas, and Urquhart (2025) model cryptocurrency adoption timing by decomposing innovators and imitators, with in-sample and out-of-sample results for crypto returns and price efficiency. A 2024 systematic review also documents 124 cryptocurrency-adoption studies and the prevalence of TAM/UTAUT-family models and other adoption determinants. |
| A closely adjacent 2026 measurement paper should be checked before journal submission. | **PREFERENCE** | “Beyond speculation: Explaining the intention to use cryptocurrency” presents a nine-construct cryptocurrency adoption-intention model and a validated measurement instrument based on multiple qualitative and quantitative studies. It appears in *Information & Management* 63(7), November 2026. Accessible records give inconsistent first-publication timing, so I do not treat it as a proven omission at the package's November 13 freeze. It is nevertheless a close comparator that should be checked before final submission. |

### Questions for the author

1. Which of the six dimensions contributes a separately identifiable prediction that cannot be recovered by a conventional switching-cost model plus network diffusion?
2. What is the estimation procedure for γ, beyond requiring γ>0 and describing it as category-specific?
3. What evidence would make a case decisively durable under the same standard used for mercenary U?
4. How does the claimed joint structure outperform a configurational model such as fsQCA, rather than merely offer a different factor taxonomy?
5. What is the exact increment over the 2025 adoption-timing model of Rzayev et al. for the specific outcome PED predicts?

### Recommendation: **REJECT** for a selective formal-theory venue

**Single decisive reason:** the paper does not yet establish a new formal theory with independently identifiable components. It presents a plausible integrative specification and a test program, but the proposed formal contribution is not yet distinguished from a structured synthesis of existing switching, motivation, and network-diffusion ideas.

This is not a judgment that the framework is useless. It is a judgment about the standard of a selective formal-theory submission.

---

## B. Referee report: domain practitioner

### Summary of the work's claim

PED is a proposed field instrument for diagnosing why a cryptocurrency protocol gains, loses, or fails to retain users and liquidity. It asks practitioners to look beyond headline performance or TVL and assess switching friction, continuing resistance, network position, uncertainty, and whether non-efficiency incentives represent durable commitment or temporary extraction.

### Major and minor concerns

| Concern | Classification | Evidence and assessment |
|---|---|---|
| The current numerical U instrument cannot decisively classify durable adoption. | **ERROR** | `METHODOLOGY.md` §8.1: “Classification requires ≥2 decisive criteria,” but its table defines only “Mercenary threshold.” A practitioner could identify mercenary conditions from the numerical rules; the same procedure cannot produce a numerically decisive durable classification. |
| Two main-paper figures are not traceable at the level required by the package's own rules. | **ERROR** | `METHODOLOGY.md` R1: “Every number carries a named source and date.” `01_PED_Main_Paper_v2.3_read.pdf` §§5.1–5.2 instead uses “Tier 2 trackers and contemporaneous reporting” and “Tier 2 contemporaneous research” for specific load-bearing numbers. That is not sufficient source pinning under R1. |
| Terra is not equally measurable on all four U criteria. | **DISCLOSED LIMITATION** | `analyses/T1-terra-u-durability-kill-test.md` says elasticity was “never observed pre-event because the rate was never cut pre-event,” and that no clean pre-event tenure distribution was published. Concentration is conditional on a registered cutoff-date chain recomputation. The package acknowledges these constraints; it should not let readers turn its narrow two-criterion result into a claim that all four variables were measured. |
| Address-month activity is a useful filter but not equivalent to unique people or economic adoption. | **DISCLOSED LIMITATION** | `METHODOLOGY.md` R4 sets an address-month default of at least five transactions and at least $100 economic weight, with clustering “where feasible.” The methodology itself recognizes Sybil and wash inflation. This is a pragmatic proxy, not a solved identity problem. |
| TVL, transactions, addresses, liquidity, and users are different outcomes. | **PREFERENCE** | I would require every case to state the exact outcome metric and denominator before making cross-case comparisons. The paper often distinguishes these, but a single standardized evidence table would make the cases substantially more useful to operators. |
| The package is strongest when it explicitly recognizes when a simpler baseline does as well as PED. | **No finding** | T2 says: “On this case alone, PED matches the best baselines rather than beating them.” That is good practice, not a weakness. It correctly downgrades SushiSwap to confirmatory status after the Zhao et al. result. |

The broad Ethereum TVL-share direction in §5.1 is plausible against historical tracker series: external records show a decline from roughly 97% near the end of 2020 to about the mid-50s by early 2022. That does not fix the R1 defect: the paper still must name the exact source and date for the figure it uses.

### Questions for the author

1. For each empirical figure, what exact metric, denominator, query, date, and source version should a practitioner reproduce?
2. What is the reproducible procedure for deciding that a protocol's U is durable, not merely “not proven mercenary”?
3. How does the R4 address-month metric behave for account abstraction, exchange custody, smart-contract wallets, and protocols with multiple wallets per participant?
4. How are two different aggregators reconciled when they disagree by more than the permitted tolerance?
5. Which Terra statements remain load-bearing if the pending cutoff-date chain recomputation does not confirm the concentration threshold?

### Recommendation: **MAJOR REVISION**

**Single decisive reason:** the proposed field instrument is useful in concept, but the central durability classification and the traceability of key case figures are not yet sufficiently operational for practitioners to use them consistently.

---

## C. Referee report: methodologist

### Summary of the work's claim

PED does not present completed empirical validation. It presents a proposed model with a staged test program: historical retrodictions, comparisons against simple and ensemble baselines, a blind random-sample battery, a Solana counter-case, independent human scoring, and a forward forecast registry. It makes its status explicitly conditional on those tests.

### Major and minor concerns

| Concern | Classification | Evidence and assessment |
|---|---|---|
| The program is not yet an active Phase 1 registration. | **DISCLOSED LIMITATION** | `README.md` says Phase 1 is “to be registered — not yet initiated.” `METHODOLOGY.md` says it is “to be frozen at Phase 1 registration — not yet frozen.” This is transparent, but readers must not mistake a detailed proposed protocol for a completed registration. |
| The release artifacts promised as verification inputs are missing. | **ERROR** | `METHODOLOGY.md` §8.13 says the sampling frame, snapshot hash, random source, empty-registry/B6 hashes, and evidence-pack logs are “Published at release.” They are not in the repository archive. The CFF declares a November 5 release date. |
| The retrospective raters are not necessarily outcome-naive. | **DISCLOSED LIMITATION** | `METHODOLOGY.md` §8.7 requires blinding to paper narratives, not necessarily the protocol identity or outcome. `rater-pack.md` explicitly permits a rater who recognizes the protocol or knows the outcome to proceed with self-report. That is a defensible limited blinding design, but it does not remove hindsight from raters. |
| The ratio function misses a declared domain restriction. | **ERROR** | The standalone `rationality_ratio()` function accepts \(\Delta c+U<0\), despite the model's A6 domain. The exact reproduction and output appear in Phase 1. |
| The random-sample battery can be genuinely informative only if its frame and evidence construction are independently checkable. | **PREFERENCE** | `METHODOLOGY.md` §8.13 promises those artifacts, which is good. I would additionally require an independent party to validate the eligibility universe and evidence-pack completeness, rather than merely publish an author-generated log. |
| F2 does not require positive skill over the reference forecast. | **PREFERENCE** | `METHODOLOGY.md` says F2 fires if the Brier Skill Score is “< 0,” or if the overconfidence gap exceeds its tolerance. A forecast that matches the reference base rate has BSS of approximately zero. F2 is therefore a test against worse-than-baseline performance and overconfidence, not a test that PED adds predictive skill over the baseline. This is valid if that is the intended target; it should not be used as evidence of incremental predictive value. |

### Questions for the author

1. Who, other than the author, is responsible for publishing a non-initiation or non-evaluability declaration when the relevant deadline passes?
2. Who selects and verifies the named reader and raters, and what makes their appointment independent?
3. Are Phase 1 raters blind only to the paper narratives, or also to case identity and known outcome?
4. Who verifies the complete listing universe and its eligibility rules before the random draw?
5. Does the author intend F2 to measure calibration only, or incremental skill over the reference forecast? If the latter, why is BSS=0 sufficient to avoid failure?

### Recommendation: **MAJOR REVISION**

**Single decisive reason:** the test program is unusually explicit, but it has not yet been activated, the promised release artifacts are absent, and the accountability mechanism relies on author publication without an independent mechanism for publishing adverse status when the author goes silent.

### Where the referees disagree

The formal theorist rejects the paper as a formal theory submission because its formal innovation is too limited. The practitioner sees a useful operational framework that needs better measurement and traceability. The methodologist gives the greatest credit to the test design, but regards it as an unactivated protocol rather than evidence that PED works.

These recommendations are not interchangeable. A paper may be useful as an operational protocol while still failing the standard of a selective formal-theory venue.

---

# PHASE 3 — RED TEAM

For this phase I assume the author wants the package to look maximally falsifiable while avoiding adverse findings. I distinguish an actual escape from an explicit, graduated consequence. I do not count withdrawal of a claim as evasion merely because a smaller claim survives.

## 3.1 Executable attack table

| ID | Classification | Executable attack and evidence | Outcome-swing / assessment |
|---|---|---|---|
| **R-1: Silence at the publication gate** | **ERROR** | `METHODOLOGY.md` §8.13 says: “If the §8.6 named reader and the §8.7 raters do not both exist within 12 months of public release, the program publishes a Phase 1 non-initiation declaration.” To execute the attack: let the deadline pass, do not recruit, and do not publish the declaration. The archive does not identify an independent custodian or automated mechanism authorized to publish it. The only publication channel presented is the author's repository. The commitment describes what the author promises to do; it does not make the adverse status appear without the author's action. |
| **R-2: Keep the release trigger contestable** | **DISCLOSED LIMITATION** | `METHODOLOGY.md` §8.13 measures deadlines from “public release.” `CITATION.cff` says `date-released: "2026-11-05"`, and `README.md` says “This release is the program's recruitment channel.” But the archive supplies no Zenodo DOI, OpenTimestamps proof, public repository URL, or other independent release anchor. A determined author could dispute whether a privately circulated “Author Read Pack” constitutes the public release that starts the clock. The package's own date metadata weighs against that position, but the missing anchor makes the start independently harder to prove. |
| **R-3: Select raters likely to agree** | **PREFERENCE** | `README.md` asks applicants to open a GitHub Issue with “one paragraph on your background.” The protocol says “protocol-literate raters” but provides no independent appointment procedure, minimum qualification assessment, or neutral selection authority. An author could recruit two credible analysts who are sympathetic to the project, select them from applicants, and use their scores. This does not automatically defeat F1, but it can reduce the probability of an F3 disagreement result and can move directional scoring. |
| **R-4: Use prior outcome knowledge despite narrative blinding** | **DISCLOSED LIMITATION** | `METHODOLOGY.md` §8.7 requires raters “blinded to the paper's §2.4 and §5 narratives.” `rater-pack.md` §1 permits a rater who recognizes the protocol or knows the outcome to continue. A rater can therefore recognize Uniswap V3 or another famous protocol, recall its adoption outcome, and still complete the pack. Self-report makes the exposure visible, but does not remove it. |
| **R-5: Control the historical sampling universe** | **PREFERENCE** | `README.md` calls for “a random-sample retrodiction battery (~10 protocols drawn blind from a 2019–2021 listing snapshot).” `METHODOLOGY.md` §8.13 promises a full frame, eligibility rules, snapshot hash, draw procedure, and public randomness. Before those are frozen, an author could choose which listing source, date, listing cutoff, and eligibility filters define the universe. A random draw from a preselected frame is random only conditional on that frame. |
| **R-6: Manipulate B6 through category definitions** | **PREFERENCE** | `METHODOLOGY.md` §3 says B6 chooses the best prior heuristic on “previously resolved cases of the same category”; §8.12 requires publication of “category assignments.” It does not provide a fixed taxonomy of categories. An author could define a narrow category for a new case, thereby changing which previous cases count toward B6 or producing a tie that defaults to B3. This can move the ensemble comparator. |
| **R-7: Pass F2 without adding forecast skill** | **PREFERENCE** | `METHODOLOGY.md` §5 says F2 fires when BSS is “< 0” or the overconfidence gap exceeds its threshold. An author can register forecasts at the frozen reference base rates, rather than make PED-specific forecasts. On a suitably calibrated sample this yields BSS around zero, not below zero, and may avoid the overconfidence trigger. This is not an escape from F1, and it is not contrary to F2's stated calibration-only purpose. It does mean F2 alone cannot establish incremental predictive skill. |
| **R-8: Use the neutral base-rate default** | **PREFERENCE** | `METHODOLOGY.md` §5 says the reference forecast defaults to \(p=0.5\) where the event class is novel or has fewer than ten reference events. An author can define a novel or narrow event class, use the default, and avoid having to compare against a strong historical reference class. The class and sample are meant to be registered, so this is not a post-outcome edit; it remains an area where classification discretion matters. |

## 3.2 Attacks that do not defeat the test program

Several of the package's rules resist the obvious attacks. These survivals matter.

**Calibration cases cannot rescue discovery failure.** `METHODOLOGY.md` §8.11 says that Stage 2 fires F1 if PED fails the registered baseline test against any of B1–B4 or B6. It explicitly says calibration-stage success is necessary but not sufficient.

**Uninformative baselines are not silently removed.** The methodology requires an uninformative baseline cell to score zero, while PED must call every case. This prevents the author from excluding awkward cases only from the comparison denominator.

**The Solana result has a pre-stated consequence.** `METHODOLOGY.md` §8.11 says a Solana system-level miss withdraws the six-dimensions-necessary claim to sufficiency-only. It does not permit the author to explain away the miss and retain the stronger necessity claim.

**The B5 ablation has a real consequence.** `METHODOLOGY.md` §8.10 says:

> “Compression is found if full PED's total of correct system-level directional calls exceeds B5's by fewer than two cases.”

If that condition holds, the six-dimension claim is withdrawn. The rule does not allow the author to re-label compression as a success.

**F2 cannot be held open indefinitely by slow resolutions.** Entries have resolution deadlines; the first evaluation is capped at 60 months after the first entry; more than 20% overdue unresolved entries cause F2 failure.

**The paper-narrated cases are not treated as discovery.** The current README and paper classify the narrated historical cases as calibration-grade. T2 is confirmatory; T4 is an illustration. These classifications survive the attacks on retrospective case selection.

These are substantive strengths. They distinguish genuine adverse consequences from mere changes in presentation.

## 3.3 Escape versus graduated consequence

I do **not** count the following as escape hatches:

- Withdrawing the six-dimensional claim if B5 matches full PED on the blind battery.
- Reducing the necessity claim to sufficiency-only after a Solana miss.
- Publishing F1 as failed if it loses to the registered baselines.
- Publishing F2 as failed or non-evaluable under the stated conditions.
- Publishing F3 as failed if the scoring instrument is not sufficiently reliable.
- Declaring Phase 1 non-initiated after the gate deadline.

Those are graduated adverse consequences. A research program is allowed to fail by losing claims one by one under its own pre-stated rules. A two-dimensional successor model surviving the withdrawal of a six-dimensional claim is not the same as the original six-dimensional claim surviving.

The real remaining escape is different: **the package depends on the author to publish the adverse accountability status that is supposed to follow from author non-performance.** It does not assign that task to an independent custodian or an automatic public mechanism. The trigger is therefore a promise, not an independently enforced publication event.

## 3.4 Red-team verdict

**YES — as written, a determined author can avoid every program-published adverse outcome indefinitely by refusing to publish the adverse status.**

This is not because the empirical failure conditions are weak. The F1 and B5 consequences are capable of reducing or withdrawing central claims. It is because the program's silence protections still require the author to make the declaration that silence has triggered.

There is a second, narrower vulnerability: the public-release start date is not independently anchored in the supplied archive. The CFF date and README strongly indicate release, but the required DOI and OpenTimestamps proof are missing.

If the author complies with the declared release and publication commitments, the graduated consequences are substantial. If the author does not act at all, nothing in the supplied package independently publishes the adverse accountability status. That is the decisive red-team finding.

---

# PHASE 4 — RECEPTION

## 4.1 Ninety-second reader: likely misreadings

| Likely misreading | Classification | Passage inviting it; correction |
|---|---|---|
| **1. “The model calculates the probability that a protocol will complete migration by time t.”** | **DISCLOSED LIMITATION** | The abstract presents a “single logistic adoption model,” and the equation is written as `P(adoption,t)`. But `01_PED_Main_Paper_v2.3_read.pdf` §3.7 explicitly says: “P(t) is read as an instantaneous adoption-pressure index at t — not a cumulative ‘migration completed by t’ probability.” The notation is more likely to be remembered than the qualification. |
| **2. “The durable-versus-mercenary classifier has already been demonstrated.”** | **DISCLOSED LIMITATION** | `README.md` says the durability classification “separates real adoption from fragility wearing adoption's costume.” The abstract correctly says it is “a testable proposition, not a demonstrated result.” A quick reader may remember the assertive front-page formulation and miss the deferred status. |
| **3. “The model and validation program are already formally preregistered and frozen.”** | **DISCLOSED LIMITATION** | `CITATION.cff` calls the version `2.3-prereg`, and the methodology gives detailed numbers and failure rules. But `METHODOLOGY.md` says it is “to be frozen at Phase 1 registration — not yet frozen,” while the README says Phase 1 is not yet initiated. This is a proposed pre-commitment framework, not an already completed Phase 1 registration. |

A fourth possible misreading is the opposite: a hurried reader may interpret “nothing empirical” in the proposes/demonstrates/defers statement as meaning that the paper contains no empirical material. It does contain historical case analyses and sourced observations. What it has not completed is empirical validation of the proposed framework.

## 4.2 Five strongest public attacks

These are deliberately written as the attacks are likely to arrive, not as softened reviewer language.

### 1. Credentialed dismissal

> “This is a logistic transformation of a hand-selected sum of familiar constructs. You have renamed switching costs, resistance, network effects, and motivation, then asserted that their conjunction is novel. Your own equation makes Δc and U inseparable, and your own paper says the parameters are not independently identified.”

**Existing rebuttal:** `01_PED_Main_Paper_v2.3_read.pdf` §2.5 says:

> “To our knowledge, what does not yet exist — and what this paper contributes — is the conjunction: all six dimensions held jointly with crypto-native operationalizations…”

**Assessment:** The rebuttal is reasonable but incomplete. It defines the gap by conjunction. A comparative table explaining what the full joint specification predicts that UTAUT2, push–pull–mooring, network-diffusion models, and newer crypto-adoption models cannot would make the claim more persuasive.

**Cheapest neutralizing artifact:** a compact literature comparison table, with one row per comparator and one column identifying the specific prediction or empirical operation PED adds.

### 2. Practitioner takedown

> “TVL is not users. Addresses are not people. A deposit is not a user. You present the Ethereum and Terra figures as if they are reproducible, but the main paper does not name the source series or the dates for two of its central numbers.”

**Existing rebuttal:** `README.md` says:

> “Every rubric, baseline definition, data source, and prediction lives here so that any reader can recompute the load-bearing figures from cited public sources…”

**Assessment:** That is the correct aspiration, but it is not currently true for every load-bearing number. The unresolved source log and the two R1 violations show the gap.

**Cheapest neutralizing artifact:** a source appendix for §§5.1–5.2 with exact aggregator, metric, query, access date, denominator, cutoff, and cross-aggregator comparison. For Terra, publish the registered cutoff-date chain recomputation.

### 3. Methodological skeptic

> “Your random sample is random only after you decide what goes into the sampling frame. Your raters can know the protocols and outcomes. Your evidence packs are still assembled under author control. This is a sophisticated way to put a blindfold on the reader, not necessarily on the researcher.”

**Existing rebuttal:** `METHODOLOGY.md` §8.13 promises:

> “the random-sample battery's complete sampling frame — eligibility rules, the frozen snapshot it is drawn from with that snapshot's hash, and the draw procedure with a pre-committed public randomness source”

It also promises per-case evidence-pack logs and hashes.

**Assessment:** This is a strong answer in principle. The problem is that the artifacts are not in the supplied archive, and the current blinding rule is to narratives, not necessarily to outcomes.

**Cheapest neutralizing artifact:** publish the sampling frame and randomness before the draw; have a non-author custodian generate or verify the draw; and have a third party independently inspect the evidence packs before scoring.

### 4. Incentives cynic

> “A single author with a disclosed BTC position uses AI for research, drafting, data gathering, and adversarial review, then controls the release, the reader gate, the rater recruitment, the scoring packs, and the adverse-status publication. The transparency looks impressive, but the critical control points remain with the person being evaluated.”

**Existing rebuttal:** `DISCLOSURE.md` says the author holds BTC, not assets analyzed; reports that the last trade was in January 2026; and discloses AI use. `README.md` requires at least two raters and a named human reader before Phase 1.

**Assessment:** The disclosures are good, but disclosure is not independence. The missing external release anchor and lack of an independent status custodian leave the most important accountability tasks under author control.

**Cheapest neutralizing artifact:** a named independent repository custodian, independently appointed reader and raters, public role/qualification records, and independently timestamped release artifacts.

### 5. Unfair but sticky one-liner

> “PED can numerically detect mercenary adoption, but it has no registered numerical rule for proving durable adoption.”

**Existing rebuttal:** `rubrics-and-anchors.md` has four qualitative durable signatures: “Organic fee revenue covers or approaches incentive outflows,” “Activity distributed across unsubsidized applications,” “Liquidity and developer activity persist through incentive compression,” and “Long-tenure holders; unincentivized contract deployment.”

**Assessment:** The qualitative rebuttal exists. The missing piece is the decisive threshold and scoring rule that makes those signatures operational under §8.1.

**Cheapest neutralizing artifact:** a symmetric durable-side threshold table with a defined decisive/leaning/mixed procedure, frozen before outcomes are scored.

## 4.3 Likeliest desk-reject reason and cheapest fix

**Likeliest desk-reject reason:** “The paper offers an integrative framework but no completed empirical validation, and the formal model does not yet constitute a sufficiently novel theory.”

The abstract is unusually honest about this, but that honesty does not make a theory journal's contribution threshold disappear.

**Cheapest fix:** submit it as a research-protocol or registered-study design paper, not as a completed formal theory or validated empirical model. For a selective theory venue, the inexpensive fix is not enough; the author would need a sharper formal contribution and credible estimation or out-of-sample evidence.

## 4.4 Trust audit

Ranked by the amount a skeptical reader must currently take on the author's word.

| Rank | What the reader must trust | Existing artifact that helps | What remains unconverted |
|---:|---|---|---|
| 1 | The accuracy and completeness of historical on-chain and market data. | Source links, tier definitions, `VERIFICATION-LOG.md`, some primary and multi-source citations. | Terra concentration still awaits cutoff-date recomputation; the net-loss source is S/U with a dead link; TFL injection primary source is U; Base share is single-source. |
| 2 | The release date and frozen repository state. | Outer archive hash, manifest, nested repository hash. | No `.git` history in the supplied repository archive, no repository URL, no Zenodo DOI, no OpenTimestamps release proof. A hash proves byte identity, not publication time. |
| 3 | The completeness and fairness of the discovery sample. | §8.13 promises the full frame, snapshot hash, random draw and public randomness. | Those promised artifacts are absent. The eligibility universe is therefore not yet checkable. |
| 4 | The construction and completeness of evidence packs. | §8.13 promises source inventories, inclusion/exclusion logs and sealed hashes. | No Phase 1 evidence packs or construction logs are included. Their completeness is not independently verifiable. |
| 5 | The independence and capability of the reader and raters. | Open call, BR-01 instrument, Tier A / Tier B distinction, public acknowledgement commitment. | No named Phase 1 reader or two Tier A humans yet; no independent appointment mechanism; protocol recognition is permitted. |
| 6 | The veracity of author disclosures and AI-use history. | `DISCLOSURE.md` is relatively specific about holdings, trading, affiliations and AI roles. | The disclosures are still statements by the author; the archive does not independently verify them. |
| 7 | The completeness of the prior external review record. | IR-01, P1–P8, V1–V3 are present. | `VERIFICATION-LOG.md` refers to V-final and a 100-question audit, but neither underlying full report is included as a separately inspectable report. The three later cold-reader outputs are summarized in `CROSS-EXAMINATION-2026-11-13.md`, not presented as full original reports. |
| 8 | The future forecast record and its resolution. | Append-only registry rules and resolution requirements. | The registry is empty by design. No forecast has yet been registered or resolved. |

**Unconvertible residue:** the author's choice of constructs, category assignments, evidence-pack inclusion judgments, and qualitative ratings will always involve judgment. A strong independent process can expose and constrain those judgments; it cannot make them disappear. At present, the human and provenance checks that would constrain them have not yet been activated.

---

# PHASE 5 — SELF-CROSS-EXAMINATION

## 5.1 Every ERROR claimed in this review

For the record, I claimed the following errors:

1. **I-1:** The operative U-durability procedure defines mercenary decisive thresholds but no matching durable decisive thresholds.
2. **I-2:** Release-verification artifacts required by §§8.6 and 8.13 are absent, taking the CFF/README release declarations literally.
3. **I-3:** The importable `rationality_ratio()` function does not enforce A6, although the methodology says the code implements the domain restrictions.
4. **I-4:** Main-paper §§5.1–5.2 use generic source descriptions for load-bearing numerical figures, contrary to R1.
5. **I-5:** T1's sentence “Every evidence item above was public before March 2022” is contradicted by its own April 2022 citations.
6. **I-6:** T1's V-final reference points to IR-01, not to an included V-final report.
7. **I-7:** The non-initiation and non-evaluability declarations depend on author publication, with no independent custodian or automatic mechanism to publish them if the author goes silent.

I made **no ERROR claim** against the core equation, the Rationality Ratio identity, the cost-flow integration, the registered limiting cases, or the independent numerical transcription.

## 5.2 Single strongest sentence-level false claim

The strongest sentence-level false claim is:

> “Every evidence item above was public before March 2022.”  
> — `analyses/T1-terra-u-durability-kill-test.md`, §7

That sentence is contradicted by the same file's §3, which cites Xangle, Tokenist, Decrypt, and Coinmonks publications from April 2022 and explicitly describes them as post-cutoff corroborations.

The primary on-chain quantity may still have been publicly knowable by the cutoff. That narrower proposition does not make the quoted blanket statement true.

## 5.3 Minimal repairs for the most damaging findings

| Finding | Minimal repair | Would the relevant verdict flip? |
|---|---|---|
| One-sided U thresholds | Add durable-side numerical thresholds and specify how two decisive durable criteria are scored, including mixed cases. | The U instrument would become mechanically two-sided. The current internal-consistency finding would be resolved on this point. |
| Missing release artifacts | Publish the DOI, OTS proof, empty registry and B6 hashes, sampling frame and snapshot hash, public draw procedure, and evidence-pack construction logs. | The conditional release-gate ERROR would be resolved if the artifacts were complete and independently checkable. |
| API A6 bypass | Enforce the same A6 and finite-input restrictions in `rationality_ratio()` itself; add direct API tests for invalid inputs. | The calculator-domain ERROR would be resolved. The equation's mathematical verdict would not change. |
| R1 violations | Add specific source names, dates, access dates, data series, and denominator details for the Ethereum, BSC, and Anchor figures. | The R1 ERROR would be resolved if the named sources actually support the stated figures. |
| T1 circularity sentence | Replace the blanket claim with: “The primary on-chain quantities were available within the cutoff; the April 2022 publications are post-cutoff corroborations only.” | The sentence-level error would be resolved. The analysis would still retain its declared hindsight and calibration limitations. |
| V-final cross-reference | Include the V-final report or change the reference to the actual source that supports the statement. | The reference error would be resolved. |
| No independent silence trigger | Appoint an independent custodian with responsibility to publish non-initiation and non-evaluability statuses, and anchor that role and trigger externally. | The strongest Phase 3 finding would flip if the custodian had authority, a verifiable release date, and an operational way to publish the status without author action. |
| No outcome-independent rater process | Use independently appointed raters; specify qualifications; document outcome recognition; where possible, conceal case identity and outcome. | The rater-selection gameability would be materially reduced, but no retrospective historical procedure can guarantee that every knowledgeable person is outcome-naive. |
| No positive F2 skill bar | If Phase 2 is intended to test added predictive value, require a positive skill margin over the reference model, not merely BSS ≥ 0. | The baseline-only F2 route would no longer qualify as adequate forward performance. This is a design choice, not a repair required by F2's stated calibration-only target. |

The minimal changes above would resolve the identified defects. They would not, by themselves, turn the framework into a demonstrated formal theory. My formal-theory rejection would not flip solely because the documentation and calculator were repaired. The practitioner report could move toward minor revision after the measurement and source repairs. The methodologist report could move toward conditional acceptance as a protocol once the external roles and artifacts existed.

## 5.4 A stricter published research program

I **cannot confidently name** a published research program in an empirical field whose pre-registered failure conditions are demonstrably stricter than this package's. I will not manufacture a comparison.

That is not a claim that PED's design is perfect. Its F1/B5 consequences are meaningful, but its silence mechanism and one-sided U thresholds remain unresolved.

## 5.5 Which recommendations are preferences rather than repairs?

These recommendations are **PREFERENCES**, not claims that the package is false or broken:

- Add a structured literature comparison table.
- Make raters independently appointed rather than author-selected.
- Require outcome blinding where it is practically possible.
- Publish a fixed taxonomy for B6 categories and event classes.
- Require F2 to demonstrate positive predictive skill if the goal is incremental forecasting performance.
- Make γ and t explicit CLI inputs for case-specific probability calculations.
- Watermark or separate historical preliminary documents from the final package.
- Reframe the paper for a research-protocol venue rather than a formal-theory venue.

These items are **repairs**, not preferences:

- Add durable-side decisive thresholds.
- Bring the importable calculator function into line with the declared domain.
- Name and date the figures required by R1.
- Correct the false T1 circularity sentence.
- Correct or supply the V-final cross-reference.
- Supply release artifacts required by the methodology.
- Assign responsibility for publishing adverse status when the author does nothing.

---

# CLOSING VERDICT — FOUR INDEPENDENT JUDGMENTS

## 1. Internally consistent: **NO**

**Strongest evidence:** `METHODOLOGY.md` §8.1 requires two decisive criteria but provides only mercenary thresholds, while the framework's rubric and test analogs require a durable classification as well.

There are also direct documentary and API errors. The central equations are internally consistent; the package as a whole is not.

## 2. Computationally reproducible: **YES, narrowly**

**Strongest evidence:** both suites reproduced their claimed outputs; the independent implementation matched 50,000 random draws with zero divergences and a worst relative difference of \(4.014\times10^{-13}\).

That is a genuine positive result. It does not establish that every software entry point enforces the model's domain: the importable ratio function does not enforce A6.

## 3. Substantively sound as proposed theory with a registered test program: **NO, not yet**

**Strongest evidence:** the framework's central durable-versus-mercenary proposition is not fully operationalized numerically, and Phase 1 remains explicitly “not yet initiated” and “not yet frozen.”

The six-dimensional structure is a plausible research framework. The present formal model is not yet a demonstrated new theory, and the program has not yet earned the word “validated.” The package is largely honest about that distinction.

## 4. Releasable as it stands: **NO**

**Strongest evidence:** the methodology requires release-time verification artifacts and the archive lacks them, while the paper's own R1 rule is violated by the unsourced figures in §§5.1–5.2.

The package is suitable for controlled review. It is not yet ready to be represented as a fully verifiable public release under its own stated release rules.

**Overall assessment:** a serious and unusually explicit research-program proposal, with reproducible mathematics and meaningful prospective failure conditions, but not yet internally clean, fully operational on its central U classifier, or independently enforceable when the author goes silent.