<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Unified terminal audit. Build reviewed: repo zip 70cb0e0c…d0bc. Four ERRORs, all repaired. Dispositions: Addendum 19.

---

# Terminal audit — PED Final Pack v2.3 / Repository v1.0-rc

**Audit date:** November 15, 2026  
**Object reviewed:** the exact uploaded archive, not an earlier copy or a prior review’s description.

## Executive verdict

The package is substantially more serious than a conventional independent research preprint. It has a transparent reduced-form model, explicit limitations, declared retrospective bias, defined comparison baselines, sequential failure conditions, and an unusually detailed plan for making future non-performance visible.

It is not, however, a clean terminal build.

I found **four ERRORs**:

1. The manifest and verification log both overstate the calculator test count: the current suite runs 21 checks, not 22.
2. The calculator breaks the model’s common-rescaling invariance for valid finite inputs near floating-point limits.
3. The U-durability rubric says all four criteria are measurable before outcomes resolve, while the methodology explicitly makes capital elasticity non-evaluable when there is no observable incentive cut or registered natural experiment.
4. The latest instrument-completion checklist points to §8.9 for transparency requirements that §8.9 does not specify.

I found **eight DISCLOSED LIMITATIONS** and **eight PREFERENCES**. The disclosed limitations are important, but they are not defects merely because they are weaknesses. The preferences are design improvements, not errors.

The most consequential red-team result is independent of those four errors: **the author can avoid every public adverse outcome indefinitely by never initiating public release.** That is permitted by the package’s own present rules. Once public release occurs, the subsequent deadlines and adverse-status mechanism are considerably stronger.

**Overall:** strong research-program architecture; promising but underdeveloped theory; no completed empirical validation; not yet a registered study; not ready to be represented as a clean final public-release build.

---

# PHASE 0 — Intake

## 0.1 Exact archive identity

| Object | Bytes | SHA-256 |
|---|---:|---|
| `PED_Final_Pack_v2.3_v1.0rc(4).zip` | 923,210 | `a38eca227f4691e125142c55f07ed73975ff3ce2a75fb3d954c1730c69fc5eb3` |

I computed the hash from the uploaded archive itself.

Both ZIP integrity checks passed:

- Outer archive: `ZipFile.testzip()` returned `None`.
- Nested repository archive: `ZipFile.testzip()` returned `None`.

No unreadable archive members or CRC failures were encountered.

## 0.2 Every outer-archive member

The following are the six files contained directly in the outer ZIP. I computed the byte sizes and SHA-256 hashes independently.

| File | Bytes | SHA-256 |
|---|---:|---|
| `00_Author_Read_Cover_v3.pdf` | 42,660 | `db6c3ff49fcd7913d5716c200a66c41541e1cf8c4fd6bc87908b374e369f052c` |
| `01_PED_Main_Paper_v2.3_read.pdf` | 163,767 | `85bc0e2837ee8ac0cb75c8431084ee21d35f08924573da4e6c417548b32499fc` |
| `02_PED_Evaluation_Kill_Tests.pdf` | 164,350 | `dfc11ed9221f14038f33be9cd982d9e49009e222281000f35e9e1b4e30c1a2ce` |
| `03_PED_Repository_Compilation_v1.0rc.pdf` | 441,270 | `17464e1f1e9f23133a8684130e4b4b52534b14230665191199b31fd573647644` |
| `ped-repo-v1.0-rc.zip` | 191,887 | `70cb0e0cd24a3f36b8e014344c397afb9215dc746cb94c26e08db2291261d0bc` |
| `MANIFEST.txt` | 1,104 | `c266babc1f1094e631241294d465f05e4bb335606037cbfb70a71fa43865660c` |

## 0.3 Every file in the nested repository ZIP

There are 33 files in the nested repository ZIP. No additional nested archives were found.

| File | Bytes | SHA-256 |
|---|---:|---|
| `CITATION.cff` | 641 | `442d3c7b2b8bc4b8453f2b828cc9c8b3e56bef79667943af6f9b598fe9639cfb` |
| `DISCLOSURE.md` | 2,570 | `1059588fcdfdb24cc9ab4429caac773a55939a9ee1c1ad75fc11e1caee764db0` |
| `LICENSE` | 1,222 | `a03cbff944d936824f17b73c637973be925f33377bdab64a037b9fea1f32ac76` |
| `README.md` | 10,370 | `c37691e987533bd10994f48a21694ef600ca542a91e7014a70c63cfcc5618261` |
| `analyses/README.md` | 3,861 | `c1410c8cef5c56806daa28f62b4b6428d7163adb32e5914bbd12a7662cc52433` |
| `analyses/T1-terra-u-durability-kill-test.md` | 11,241 | `ec682f7b001cb0dbbebe83612f86c8be0ca96f554622d19f8168b067a718ea0c` |
| `analyses/T2-sushiswap-directional-retrodiction.md` | 5,097 | `8b762c91a4d512524ec6c16de44e209d68b68d6ab8ee84e393c9aa5f9ea2b65e` |
| `analyses/T3-baseline-ablation-scoreboard.md` | 6,048 | `ac24e09f9a23f4b061afe563f5dcf2e53687ac5ee3d5c5e62c0683f55c187276` |
| `analyses/T4-eos-hostile-selection-retrodiction.md` | 12,886 | `c52bf0a0b22dc045ad3f466d2563b2ad28802f3d5a4396a36e360d34bfcdcef3` |
| `analyses/VERIFICATION-LOG.md` | 49,254 | `60d95eda6070a512cae8c0bbc560b4d50e445b37b387e9caba63dce329323871` |
| `instruments/BR-01/admin-protocol.md` | 3,317 | `aad2d90ba69d7222cf0e23d3b4cfb1934945d822280b3730945c1fa9db648a24` |
| `instruments/BR-01/rater-pack.md` | 8,638 | `5a5a5c86d11a437febbe6ba13681e345634cebe66606a0fc53fa2f3e90232376` |
| `methodology/METHODOLOGY.md` | 29,536 | `1f1b3aa935b8c5315c34e2e35a78fb5d4ce1095d8bbbced7f27b75bd1cd3275e` |
| `methodology/rubrics-and-anchors.md` | 6,204 | `fb4c57d72ac6dfa8d2538644e2c30f94e5f89b756106d39cf31d8245358b3855` |
| `registry/README.md` | 1,808 | `84fb654a0dc4d44b578b53b40740d53540fa7b3caba3b6053c5120ab0fe2a1f5` |
| `registry/entries/.gitkeep` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `reviews/CROSS-EXAMINATION-2026-11-13.md` | 4,173 | `d2e42caabd6b75de8ce25c0006d4ccb0627ce1b2236adef2798a6ff277e4379c` |
| `reviews/IR-01-referee-report.md` | 15,845 | `b00298fc0bf902e3287598751d21d8771b993cd4653e72b0b8a5104b0e83fd33` |
| `reviews/P1-prior-art.md` | 27,663 | `91f164d19499a504f0d8bc82433be2a2f97482998f6764b15786d41c30c8afb8` |
| `reviews/P2-formal.md` | 26,703 | `600947b3ec2c0949c46ad4e07c4b80d44fc4a60d4b9d515c4055d140b9fd76ea` |
| `reviews/P3-remaining-cases.md` | 24,028 | `dc8c3f40254d38be9d6f7a0d2cfedf3d34f38fb39f9fb7f551587d185c06fb4f` |
| `reviews/P4-methods.md` | 36,935 | `4ba44889d04ff5855c96c2d977c7a83c3f26720e79ffbaab64ce70b12cb982f4` |
| `reviews/P5-legal.md` | 32,262 | `bc2191a25f13d0068f2c0e7bd588d7bf7bf5b05b0f672ae39ad678b1d525d068` |
| `reviews/P6-reproduction.md` | 24,559 | `81e3904f83ada55e811ae9fb03bdd47f23bf212c9a2cb95834bb5dfc81b93418` |
| `reviews/P7-hostile-take.md` | 15,067 | `1127c37429b579bbba1e92e76768ebb9282d1cdd85b12475930b5729e85ed37a7` |
| `reviews/P8-claims-tone.md` | 17,201 | `b31d3eb939903b4632a215790ca0f279d6eb4b8c485ef7b3cf24ac4349e10921` |
| `reviews/V1-math-verification-2026-11-05.md` | 11,124 | `d3d64d71ac950af07ebc51716c91e1ce2373fc4bfba4c00a62246e55b8fa6894` |
| `reviews/V2-citation-verification-2026-11-05.md` | 7,537 | `bc527876d1be3550f6ac06b73a845a38c42fa1c5633137c754a0a4cb273d73bf` |
| `reviews/V3-fallacy-review-2026-11-05.md` | 26,545 | `fb678d4f02276184aad1bad23178856b5304181417e2010be0ff15d7de966b45` |
| `templates/retrodiction-template.md` | 1,284 | `c32823fcaf57d63f5005a0539582d82c5fc78c857cfcd0fc1c0a3bab0d4dbf5b` |
| `tools/rationality_ratio.py` | 11,157 | `c7a9bea6a8c78555b0494fe2c937b7a18ef0697184d7ccb13d778763f5cf033f` |
| `tools/test_independent_implementation.py` | 5,833 | `9f5e942096b88012e5010ec6d9aa4343c49599faaee4ab6c0c38df98c9264680` |
| `tools/test_rationality_ratio.py` | 4,612 | `56f41961f04a589c4b7bf71c9b5b4e32f3ac1179168703d7ea15735520c7750e` |

The `MANIFEST.txt` hashes for the five packaged deliverables all match my independent computations. The manifest does not hash itself or the outer archive, which is not a mismatch. The nested repository has no separate internal manifest.

**Manifest result:** five of five listed payload hashes match. No checksum mismatch.

## 0.4 PDFs: text extraction, rendering and metadata

I extracted text and rendered all four PDFs. Their page counts are:

| PDF | Pages | Page format |
|---|---:|---|
| Author read cover | 1 | A4 |
| Main paper | 16 | A4 |
| Evaluation / kill tests | 11 | A4 |
| Repository compilation | 40 | A4 |

I inspected rendered contact sheets and extracted text. I found:

- No visible page clipping that obscures text.
- No visibly unreadable glyphs.
- No broken page layouts that prevent reading.
- No materially stale title block that contradicts the current repository status.
- The evaluation PDF’s opening page prominently says **“HISTORICAL SNAPSHOT — SUPERSEDED”** and identifies its earlier cutoff. That is the correct way to carry an old evaluation forward in an append-only record.
- The author-read cover has a historical note added November 15.
- The main paper’s title and version are consistent with the current v2.3 pack.

One cosmetic observation: the PDF Info `Title` metadata field is blank on the cover, main paper and repository compilation; the evaluation PDF has no useful title field. This does not make their visible title blocks wrong.

### Phase 0 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| P-07 | **PREFERENCE** | Low | Populate the PDF Info title metadata for indexing and document-management tools. Evidence: the `pdfinfo` output for `00_Author_Read_Cover_v3.pdf`, `01_PED_Main_Paper_v2.3_read.pdf`, and `03_PED_Repository_Compilation_v1.0rc.pdf` returns `Title:` with an empty value. The visible document titles themselves are readable and consistent. |

No Phase 0 ERROR findings. No unreadable files. No manifest hash mismatches.

## 0.5 Test suites — both locations

There are two test-suite files in the repository:

- `tools/test_rationality_ratio.py`
- `tools/test_independent_implementation.py`

I ran both from their own directory and again from the repository root.

### Suite 1 — `test_rationality_ratio.py`

Commands:

```bash
cd ped-repo-v1.0-rc/tools
python3 test_rationality_ratio.py
```

and:

```bash
cd ped-repo-v1.0-rc
python3 tools/test_rationality_ratio.py
```

Both executions returned the following output, with exit status 0:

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
PASS  API refuses dc+U<0 (A6) in rationality_ratio()
PASS  CLI refuses P-path without explicit --gamma/--t (exit 2)
PASS  API refuses rationality_ratio NaN
PASS  API refuses network_gate inf
PASS  API refuses adoption_pressure denom<=0
PASS  gate underflow returns 0.0, not an error
PASS  docstring example: g=0.111, Z=-2.815, P=0.057

ALL TESTS PASS
```

**Actual count: 21 PASS lines, not 22.**

### Suite 2 — `test_independent_implementation.py`

Commands:

```bash
cd ped-repo-v1.0-rc/tools
python3 test_independent_implementation.py
```

and:

```bash
cd ped-repo-v1.0-rc
python3 tools/test_independent_implementation.py
```

Both executions returned the following output, with exit status 0:

```text
PASS  independent transcription vs production module: 50000 draws, 0 divergences, worst rel diff 4.014e-13
PASS  g(N_crit) = 1/2 (paper §3.7)
PASS  g(0) = 0 on the registered domain
PASS  docstring example from paper equations: Z(1) = -2.815
PASS  docstring example from paper equations: P = 0.057
PASS  Z(0)>0 <=> R>1/g on the independent implementation (5k draws)

ALL TESTS PASS
```

**Actual count: 6 PASS lines.**

The independent implementation is a genuine strength. It independently transcribes the equation rather than importing the production calculator, and it agrees over 50,000 moderate-magnitude draws. That is much more informative than testing the code against itself.

It does not, however, test the full finite floating-point domain. The counterexample in Phase 2 demonstrates why that distinction matters.

---

# PHASE 1 — The self-audit audit

## 1.1 Latest repair claims checked against the current archive

I worked backward from Addendum 18.

| Log entry | Claim checked | Current-tree result |
|---|---|---|
| Addendum 18 — Nov 15 | Paper §4.3 no longer claims complete six-dimension anchors exist in the repository. | **Verified.** The paper now distinguishes the Cᵢ/Fₛ pilot anchors from the complete Phase 1 instrument. |
| Addendum 18 — Nov 15 | Concentration criterion now requires a subsidized or incentive-bearing venue. | **Verified.** `METHODOLOGY.md` §8.1 and `rubrics-and-anchors.md` use consistent subsidy/incentive language. |
| Addendum 18 — Nov 15 | Zero revenue and zero emissions is non-evaluable on both sides. | **Verified.** Present in `METHODOLOGY.md` §8.1. |
| Addendum 18 — Nov 15 | One item cannot be scored twice across dimensions. | **Verified.** The exact-one-dimension evidence-allocation rule is present in `rubrics-and-anchors.md`. |
| Addendum 18 — Nov 15 | U measures observable incentive-dependence and persistence, not inner motivations. | **Verified.** The clarification is in `rubrics-and-anchors.md`. |
| Addendum 18 — Nov 15 | Instrument-completion checklist is registered as a precondition. | **Present, but its §8.9 cross-reference is inaccurate.** See E-04 below. |
| Addendum 17 — Nov 15 | T1 cutoff repair was completed after the earlier partial repair. | **Verified.** T1 §2 and §7 both now use “on or before March 31, 2022.” The analyses index is consistent. |
| Addendum 17 — Nov 15 | The paper’s Z(0) ↔ R result now qualifies N > 0 and states the N = 0 behavior. | **Verified.** Main paper §3.7 includes both conditions. |
| Addendum 17 — Nov 15 | README distinguishes Git history from OpenTimestamps tamper evidence. | **Verified.** README and `registry/README.md` now agree. |
| Addendum 17 — Nov 15 | Calculator rejects non-finite inputs, enforces the denominator restriction, and handles gate underflow. | **Partially verified.** Those guards exist. They do not prevent intermediate overflow from valid finite inputs; see E-02. |
| Addendum 17 — Nov 15 | Both suites pass from two working directories, 22/22 and 6/6. | **The two-directory behavior is verified. The 22/22 count is not.** Actual output is 21/21 and 6/6. |
| Addendum 16 — Nov 14 | Seven prior defects repaired, including A6 API enforcement, durable-side U thresholds, source naming, T1 cutoff wording and pre-release CFF status. | **Verified in the current files.** |
| Addendum 15 — Nov 13 | §8.13 activation deadlines and consequences installed. | **Verified.** Current `METHODOLOGY.md` contains them. |

The earlier T1 cutoff repair is particularly worth noting. Addendum 16 reported it fixed when one half was still wrong. Addendum 17 acknowledges this explicitly and corrects it. The current T1 file is now internally consistent on the cutoff. I found no remaining instance of that particular half-applied repair in the current version.

The older Addenda 1–14 are historical records. Their prior wording is not automatically a present defect because the repository is append-only and later entries explicitly supersede earlier decisions. I did not treat an old, clearly historical statement as current merely because it remains in the log.

## 1.2 Current status claims checked

The following status claims are consistent with the archive:

- Repository version is `v1.0-rc`.
- Main paper is v2.3.
- Phase 1 has not been initiated.
- Methodology is not yet frozen.
- Complete six-dimension anchors and a full rater pack are not yet in the current repository.
- Named reader and additional human raters remain open roles.
- Registry is intentionally empty.
- The current package is pre-release.
- Public release and the §8.13 clocks have not yet begun.
- The evaluation PDF is a superseded historical snapshot.
- T4/EOS is an illustration, not a resolution of the compression question.
- Terra is a qualitative kill-test/calibration case, not a numeric-threshold validation case.

The archive contains no `.git` directory or OpenTimestamps proof. That is consistent with the stated pre-release condition, but it has implications for the trust audit.

## Phase 1 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| E-01 | **ERROR** | Low | The current test-count claim is false. `MANIFEST.txt` says: “**Test suites pass (22/22, 6/6, from any directory)**.” `analyses/VERIFICATION-LOG.md`, Addendum 17, says: “**22/22 and 6/6 PASS, verified from two working directories**.” But `tools/test_rationality_ratio.py` emits 21 PASS lines, and both executions I ran returned 21. The suite passes; the recorded count is wrong. |
| D-01 | **DISCLOSED LIMITATION** | Critical | There is no pre-release deadline. `analyses/VERIFICATION-LOG.md`, Addendum 17, says: “**Declined, with reasons: a pre-release release-by date (P3-01) — release timing is coupled to the companion book's launch, and before release no public claims exist to hold accountable; the §8.13 regime deliberately binds from release.**” README states: “**the §8.13 clocks start only at that release**” (`README.md`, §Participation). A public accountability regime cannot enforce a deadline before the author chooses to activate it. This is the decisive global escape. |
| D-02 | **DISCLOSED LIMITATION** | High | The study is not registered or fully frozen. `METHODOLOGY.md:3`: “**Status: to be frozen at Phase 1 registration — not yet frozen.**” `rubrics-and-anchors.md:5` says the complete six-dimension instrument is completed and frozen at Phase 1 registration. README says the reader and rater roles are open and: “**Phase 1 registration is not initiated by this release**” (`README.md:48–53`). These are explicit preconditions, not misrepresented completed work. They do mean there is no currently executable six-dimension scoring instrument. |
| D-03 | **DISCLOSED LIMITATION** | High | T1 still carries release-pass evidence blockers. `VERIFICATION-LOG.md:179` says: “**Anchor ~67–72% concentration — X pending the registered cutoff-date chain recomputation (→ P); Anchor $2.88M/day net-loss computation — S/U (alanauch link dead; structural deficit M via live sources); Do Kwon deposits-up-borrowing-down quote — X/U (primary to pin); TFL ~$70M July 2021 injection — U (primary to pin)**” and concludes: “**All U items are release-pass blockers under R5.**” This is honestly disclosed, but the Terra evidence is not yet fully reproducible. |
| D-07 | **DISCLOSED LIMITATION** | Moderate | The audit trail and prior independent-review provenance are not independently authenticated by this archive. `README.md:15` says Git history is “**the audit trail**” and OpenTimestamps is “**the tamper-evidence claim**”; neither the Git history nor timestamp proofs are in the ZIP. The log’s statements about fresh-context and third-party reviews are records of what the author says occurred, not independently authenticated session evidence. The present archive hash proves the bytes reviewed, not the chronology of their earlier creation and revision. |

**Phase 1 conclusion:** the most recent repair claims are substantially borne out in the current files. The most important incomplete repair was caught and corrected by the author’s own Addendum 17. The remaining log problems are the wrong test count and the inaccurate §8.9 pointer, not evidence of a current half-applied T1 cutoff repair.

---

# PHASE 2 — Integrity and reconstruction

## 2.1 The proposition graph: core model

The central model in `01_PED_Main_Paper_v2.3_read.pdf`, §3.7, is:

\[
P(\text{adoption},t)=\frac{1}{1+e^{-Z(t)}}
\]

\[
Z(t)=\frac{1}{V}
\left[
(\Delta c+U)g(N)-F_s-\frac{C_i}{\tau}e^{-t/\tau}
\right]
\]

\[
g(N)=\frac{(N/N_{\mathrm{crit}})^\gamma}
{1+(N/N_{\mathrm{crit}})^\gamma}
\]

I reconstructed the identities from the stated definitions.

### Gate properties

On the registered domain \(N\geq0\), \(N_{\mathrm{crit}}>0\), \(\gamma>0\):

- \(g(0)=0\).
- \(g(N_{\mathrm{crit}})=1/2\).
- \(g(N)\) increases monotonically for positive \(N\).
- \(g(N)\to1\) as \(N\to\infty\).
- For every finite positive \(N\), the mathematical value is below 1.

These properties are correctly represented by the equation and ordinary numerical implementation. The production code returns the floating-point approximation `1.0` for sufficiently extreme positive log ratios, which its own implementation identifies as a numerical saturation behavior.

### Rationality Ratio identity

Let:

\[
D=F_s+\frac{C_i}{\tau}>0,\quad B=\Delta c+U\geq0
\]

Then:

\[
R=\frac{B}{D}
\]

At \(t=0\):

\[
Z(0)=\frac{1}{V}(Bg(N)-D)
\]

Since \(V>0\) and \(D>0\):

\[
Z(0)>0 \iff Rg(N)>1
\iff R>\frac{1}{g(N)}
\]

This is correct for \(N>0\). At \(N=0\), \(g=0\), so \(Z(0)=-D/V<0\), and no finite threshold applies. The paper now explicitly includes that qualification.

### Cost-flow identity

The one-time implementation-cost stock is represented by the flow:

\[
\frac{C_i}{\tau}e^{-t/\tau}
\]

For \(\tau>0\):

\[
\int_0^\infty \frac{C_i}{\tau}e^{-t/\tau}\,dt=C_i
\]

This is correct. The cost is counted once in flow units over an unbounded horizon.

### Dimensional consistency

The package’s stated units are coherent:

- \(\Delta c,U,F_s,V\): common net-utility-per-user-period unit.
- \(C_i\): stock equivalent in that unit.
- \(C_i/\tau\): flow in the same per-period unit.
- \(N,N_{\mathrm{crit}}\): same adoption-count or adoption-measure units.
- \(\gamma\): dimensionless.
- \(t,\tau\): same time unit.
- \(Z\): dimensionless, as required by the logistic function.

The derivation is sound under the declared assumptions.

### Boundary and limiting behavior

I checked the equation at the relevant boundaries:

| Boundary or limit | Consequence |
|---|---|
| \(N=0\) | Gate is zero; adoption pressure is negative under the registered domain. |
| \(N=N_{\mathrm{crit}}\) | Exactly half the gross benefit enters the net score. |
| \(N\to\infty\) | Gate approaches one; network discount vanishes. |
| \(t=0\) | Full initial amortization flow \(C_i/\tau\) is present. |
| \(t\to\infty\) | The implementation-cost flow tends to zero. |
| \(V\to\infty\) | \(Z\to0\); logistic index tends to one half. |
| \(V\to0^+\) | The logistic index approaches a step at the sign of the bracket, with one half at zero. |
| \(\gamma\to0^+\), \(N>0\) | Gate tends to one half for fixed positive \(N/N_{\mathrm{crit}}\); the \(N=0\) endpoint remains zero. |
| \(\gamma\to\infty\) | Gate approaches a step around \(N_{\mathrm{crit}}\), retaining the half-value at the threshold. |
| \(\tau\to\infty\), finite \(t\) | Initial amortization flow tends to zero; over the full infinite horizon the integrated cost remains \(C_i\). |
| \(\tau\to0^+\) | The cost flow concentrates near \(t=0\); for fixed positive \(t\), it tends to zero. |

No further mathematical error was demonstrated in these identities.

## 2.2 The critical-mass slope description

The paper says:

> “The critical-mass threshold Ncrit marks the network gate’s half-realization point — the region where realized benefit rises fastest with network growth”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.4.

The first part is correct: at \(N=N_{\mathrm{crit}}\), \(g=1/2\).

The second part needs qualification. Define \(x=N/N_{\mathrm{crit}}\). Then:

\[
\frac{dg}{dN}
=
\frac{\gamma}{N_{\mathrm{crit}}}
\frac{x^{\gamma-1}}{(1+x^\gamma)^2}
\]

For \(\gamma=1\), the absolute marginal slope is:

\[
\frac{dg}{dN}
=\frac{1}{N_{\mathrm{crit}}(1+x)^2}
\]

That slope is largest at \(N=0\), not at \(N=N_{\mathrm{crit}}\). For \(\gamma=2\), the maximum occurs at \(x=1/\sqrt3\), also not at one.

There is a natural interpretation under which the prose is correct: the slope with respect to **log network size**, \(d g/d\ln N\), is maximized at \(N=N_{\mathrm{crit}}\). The text does not specify that derivative.

I therefore classify this as a preference for precise mathematical wording rather than a definitive ERROR: the half-realization statement is correct, and the “fastest” statement can be rescued by an explicitly proportional-growth interpretation.

## 2.3 Code reconstruction and adversarial inputs

### E-02 — finite-input overflow breaks a stated identity

The paper states:

> “Z is invariant to a common rescaling of (Δc, U, Fₛ, Cᵢ, V), so only ratios to V are identified”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7.

The implementation does not preserve that identity across the full registered finite-input domain.

In `tools/rationality_ratio.py`, the function computes the denominator and numerator by adding the raw values before division:

```python
denom = fs + ci / tau
...
return (dc + u) / denom
```

`adoption_pressure()` similarly forms the raw arithmetic terms before dividing by \(V\).

#### Exact reproduction

Run from the repository’s `tools/` directory:

```bash
python3 - <<'PY'
from rationality_ratio import rationality_ratio, adoption_pressure

base_R = rationality_ratio(0.8, 0.4, 0.8, 0.6, 1.0)
scaled_R = rationality_ratio(
    1.2e308, 6e307, 1.2e308, 9e307, 1.0
)

base_P = adoption_pressure(
    0.8, 0.4, 0.8, 0.6, 1.0,
    1.0, 1.0, 1.0, 1.0, 0.0
)
scaled_P = adoption_pressure(
    1.2e308, 6e307, 1.2e308, 9e307, 1.0,
    1.5e308, 1.0, 1.0, 1.0, 0.0
)

print(base_R, scaled_R)
print(base_P, scaled_P)
PY
```

Actual output:

```text
0.8571428571428573 nan
(-0.7999999999999999, 0.3100255188723876, 0.5) (inf, 1.0, 0.5)
```

All inputs are finite and domain-valid. The second set is a common scale factor of \(1.5\times10^{308}\) applied to the same five terms. The mathematical result should be unchanged:

- \(R\approx0.8571428571\)
- \(Z=-0.8\)
- \(P\approx0.3100255\)

Instead, the calculator returns `nan`, `inf`, and `1.0`.

The CLI also exits successfully:

```bash
python3 rationality_ratio.py \
  --dc 1.2e308 --u 6e307 --fs 1.2e308 --ci 9e307 \
  --tau 1 --v 1.5e308 --n 1 --n-crit 1 --gamma 1 --t 0
```

Actual output:

```text
Rationality Ratio R = nan   (costs exceed benefits)
g(N) = 0.500   Z(t=0) = inf   P(adoption pressure) = 1.000
Reminder (R3): report P as a range under stated assumptions, never as a point estimate with implied precision. P is an instantaneous pressure index, not a cumulative 'migrated by t' probability.
R1 check: every input above must have a named source+date or be labeled an assumption in the accompanying analysis.
EXIT=0
```

There is an additional valid-domain failure at a degenerate zero-net-benefit boundary:

```python
adoption_pressure(2, 0, 0.5, 0.5, 1, 1e-309, 1, 1, 1, 0)
```

Actual output:

```text
ValueError: Z is NaN — an input is not a finite number.
```

The mathematical bracket is exactly zero, so the correct result is \(Z=0\), \(P=0.5\). The failure occurs because the implementation computes `1/v` as infinity and then multiplies by zero.

**Classification: ERROR.** The package’s ordinary-range tests pass, but the production calculator does not correctly implement its own scale-invariance proposition for all valid finite inputs.

## 2.4 U-durability measurability

### E-03 — universal measurability claim is too broad

The rubric states:

> “All four are measurable from Tier 1–2 sources before outcomes resolve.”  
> — `methodology/rubrics-and-anchors.md:49`.

The methodology qualifies one of the four criteria:

> “absent an observable cut or registered natural experiment in the window, this criterion is **non-evaluable** on the durable side, never decisive”  
> — `methodology/METHODOLOGY.md:73`.

The T1 analysis is even more explicit about its own case:

> “the rubric's observable, liquidity exiting on marginal APR reductions, was never observed pre-event because the rate was never cut pre-event.”  
> — `analyses/T1-terra-u-durability-kill-test.md:26`.

The criterion can be measured when the necessary event exists. It cannot always be measured in every case from pre-outcome evidence. The methodology has the more accurate statement.

**Classification: ERROR.** The rubric’s blanket measurability claim should be narrowed to conditional measurability.

## 2.5 Cross-reference reconstruction

The latest checklist says:

> “per-case freezing of revenue/emissions accounting conventions, concentration denominators, and clustering tool/version per §8.9's transparency outputs.”  
> — `analyses/VERIFICATION-LOG.md`, Addendum 18.

But `METHODOLOGY.md` §8.9 defines the transparency outputs as:

> “raw totals, informative-cell proportions, and per-baseline exclusion counts”  
> — `methodology/METHODOLOGY.md:121`.

Those are the scoreboard outputs. They are not the per-case accounting conventions, concentration denominators, or clustering tool/version requirements.

The closest related section is §8.13, which calls for evidence-pack logs and published sampling-frame information. The actual measurement conventions are registered as an Addendum 18 precondition, but the §8.9 pointer does not identify them.

**E-04 — ERROR.** This is a wrong cross-reference in the latest instrument-completion checklist. The checklist exists; the pointer is what is wrong.

## 2.6 Cross-file proposition graph: reconciliation summary

| Commitment | Locations checked | Result |
|---|---|---|
| Model equation and network gate | Main paper §3.7; `METHODOLOGY.md`; production calculator; independent transcription | Agrees for ordinary tested inputs; finite-overflow counterexample E-02. |
| Domain restrictions | Paper §3.7; methodology model-form statement; code guards | Agrees on stated restrictions. |
| \(g(0)=0\), \(g(N_{\rm crit})=1/2\) | Paper, code, tests, independent implementation | Agrees. |
| \(Z(0)>0 \iff R>1/g(N)\) | Paper, code, docstrings, tests | Correct with N > 0 qualification; N = 0 is handled. |
| Cost amortization | Paper §3.7; code; test integration | Correct in mathematical form. |
| Meaning of \(P(t)\) | Paper §3.7; README; calculator reminder | Consistent: instantaneous adoption-pressure index, not cumulative migration probability. |
| Six named dimensions | Paper §§3–4; README; rubrics | Conceptually consistent, but not six independently identified cardinal parameters. The paper discloses this. |
| U durability thresholds | Paper §3.5; rubric; Methodology §8.1; T1 | Broad criteria agree; universal measurability statement does not. |
| Evidence allocation | `rubrics-and-anchors.md`; Addendum 18 | Present and consistent. |
| Baselines B1–B6 and B5 compression | Methodology; README; T3/T4 | Current status consistent. T3 is explicitly pre-B6 and not current F1 evidence. |
| F1 sequential decision procedure | Methodology §§5, 8.9–8.11; README | The sequential procedure is internally aligned. |
| F2 volume, horizon and evaluation | Methodology §§5, 8.13; README | Aligned. It tests calibration, not positive skill. |
| F3 inter-rater agreement | Methodology §§8.5, 8.7, 8.12; BR-01 | Aligned; reliability not yet demonstrated. |
| Public release and registration status | Manifest; README; CITATION.cff; registry; Methodology | Aligned: pre-release, no Phase 1 registration, empty registry. |
| Current T1 cutoff | T1 §§2 and 7; analysis index; verification log | Aligned after the Addendum 17 correction. |
| T4/EOS status | T4; analyses index; Methodology; README | Aligned: illustration only, compression remains open. |
| §8.9 checklist pointer | Addendum 18 versus Methodology §8.9 | Incorrect: E-04. |

All relative Markdown links I checked resolve. I found no broken file links. The §8.9 issue is semantic: the target section exists, but does not contain what the citing text says it does.

## 2.7 Canonical empirical fact sheet

This is where the package’s own epistemic qualifications matter most.

| Subject | Current record | What the evidence does and does not establish |
|---|---|---|
| Terra / Anchor | T1 cutoff: March 31, 2022. Collapse: May 2022. Qualitative U instrument: 2/4 decisive, 2 leaning, with concentration conditional on on-chain recomputation. | T1 is a qualitative kill test, not a numeric-threshold validation. The numeric threshold is calibrated on Terra and cannot be tested by it. |
| Terra revenue/emissions | T1 describes a contemporaneous figure of approximately $1.8M/day revenue against a $2.88M/day net loss; it now notes that the implied approximately 2.6× outflow/revenue relationship would be *leaning*, not decisive, under the registered 3× numeric rule. | The key net-loss link is dead and single-source. The structural deficit is corroborated, but the precise number is not independently reproduced from the current package. |
| Terra concentration | Secondary figures around 67–72% are identified as post-cutoff corroboration. | The package says the decisive classification is conditional on a March 31, 2022 on-chain recomputation. That calculation is still a release-pass blocker. |
| SushiSwap / Uniswap | T2 records more than $800M moving in the initial attack and a subsequent recovery, while distinguishing raw TVL from the pool-level short-window result. | T2 acknowledges that Zhao et al. (2024) found no statistically significant deposit-side displacement in the short post-attack window and increased Uniswap volume. The package says the windows and outcome variables differ; it does not present this retrodiction as discovery. |
| T2 baselines | T2 explicitly says B1 and B3 also called the case correctly. | On this case alone, PED matches the best baselines rather than beating them. Its claimed contribution is explanatory texture, not unique directional accuracy. |
| T3 six-case scoreboard | Six historical cases; pre-B6; B5 roughly matches full PED on that set. | This is not current F1 performance. It initially raised a compression signal. The later EOS case no longer resolves that signal. |
| EOS | T4 calls the direction correctly but was selected after the compression signal and with the outcome known. | T4 is now explicitly an illustration, not evidence that the six-dimension model beats B5. The Solana counter-case and random battery remain necessary. |
| Solana | Standing counter-case, registered as a Phase 1 extension. | It is not a completed current retrodiction in the archive. |
| Base / Arbitrum | The paper’s own current-state discussion records an incorrect directional call. | This is an important admission, not an independently validating result. It should remain visible in any summary of the program’s track record. |

For wider context, the scholarly prior art is relevant to how much novelty the theory can claim. UTAUT2 already models hedonic motivation, price value and habit in technology adoption; Cong, Li and Wang model endogenous token-platform adoption with network effects and intertemporal feedback; Sockin and Xiong model token-price fragility when speculative trading crowds users out. The package itself cites these works and does not claim that non-efficiency motivation is an entirely new observation. [AIS eLibrary](https://aisel.aisnet.org/misq/vol36/iss1/13/)

### Phase 2 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| E-02 | **ERROR** | Moderate | The production code violates common-rescaling invariance for valid finite inputs. Exact reproduction and outputs are above. |
| E-03 | **ERROR** | Low | The rubric’s blanket claim that “All four are measurable” conflicts with the explicit non-evaluable condition for elasticity. Exact evidence: `rubrics-and-anchors.md:49`, `METHODOLOGY.md:73`, `T1:26`. |
| E-04 | **ERROR** | Low | Addendum 18 points to §8.9 for measurement conventions that §8.9 does not define. Exact evidence: Addendum 18 in `VERIFICATION-LOG.md`; `METHODOLOGY.md:121`. |
| P-01 | **PREFERENCE** | Moderate | Make the derivative interpretation explicit. `01_PED_Main_Paper_v2.3_read.pdf`, §3.4 says Ncrit is “the region where realized benefit rises fastest with network growth.” If this means proportional growth, state \(d g/d\ln N\); if absolute adopter increments, the claim is not generally true. |
| D-05 | **DISCLOSED LIMITATION** | High | The model’s dimensions are not all separately identified from the equation. The paper says: “Δc and U enter only as a sum, so within any single case U is identified only as a residual after an independent cardinal measurement of Δc” and “Ncrit is weakly identified from adoption data alone” (`01_PED_Main_Paper_v2.3_read.pdf`, §3.7). This is disclosed, but materially narrows the meaning of “six-dimensional” estimation. |

---

# PHASE 3 — Three referee assessments

These are three disciplinary referee lenses applied to the package, not three actual outside human referees. I cannot authenticate or manufacture independent human reports. Each lens is evaluated separately below.

## A. Formal theorist

### Restatement of the claim

PED proposes a reduced-form adoption-pressure index in which efficiency and non-efficiency benefits are gated by network position, opposed by resistance and decaying implementation costs, with uncertainty scaling the decisiveness of the net result. Its more distinctive claim is that non-efficiency utility can be assessed not merely by magnitude but by durability: does adoption persist when incentives compress?

### Main assessment

The formal structure is clear enough to understand, derive and implement. It is not yet a strongly derived theory of protocol adoption.

The components are conceptually recognizable, but the mathematical specification compresses them. \(\Delta c\) and \(U\) enter only through their sum. \(F_s\) and the amortized \(C_i\) enter as opposing terms. The network effect is represented through a chosen saturating power-law gate. \(V\) scales the aggregate. The model does not estimate six independently identified causal effects from one observed adoption path.

The author recognizes this. The problem is not concealment. The problem is that the theoretical contribution is correspondingly narrower.

The paper’s own limitations include:

> “A9) exogenous N — adoption probability does not feed back into network size, so the model is a static map from conditions to pressure, and genuine tipping dynamics would require a feedback closure N′ = f(P, N) that is not specified here.”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7.

This matters because the paper’s network discussion describes feedback and critical-mass dynamics, whereas the current formal equation cannot generate endogenous network growth.

The prior-art problem is real but not fatal. The paper acknowledges:

> “Non-efficiency motivation is not an original observation”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §2.5.

It then makes the narrower contribution claim:

> “what does not yet exist — and what this paper contributes — is the conjunction: all six dimensions held jointly with crypto-native operationalizations …; an ex-ante, falsifiable instrument that classifies non-efficiency motivation by durability …; and an estimation-and-validation methodology”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §2.5.

That is a legitimate synthesis claim to investigate. It is not yet established by comparative evidence.

The relevant alternative literature is not distant or irrelevant. UTAUT2 includes hedonic motivation and price value; Cong, Li and Wang specify endogenous network adoption and token-price feedback; Sockin and Xiong model speculative token trading as a possible source of platform fragility. These alternatives cover parts of the proposed mechanism and should be compared more rigorously. [AIS eLibrary](https://aisel.aisnet.org/misq/vol36/iss1/13/)

### Required questions

1. Why is this additive-gated form preferable to an endogenous adoption model with user-network feedback?
2. What evidence shows that \(U\) is empirically distinguishable from efficiency, switching cost, network position and resistance?
3. Why is a symmetric logistic mapping preferable to other link functions or an explicit status-quo threshold?
4. Does the durability instrument add information beyond existing token-incentive and user-retention measures?
5. What is the formal reason for treating the proposed six dimensions as sufficiently exhaustive?

### Verdict

**REJECT for a selective formal-theory venue.**

**Single decisive reason:** the equation is a transparent reduced-form synthesis, not yet a derived, empirically identified new mechanism. The author’s own disclosures support that judgment.

This is not a judgment that the theory is false. It is a judgment that the formal contribution is not yet strong enough for a selective theory paper.

## B. Domain practitioner

### Restatement of the claim

PED is an operational framework for diagnosing protocol transitions across user, professional and builder segments. It argues that adoption cannot be understood from efficiency, liquidity or distribution alone; the persistence of incentive-driven participation matters. Its practical contribution would be a repeatable way to score these dimensions using dated public evidence and to test whether the result beats simple heuristics.

### Main assessment

The package shows good awareness of the danger of retrospective narratives. It is especially valuable that it preserves adverse cases, corrects the T3 scoreboard’s construal problem, and reclassifies EOS after recognizing that it cannot resolve compression.

But the empirical foundations are uneven.

Terra carries too much evidentiary weight for a case whose decisive concentration measurement remains conditional. The package says so itself. The $2.88M/day net-loss calculation rests on a dead link; the July 2021 TFL injection needs a primary citation; the concentration ratio needs the cutoff-date chain recomputation. Capital elasticity was not directly observed before the event.

The T1 analysis says:

> “the concentration criterion's decisive status is conditional on a registered cutoff-date chain recomputation”  
> — `analyses/T1-terra-u-durability-kill-test.md:8`.

The unresolved evidence is not incidental if Terra is the central illustration of the durability claim.

The operational rules also need more precision before use on new cases. R4 says clustering is applied:

> “where tooling permits”  
> — `methodology/METHODOLOGY.md:25`.

The latest checklist requires per-case revenue/emissions conventions, concentration denominators and clustering tools to be frozen, which is a sensible step. But the algorithm, feasibility rule and denominator choices are not yet present as a completed instrument.

The package correctly records the SushiSwap literature tension:

> “This is in tension with the raw TVL narrative cited in §3 … but the window and outcome variables differ”  
> — `analyses/T2-sushiswap-directional-retrodiction.md:25`.

That is a good disclosure. It also means the case is not a straightforward confirmation.

### Required questions

1. Where is the reproducible March 31, 2022 Anchor-deposit / UST-supply calculation?
2. What precise denominators are used for each concentration measure?
3. Which clustering algorithm, version and feasibility rule will be used?
4. How will cases be treated when there is no incentive cut or natural experiment?
5. How will the random sample avoid excluding failed protocols whose data are incomplete or unavailable?

### Verdict

**MAJOR REVISION.**

**Single decisive reason:** a central empirical case still depends on unresolved or conditional source work, and the measurement conventions needed to reproduce the classifications are not yet frozen.

The author is unusually candid about this. Candid disclosure reduces the risk of misleading the reader; it does not replace the missing evidence.

## C. Methodologist

### Restatement of the claim

PED is a proposed, pre-committed empirical research program. It separates calibration cases from discovery-grade tests, defines baselines, sets sequential failure conditions, includes a compression test that can withdraw the six-dimension claim, requires blinded human scoring, and creates deadlines that turn non-performance into an adverse public status.

### Main assessment

This is the strongest part of the package.

The design is materially better than a loose promise to test a theory later. It has defined:

- calibration versus discovery evidence;
- F1, F2 and F3;
- B1–B6;
- a B5 compression consequence;
- Solana’s special role;
- a three-valued outcome taxonomy;
- registration and scoring deadlines;
- public sampling and evidence-pack artifacts.

The central weakness is readiness. The Methodology itself says:

> “Status: to be frozen at Phase 1 registration — not yet frozen.”  
> — `methodology/METHODOLOGY.md:3`.

The rubrics say the full six-dimension instrument does not yet exist as a completed pack, while the README says Phase 1 has not been initiated. The current repository has one Tier B pilot, not the required full set of Tier A human raters and independent reliability results.

The blinding is also narrower than a general reader may infer. The raters are blinded to the paper’s case narratives, not necessarily to historical outcomes. The test cases are historical. A protocol-literate rater may know the outcome from public information, and the author necessarily knows the history. That is acceptable for a declared retrodiction design, but it is not equivalent to a genuinely outcome-blind prospective test.

F2 is another example of scope being correctly disclosed but modest. The author explicitly declines a positive-skill bar; F2 is a calibration test. Passing it would not establish predictive skill beyond the reference forecast.

### Required questions

1. Are the complete anchors, scoring pack, metric definitions and sample eligibility rules frozen before any Phase 1 scoring?
2. Who chooses the reader and raters, and what qualification or conflict criteria govern selection?
3. Will raters be shielded from case identity and outcome information where possible, not merely paper narratives?
4. Who independently checks the sample frame’s completeness?
5. What does a passing F2 result mean if forecasts are calibrated but do not beat the base-rate benchmark?
6. How are missing or non-evaluable dimensions handled in the final system-level decision?

### Verdict

**MAJOR REVISION.**

**Single decisive reason:** the validation program is not yet frozen or registered, and its complete measurement instrument and human scoring apparatus remain outstanding.

---

## Phase 3 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| D-04 | **DISCLOSED LIMITATION** | High | The case material is retrospective and outcome-aware. README says: “**the four completed case analyses are structured illustrations conducted with outcomes known, not tests**” (`README.md:11`). T4 says it was “**selected after the T3 compression signal appeared, with its outcome known**” (`T4:53`). The package correctly limits the evidentiary function of these analyses. They do not establish discovery-grade performance. |
| D-03 | **DISCLOSED LIMITATION** | High | T1’s source and calculation limitations remain. Evidence is quoted under Phase 1. This is particularly important to the practitioner referee’s assessment. |
| D-05 | **DISCLOSED LIMITATION** | High | The paper acknowledges that U is a residual and Ncrit is weakly identified; A9 excludes endogenous network feedback. Evidence quoted under Phase 2. |
| D-06 | **DISCLOSED LIMITATION** | Moderate | The author deliberately declined a positive-skill requirement. Addendum 16 says: “**Declined, with reasons: an F2 positive-skill bar (F2 is registered as a calibration test**” (`VERIFICATION-LOG.md`, Addendum 16). F2 can test calibration and overconfidence; it does not require beating the base rate. |
| P-02 | **PREFERENCE** | High | The formal argument would be stronger with a comparative model-selection section. The paper’s own novelty formulation is “**the conjunction**” (`01_PED_Main_Paper_v2.3_read.pdf`, §2.5). I would require a structured comparison against UTAUT2, tokenomics/network-adoption models and the cryptocurrency-fragility literature, explaining what the current form adds and what it deliberately leaves out. |
| P-03 | **PREFERENCE** | High | Add an independent construct-validity program for the six dimensions. The paper itself says “**Δc and U enter only as a sum**” and that U is identified “**only as a residual**” (`01_PED_Main_Paper_v2.3_read.pdf`, §3.7). The one-fact-one-dimension rule helps prevent double-counting; it does not establish discriminant validity. |

---

# PHASE 4 — Red team

For this phase only, I assume the strongest hostile hypothesis: the package has been designed to appear falsifiable while preserving ways for the author to avoid an adverse result.

That is a stress test of the rules, not a claim about the author’s actual intention.

## 4.1 Highest-impact escape: do not release

The executable sequence is simple:

1. Keep the archive in pre-release status.
2. Do not publicly release the repository or paper.
3. Do not create the public registry release artifacts or release timestamp.
4. Do not start the §8.13 clocks.
5. Keep release timing coupled to the companion-book launch, which has no package-enforced longstop.

This is allowed by the exact wording of the current package.

The README says:

> “The public release — which has not yet occurred: this archive is the pre-release pack, and the §8.13 clocks start only at that release”  
> — `README.md:48`.

The verification log says:

> “release timing is coupled to the companion book's launch”  
> — `analyses/VERIFICATION-LOG.md`, Addendum 17.

The author can therefore indefinitely avoid every public empirical result and every public accountability deadline by not releasing.

This is not a clever interpretation of a vague clause. It is the expressly chosen policy.

## 4.2 Remaining author discretion, ranked by possible outcome swing

| Rank | Residual discretion | Executable permitted sequence | Outcome-swing potential | Existing safeguard and residual |
|---:|---|---|---|---|
| 1 | Release timing | Never publish the public release; keep all activation clocks inactive. | **Extreme** | No pre-release longstop exists. |
| 2 | Random-sample eligibility frame | Choose the eligible universe and inclusion rules; exclude cases whose data are judged inadequate; hash the resulting frame; use the public random source to select the sample. | **High** | §8.13 requires the frame, snapshot hash, eligibility rules and random draw. The draw can be random while the frame remains selectively constructed. |
| 3 | Rater and reader selection | Receive applications; select two applicants meeting the open-ended “protocol-literate” description; reject others as insufficiently qualified. | **High** | At least two raters, narrative blinding and no authorship stakes are useful safeguards. There is no objective qualification rubric, independent appointing body or conflict-selection procedure. |
| 4 | Metric denominators and measurement conventions | Select case-specific revenue/emissions conventions, concentration denominators and clustering tools before the formal Phase 1 scoring; lock them once selected. | **High** | Addendum 18 makes these preconditions. But the historical cases are already known to the author, and the checklist currently resides in the log rather than a fully operational methodology section. |
| 5 | R4 clustering feasibility | Choose a tool/version for a case, or determine clustering is not feasible for that chain and report only the non-clustered result alongside the unfiltered figure. | **Moderate–high** | R4 requires reporting unfiltered counts and says clustering occurs “where tooling permits.” There is not yet a common feasibility or minimum-quality rule. |
| 6 | B6 category assignment | Define the “same category” classification for a new case; the selected historical category determines which heuristic has the best record and becomes B6. | **Moderate** | §8.12 requires category assignments and selection records to be published before outcome inspection. The category taxonomy itself is not sufficiently specified in the current files. |
| 7 | F2 forecast selection | Register forecast classes for which the reference rate and event definitions are tractable; make forecasts that are calibrated but not necessarily more accurate than the baseline. | **Moderate** | Eligibility rules exclude near-certainties and mechanically scheduled events. F2 is explicitly a calibration test, not a skill test. This is not an escape from the claimed test; it is a limit on what passing proves. |

### Rater-selection exploit in more detail

README says:

> “Protocol-literate people — DeFi analysts, protocol engineers, researchers”  
> — `README.md:50`.

Applications are made by submitting a GitHub Issue with one paragraph about the applicant’s background.

A determined author could:

1. receive several applications;
2. choose two qualified but thesis-sympathetic applicants;
3. reject more critical candidates based on the undefined “protocol-literate” criterion;
4. have the chosen raters score the evidence packs while blinded to the paper narratives.

This does not violate the literal rules. F3 can detect disagreement, but two similarly predisposed raters can agree with each other. Agreement is not proof of validity.

### Sampling-frame exploit in more detail

The random-sample battery is a meaningful defense against selecting only cases that make PED look good. But randomization protects the draw from the frame; it does not necessarily protect the construction of the frame.

A determined author could define an eligibility frame containing only protocols with adequate historical data or other favorable inclusion features, then carry out a perfectly random draw from that frame.

The package does promise to publish the frame and eligibility rules, which makes the decision inspectable. What is missing is a sufficiently objective universe definition and an independent completeness check against a broader historical listing.

### Denominator and clustering exploit in more detail

The concentration threshold depends on a relevant deposit/liquidity base. The practical result can move materially depending on whether the numerator and denominator are defined as protocol deposits, circulating supply, total liquidity, a subset of incentivized pools or another base.

The checklist promises these will be frozen before Phase 1 registration. That is good. It does not yet specify a uniform decision procedure for how a denominator is chosen or what level of clustering-tool performance makes filtering feasible.

In historical cases, the author has already seen the outcomes. A formal freeze before Phase 1 scoring still helps, but it cannot make the author’s earlier knowledge disappear.

## 4.3 Silence attack

The package has made meaningful progress here.

It says:

> “The declarations above are author-published — a single-author program has no custodian who can be compelled to publish them.”  
> — `methodology/METHODOLOGY.md:152`.

It then makes deadline dates externally timestamped and says:

> “Silence is thereby not invisible but provable, and the breach record is the reader's to make”  
> — `methodology/METHODOLOGY.md:152`.

After release, the following consequences are specified:

- no named reader and raters within 12 months: publish Phase 1 non-initiation;
- reader and raters recruited but no registration within 60 days: publish non-initiation;
- no first forward-registry entry within 6 months: F2 non-evaluability publishes;
- missed scoring deadlines: breach enters the same provability regime;
- overdue unresolved forecasts beyond the stated threshold: F2 fails.

If the author stays silent after public release, a reader can demonstrate the missed date from the timestamped artifacts. The package does not guarantee that somebody will publish the adverse declaration, but it does make the breach independently provable without the author’s cooperation.

That is a meaningful change from a system where the author alone controls whether failure is acknowledged.

## 4.4 Escape paths versus genuine adverse consequences

These must not be conflated.

The following are **not escapes**:

- F1 failing its discovery-grade comparison.
- B5 compressing the full model and triggering withdrawal of the six-dimension claim.
- A Solana system-level miss withdrawing the “six dimensions necessary” claim to sufficiency-only.
- F2 failing or becoming non-evaluable.
- F3 disagreement or low reliability.
- A missed registration, forecast or scoring deadline becoming a public adverse status.
- Phase 1 non-initiation being declared.

These are graduated adverse consequences. A research program that loses a claim, reports a failure or publishes a non-evaluable status has not escaped falsification. It has failed in a specified, inspectable way.

The critical distinction is that the author can avoid all of them by never activating the public program.

### Phase 4 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| D-01 | **DISCLOSED LIMITATION** | Critical | No release-by deadline. Evidence and executable sequence given above. |
| D-08 | **DISCLOSED LIMITATION** | High | Measurement and sampling discretion remains before Phase 1. `METHODOLOGY.md:25`: “**cluster-filtered where tooling permits**.” Addendum 18 requires later freezing of denominators and tool/version, while §8.13 requires publication of the sample frame. The discretionary choices are visible, but not all have objective selection rules. |
| P-04 | **PREFERENCE** | High | Make rater/reader selection more independent, with explicit qualification and conflict criteria. Evidence: README invites self-selected applicants based on a paragraph about their background (`README.md:50–51`). |
| P-05 | **PREFERENCE** | Moderate | Define an objective case-category taxonomy before B6 selection. `METHODOLOGY.md:36` selects B6 using the strongest prior on “**previously resolved cases of the same category**,” but the category system is not sufficiently pinned down. |

### Red-team verdict

**Yes: a determined author can avoid every adverse outcome forever.**

The decisive reason is not an escape in F1, F2 or F3. It is the absence of a pre-release longstop. The author may never release, and the activation clocks never begin.

The conditional verdict is different:

**After public release and timestamping of the deadlines, the program cannot avoid all adverse accountability statuses merely through silence.** The deadlines, non-initiation state and reader-published breach mechanism make subsequent non-performance independently demonstrable.

So the program is genuinely falsifiable **after activation**. It is not compelled to activate.

---

# PHASE 5 — Reception

## 5.1 The three most likely 90-second misreadings

### Misreading 1: “This is a probability model of migration by time \(t\).”

Why it is invited: the paper defines \(P(\text{adoption},t)\) through a logistic equation.

The correction is already present:

> “P(t) is read as an instantaneous adoption-pressure index at t — not a cumulative ‘migration completed by t’ probability”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §3.7.

The correction is important enough that it should be immediately visible wherever the equation is introduced. A reader who skims the abstract and formula could easily treat the logistic output as a probability of completed migration.

### Misreading 2: “The paper claims the six dimensions are newly discovered and independently estimated.”

Why it is invited: the paper calls PED six-dimensional and describes U as its most distinctive dimension.

But it explicitly says:

> “Non-efficiency motivation is not an original observation”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §2.5.

And it discloses that \(\Delta c\) and \(U\) enter only as a sum, making U a residual estimate conditional on an independent measurement of \(\Delta c\).

The novelty claim is narrower than many readers will initially infer: the proposed conjunction, crypto-specific operationalization, durability instrument and validation method.

### Misreading 3: “The four historical case analyses validate PED.”

Why it is invited: the package presents substantive Terra, SushiSwap, T3 and EOS material, with directional calls and baseline scoreboards.

The README already corrects it:

> “the four completed case analyses are structured illustrations conducted with outcomes known, not tests”  
> — `README.md:11`.

The paper also says it reports no completed empirical validation. This is not a hidden limitation. The risk is that readers will absorb the case results before absorbing the qualification.

## 5.2 Abstract-level claim audit

| Abstract-level claim | Does the body support it? | Audit judgment |
|---|---|---|
| PED is a six-dimensional adoption framework. | Yes, as a conceptual and scoring framework. | Supported. Not proof that six independently identified cardinal effects exist. |
| The model has a logistic adoption-pressure representation. | Yes. | Mathematically coherent over ordinary inputs, with the finite-input code defect E-02. |
| U is a first-class determinant and durability distinguishes persistent from incentive-dependent adoption. | It is advanced as a proposition with a proposed instrument. | Testable proposition, not demonstrated result. |
| Existing work has not jointly operationalized the same conjunction. | The paper cites relevant related work and states a narrow novelty claim. | Plausible but not established by a comprehensive comparative analysis. |
| The validation program has pre-committed failure conditions. | Yes, many detailed failure conditions exist. | Strong program architecture. Not yet fully frozen or registered. |
| The complete validation program is “specified in full.” | The decision architecture is detailed, but the complete six-dimension anchors and full scoring pack remain future prerequisites. | Overstated if read as meaning that the entire scoring instrument is already complete. |

## 5.3 The five strongest public attacks

These are the attacks most likely to arrive, not necessarily fair descriptions of the work.

### 1. Credentialed dismissal

**Attack:** “This is a curated synthesis of existing adoption constructs wrapped in a logistic equation, not a new theory.”

Grounding passage:

> “Non-efficiency motivation is not an original observation”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, §2.5.

**Existing rebuttal:** the paper’s claim is the conjunction of six dimensions, crypto-specific operationalizations, a durability instrument and a validation methodology.

**What would neutralize it:** a comparative theory table against UTAUT2, Cong–Li–Wang and Sockin–Xiong, showing which mechanisms each captures, what PED adds, and why its reduced-form structure is preferable for the stated scope.

A literature table alone would not prove originality; it would make the novelty claim more disciplined.

### 2. Practitioner takedown

**Attack:** “The Terra example still depends on an uncomputed Anchor concentration ratio, a dead source for the net-loss number and an unpinned primary source for a major injection.”

Grounding passage:

> “All U items are release-pass blockers under R5.”  
> — `analyses/VERIFICATION-LOG.md:179`.

**Existing rebuttal:** T1 now says concentration is conditional on the cutoff-date recomputation and openly classifies the numerical revenue/emissions evidence as leaning under the 3× threshold.

**What would neutralize it:** publish the March 31, 2022 on-chain calculation with contract address, block reference, denominator definition, query, output and independent reproduction instructions. Pin the TFL source and replace the dead net-loss link with an independently reproducible calculation.

### 3. Methodological skeptic

**Attack:** “Every historical success or failure is known; the author has written the theory around the history. The study that might genuinely test it has not begun.”

Grounding passage:

> “the four completed case analyses are structured illustrations conducted with outcomes known, not tests”  
> — `README.md:11`.

**Existing rebuttal:** the package explicitly separates calibration cases from discovery-grade cases, proposes Solana and a random sample, uses blinded human raters and establishes F1 failure conditions.

**What would neutralize it:** complete Phase 1, including the full instrument, independently reviewable sample frame, externally timestamped registration, sealed evidence packs and scoring by genuinely independent raters. No additional retrospective narrative can neutralize this attack.

### 4. Incentives cynic

**Attack:** “A sole author controls the paper, recruitment, study timing and release. The work is tied to a companion book. There is no independent custodian.”

Grounding passage:

> “release timing is coupled to the companion book's launch”  
> — `analyses/VERIFICATION-LOG.md`, Addendum 17.

And:

> “a single-author program has no custodian who can be compelled to publish them”  
> — `methodology/METHODOLOGY.md:152`.

**Existing rebuttal:** the author discloses conflicts and AI use, forbids rater authorship stakes, and makes post-release deadlines independently provable.

**What would neutralize it:** an independent program custodian, third-party rater appointment, conflict declarations and an externally timestamped pre-release longstop. The present deadline regime addresses post-release silence, not indefinite pre-release delay.

### 5. Unfair but sticky one-liner

**Attack:** “Six dimensions in the title; three additive buckets in the equation.”

Grounding passage:

\[
Z(t)=\frac{1}{V}\left[(\Delta c+U)g(N)-F_s-\frac{C_i}{\tau}e^{-t/\tau}\right]
\]

**Existing rebuttal:** the identification section openly explains why U is a residual and why the framework relies on an ordinal durability assessment rather than pretending to separately identify every cardinal parameter.

**What would neutralize it:** a one-page identifiability diagram that shows which dimensions are separately scored, which are combined in the reduced-form equation, and which claims are cardinal versus ordinal. The blind battery must then show that the full framework contributes beyond B5.

## 5.4 Likeliest desk-reject reason and cheapest fix

**Likeliest reason:** the paper offers a potentially useful framework and unusually detailed validation design, but the theory is underderived, no independent empirical validation has been completed, and the program is not yet frozen or registered.

For a selective empirical or formal theory venue, changing the title or abstract would not solve that.

**Cheapest credible fix:** position the current manuscript as a framework-and-protocol paper, not as an empirical contribution. Complete the Phase 1 instrument and registration before submitting it as a registered research protocol. For an empirical or theory venue, the meaningful fix is to run the discovery-grade program and show results.

## 5.5 Trust audit: what a skeptical stranger must still take on the author’s word

Ranked by importance:

| Rank | Trust dependency | Artifact in the current package | What would convert it to “check it yourself”? |
|---:|---|---|---|
| 1 | Freeze chronology and pre-registration history | Current ZIP hash and a self-maintained verification log | Public Git history, externally timestamped commits and OpenTimestamps proofs. The present ZIP proves its own bytes, not the sequence in which earlier versions were created. |
| 2 | Release and activation chronology | A pre-release declaration; no public release timestamp | Public release record, dated deadline artifacts and a third-party custodian or reader authorized to publish breaches. |
| 3 | Sampling-frame completeness | A future commitment to publish eligibility, frozen snapshot and random draw | Actual archived snapshot, full eligibility rules, frame hash, public randomness result and independent completeness check. |
| 4 | T1 concentration and source gaps | A disclosed conditional classification and source-status log | Reproducible on-chain query and output for the cutoff date; pinned primary evidence for the remaining source gaps. |
| 5 | Rater independence and competence | Open call, BR-01 pilot and requirements for at least two human raters | Named raters, qualification evidence, conflict declarations, raw scoring sheets and independent appointment or selection review. |
| 6 | Author’s financial and AI-use disclosures | `DISCLOSURE.md` | Independent attestation can verify some conflicts; the author’s account of intellectual origin and AI interactions remains partly self-reported. |
| 7 | Correctness of the calculator on its tested range | Source code, two test suites, independent implementation and the outputs reproduced in this audit | Already independently checkable for the tested range. The current finite-input counterexample shows why more adversarial tests are needed. |
| 8 | Empirical source values | Named public links and a source-status log | Archived raw source snapshots, reproducible queries and complete inclusion/exclusion logs. |

The unconvertible residue should be stated plainly: no artifact can fully prove the author’s motives, the authenticity of every prior AI review session, or the author’s complete historical knowledge of public outcomes. The package can reduce those dependencies; it cannot eliminate them.

### Phase 5 findings

| ID | Classification | Severity | Finding and verbatim evidence |
|---|---|---:|---|
| P-08 | **PREFERENCE** | Moderate | Tighten the abstract’s readiness language. The abstract says the “**companion validation program is specified in full and built for formal public registration**” (`01_PED_Main_Paper_v2.3_read.pdf`, Abstract), while the complete six-dimension anchors and rater pack remain prerequisites. A more exact formulation would distinguish the completed decision architecture from the pending measurement instrument. |

The five attacks above are not five additional Errors. They are reception risks; several already have direct rebuttals in the package. The preferences identify what would make those rebuttals more persuasive.

---

# PHASE 6 — Self-cross-examination

## (i) Every ERROR claimed

I claimed exactly four ERRORs:

1. **E-01:** manifest and verification log state 22/22 calculator tests; actual current suite produces 21 PASS outputs.
2. **E-02:** finite, domain-valid inputs cause overflow and break common-rescaling invariance in `rationality_ratio()` and `adoption_pressure()`.
3. **E-03:** `rubrics-and-anchors.md` says all four U criteria are measurable from Tier 1–2 sources before outcomes resolve, while capital elasticity is explicitly non-evaluable absent an observable cut or natural experiment.
4. **E-04:** Addendum 18 points to §8.9 for accounting conventions, concentration denominators and clustering tool/version requirements that §8.9 does not specify.

No other claim in this audit is classified as an ERROR.

The critical-mass slope wording is a PREFERENCE because proportional-growth interpretation can rescue it. I have not converted an ambiguity into a definitive mathematical defect.

## (ii) Strongest sentence-level claim I believe is false

The clearest false sentence is:

> “All four are measurable from Tier 1–2 sources before outcomes resolve.”  
> — `methodology/rubrics-and-anchors.md:49`.

The methodology itself makes one criterion non-evaluable when an observable incentive cut or registered natural experiment does not exist. T1 also acknowledges that no pre-event rate cut existed in its case.

This is a false universal formulation, not a criticism that the instrument is generally useless.

## (iii) Minimal changes resolving the most damaging findings

| Finding | Minimal correction | Would the major verdict change? |
|---|---|---|
| D-01: no pre-release longstop | Set an externally timestamped release-by date. If no public release occurs by that date, publish an adverse non-release status. | **Yes.** The global red-team verdict would change from yes to no, assuming the adverse status is independently provable. |
| E-02: arithmetic overflow | Use numerically stable rescaling before intermediate sums and products; test extreme finite common rescalings and the zero-bracket/tiny-V boundary. | It removes the computational ERROR. It does not resolve the theory’s underidentification or the program’s unregistered status. |
| E-01: incorrect test count | Change the manifest and Addendum 17 from 22/22 to 21/21, unless a missing twenty-second test is actually added and executed. | No substantive referee verdict changes. Record accuracy improves. |
| E-03: universal measurability statement | Say the four criteria are measurable when the corresponding observable evidence exists; explicitly identify capital elasticity as conditionally non-evaluable. | No, but it removes a misleading instrument claim. |
| E-04: inaccurate §8.9 pointer | Correct the pointer and move the checklist into the Methodology as an explicit preregistration requirement. | No, but it improves traceability. |
| D-02: incomplete Phase 1 instrument | Complete all six sets of anchors, the full rater pack, sampling frame, categories and case-level measurement conventions before registering. | **Likely yes for the methodologist**, from major revision to a protocol capable of minor revision or acceptance. It would not establish empirical truth. |
| D-03: Terra source blockers | Publish the cutoff-date chain calculation and pin the missing primary sources. | **Likely yes for the practitioner**, if the recomputation confirms the stated criterion and remaining case evidence is also sufficiently reproducible. |
| P-02: theoretical comparison | Add a serious formal comparison with competing frameworks, including why this form is preferable. | It improves the theory submission, but probably does not alone flip a selective theory referee’s rejection. |
| P-04: rater selection | Use independent appointment or objective qualification and conflict criteria. | It materially reduces the incentives attack, but it does not change the theory’s present empirical status. |

## (iv) A published research program with stricter failure conditions

I cannot confidently name a published research program whose **entire** preregistered failure-condition system is demonstrably stricter than this package’s across all relevant dimensions.

There are rigorous experimental and clinical-trial protocols with explicit stopping boundaries and independent oversight. But comparing them with PED as a strictly stronger complete system would require a defensible common standard across different research designs. I cannot support that stronger claim here.

## (v) Repairs versus preferences

### Actual corrections needed for demonstrated errors

- Correct the 22/22 test-count claim or add and run the missing test.
- Fix finite-input arithmetic so the calculator respects the mathematical scale invariance it claims.
- Narrow the universal measurability sentence in the U-durability rubric.
- Correct the §8.9 cross-reference and relocate the instrument-completion checklist into the binding Methodology.

These address demonstrated package defects.

### Preferences, not repairs to demonstrated errors

- Develop a more explicit theoretical comparison with competing adoption and token-economics models.
- Add discriminant-validity evidence for the six constructs.
- Improve independent selection and qualification of readers and raters.
- Pin a taxonomy for B6 categories and more objective R4 clustering rules.
- Consider adding a positive forecast-skill threshold if the program eventually wants to claim predictive skill rather than calibration.
- Add PDF title metadata.
- Clarify the derivative coordinate behind the critical-mass “rises fastest” language.
- Clarify the difference between the fully specified failure architecture and the still-pending complete measurement instrument.

A preference should not be treated as a defect merely because I would design the study differently.

## (vi) Do any findings concern the theory’s truth?

**No ERROR identified here establishes that the core PED theory is false.**

E-01, E-02 and E-04 concern the record, code and measurement specification. E-03 concerns a cross-reference. The slope-language issue is a wording/definition clarification.

The theory may ultimately be right or wrong. The current archive does not establish its truth.

The paper itself states:

> “PED’s most distinctive claim — advanced as a testable proposition, not a demonstrated result”  
> — `01_PED_Main_Paper_v2.3_read.pdf`, Abstract.

That is the right epistemic position. The program’s job is to discover whether the proposition survives its registered tests. It has not yet done so.

---

# Final findings ledger and counts

The tables above contain the unique findings. Where the same issue reappears in a later phase, it retains its original ID and is not counted again.

| Classification | Count |
|---|---:|
| **ERROR** | **4** |
| **DISCLOSED LIMITATION** | **8** |
| **PREFERENCE** | **8** |
| **Total** | **20** |

The four ERRORs are E-01 through E-04. There are no other ERROR claims in this audit.

---

# Five independent closing judgments

| Judgment | Verdict | Single strongest piece of evidence |
|---|---|---|
| **Internally consistent** | **NO** | The explicit cross-file measurability conflict: rubric says “All four are measurable”; Methodology says capital elasticity is non-evaluable without an observable cut or registered natural experiment. |
| **Computationally reproducible** | **YES, narrowly** | Both suites reproduce identically from both working directories; the independent implementation matches over 50,000 moderate-magnitude draws. But E-02 shows that reproducible output is not always mathematically correct across the valid finite domain. |
| **Its own record-keeping accurate** | **NO** | Manifest and Addendum 17 report 22/22 tests; the current suite emits 21 PASS lines. |
| **Substantively sound as proposed theory with a registered test program** | **NO, not yet** | The Methodology states that it is “not yet frozen”; the complete measurement instrument and Phase 1 registration remain pending. The research architecture is promising, but there is no completed empirical validation. |
| **Releasable as the pre-release package it declares itself to be** | **NO as a clean terminal build; yes as an audit candidate** | It correctly labels itself pre-release and discloses unresolved blockers, but a package presented as frozen should not contain a false test count, a finite-domain implementation failure and a misleading measurability claim. |

## What PED is trying to accomplish

PED is trying to build an externally falsifiable framework for explaining why cryptocurrency protocols attract, retain or lose participants.

Its distinctive proposition is that efficiency, implementation costs, resistance, network position, uncertainty and non-efficiency utility need to be examined jointly—and that the *durability* of incentive-driven or identity-driven participation may distinguish persistent adoption from temporary adoption that looks stronger than it is.

But the package is trying to do something beyond proposing an equation. It is attempting to establish a research program in which:

- the theory is translated into observable commitments;
- ordinary heuristic baselines must be beaten;
- a simpler two-dimension model can replace the six-dimension framework if it performs just as well;
- historical illustrations cannot stand in for discovery-grade evidence;
- independent human raters must score cases;
- missing work and failed tests become public adverse statuses.

That ambition is valuable. The strongest part of PED is arguably not its logistic equation; it is the attempt to bind a theory to consequences that the author does not get to redefine after seeing the results.

The central weakness is that the machinery is not yet activated, and the author can still choose never to activate it. Correcting that, completing the measurement instrument and resolving the source blockers would materially improve the research program. None of those changes would predetermine whether the theory is true.

---

# Exact hashes of the reviewed object

The outer archive I reviewed:

`a38eca227f4691e125142c55f07ed73975ff3ce2a75fb3d954c1730c69fc5eb3`

The nested repository ZIP it contains:

`70cb0e0cd24a3f36b8e014344c397afb9215dc746cb94c26e08db2291261d0bc`

Those are the exact hashes of the uploaded archive and the repository archive inside it. All file hashes and byte sizes are listed in Phase 0 above.