<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Fresh-context referee adjudication of the re-review (99 claims) plus an independent sweep (S1–S17). Build reviewed: b7850c33…6dde. Dispositions: Addendum 17.

---

I'll read the review in full, then unpack and hash the archive, run its tests, and adjudicate each claim against the files.

# Referee report: PED Final Pack v2.3 / repo v1.0-rc

**Bottom line.** The review was written against the build I hold (both hashes match), so nothing in it is stale. Its four ERROR findings all reproduce. Of 99 extracted claims, 72 are confirmed, 5 refuted, 16 are preferences and 6 are unverifiable from the package. The review under-counts defects: my sweep found 17 further errors, including one the package logs as repaired that is still wrong (T1 §7).

## Step 0 — Intake

**Outer archive:** `PED_Final_Pack_v2.3_v1.0rc.zip`, 897,085 bytes, SHA-256 `8d40af6e91d41447c47ac1f1bb235e68b2717fee3df5f566483e9c2a48fa3c6a`. Integrity test passes for both archives. There are no archives nested below `ped-repo-v1.0-rc.zip`.

```
OUTER (6 files)                                bytes   sha256
00_Author_Read_Cover_v3.pdf                    38554   113570c61398e9445ecc1afc2f0f85b57e1024c41ac6a2037f2ffee6377acb0b
01_PED_Main_Paper_v2.3_read.pdf               163296   d0bd682556a3021fc32c9ea09cc309adda9a32040b8fdeed6d53ca0eda20d806
02_PED_Evaluation_Kill_Tests.pdf              162927   f459e452c5057cc406a6bdb71d74b5f7f05f7d5ceab9deaf3e3ccdac6f309b2d
03_PED_Repository_Compilation_v1.0rc.pdf      424712   1cdfea6f9df9488ce82bb7912a090cd3025e44b8c53013eb8d87e3435c59183b
ped-repo-v1.0-rc.zip                          187910   b7850c333b84118418136ce190ba7a599b96e6a808111e811c1086319ad66dde
MANIFEST.txt                                    1129   be1bc699e2ef4d7f432cf958dc66ac7d2a8a0cffab01f1967c2a54f92db501ee

NESTED ped-repo-v1.0-rc.zip (42 entries = 33 files + 9 directories)
CITATION.cff                                     641   442d3c7b2b8bc4b8453f2b828cc9c8b3e56bef79667943af6f9b598fe9639cfb
DISCLOSURE.md                                   2567   af136cf7b87d64b8d324eed58ec770e40e0b09fb6bcb46c188dc0507e46c870a
LICENSE                                         1222   a03cbff944d936824f17b73c637973be925f33377bdab64a037b9fea1f32ac76
README.md                                      10149   5879a03f8b2dc3b660c5884ceef7173c20680b58c97f5b3c5d58739444bcbf1e
analyses/README.md                              3773   73da9fc62246a7d19e3b42d0c478281872a4a0a8240532047abba8898f241bbd
analyses/T1-terra-u-durability-kill-test.md    10697   2f8792ad8ce7aa74800d022feb5e52f1bc77a7150f87d53c99e8b104cb1df571
analyses/T2-sushiswap-directional-retrodiction.md 5097 8b762c91a4d512524ec6c16de44e209d68b68d6ab8ee84e393c9aa5f9ea2b65e
analyses/T3-baseline-ablation-scoreboard.md     6048   ac24e09f9a23f4b061afe563f5dcf2e53687ac5ee3d5c5e62c0683f55c187276
analyses/T4-eos-hostile-selection-retrodiction.md 12886 c52bf0a0b22dc045ad3f466d2563b2ad28802f3d5a4396a36e360d34bfcdcef3
analyses/VERIFICATION-LOG.md                   42548   745190bf01db380b30150820bd7fd15b3e3722adc6898eba337dcecb9f16747a
instruments/BR-01/admin-protocol.md             3053   481af50e7a7ebb6df74993363dee6f3f78b9b59cd542324653d1dacd161243ff
instruments/BR-01/rater-pack.md                 8638   5a5a5c86d11a437febbe6ba13681e345634cebe66606a0fc53fa2f3e90232376
methodology/METHODOLOGY.md                     28649   bc8d0983acd96a3064e448eeaf2fb31c09a147d0f304d6f603b9c974d03786dc
methodology/rubrics-and-anchors.md              4900   0a6da10260a05f34849dc07c2b53df95ae33320793925a21fcdc0756955bce71
registry/README.md                              1808   84fb654a0dc4d44b578b53b40740d53540fa7b3caba3b6053c5120ab0fe2a1f5
registry/entries/.gitkeep                          0   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
reviews/CROSS-EXAMINATION-2026-11-13.md         4120   30758f6299fb16dbc9349d688b069d5ff90b5db1c6372c73b89d83390f506c42
reviews/IR-01-referee-report.md                15845   b00298fc0bf902e3287598751d21d8771b993cd4653e72b0b8a5104b0e83fd33
reviews/P1-prior-art.md                        27663   91f164d19499a504f0d8bc82433be2a2f97482998f6764b15786d41c30c8afb8
reviews/P2-formal.md                           26703   600947b3ec2c0949c46ad4e07c4b80d44fc4a60d4b9d515c4055d140b9fd76ea
reviews/P3-remaining-cases.md                  24028   dc8c3f40254d38be9d6f7a0d2cfedf3d34f38fb39f9fb7f551587d185c06fb4f
reviews/P4-methods.md                          36935   4ba44889d04ff5855c96c2d977c7a83c3f26720e79ffbaab64ce70b12cb982f4
reviews/P5-legal.md                            32262   bc2191a25f13d0068f2c0e7bd588d7bf7bf5b05b0f672ae39ad678b1d525d068
reviews/P6-reproduction.md                     24559   81e3904f83ada55e811ae9fb03bdd47f23bf212c9a2cb95834bb5dfc81b93418
reviews/P7-hostile-take.md                     15067   1127c37429b579bbba1e92e76768ebb9282d1cdd85b12475930b5729e85ed37a
reviews/P8-claims-tone.md                      17201   b31d3eb939903b4632a215790ca0f279d6eb4b8c485ef7b3cf24ac4349e10921
reviews/V1-math-verification-2026-11-05.md     11124   d3d64d71ac950af07ebc51716c91e1ce2373fc4bfba4c00a62246e55b8fa6894
reviews/V2-citation-verification-2026-11-05.md  7537   bc527876d1be3550f6ac06b73a845a38c42fa1c5633137c754a0a4cb273d73bf
reviews/V3-fallacy-review-2026-11-05.md        26545   fb678d4f02276184aad1bad23178856b5304181417e2010be0ff15d7de966b45
templates/retrodiction-template.md              1284   c32823fcaf57d63f5005a0539582d82c5fc78c857cfcd0fc1c0a3bab0d4dbf5b
tools/rationality_ratio.py                     10518   335fe8ae2e85eeb3111254caaad541c45574798ffde02abcef5f19821a7ec92c
tools/test_independent_implementation.py        5747   132ca931ea1c71fb184b07224ce9c634b657908cb002f4b9044569589325a532
tools/test_rationality_ratio.py                 3990   ff763615792973e75f60ca384941176636dd2e9f1afba849a32840ed20190ea3
```

**Manifest.** All five payload hashes printed in `MANIFEST.txt` match my computation. The manifest does not hash itself.

**Review's hashes.** The review states repo freeze `b7850c33…6dde` and outer `8d40af6e…c6a`; both match what I hold. All 40 size-and-hash rows in the review match my values. Its repo line numbers match these files, and its PDF line numbers match `pdftotext -layout` output of these PDFs. **No finding is STALE-SUSPECT.** The review names the file `…v1.0rc(2).zip`; only the name differs.

**Test suites** (Python 3.13.18, run from `tools/`):

```
$ python3 test_rationality_ratio.py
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
PASS  docstring example: g=0.111, Z=-2.815, P=0.057

ALL TESTS PASS            (exit 0)

$ python3 test_independent_implementation.py
PASS  independent transcription vs production module: 50000 draws, 0 divergences, worst rel diff 4.014e-13
PASS  g(N_crit) = 1/2 (paper §3.7)
PASS  g(0) = 0 on the registered domain
PASS  docstring example from paper equations: Z(1) = -2.815
PASS  docstring example from paper equations: P = 0.057
PASS  Z(0)>0 <=> R>1/g on the independent implementation (5k draws)

ALL TESTS PASS            (exit 0)
```

The manifest's "17/17, 6/6" is true of this build.

**Scope limits.** I read the twelve historical review files (IR-01, P1–P8, V1–V3) by targeted search only. I checked nothing against the web. PDF rendering was checked by automated text-box bounds on all 68 pages plus one rendered page.

## Steps 1, 2 and 4(a) — Claims and adjudication

Abbreviations: METH = `methodology/METHODOLOGY.md`, VLOG = `analyses/VERIFICATION-LOG.md`, RR = `tools/rationality_ratio.py`, paper = `01_PED_Main_Paper_v2.3_read.pdf`. Homogeneous items (hash rows, deadline rows) are grouped with their count stated; "a/b" marks a split claim.

| # | Review's claim | Class | Evidence |
|---|---|---|---|
| 1 | Reviewed freeze hash b7850c33…, outer 8d40af6e… | CONFIRMED | My SHA-256 values are identical; MANIFEST: "<- THE FREEZE HASH" |
| 2 | Outer archive is 897,085 bytes, six files, intact | CONFIRMED | `unzip -t`: "No errors detected"; 6 entries |
| 3 | Six outer files' sizes and hashes | CONFIRMED | 6/6 identical to the listing above |
| 4 | Nested zip: 42 entries, 33 files, 9 directories, no further archives | CONFIRMED | `unzip -l`: "42 files"; 33 regular files extracted |
| 5 | 33 nested files' sizes and hashes | CONFIRMED | 33/33 identical |
| 6 | Manifest's five payload hashes match | CONFIRMED | Scripted comparison: 5/5 OK |
| 7 | Manifest states freeze date and test counts | CONFIRMED | MANIFEST: "Frozen November 14, 2026 · VERIFICATION-LOG Addenda 1–16 complete · Test suites pass (17/17, 6/6)" |
| 8 | PDFs total 68 pages (2/16/11/39) | CONFIRMED | `pdfinfo` Pages: 2, 16, 11, 39 |
| 9 | No clipping or unreadable glyphs | CONFIRMED | 0 of 39,512 words outside page boxes; 0 U+FFFD; overlap not exhaustively checked |
| 10 | Evaluation PDF has a snapshot banner; cover has none | CONFIRMED | 02 PDF p.1: "HISTORICAL SNAPSHOT — SUPERSEDED"; cover has no such text |
| 11 | Six dimensions and symbols agree | CONFIRMED | README table: "Δc … Cᵢ … Fₛ … γ, N … U … V"; same six in paper §1.2 and rubrics |
| 12 | Model form agrees across paper, METH, code | CONFIRMED | METH l.5: "g(N) = (N/N_crit)^γ / (1 + (N/N_crit)^γ)"; suite 2: "0 divergences" |
| 13 | Declared domain agrees | CONFIRMED | METH l.5: "V > 0, γ > 0, τ > 0, N ≥ 0 with N_crit > 0, t ≥ 0, Fₛ + Cᵢ/τ > 0, Δc + U ≥ 0"; the paper alone adds "(for R to be defined)" |
| 14 | R algebra correct on N > 0 | CONFIRMED | Suite 1: "PASS Z(0)>0 <=> R>1/g(N) over 20k random draws" |
| 15 | Dimensional consistency passes | CONFIRMED | Paper §3.7: "so that Z is dimensionless as the logistic form requires" |
| 16a | U thresholds agree in METH §8.1, T1, VLOG; Terra is calibration-only | CONFIRMED | METH §8.1: "> 60% of the relevant deposit/liquidity base"; T1: "confirming > 60% (§8.1 threshold)" |
| 16b | …and agree in `rubrics-and-anchors.md` | REFUTED | That file has no numeric threshold; l.40 says only "Incentive payouts exceed organic protocol revenue by multiples" |
| 17 | τ 6/12/24, N_crit case-specific, P ≤ 0.2 | CONFIRMED | METH §8.2: "retail 6 · professional/institutional 12 · builders 24"; "P ≤ 0.2 assigned ex ante" |
| 18a | R4 default fixed; clustering discretionary | CONFIRMED | METH l.25: "≥5 transactions **and** ≥$100 of economic weight; cluster-filtered where tooling permits" |
| 18b | R4 threshold "agrees" with rubrics and case procedures | REFUTED | The threshold occurs in one file only; rubrics l.32 says "quality-filtered adoption measures (rule R4)" |
| 19 | "—" scores zero; PED must call every case | CONFIRMED | METH §8.9: "scores 0 for that baseline … and PED must call every case" |
| 20 | F1–F3 rules agree; no executable scoring engine | CONFIRMED | VLOG Add. 14: "the Phase 1 scoring engine, which by design does not exist until Phase 1 registration" |
| 21a | Forecast volume and deadlines agree in METH and README | CONFIRMED | README l.93: "≥10 registered forecasts within 36 months of the first entry" |
| 21b | …and in the registry README | REFUTED | `registry/README.md` states no volume or horizon figure; only "its first entry is registered after Phase 1 registration" |
| 22 | Case roles agree (T1–T4) | CONFIRMED | README l.91: "Terra (the §8.1 calibration case), SushiSwap (outcome-aware, confirmatory), the historical pre-B6 scoreboard, and EOS (an illustration" |
| 23 | Open source items disclosed; some are release blockers | CONFIRMED | VLOG l.179: "All U items are release-pass blockers under R5." |
| 24 | No impossible sequence in cover, log, METH, README, manifest; cover is stale | CONFIRMED | None found in those files; date defects elsewhere are in my sweep (S1, S8, S9) |
| 25 | Nine relative Markdown links, all resolve | CONFIRMED | Scripted: "relative md links: 9 resolving: 9" |
| 26 | Derivation holds for N > 0; cost flow integrates to Cᵢ | CONFIRMED | Suite 1: "PASS cost flow integrates to Ci (±0.1%)" |
| 27a | P1-01: theorem unqualified at N = 0, which is in the domain | CONFIRMED | Paper §3.7: "with g = 0 only at N = 0" and "Z(0) > 0 if and only if R > 1/g(N)"; RR l.12–13: "exact at every point of the domain with N > 0". Run at N=0: Z(0) = −2.0, 1/g raises ZeroDivisionError |
| 27b | P1-01 severity "Critical" | PREFERENCE | No registered rule uses the N = 0 case; paper §3.8: "the Z-sign criterion alone governs" |
| 28 | P1-02: README contradicts registry README on tamper evidence | CONFIRMED | README l.15: "tamper-evidently timestamped by git history"; registry README l.11: "git history alone is not the tamper-evidence claim; the external anchors are" |
| 29 | P1-03: `adoption_pressure()` omits the Fₛ+Cᵢ/τ > 0 check | CONFIRMED | Reproduced: `(2.0, 0.8807970779778823, 0.5)`; RR l.44: "Violations are refused, not silently computed." The paper scopes this restriction "(for R to be defined)", so "High" is generous |
| 30 | P1-03: `network_gate()` and `rationality_ratio()` accept non-finite inputs | CONFIRMED | Reproduced: "ratio_nan= nan", "ratio_inf= inf", "gate_nan= nan". VLOG Add. 5's "non-finite inputs refused" holds only for the CLI |
| 31 | CLI has validation that imports lack | CONFIRMED | RR l.152: "REFUSED: non-finite input(s)" sits in `main()` only |
| 32 | P1-04: test line 47 has a precedence false-positive | CONFIRMED | Line 47: `r.returncode == 2 and "ORDINAL" in r.stderr.upper() or "ordinal" in r.stderr`; mock with returncode 0 prints `True`. The real CLI does exit 2 |
| 33 | P1-05: cover is dated Nov 5 and overtaken | CONFIRMED | Cover: "Changes from here come only from your read and the named human reader."; VLOG Add. 16: "seven verified defects repaired" |
| 34 | Suites give 17 and 6 passes; 50,000 draws, 4.014e-13 | CONFIRMED | My output above is identical |
| 35 | Theorem tests draw only N > 0 | CONFIRMED | Test l.27: "random.uniform(0.01,1000)"; independent test l.126: "rng.uniform(0.1, 1e6)" |
| 36 | No other numeric-threshold mismatch | CONFIRMED | My sweep found no value or strictness mismatch (see Step 3, clean checks) |
| 37 | Model is static (A9) | CONFIRMED | Paper §3.7: "the model is a static map from conditions to pressure" |
| 38 | U identified only as a residual; N_crit weakly identified | CONFIRMED | Paper §3.7: "U is identified only as a residual after an independent cardinal measurement of Δc" |
| 39 | Paper credits UTAUT2 and Bass lineage | CONFIRMED | Paper §2.1: "is a direct antecedent of PED's U" |
| 40 | Wants a formal comparison with alternatives | PREFERENCE | VLOG Add. 16: "Declined, with reasons: … the literature-comparison table" |
| 41 | Referee A: REJECT | PREFERENCE | Venue judgment; abstract claims only "theoretical and methodological" contributions |
| 42a | R4 is an address-month proxy | CONFIRMED | METH l.25: "an address-month counts as active" |
| 42b | EOSIO bot study (>30% of accounts) | UNVERIFIABLE | External; needs the cited DOI |
| 43a | T1 conditional verdict; Terra permanently ineligible as a test | CONFIRMED | T1 l.25: "decisive, conditional on the registered cutoff-date recomputation"; METH l.78: "permanently ineligible as a test of it" |
| 43b | NBER account of the run | UNVERIFIABLE | External; the paper only lists "NBER Working Paper No. 31160" |
| 44a | Uniswap LP claim is qualified | CONFIRMED | Paper §5.3: "a 17-pool, May–September 2021 sample" |
| 44b | $199.3m fees, $260.1m loss, 43%, 49.5% | UNVERIFIABLE | External; needs arXiv:2111.09192 |
| 45a | T2 describes temporary flight and reversal | CONFIRMED | T2 l.17: "never durably displaced it on volume or liquidity leadership" |
| 45b | Journal of Operations Management study | UNVERIFIABLE | External; the paper cites Zhao et al. as "57th Hawaii International Conference on System Sciences" |
| 46a | Base mechanism presented as a hypothesis | CONFIRMED | Paper §5.4: "The reading is a hypothesis, not a measurement" |
| 46b | The Block's reporting on Base | UNVERIFIABLE | External |
| 47 | Wants a fuller U accounting protocol | PREFERENCE | METH §8.1 fixes thresholds; the review itself says the text "does not establish that the resulting classifications are false" |
| 48 | Package limits Terra claim; EOS is an illustration with bot-heavy usage | CONFIRMED | T1 §4: "PED claims the fragility class — not the trigger"; T4 l.20: "gambling- and bot-dominated" |
| 49 | Referee B: MAJOR REVISION | PREFERENCE | Judgment |
| 50 | Methodology not frozen or registered | CONFIRMED | METH l.3: "to be frozen at Phase 1 registration** — not yet frozen" |
| 51 | Raters blinded to narratives, not outcomes | CONFIRMED | Rater pack l.9: "you may still complete the exercise"; METH §8.7 requires only "protocol-literate raters blinded to the paper's §2.4 and §5 narratives" |
| 52 | README says nothing empirical is demonstrated | CONFIRMED | README l.11: "and nothing empirical" |
| 53 | Sampling frame and pack logs not in this archive | CONFIRMED | METH l.154: "Published at release" |
| 54 | F2 is calibration only; wants a positive-skill bar | PREFERENCE | METH F2: "is < 0"; VLOG Add. 16: "Declined, with reasons: an F2 positive-skill bar" |
| 55 | Wants power analysis and a wider sample | PREFERENCE | METH §8.9: "correct = 1, incorrect = 0" is a stated design |
| 56 | Program can withdraw real claims | CONFIRMED | METH §8.10: "the six-dimension claim is withdrawn" |
| 57 | Referee C: MAJOR REVISION | PREFERENCE | Judgment |
| 58a | P3-01: no release-by date; clocks start only at release | CONFIRMED | METH §8.13: "within **12 months of public release**"; README l.48: "has **not yet occurred**". VLOG Add. 7's "release remains book-triggered, December" is intent, not a rule |
| 58b | Quotes "the §8.13 clocks start only at that release" as MANIFEST text | REFUTED | MANIFEST reads "public release (which starts the §8.13 clocks and publishes the release verifiability artifacts) has not yet occurred"; the quoted words are README l.48 |
| 59 | P3-02: no deadline for Stage 1, Stage 2 or F3 completion | CONFIRMED | METH §8.13 sets only "12 months", "60 days", "6 months of Phase 1 registration" |
| 60 | P3-03: outcome-aware raters may score F1 | CONFIRMED | Same evidence as 51; admin l.27: "rater identified Uniswap v3 and its outcome" |
| 61 | P3-04: no random allocation or conflict screen | CONFIRMED | Admin l.9: "Eligible raters: anyone with no exposure to the PED project"; no allocation rule in any file |
| 62 | P3-05: clustering method not fixed | CONFIRMED | METH l.25: "cluster-filtered where tooling permits" |
| 63 | P3-06: sampling frame undefined pre-release | CONFIRMED | README l.96: "~10 protocols drawn blind from a 2019–2021 listing snapshot" |
| 64 | P3-07: wants full U accounting rules | PREFERENCE | Same as 47 |
| 65 | P3-08: no status attached to omitted release artifacts | CONFIRMED | METH l.154 lists artifacts; no consequence clause follows |
| 66 | Five post-release deadlines hold (recruit, register, first entry, volume, resolution) | CONFIRMED | METH: "12 months", "60 days", "6 months", "ten registered forecasts within 36 months", "more than 20%… F2 is scored **FAILED**" |
| 67 | F1 and F3 scoring have no completion deadline | CONFIRMED | Same as 59 |
| 68 | Raw sheets filed by the administrator, no timed deposit | CONFIRMED | Admin l.7: "log the run here; file the raw sheet" |
| 69 | Deadlines are timestamped; reader may declare a breach | CONFIRMED | METH l.152: "invited and authorized to publish any breach declaration the author has not" |
| 70 | Six graduated-consequence quotations | CONFIRMED | e.g. METH §8.11: "**F1 fires immediately**" |
| 71 | An author could avoid every adverse outcome by not releasing | CONFIRMED | Textual reading of 58a; future conduct itself cannot be checked |
| 72 | Misreading risk: "Dynamics" title | PREFERENCE | Reception forecast; quoted A9 passage is accurate |
| 73 | Misreading risk: U looks separately measured | PREFERENCE | Reception forecast; README l.28 "a first-class, ex-ante measurable determinant" is quoted accurately |
| 74 | Misreading risk: program looks registered | PREFERENCE | Reception forecast; abstract "specified in full and built for formal public registration" is quoted accurately |
| 75 | Abstract claims no validation | CONFIRMED | Abstract: "reports no completed empirical validation and claims none" |
| 76 | Rebuttal citations (DISCLOSURE l.3–9, README l.11, METH l.152) | CONFIRMED | DISCLOSURE l.5: "the author's last trade of any kind was in January 2026" |
| 77 | Desk-reject reason and cheapest fix | PREFERENCE | Venue judgment |
| 78 | Trust audit; VLOG l.177–179 items | CONFIRMED | VLOG l.179: "Anchor $2.88M/day net-loss computation — **S/U**" |
| 79 | Four ERRORs claimed, each real | CONFIRMED | Rows 27a, 28, 29–30, 32 |
| 80 | No other false sentence-level proposition exists | REFUTED | Paper §5.4: "barred from load-bearing use by Section 4.2"; the rule is in the §4.1 table. More in Step 3 |
| 81 | Strongest false sentence is README l.15 | CONFIRMED | Row 28 |
| 82 | The four P1 repairs are repairs, not taste | CONFIRMED | R·g(N) > 1 is defined at N = 0 and equivalent for N > 0 |
| 83 | Repairs for P3 and P4 items | PREFERENCE | Design proposals for confirmed gaps |
| 84 | Many Labs 2 comparator; no stricter program named | UNVERIFIABLE | External |
| 85 | Six listed preferences are preferences | PREFERENCE | Agreed; e.g. VLOG Add. 16 on F2 |
| 86 | Verdict: internally consistent — NO | CONFIRMED | Row 28 |
| 87 | Verdict: reproducible — YES, narrowly | CONFIRMED | Row 34 |
| 88 | Verdict: substantively sound — NOT YET | PREFERENCE | Evaluative; its cited facts (rows 37, 38, 50) are confirmed |
| 89 | Verdict: releasable — NO | CONFIRMED | Rows 79 and 23; MANIFEST: "PRE-RELEASE pack" |

## Step 3 and 4(b) — Independent sweep

| ID | Class | Finding | Verbatim evidence |
|---|---|---|---|
| S1 | ERROR (moderate) | T1 §7 still states the pre-restatement cutoff. VLOG Add. 16 (I-5) logs this sentence as repaired; only the April-corroboration half was fixed. | T1 §2: "originally declared "before March 2022"; two criteria drew on late-March facts"; T1 §7: "rests on quantities public before March 2022"; T1 §3: "as of March 31, 2022" |
| S2 | ERROR (moderate) | T1 counts revenue-to-emissions as "decisive", but its only quantified figures give about 2.6×, not > 3×, and come from a dead-linked blog. T1 applies §8.1 to concentration only. | METH §8.1: "decisive** only when it clears its threshold on Tier 1–2 data" and "> 3× organic protocol revenue"; T1: "~$1.8M/day revenue against a **$2.88M/day net loss**" (payouts ≈ $4.68M/day) |
| S3 | ERROR (low) | Wrong section pointer in the paper. | Paper §5.4: "Tier 4, barred from load-bearing use by Section 4.2"; the rule "Never load-bearing; cited only as claims" is in the §4.1 table |
| S4 | ERROR (low) | Calculator cites METH §8.2 for per-case evaluation time; §8.2 has no such rule. | RR l.140–141: "evaluation time is registered per case (§8.2)"; §8.2 covers τ, N_crit and the P threshold |
| S5 | ERROR (low) | DISCLOSURE over-cites the paper. | DISCLOSURE l.9: "(R1–R5); their origins are documented in the paper (§5.5)"; paper §5.5: "the concrete origin of integrity rule R5" |
| S6 | ERROR (low) | Admin protocol cites §8.7 for a Tier A/human rule that §8.7 does not contain. This is the textual root of review row 51. | Admin l.33: "reserved for human, protocol-literate raters (METHODOLOGY §5 F3, §8.7)"; §8.7 has neither "Tier A" nor "human" |
| S7 | ERROR (low) | Unreconciled wording: open-ended wait versus a 12-month deadline. Whether Phase 1 can register after a non-initiation declaration is unstated. | METH §8.7 and paper §6.1: "however long that takes"; METH §8.13: "non-performance is an adverse status, never ordinary progress" |
| S8 | ERROR (low) | Stated production window ends before dated November work. The "after trading ceased" claim is unaffected. | DISCLOSURE l.5: "(June–October 2026)"; paper §5.1: "accessed November 2026"; T1: "qualified November 7, 2026" |
| S9 | ERROR (low) | Banner dates the snapshot to Oct 6; the body reports Oct 22 results. | 02 PDF: "the program's state at that date"; body: "BR-01 result — first independent rubric application (October 22, 2026)" |
| S10 | ERROR (low) | README's sourcing claim is not true of T1–T4: no access dates, one tier label, and T1's decisive revenue evidence is news coverage. | README l.100: "cite Tier 1–2 sources … with access dates"; "accessed" occurs 0 times in T1–T4 |
| S11 | ERROR (low) | Paper describes artifacts the archive lacks. | Paper §6.4: "data extraction queries, datasets … are maintained in an open repository"; the archive has neither |
| S12 | ERROR (low) | BR-01 R1 raw sheet is not in the archive. | Admin l.23: "All raw sheets preserved verbatim"; `instruments/BR-01/` holds two files only |
| S13 | ERROR (low) | An audit cited in the record has no log entry; the only logged hash-verified pass reports the opposite counts. Same file says eight changes, lists six. | CROSS-EXAMINATION l.3: "multilateral integrity audit (zero S1/S2; three PASS verdicts"; VLOG Add. 13: "**4 S1, 8 S2, 8 S3"; "Eight hardening changes were adopted" |
| S14 | ERROR (low) | Divergence-reporting path crashes on an undefined name. | Independent test l.105: `P {p_a} vs {p_b}`; forced divergence gives "NameError: name 'p_b' is not defined" |
| S15 | ERROR (low) | Suite 1 depends on the working directory, and the NaN check passes when the CLI never runs. Four guards are untested despite the log's claim. | Run from repo root: "FAIL CLI refuses rubric-score pattern", "PASS CLI refuses NaN (exit 2)"; VLOG Add. 12: "all domain guards" |
| S16 | ERROR (low) | A valid-domain input is refused with an opaque message. | `network_gate(1e-300, 1e300, 1.0)` → "ValueError math domain error"; CLI prints "REFUSED: math domain error" |
| S17 | ERROR (low) | T1 and T3 text contradict T3's own table on Terra. | T1 §5: "Only motivation-durability classification catches it"; T3 Terra row: "✓ (fiat/stables retained)" under B3 |
| S18 | PREFERENCE | Labelling. | MANIFEST "Addenda 1–16" but no section titled Addendum 1–3; CITATION "version: 2.3-prereg" vs "v1.0-rc"; README map omits the test files and CROSS-EXAMINATION; T1 "Kill test… PASSED" beside README "not tests" |
| S19 | DISCLOSED LIMITATION | Several review reports are not filed; the package says so for one. | T1 l.6: "no standalone V-final report file exists" |

**Checked and clean:**
- Every numeric commitment I traced has the same value and strictness wherever it appears: P ≤ 0.2, τ 6/12/24, 12 months / 60 days / 6 months, 10 forecasts in 36 months, the 36- and 60-month horizons, > 20% overdue, κ 0.40 / 0.61, the eight §8.1 thresholds, and "fewer than two".
- The compilation PDF matches the current text of all 16 repo files it includes and prints the correct freeze hash.
- Date arithmetic holds: "nearly eighteen years" and "≥5 weeks" (39 days) are correct, and the test-count history 15 → 17 is consistent.

## Step 4(c) — Counts

| Class | Count |
|---|---|
| CONFIRMED | 72 |
| REFUTED | 5 |
| STALE | 0 |
| PREFERENCE | 16 |
| UNVERIFIABLE | 6 |
| Total | 99 |

## Step 4(d) — Four judgments

1. **Internally consistent: NO.** README l.15 says predictions are "tamper-evidently timestamped by git history"; registry README l.11 says "git history alone is not the tamper-evidence claim".
2. **Computationally reproducible: YES, for the calculator only.** Both suites reproduce to the digit ("worst rel diff 4.014e-13"). No F1–F3 scoring code exists to reproduce.
3. **The review's overall verdict is supported.** Its call for "substantial revision before public release" rests on four errors that all reproduce and on gaps the package's own text confirms. Its five refuted claims are coverage overstatements and one misattributed quote. Two cautions: "Critical" for the N = 0 wording is overstated, and its error count is too low.
4. **An unrepaired defect remains: T1 §7.** VLOG Add. 16 records it as fixed, yet the file still reads "rests on quantities public before March 2022" under a cutoff restated to March 31, 2022.

## Step 4(e) — Minimal repairs (nothing changed)

**Review's confirmed errors**
- **P1-01:** in paper §3.7 and the cover, state the equivalence "for N > 0", or write it as R·g(N) > 1.
- **P1-02:** README l.15: git history is the audit trail; the OpenTimestamps anchors are the tamper evidence.
- **P1-03:** either add finite-input checks to the three public functions and the denominator check to `adoption_pressure()`, or narrow the docstring to say the denominator rule binds R only.
- **P1-04:** parenthesise line 47: `returncode == 2 and ("ORDINAL" in … or "ordinal" in …)`.
- **P1-05:** add a dated "historical snapshot" line to the cover.

**Review's confirmed gaps (design decisions, decided elsewhere)**
- **P3-01:** a release-by date in §8.13.
- **P3-02:** completion deadlines for Stage 1, Stage 2 and F3.
- **P3-03:** state in §8.7 whether F1 scorers must be Tier A.

**New errors**
- **S1:** T1 §7: replace "before March 2022" with "on or before March 31, 2022".
- **S2:** either show the > 3× ratio from Tier 1–2 data, make the criterion conditional as concentration is, or state that T1's "decisive" is the pre-§8.1 qualitative sense.
- **S3:** "Section 4.2" → "Section 4.1".
- **S4:** drop "(§8.2)" for evaluation time, or point to paper §3.7.
- **S5:** "their origins" → "R5's origin".
- **S6:** remove "§8.7" from admin l.33, or add the rule to §8.7.
- **S7:** add "subject to the §8.13 deadlines" after "however long that takes" in both places.
- **S8:** change the window to "June–November 2026" in both disclosures.
- **S9:** banner: "dated October 6, 2026, with updates through October 22".
- **S10:** add access dates and tier labels to T1–T4, or narrow README l.100.
- **S11:** paper §6.4: "will be maintained".
- **S12:** file the R1 sheet, or state where it is held.
- **S13:** log the audit in VLOG or remove the reference; correct "Eight".
- **S14:** define `p_b`, or print `P_paper(z_b)`.
- **S15:** resolve the CLI path from `__file__`; assert "REFUSED" in stderr for the NaN test; add the four guard tests or amend "all domain guards".
- **S16:** catch the underflow and return 0.0 or a named refusal.
- **S17:** "Only … among the non-incumbent heuristics", or note B3's pass.

## Hashes of what I reviewed

- Outer archive: `8d40af6e91d41447c47ac1f1bb235e68b2717fee3df5f566483e9c2a48fa3c6a` (897,085 bytes)
- Repository zip (freeze hash): `b7850c333b84118418136ce190ba7a599b96e6a808111e811c1086319ad66dde`
- `MANIFEST.txt`: `be1bc699e2ef4d7f432cf958dc66ac7d2a8a0cffab01f1967c2a54f92db501ee`
- Paper PDF: `d0bd682556a3021fc32c9ea09cc309adda9a32040b8fdeed6d53ca0eda20d806`
- All 39 per-file hashes are in the Step 0 listing.