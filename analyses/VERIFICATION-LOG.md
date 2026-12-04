# Citation Verification Log

Re-verification of load-bearing claims with sources INDEPENDENT of those cited in the analyses. Conducted October 23, 2026, pre-release. Method: each load-bearing figure re-searched; corroborating sources must not appear in the original citation list. Single-sourced items are flagged rather than hidden.

## Terra (T1)

| Claim | Original source(s) | Independent corroboration (Oct 23 2026) | Status |
|---|---|---|---|
| ~67% of UST in Anchor (Feb 2022, post-top-up) | Xangle | Decrypt (Apr 23 2022): ~12.67B of 17.84B UST in Anchor = ~71–72% — concentration GREW after our cited snapshot; our claim is conservative | ✅ Corroborated (conservative) |
| $450M reserve injection, Feb 2022 | Yahoo Finance, BeInCrypto | Decrypt (Apr 2022) confirms the $450M February injection. Attribution nuance: sources variously credit LFG or Do Kwon/TFL (same event; LFG announced Feb 18). Noted. | ✅ Corroborated |
| Semi-dynamic rate (Prop 20), ≤1.5pp/month, adopted late Mar 2022 | Xangle | Decrypt (Apr 2022) confirms Proposal 20 and the 1.5pp/month cap | ✅ Corroborated |
| Structural deficit (yield paid ≫ borrow revenue) | alanauch (Medium) | Decrypt: "roughly four lenders for every one borrower"; Arca CIO: "Anchor needs constant capital infusions"; Cointelegraph headline on falling reserves | ✅ Structure corroborated |
| Precise $2.88M/day net loss (Mar 6 2022) | alanauch (Medium) only | No independent recomputation found | ⚠️ Single-source; already attributed in-text as "a contemporaneous analysis computed" — framing is correct, keep |
| Reserve → $12.6M (~80% drop), −$1–1.6M/day | Yahoo + BeInCrypto | Two original sources + Cointelegraph depletion coverage | ✅ Multi-source |

## SushiSwap (T2)

| Claim | Original | Independent corroboration | Status |
|---|---|---|---|
| ~$800M+ migrated Sept 9 2020 | Gemini, CryptoGloss | The Block: "SushiSwap initiates migration of over $800M in liquidity funds from Uniswap" | ✅ Corroborated |
| Uniswap TVL cut ~half or more | Gemini | Forklog: "Uniswap loses 70% of liquidity due to asset migration to the SushiSwap fork" | ✅ Corroborated (range noted: 50–70% across sources) |
| UNI airdrop → rapid recovery | Dexola | Yahoo/CoinDesk: "$2B Locked: Uniswap Now Bigger Than Entire DeFi Industry Just Two Months Ago"; CoinDesk: "Uniswap Takes Lead Over SushiSwap Less Than 24 Hours After SUSHI Rewards Drop" | ✅ Corroborated, incl. bidirectional emission-chasing |

## Layer-2 competition (Paper §5.4)

| Claim | Original | Independent corroboration | Status |
|---|---|---|---|
| Base flipped Arbitrum, late 2024 | CoinGape/IntoTheBlock | iTiger: "Base Beats Arbitrum"; Bankless: "Base winning L2"; ambcrypto flip coverage | ✅ Corroborated |
| Base growth trajectory 2024 | The Block | Yahoo: Base surpasses $4B TVL; FXStreet (Apr 2024): Base monthly txs outstrip Ethereum and Arbitrum | ✅ Corroborated |
| Base ≈46.6% of L2 DeFi TVL (2025 peak) | The Block 2026 L2 Outlook only | No second source for the exact figure | ⚠️ Single Tier-2 source; attributed inline ("per The Block") — framing correct, keep |

## EOS (T4)

| Claim | Original | Independent corroboration | Status |
|---|---|---|---|
| $4.1–4.2B year-long ICO; mainnet Jun 14 2018 | Wikipedia, securities.io | Multi-source within originals (Wikipedia cites CNBC, Business Insider primary coverage) | ✅ Multi-source |
| RAM ~715 EOS (~$6,455)/MB Jul 4; ~85–86% hoarded | CryptoSlate ×2, CryptoGlobe, Huobi, CaptainAltcoin | Already ≥4 independent contemporaneous sources | ✅ Multi-source |
| One developer spent $200k on RAM for an airdrop | LiquidEOS (Medium) only | — | ⚠️ Single-source anecdote; non-load-bearing (RAM price itself is the load-bearing claim and is multi-sourced) |
| Account freezes (7→34) before/without ECAF, Jun 2018 | TNW, news.bitcoin.com, crypto.news, CoinMarketCap | Already ≥4 independent sources | ✅ Multi-source |
| ~50% of supply in <10 wallets | crypto.news | Reported at the time; treated as a contemporaneous report, attributed | ✅ Attributed report |
| Buterin plutocracy essay, March 2018 | (named from memory) | Verified: "Governance, Part 2: Plutocracy Is Still Bad" exists (Mar 2018; mirrored on HackerNoon); contemporaneous EOS-plutocracy coverage also in The Block | ✅ Verified |
| SEC $24M settlement, Sept 2019 | Wikipedia, securities.io | Multiply documented | ✅ Multi-source |

## Verdict

Every load-bearing claim is multi-source corroborated or correctly attributed as a single-source report in the text. Three single-source items are flagged above; all three are already framed in-text with attribution hedges, and none is structurally load-bearing on its own. No numbers required correction. This log ships with the repository; readers are invited to extend it.

---

## IR-01 addendum (October 30, 2026) — independent referee re-verification

An independent referee (fresh AI session, web-verified; report archived at `../reviews/IR-01-referee-report.md`) re-checked T1 and T4. Resulting corrections, all applied same day:

| Item | Finding | Disposition |
|---|---|---|
| TFL ~$70M first Anchor capitalization "May 2021" | **Date contradicted** — contemporaneous coverage says **July 2021** | Corrected in T1 |
| Reserve burn "$1–1.6M/day from December 2021" | **Overstated for Dec–Jan** (~$0.6M/day per The Block/Cointelegraph; $1M+/day only from February) | Corrected in T1 to the two-phase figure |
| T1 cutoff "before March 2022" | Violated by two criteria using late-March/April-published facts | Cutoff restated to ≤ March 31, 2022 (restatement dated 2026-10-30); elasticity criterion demoted to "untested — strong circumstantial lean"; verdict restated as 2-decisive + 2-leaning |
| EOS freezes "34 … before and without ECAF" | **Wrong for stage two** — 27 accounts frozen *on ECAF's order* (CoinDesk, Jun 22 2018) | Corrected in T4; stage one (7 accounts) remains the constitutional breach |
| EOS dev-Cᵢ "prohibitive (3–4)" | Contradicted in-window: July 26 RAM supply vote, price halving (Investing.com), Sept 25% account-cost cut (CryptoSlate), ~200 dApps in 5 months (The Block) | Re-scored as 3 with transient spike; counter-evidence and R4/U-quality reframe added |
| "$200,000 RAM airdrop" anecdote | Could not be confirmed; misattributed | **Removed** |
| "~50% of supply in <10 wallets" | Confirmed (Bitcoinist 2018) but conflates exchange custody with ownership | Custody caveat added; 2018 source added |
| SEC settlement cited inside T4's in-window §3 | Self-contradiction with §7 | Moved outcome-side (§4) |
| Solana 2020–21 counterexample to "six dimensions necessary" | Substantive; unanswered | **Registered** as next Phase-1 extension; T4 finding held at case-set strength |

Single-source items from the Oct 23 log remain flagged; the $200k item is now resolved by removal.

## Reference-details check (October 30, 2026)

Bibliographic details of all 26 reference-list entries reviewed; details independently verified for the entries judged at risk:

| Entry | Check | Result |
|---|---|---|
| Sockin & Xiong (2023), *Mgmt Sci* | Pages | **Error found & fixed earlier today**: 6684–6707 → 6417–6426 (IDEAS/RePEc) |
| Xu et al. (2023), *ACM CSUR* | Pages "1–50" | **Unverifiable** — replaced with confirmed DOI form (10.1145/3570639, via arXiv record) |
| Werner et al. (2022), AFT'22 | Venue, authors | **Confirmed** (AFT'22 program, Session B, Sep 19 2022); page range 30–46 plausible but not independently confirmed — flagged, retained |
| Remaining 23 entries (Rogers, Bass, Katz & Shapiro ×2, Arthur, David, Davis, Venkatesh, Moore, Klemperer, Shapiro & Varian, Rochet & Tirole, Eisenmann, Granovetter, Bikhchandani, Cong, Gandal & Halaburda, Schär, Daian, Monegro, Nakamoto, Buterin, Dixit & Pindyck, Meneses Falconi) | Canonical details | Consistent with standard records; no discrepancies identified |

---

## Eight-audit cycle addendum (October 30, 2026, evening)

Eight independent fresh-session audits ran (P1 prior-art, P2 formal, P3 remaining cases, P4 methods, P5 legal screen, P6 cold reproduction, P7 hostile simulation, P8 claims-tone); all reports archived verbatim in `../reviews/`. Citation repairs applied from P5/P6:

| Item | Finding | Disposition |
|---|---|---|
| T1 burn-rate citation (The Block) | Cited article is post-cutoff and does not contain the figure | Citation removed; figure rests on Cointelegraph (confirmed by P6) |
| T1 alanauch deep-dive link | Dead link; $1.8M/$2.88M figures permanently single-source | Flagged inline; structural deficit corroborated by live sources |
| T1 Coinmonks citation | Mis-dated (actually Apr 14 2022, post-cutoff); quote attachment corrected | Re-dated, quote reworded to indirect attribution; primary source to pin pre-release |
| T1 TFL ~$70M July 2021 | Confirmed by P6 via contemporaneous coverage; no pinned URL yet | Named-source citation; URL to pin in release pass |
| T4 legal rewordings (D1–D4, D10, D15) | P5 defamation screen | Applied; see reviews/P5-legal.md |
| T3 Merge row B3/B4 | P3: construal gerrymandering | B3 re-scored —; construal note added; written construal rule required before Phase 1 |
| P6 independent re-derivation of T1 | **Classification MERCENARY reproduced independently (2 decisive + 2 leaning)** | Logged: the core result survived a cold reproduction |

---
## Addendum 4 — Consolidated final revision (October 30, 2026)

Executed on author authorization ("proceed with all") following the P1–P8 audit cycle and the five-decision sheet:

- **D1 (model, Option A):** Paper §3.7–§3.8 replaced with the corrected specification — bounded network gate g(N) = (N/N_crit)^γ/(1+(N/N_crit)^γ), flow-consistent cost term (Cᵢ/τ)e^(−t/τ) (so R > 1 ⟺ Z(0) > 0 at gate saturation, exactly), 1/V re-interpreted as random-utility noise scaling (McFadden, 1974) with the option-value reading (Dixit & Pindyck) stated as a limitation rather than a property, assumptions extended to A1–A11, identification/normalization paragraph added, forbidden outcomes restated as registered P ≤ 0.2 events, domain restrictions stated. `tools/rationality_ratio.py` reimplemented to match, with overflow-safe sigmoid and γ/τ/V/A6 domain guards (fixes the two defects found in audit P2); tested against P2's failure inputs.
- **D2 (crediting):** §1.2 contributions retreated to joint-structure + durability instrument + registered methodology; §2.1–§2.5 rewritten to credit antecedents (UTAUT2; Farrell & Saloner 1985/86; Bansal et al. 2005; Kim & Kankanhalli 2009; Weitzel et al. 2006; Luther 2016; Abadi & Brunnermeier 2018; Huberman et al. 2021; Jia & Yin 2022; Liu, Makarov & Schoar 2023; Messias et al. 2023; Akerlof & Kranton 2000; Hirschman 1970; Zhao et al. 2024; Loesch et al. 2021; McFadden 1974); the false "usually treated as noise" gap claim removed; ~16 reference entries added (arXiv/NBER IDs verified at insertion).
- **D3:** numeric defaults adopted wholesale into `methodology/METHODOLOGY.md` §8 (U-durability thresholds, τ defaults, N_crit band rule, F1/F2/F3 numeric forms, mechanical B1–B4 rules + construal rule, joint-sensitivity rule, Eckstein terminology, BR-01 → pilot, anchoring, human-reader gate). F1's baseline clause corrected to B1–B4 (B5 diagnostic) in both paper and methodology.
- **D5:** SushiSwap retrodiction disclosed in paper §6.1 and §2.4 as a declared methods replication of Zhao et al. (2024).
- **P3 case corrections:** §5.1 share-loss honesty (TVL-share erosion and BSC transaction flip stated; outage→resistance claim segmented and the post-outage price peak acknowledged; exogenous Terra/FTX V-shocks credited); §5.3 launch-convention/builder mechanism added, simplicity-as-U demoted to hypothesis, Loesch et al. (2021) delivered-returns caveat added, "exactly as modeled" → "consistent with".
- **P8 flags:** abstract and §1 hedged ("high rates", "we argue", "suggest", "difficult to explain"), Tier 2 census and gas-archive attributions added, §3.3/§4.2/§4.4/§5.2/§5.4 wording corrections applied.
- **P7 remedy:** same-day-cycle scope note added to IR-01 header; binding human-reader gate registered (METHODOLOGY §8.6).

Paper is now **Draft v2.2**; repository **v0.9 (release candidate)**. Per the program's declaration: the AI-audit era closes with this revision — subsequent changes come only from the author's end-to-end read and the named human reader.


---
## Addendum 5 — November 5, 2026: disclosure edits, delta-verification cycle V1–V3, and the falsifiability repair

**Author-directed disclosure edits (morning):** "substantially" removed from the §7 AI-use sentence (scope list untouched — the never-narrow rule holds); protocol-study start corrected 2016 → 2017; the book-comparison clause removed from §8 (each document now discloses its own scope; alignment-of-principle sentence retained); §7's earlier-drafts narration trimmed to a pointer (the incident record itself stays in §5.5 and this log — evidence, not disclosure).

**Delta-verification cycle (V1–V3, fresh-context AI reviewers, reports in `reviews/` verbatim):** commissioned because the October 30 revision had itself never been reviewed by fresh eyes.

- **V1 (math):** 10 claims independently CONFIRMED (gate midpoint, cost integral, dimensions, rescaling invariance, identification, McFadden scaling, V-invariant boundary, calculator fidelity). 7 defects → all fixed in v2.3 same day: exactness restated as Z(0) > 0 ⟺ R > 1/g(N); domain list completed (N ≥ 0, N_crit > 0, t ≥ 0); P defined as an index with a registered per-case bridge to scored event probabilities; §3.8(i) re-registered on the Z-sign criterion (the R < 1 "equivalence" was false for t > 0 — the one substantive mathematical error, caught before it could misfire the falsification machinery); calculator: A6 enforced on the R path, t < 0 refused, non-finite inputs refused — re-tested against V1's own counterexamples.
- **V2 (citations):** 14/16 verified against the literature. Fixed: Loesch et al. author order + "positions"→"LPs"; Zhao et al. author initials and title corrected, and the §2.4/§6.1 characterization rewritten — Zhao et al. found NO significant deposit-side displacement (~1-week window), so "temporary capital flight, established quasi-experimentally" was withdrawn, the "methods replication" framing dropped (different window and outcome variable), and the TVL-narrative tension recorded in T2 §4b rather than resolved.
- **V3 (hostile fallacy review):** verdict — "honest by the field's standards, not yet by its own": the channels through which the framework could genuinely lose were structurally defused. Same-day wording fixes: Tier 4 figure demoted to hypothesis (§5.4); real-time 2025 L2 miss stated in §5.4; "anchors"→"illustrates"; abstract/§9 necessity claims deflated; SPLIT construal admitted (§5.1); LP-side Δc marked overstated per §3.1 (§5.3); "one domain" overclaims corrected; METHODOLOGY "frozen" header corrected; 2025-draft trading carve-out closed (§8); Bitcoin registry-scope note (§6.2); §5.3 editing artifact removed.

**Eight structural decisions (author: "apply all"):**
1. Phase 1 scoring by ≥2 raters blinded to §§2.4/5; author scores calibration-grade only; registration waits on recruitment (§8.7).
2. Solana counter-case + random-sample battery brought inside F1; discovery-grade failures fire F1 regardless of calibration-grade results.
3. Ensemble baseline B6 registered (best ex-ante single heuristic per case) — the portfolio rival; losing to B6 is a loss.
4. Directional falsification analogs (i-d)–(iii-d) registered — fire from ordinal scores alone; one Phase 1 case to be bound to cardinal mode (§8.8).
5. Volume commitment: ≥10 registered forecasts within 36 months, shortfall published as F2 non-evaluability.
6. EOS reclassified: illustration, not resolution (T4 status note; T3 reading superseded in that respect); compression open until the blind battery; **compression on the battery withdraws the six-dimension claim** (B5 registered consequence). Eckstein label qualified.
7. Terra declared the calibration case for the §8.1 thresholds — permanently ineligible as their test (paper §3.5; METHODOLOGY §8.1).
8. Reviews V1–V3 published verbatim in `reviews/`, adverse verdict included, with these dispositions.

Paper is **Draft v2.3**; repository **v1.0-rc**. Registered-values note: the specific quantities in §8.8's analogs (50% compression, 180 days, ≤30% base loss, the favorable-profile floor) were author-adopted Nov 5 as registered defaults, pre-outcome for every case they will score; they freeze at Phase 1 registration like the rest of §8.

**Program status:** the verification era is closed — again, and this time with the courtroom repaired. Remaining gates before Phase 1 registration: the author's end-to-end read, the named human reader (§8.6), and blinded-rater recruitment (§8.7).

---
## Addendum 6 — November 5, 2026 (late): mechanical cross-file consistency audit

A fresh-context checker audited the paper against all repository files, the calculator (executed), and the print-pack cover: ~130 section pointers, every registered numeric value, all equations, baselines, versions, and disclosure parity. All numeric commitments, equations, and §-pointers verified identical across files. **14 findings (4 blocking, 10 minor), all closed same day:** README "frozen §8" vs METHODOLOGY "to be frozen" reconciled; METHODOLOGY §3 heading/count updated to B1–B6; T3's header updated to match the V3 reclassification (EOS = illustration, compression open); the paper's §4.3 Fₛ example re-quoted from the frozen anchors file (the frozen instrument governs); B1–B5 enumerations updated to B1–B6 in README/template/analyses index; "Forbidden-outcome" → "Disfavored-outcome" in METHODOLOGY §8.2; analyses index T4 row aligned with the reclassification; byline and README dates refreshed; METHODOLOGY/calculator stale "Paper v2.2" pointers → v2.3; CITATION.cff license corrected to dual MIT + CC-BY-4.0; the 2025-draft disclosure sentence mirrored into DISCLOSURE.md; §6.1 table horizon aligned to 12–18 months; the terminology note's scope extended to T1–T4; a change-log header added to the analyses index. Verdict after fixes: consistent. Zip and compilation rebuilt. This closes the pre-read verification record.


---
## Addendum 7 — November 6, 2026: reader-gate rescope (pre-freeze change) and release-as-recruitment

**Author decision:** the author, publishing independently, has no pre-release network from which to source the named reader; the public release will serve as the recruitment channel for both the reader and the blinded raters. Accordingly, METHODOLOGY §8.6 is **rescoped** (a pre-freeze change, permitted and recorded per this file's header): the reader gate now binds **Phase 1 registration** — matching the paper §7's own wording — rather than preprint submission. Operative protections unchanged: no registration, no discovery-grade scoring, no validation claims until reader and raters exist and are named. A Participation section (GitHub-Issue application mechanism; acknowledgments-not-authorship independence rule) was added to the README, and matching invitation sentences to paper §6.1 and §7.

**Rejected from the same external advice, for the record:** wording that "Phase 1 registration is hereby initiated via this public release" (false — registration cannot initiate without raters and the freeze; adopting it would recreate the V3 courtroom defect); a replacement README containing a wrong Phase 1 case list, a nonexistent repository structure, and a BSL/CC-NC license (the registered licenses remain MIT + CC-BY 4.0; restrictive licensing contradicts the verifiability layer and protects nothing copyright can reach); and a launch-tomorrow timeline (release remains book-triggered, December).

**Addendum 7 supplement (later Nov 6):** registered the uninformative-cell rule (METHODOLOGY §3) — "—" only where a baseline's required input is undefined, justified per cell, excluded from F1 denominators with exclusion counts reported. Closes the remaining construal-gerrymandering door adjacent to the T3 Merge-row incident; proposed by the external reviewer's follow-up pass, verified and adopted. Its second offer (re-review of calculator input validation) declined — covered three times by V1 and its counterexample re-tests. Current-voice verb scrub re-verified clean by grep ("anchors"/"prohibits" survive only in dated records under the terminology note).

---
## Addendum 8 — November 7, 2026: structured external review pass (11 findings, all resolved)

A constrained external review (fresh model, given the Nov 6 PDFs and the real repo structure under a scoped prompt) returned 11 findings; all verified here and resolved. Substantive: (1) program-level "registered" language could read as completed registration — reworded across the abstract, §1.2, §1.3, §1.4, the §6 heading ("A Pre-Committed Validation Program"), README, and CITATION.cff; item-level registrations (dated adoptions in this repository) keep the word, and §6.1 continues to state explicitly that Phase 1 registration has not been initiated. (2) registry/README's "first entry registered as part of the release" contradicted §6.2's Phase 1 conditionality — corrected: the registry stays empty at release and its first entry follows Phase 1 registration (release plan updated accordingly), with each entry citing its registration-time commit hash. (3) "where feasible" dropped from the OpenTimestamps commitment (§8.6) — it is a definite release requirement. Also fixed: stale "A1–A5" in paper §7 (eleven assumptions since Oct 30 — a cross-reference that had survived every prior audit), the §3.7 pointer §6.3→§6.1, the "solely answered for" construction (paper §7 + DISCLOSURE.md), "(Gate A)" removed from the README byline, and presentation-layer items (compilation table layout, paper table page-breaks, inline sup/sub rendering) in the PDF pipeline.

---
## Addendum 9 — November 7, 2026: the book-relation paragraph corrected against the locked manuscript (R1 applied to our own claims about the companion work)

A primary-source cross-check against the locked manuscript of *The Architecture of Money* (via its own records) showed the paper's §2.5 relation paragraph making four claims about the book that its locked text does not support: "deliberately issues no forecasts" (the book commits to seven dated expectations with published failure conditions, two — Markers 4 and 7, resolving 2032, on digital-currency adoption and private tokenized-fiat settlement — bordering PED's domain); "share no text, no terminology" (too absolute: common economic vocabulary — switching costs, network effects — is shared, and the book's Conversion Friction is a nearer analogue to Cᵢ than its Cheating Cost Principle); "arrived at independently" (indefensible between two works by one author); "roughly twenty-five centuries" (the book's own chronology runs from third-century Rome to the 2020s). The paragraph was replaced (paper rev 136) with a neutral related-work statement that: names the same-author relationship; states the book has no formal model and no probabilistic forecasts while disclosing its seven dated expectations and the two domain-bordering markers; distinguishes Cultural Legibility (societal-level meta-constraint) from U (adopter-level non-efficiency utility) without equating or operationalizing either by the other; and registers the corroboration rule — both projects are author-scored pre-blinding, so agreement between them is consistency, never independent corroboration, and PED cites primary data sources, never the book site's status labels. Residual facts for author eyeball-confirmation against his own locked text: the Rome-to-2020s span, "no formal mathematical model," and the Marker 4/7 characterizations.


---
## Addendum 10 — November 7, 2026: final external review (V-final) — six blocking findings, all resolved

The terminal full-spectrum external pass (scoped prompt, current files; verdict "NOT READY — 6 BLOCKING") was verified here; four blockers were right as stated, two right in substance. Resolutions: (1) **T1 concentration criterion** — its published corroborations (Xangle, Tokenist, Decrypt, Coinmonks) all post-date the March 31, 2022 cutoff; restated as resting on the in-window, on-chain Tier 1 quantity (Anchor deposits / UST supply — live public dashboard and contract balance), with decisive status now **conditional on a registered cutoff-date chain recomputation** (release-pass R5 item) and the verdict line qualified accordingly. (2) **T3** labeled a historical pre-B6 scoreboard — not evidence of current F1 performance; B6 scores prospectively only (retro-selection would be outcome-contaminated). (3) **README** no longer conflates the four completed calibration-grade analyses with Phase 1 retrodictions; the Phase 1 set and its not-yet-initiated status are listed separately. (4) **§8.9 registered:** the baseline-comparison statistic (verdict unit, scoring, totals over the discovery-grade set, strict exceedance vs each of B1–B4 + B6, Brier tie-break, transparency outputs). (5) **§8.10 registered:** the compression test's numeric form — compression is found if full PED's correct-call total on the battery exceeds B5's by fewer than two cases (B5 matching or beating full PED therefore also finds compression) = six-dimension claim withdrawn. (6) **F2 resolution horizon:** entries resolve within 36 months of registration; first F2 evaluation no later than 60 months after the first entry regardless; unresolved entries reported transparently. Minors applied: abstract claim marked a testable proposition; Base/Arbitrum flip hedged to tracker-dependent Sept–Oct 2024 pending the registered measure; Loesch sample qualification; T2 figure restated at its verified lower bound; T4 ICO total paired with the SEC's wording; README absolutes narrowed; paper §7's source-checking claim now points to this log's outstanding items; BR-01 Tier A reserved for humans; per-entry OpenTimestamps anchoring registered. The reviewer's independent VERIFIED tags (Merge date, Dencun, Base 2025 TVL, Zhao finding, Anchor yield and injection, SushiSwap lower bound) stand as third-party confirmations of load-bearing facts.


---
## Addendum 11 — November 7, 2026: 100-question external audit — triage against current files

The 100-question adversarial audit arrived scored against the **pre-V-final zip**: six of its ten priority items (compression threshold §8.10, F2 horizon, BR-01 Tier A, the T1 conditional, the T3 scope note, README maturity language) were already resolved in the files released an hour earlier — verified by grep against the current tree. Three residual items were real and are now fixed: (1) **T1's evidentiary role stated precisely** — it is a kill test of the *qualitative* §3.5 criteria (frozen pre-data-pull; PASS stands at that strength, conditional on the registered cutoff-date recomputation) and simultaneously the *calibration* case for the numeric §8.1 thresholds (which it can never test) — the two-instruments distinction the audit said was missing; (2) **T3's header Type line** now carries the pre-B6 historical qualifier inline, not only in the scope note; (3) **§8.11 registered** — F1 as a complete sequential decision procedure (calibration stage necessary-not-sufficient; discovery stage with §8.9 strict-outperformance against B1–B4+B6; Solana-miss consequence separated; §8.10 independent; three-valued outcome taxonomy FAILED / NON-EVALUABLE / PASSED-AT-REGISTERED-STRENGTH). The audit's remaining OPEN items are properly open — they are the questions Phase 1 itself answers (rater reproducibility, discovery-set performance) and cannot be closed by documentation. Scoreboard note: this most aggressive audit to date found zero mathematical errors, zero factual errors, and zero citation errors; all findings were operational-specification residue, consistent with the defect class shrinking monotonically across the ten review cycles.


---
## Source-status key (registered Nov 7, 2026) and classification of known items

Every load-bearing quantitative claim carries one of five statuses — they are not interchangeable and are never collapsed into one "verified" label: **P** primary/recomputable (on-chain or primary document) · **M** multi-source independent corroboration · **S** single-source, explicitly attributed · **U** unresolved (dead link / unpinned primary) · **X** post-cutoff publication of an in-window fact (usable as corroboration only).

Known items, classified: Anchor ~67–72% concentration — **X** pending the registered cutoff-date chain recomputation (→ P); Anchor $2.88M/day net-loss computation — **S/U** (alanauch link dead; structural deficit M via live sources); Do Kwon deposits-up-borrowing-down quote — **X/U** (primary to pin); TFL ~$70M July 2021 injection — **U** (primary to pin); Base 46.6% L2 share — **S** (The Block 2026 outlook, attributed); EOS $4.1–4.2B ICO total — **S** (contemporaneous reporting; SEC says "several billion"); SEC $24M settlement — **P**; Merge date, Dencun date, Anchor ~20% yield, $450M injection, SushiSwap >$800M, Zhao finding — **M** (independently confirmed in the V-final spot-checks). All U items are release-pass blockers under R5.

---
## Addendum 12 — November 7, 2026: residue of the 100-question audit closed; FREEZE

Items 11–15 of the audit's revision list (the only ones not already closed by Addenda 10–11): §8.12 registers the weighted-κ computation (quadratic weights, dimension×segment cells, pairwise exclusion, correlation caveat, cell-inventory reporting) and the B6 audit-trail requirement (published selection record at each registration, without which a B6 result is not citable); F2's reference-forecast rule now specifies per-entry event-class and base-rate registration with the novel-class default stated; the source-status key (P/M/S/U/X) is registered above with every known item classified and all U items declared release-pass blockers; and `tools/test_rationality_ratio.py` — a 15-test automated equivalence suite (gate properties, cost integral, the Z(0)>0 ⟺ R>1/g(N) correspondence over 20,000 random draws, sigmoid safety, all domain guards, both CLI refusals, and the docstring example against V1's recorded values) — passes in full and ships in the repository.

**FREEZE.** This build is the author-read baseline. The repository zip's SHA-256 is printed in the release record; any external review that does not quote this hash reviewed a stale copy and its findings are triaged against this tree before anything is applied. The remaining changes to this repository come from exactly three sources: the author's read marks, the named reader (§8.6), and the release-pass R5/source-pinning items already registered as blockers. Review passes to date: IR-01, P1–P8, V1–V3, the mechanical cross-file audit, V-final, and the 100-question audit — all findings resolved or registered as explicit limitations, Addenda 1–12.

---
## Addendum 13 — November 7, 2026: hash-verified consistency pass (first post-freeze review)

The first external review conducted under the freeze protocol: its report opened by quoting the Addendum 12 build hash back, verified correctly, before reviewing — so for the first time every finding was issued against the tree it names. Scope was internal consistency only (seven registered classes). Result: **4 S1, 8 S2, 8 S3 (cosmetic, counted not itemized); classes D (case-study facts) and G (disclosure/terminology) fully clean.** All verified and dispositioned:

**S1.** (1) Paper §3.7 claimed g ∈ (0,1) while registering N ≥ 0, under which g(0) = 0 — corrected to g ∈ [0,1) with g = 0 only at N = 0, in the paper, the calculator and its test labels. (2) §3's uninformative-cell rule said "—" cells are *excluded from the baseline's denominator* while §8.9 scores them 0 over a fixed denominator — §8.9 is the registered comparison statistic and the anti-gaming-correct treatment (exclusion would reward abstention; zero-scoring punishes it); §3 now defers to §8.9. (3) F2's first-cycle rule ("24 months or 10 resolutions, whichever is later") could outrun the 60-month evaluation deadline — now explicitly capped by it. (4) T3 dated B6's registration November 6 against November 5 everywhere else (METHODOLOGY ×2, Addendum 5) — corrected to November 5.

**S2.** Calculator docstring upgraded to the exact finite-N correspondence Z(0)>0 ⟺ R>1/g(N) (the saturation limit now stated as its special case) and to the full registered domain list; METHODOLOGY's model-form note likewise. The CLI's silent `--tau` default of 3.0 (matching no registered segment default) removed — τ is now a required argument whose help text cites §8.2's registered 6/12/24. Addendum 10's §8.10 paraphrase ("within one correct call") restated as the registered one-sided rule (exceeds by fewer than two; B5 matching or beating full PED also finds compression). analyses/README now carries T1's conditional status (concentration criterion pending the registered cutoff-date recomputation) and BR-01's pilot classification (§8.5) instead of unconditional summaries. Paper §6.3's Solana clause reworded to match §8.11's sequential procedure (a Solana system-level miss alone withdraws necessity to sufficiency-only; it does not fire F1 by itself). §8.4's synonym registration now explicitly yields to T4's sequence-based Eckstein qualification.

**S3.** Paper §4.3 no longer claims to be "quoting" the frozen Fₛ anchors — it condenses them and says so, pointing to the rubrics file for the verbatim text (this also restores the literal accuracy of Addendum 6). The three surviving bare "Paper v2" references in live program documents now state the version lineage (v2 onward; current v2.3); the reviews/ directory's verbatim historical records are deliberately unaltered.

Automated suite after all changes: **15/15 PASS.** The freeze moves to the new build hash printed in the release record; the Addendum 12 rule (external reviews must quote the current hash) continues to apply to it.

---
## Addendum 14 — November 7, 2026: independent-implementation equivalence test

The one new item from the external reviewer's proposed extended audit judged to add real value beyond the completed passes: a transcription check. `tools/test_rationality_ratio.py` tests the production module against its own stated properties, which cannot catch the case where code and paper both look right but differ from each other. `tools/test_independent_implementation.py` closes that gap: it contains a direct, naive transcription of the paper's §3.7 equations (written from the equation text alone — no production guards, no log-space gate, no shared code) and compares the two implementations over 50,000 random draws of the registered domain at moderate magnitudes. Result: **0 divergences; worst relative difference 4.0e-13** (float order-of-operations noise, within the 1e-12 bound). Where the naive form overflows (|Z| > 700), the production module is required to match the mathematical saturation limit, and does. The naive transcription also independently reproduces the recorded example values (Z = −2.815, P = 0.057) from the paper's equations alone, and satisfies Z(0)>0 ⟺ R>1/g(N) over 5,000 further draws — confirming paper→code fidelity from both directions. Both suites now pass: 15/15 and 6/6. The remainder of the proposed extended audit was declined under the Addendum 12/13 stopping rule: its workstreams restate passes already completed (V1–V3, mechanical cross-file, V-final, 100-question, hash-verified consistency), and its synthetic F1–F3 trigger testing requires the Phase 1 scoring engine, which by design does not exist until Phase 1 registration — it is registered there, not here. The freeze moves to the new build hash printed in the release record.

---
## Addendum 15 — November 13, 2026: substance-review cycle, cross-examination, and hardening round

Three cold-reader substance reviews ran against the frozen build (hash quoted and verified in each): simulated hostile peer review (three referees — all major revision), a red-team audit of the falsification machinery (initial verdict: the program's graduated consequences function as exits), and a reception pre-mortem. The author's six-question cross-examination required every finding to be classified as demonstrated defect or design preference, with verbatim evidence. The reviewers' corrected record (filed verbatim at `reviews/CROSS-EXAMINATION-2026-11-13.md`): zero error claims across all four reviews except one sentence-level chronology error; the escape-hatch characterization of graduated consequences withdrawn; the earlier Terra ex-ante and Base Tier-4 findings withdrawn as already corrected in v2.3; and, asked to name any published research program with stricter pre-registered failure conditions, both reviewers answered they could not.

**Errors fixed (paper, rev 156):** (1) "sixteen years since Bitcoin's genesis block" → "nearly eighteen years since Bitcoin's genesis block in January 2009" — a drafting-date artifact that every internal-consistency pass structurally missed (it was consistent everywhere, and wrong against the world); (2) §2.4's class-wide vampire-attack generalization narrowed to the canonical case with the class-level question marked open.

**Hardening adopted (the reviewers' surviving convergent point — author non-performance was never penalized, and several commitments required trust rather than verification):** abstract reordered so the no-completed-validation statement precedes the named cases; a "proposes / demonstrates / defers" statement added to the paper's first page and the repository README; **§8.13 registered** — activation deadlines (reader+raters within 12 months of release or a Phase 1 non-initiation declaration publishes with failure-level prominence; registration within 60 days of gate satisfaction; first registry entry within 6 months of registration), forecast eligibility floors (unresolved, non-scheduled, ≥6-month lead, base rate in [0.1, 0.9] to count toward the volume commitment), overdue-unresolved forecast scoring (>20% of due entries unresolved at evaluation → F2 FAILED, assessed against the registered horizon distribution), and release verifiability artifacts (empty registry and B6 ledger hashes, battery sampling frame + snapshot hash + pre-committed public randomness source for the draw, per-case evidence-pack construction logs with sealed-pack hashes). Pointers added at §5 F2 and §8.6. The reviewers' design principle, adopted: the package does not need more drama in its willingness to fail; it needs its existing commitments easier for strangers to verify.

Both test suites re-run after all changes. The freeze moves to the new build hash printed in the release record.

---
## Addendum 16 — November 14, 2026: two-family master review; seven verified defects repaired

The master review prompt (all four angles, evidence rules and self-cross-examination built in) ran on two independent model families against the frozen build; both quoted the hash correctly and executed both test suites. The first returned no findings and "releasable as it stands." The second returned seven ERROR claims — **all seven verified real against the frozen tree**, the strongest demonstration to date of why reviews run on multiple families: a single clean report is not evidence of a clean package.

**Repairs:** (I-1) §8.1's U-durability table was one-sided — mercenary thresholds only, though classification requires ≥2 decisive criteria and §8.8(iii-d) requires a "U durable" call; durable-side thresholds now registered as margin-bearing complements (revenue ≥ 1× emissions sustained; < 40% concentration; ≤ 15% elasticity with a non-evaluable fallback absent an observable cut; tenure ≥ 180 days), with the mixed-case rule and a symmetry disclosure. (I-3) The importable `rationality_ratio()` accepted Δc+U < 0 — A6 is now enforced in the function itself, with a direct API test. (I-4) Paper §§5.1–5.2 carried load-bearing figures on generic "Tier 2" attributions, violating R1 — now named (DefiLlama chain-TVL series; BscScan/Etherscan daily-transaction series; the Anchor share pointed at T1's pinned sourcing). (I-5) T1 §7's "Every evidence item above was public before March 2022" was contradicted by T1 §3's April 2022 corroborations — restated: load-bearing quantities in-window, April publications corroboration only. (I-6) T1's V-final reference pointed at the IR-01 file — now points at Addendum 10, where V-final's dispositions live, with the absence of a standalone V-final report stated. (I-2) CITATION.cff declared `date-released: 2026-11-05` though no public release has occurred — the field is removed until actual release, and the README now states this archive is the pre-release pack and the §8.13 clocks start only at the public release. (I-7) The §8.13 silence declarations had no mechanism beyond author self-publication — provability is now registered: deadline dates publish and timestamp at release, so a breach is independently demonstrable by any reader, and the named reader is authorized to publish any breach declaration the author has not.

**Also adopted:** `--gamma` and `--t` are now required for any P(t) computation (category-specific and per-case-registered; no defaults), with a CLI test; the October 6 preliminary evaluation PDF now carries a prominent HISTORICAL SNAPSHOT — SUPERSEDED banner naming its superseded statements. **Declined, with reasons:** an F2 positive-skill bar (F2 is registered as a calibration test; the reviewer itself classified this as a design choice); the literature-comparison table and research-protocol venue reframing (journal-submission preferences, logged for that stage, not release items).

Both suites pass after all changes: **17/17 and 6/6.** The reviewer's own repair list is fully covered: every item it classified as a repair is done; every item it classified as a preference is adopted or declined above. The freeze moves to the new build hash printed in the release record.

---
## Addendum 17 — November 15, 2026: referee adjudication of the second-family re-review; incomplete repair corrected; 22 repairs applied

A third-party referee pass (fresh context, verification-only mandate) adjudicated the second-family re-review against the current build: of 99 extracted claims, 72 confirmed, 5 refuted, 0 stale, 16 preferences, 6 unverifiable — and its own independent sweep found 17 further defects (S1–S17). All verified against this tree before application.

**The most important finding is against this log itself (S1):** Addendum 16 recorded T1 §7's cutoff sentence as repaired when only its corroboration half had been — the sentence still read "before March 2022" against the §2 cutoff restated to March 31, 2022. It now reads "on or before March 31, 2022 (the restated cutoff of §2)". An incomplete repair logged as complete is exactly the failure class this log exists to prevent; recorded here as such.

**Substantive repairs:** T1's revenue-to-emissions verdict cell now states its decisive call is under the qualitative §3.5 criterion and notes that the single quantified snapshot (≈2.6×, single-source S/U) would score *leaning* under §8.1's numeric 3× threshold — consistent with Terra's calibration-only status (S2); T1 §5 credits B3's correct mechanical call alongside the durability classification (S17); the paper's Z(0)⟺R theorem now carries its N > 0 qualifier with the N = 0 behavior stated (re-review P1-01); README's tamper-evidence sentence now matches the registry's (git history = audit trail; OpenTimestamps = tamper evidence) (P1-02); all three public calculator functions now refuse non-finite inputs, `adoption_pressure()` enforces the cost-denominator restriction, and the gate's extreme-magnitude underflow returns 0.0 instead of an opaque error (P1-03, S16); the suite's precedence bug is fixed, it runs correctly from any working directory, asserts refusal text, and adds four API-guard tests — **22/22 and 6/6 PASS, verified from two working directories** (P1-04, S15, S14).

**Documentation and citation repairs:** paper §5.4's tier-rule pointer (§4.2→§4.1, S3); calculator help's evaluation-time citation (S4); DISCLOSURE's R5-origin wording and its production window extended to June–November 2026 in both disclosures (S5, S8); the admin protocol's Tier-A citation (§8.7→§8.5) and a raw-sheet location statement (S6, S12); §8.7 now carries the §8.13-deadline subjection and the human-rater (Tier A) requirement, in the paper's §6.1 as well (S7, P3-03); §8.13 adds scoring deadlines — Stage 1/Stage 2/F3 complete and publish within 6 months of Phase 1 registration, same provability regime (P3-02); the CROSS-EXAMINATION file's description of the consistency audit corrected to the logged record (4 S1 + 8 S2, Addendum 13) and its change count to six (S13); README's access-dates claim narrowed to what the files deliver (S10); paper §6.4's repository tense corrected to release-forward (S11); the evaluation PDF's banner re-dated (snapshot Oct 6 with updates through Oct 22, S9); the author-read cover carries a historical note (P1-05).

**Declined, with reasons:** a pre-release release-by date (P3-01) — release timing is coupled to the companion book's launch, and before release no public claims exist to hold accountable; the §8.13 regime deliberately binds from release. S18's labeling items are accepted as cosmetic except where repaired above. The referee's verdicts stand as the current external record: internally consistent NO (now repaired), computationally reproducible YES, the re-review's call for revision before release supported — and this addendum is that revision. The freeze moves to the new build hash printed in the release record.

---
## Addendum 18 — November 15, 2026: substance-assessment round; three precision defects fixed; Phase 1 instrument-completion checklist registered

A post-repair substance assessment (second model family, asked "any other mistakes? is this strong or weak?") returned a verdict matching the program's own record — strong research architecture and integrity design, promising framework, underdeveloped measurement, unvalidated theory — and three concrete claims, all verified real against the tree: (1) paper §4.3 said "analogous anchor sets for the other dimensions accompany the open repository" while the rubrics file carries complete 0–4 anchors only for Cᵢ and Fₛ — the sentence now states the true contents and that the complete six-dimension instrument freezes at Phase 1 registration (paper rev 164); (2) §8.1's mercenary concentration threshold omitted the frozen rubric's subsidy qualifier ("single contract or incentive program" vs the rubric's "subsidized contract or pool") — the numeric cell now requires a subsidy- or incentive-bearing venue, so organically concentrated protocols cannot be misread as mercenary; (3) the durable-side revenue criterion was trivially satisfiable at zero emissions and zero revenue — a registered degenerate-case rule now makes the criterion non-evaluable on both sides when both quantities are ≈ 0.

**Instrument hardening adopted from the same assessment:** the rubrics file now states its freeze status unmistakably (pilot-frozen Cᵢ/Fₛ anchors vs the Phase 1 freeze of the complete instrument); an **evidence-allocation rule** is registered (each evidence item scores exactly one dimension per case-segment, assignment and rejected alternative logged — the same fact never scores twice, closing the U-vs-Fₛ double-counting channel); and the U-durability section states plainly what the instrument measures — observable incentive-dependence and persistence of the adoption base, not participants' inner motivations.

**Phase 1 instrument-completion checklist (registered precondition of Phase 1 registration):** complete 0–4 anchors for Δc, N, V, and U magnitude; the six-dimension rater pack extending BR-01; per-case freezing of revenue/emissions accounting conventions, concentration denominators, and clustering tool/version/feasibility rule, recorded in the §8.13 evidence-pack construction logs before any Phase 1 scoring *(pointer corrected Nov 16, 2026 — this list originally cited §8.9, which defines the scoreboard transparency outputs, not these conventions; the checklist is now also registered as binding METHODOLOGY §8.14)*. No discovery-grade scoring occurs on a partial instrument.

**Declined, positions unchanged:** the F2 positive-skill bar (third proposal; F2 is registered as a calibration test — Addendum 16); endogenizing N (A9 is a disclosed limitation, and the assessment's own alternative branch — describe the model narrowly as an adoption-pressure index — is what the paper already does). The assessment's closing principle is adopted into the record: the program is not made harder to falsify in order to be easier to defend. The freeze moves to the new build hash printed in the release record.

---
## Addendum 19 — November 16, 2026: terminal audit processed; four verified errors repaired; limitations and preferences logged under the pre-committed closure rule

The unified terminal audit (all phases in one mandate, hash gate passed on the exact build) returned 4 ERRORs, 8 DISCLOSED LIMITATIONS, and 8 PREFERENCES. Under the closure rule agreed before the run — errors fixed, everything else logged — the four errors were verified against the tree and repaired:

**E-01 (record-keeping).** The MANIFEST and Addendum 17 claimed "22/22" calculator tests; the suite emitted 21 PASS lines. The overcount came from counting the "ALL TESTS PASS" summary line — the same failure class this log records against others (Addendum 17's S1), now recorded against itself. Counts are henceforth taken from PASS-line output only. With the E-02 regression tests added below, the suite is now **24 checks, all passing, from any working directory**, and the release record states that count from measured output.

**E-02 (code).** The calculator violated the paper's common-rescaling invariance for valid finite inputs near float limits (a 1.5×10³⁰⁸ common scale returned nan/inf/1.0; a zero net-benefit bracket with tiny valid V raised a false NaN error because 1/V overflowed before multiplying by zero). Both functions now rescale (Δc, U, Fₛ, Cᵢ[, V]) by their common magnitude when it exceeds 1e150 — exact under the invariance the paper states — and Z is computed as bracket/V, never (1/V)×bracket. Three regression tests pin the auditor's exact counterexamples: R and Z/P invariance at 10³⁰⁸ scale, and the zero-bracket/tiny-V boundary returning Z = 0, P = 0.5.

**E-03 (instrument).** The rubrics' sentence "All four are measurable from Tier 1–2 sources before outcomes resolve" was a false universal — §8.1 itself makes capital elasticity non-evaluable absent an observable cut or registered natural experiment, and T1's own case had no pre-event cut. The sentence now states conditional measurability and names the elasticity exception. The auditor identified this as the strongest false sentence in the package; it is the only one it found.

**E-04 (cross-reference).** Addendum 18's instrument-completion checklist cited "§8.9's transparency outputs" for per-case accounting conventions, denominators, and clustering rules that §8.9 (the scoreboard outputs) does not define. The pointer is corrected in place, and the checklist is relocated into binding methodology as **§8.14**: Phase 1 instrument-completion preconditions — complete six-dimension anchors, the full rater pack, and per-case measurement freezes recorded in the §8.13 evidence-pack logs — with a registration declared without these artifacts invalid under the section's own terms.

**Logged, not acted on (pre-committed rule):** all 8 disclosed limitations — led by D-01 (no pre-release longstop; the expressly chosen, book-coupled policy, declined with reasons at Addendum 17 — the audit's verdict stands: the program is genuinely falsifiable *after activation* and is not compelled to activate) and D-02/D-03 (unfrozen instrument, Terra source blockers — both already registered as Phase 1/release-pass preconditions) — and all 8 preferences, including P-08 (the abstract's "specified in full," which the author may narrow at the release pass to distinguish the completed decision architecture from the pending measurement instrument), the critical-mass derivative wording (correct under d g/d ln N; coordinate to be stated if revised), comparative-literature and construct-validity programs (journal/Phase-1 stage), rater-appointment independence, B6 category taxonomy, and PDF Title metadata.

The audit's five closing judgments are accepted as the external record of this build's predecessor; this addendum is the repair of the three that were repairable (consistency, record accuracy, and the computational boundary), and the honest registration of the two that are status, not defect: the theory is a proposition awaiting its registered program, and the program activates at release. The freeze moves to the new build hash printed in the release record.

---
## Addendum 20 — November 29, 2026: release decoupled and dated; book relation rewritten to the final book; disclosure aligned

**Release date fixed and decoupled.** Public release is fixed for **December 8, 2026**, set independently of the author's book. Addenda 17 and 19 recorded release timing as "coupled to the companion book's launch"; that coupling is withdrawn. The book does not mention this paper, so the coupling had no methodological basis — it was a timing preference — and it left the program with no release longstop (terminal-audit finding D-01, the audit's single Critical item). METHODOLOGY §8.13 now registers the date and a consequence: if release does not occur on it, a dated non-release statement publishes with failure-level prominence. D-01 is thereby resolved rather than declined.

**Book relation rewritten (paper §2.5, reference entry).** The companion book's final text no longer contains the seven markers, their Appendix G, Table G.1, or a precursor rule — all removed before layout. Its site removed every marker page and reading on November 7. Paper §2.5 described the book as committing to "seven falsifiable markers with published failure conditions" and to "dated tests of a diagnosis"; both statements became false when the book changed. The paragraph now characterizes the book from its final text only: "The framework is diagnostic, not predictive" (p. 16), and its single forward commitment, "What the lens commits to is the reading: made before the outcome is known, dated, and published, so that the record can show where it saw clearly and where it did not" (p. 264). It also states that the book does not discuss this paper and that neither work validates the other. The quotations and page numbers were supplied by the author's book records and are being checked against the final print text before release. The reference entry now carries the final subtitle, publisher and ISBN. The paper's §7 sentence aligning its AI disclosure with the book's "Note on Sources" was removed, since that claim was not verified against the final book.

**Disclosure aligned.** Paper §8 and `DISCLOSURE.md` now open with the author's canonical disclosure, word for word, as used on the book's site and SSRN summary: "The author holds bitcoin personally. He has held various digital assets at different times since 2016." The prior wording ("a long-term position in Bitcoin (BTC)") is replaced. The specific statements are unchanged: no analyzed asset held, trading during the early conceptual phase disclosed, and the last trade in January 2026.

**Sweep.** No remaining references in the paper or in live repository files to markers, Appendix G, Table G.1, a precursor rule, the book's site readings as evidence, or the retired subtitle. Historical addenda and filed review reports keep their original wording, as this log is append-only.

---
## Addendum 21 — November 29, 2026: release pass, Terra concentration recomputed from dated figures

The registered V-final requirement asked for Anchor deposits divided by UST supply as of March 31, 2022, recomputed from chain data. That literal block-height query needs a Terra Classic archive node, which this environment cannot reach. What could be done was done, and is recorded without upgrading the criterion's status beyond what it supports.

**Numerator, now in-window.** "Anchor $UST deposits have hit 12 billion from 226k depositors" was published on the cutoff date, from Anchor's public dashboard by way of Terra's founder (U.Today, Mar 31 2022; Blockchain.News, Apr 1 2022). The numerator is therefore no longer only a post-cutoff publication of an in-window fact. **Denominator.** UST market capitalization was $16.3B at end-March 2022 (Glassnode / Terra Analytics, published by ForkLog, Apr 6 2022). **Ratio: 73.6%**, 13.6 points above the §8.1 threshold of 60%. The criterion stays decisive unless deposits were below 9.8B UST. Three other figures are consistent with it: an April estimate of about 72%, the earlier X-status figures of 67–72%, and the chain-log-based finding that Anchor held about 12 billion UST just before the May crash (NBER w31160).

**Status.** The source-status key entry "Anchor ~67–72% concentration — X pending … (→ P)" now reads **M** (multi-source, dated, independent) pending P. T1 keeps its word "conditional" on the registered chain recomputation, because the registered rule names chain data and the rule is not loosened to fit what was reachable. T1 now specifies the query (deposit balance of the Anchor money-market contract and total `uusd` supply in the bank module, at the last block of March 31, 2022 UTC) so that any reader with an archive node can close it. This item was never a U item, so it was never a release blocker. The release proceeds with T1 labelled as before, "PASSED (conditional)", with a materially stronger and fully cited basis.

---
## Addendum 22 — November 29, 2026: release pass, U-status sources pinned

The three items the source-status key held at U, which Addendum 12 made release-pass blockers under R5, are resolved:

- **TFL ~$70M July 2021 injection: U → P.** SEC v. Terraform Labs, Amended Complaint ¶78: "in July 2021, Terraform provided approximately $70 million of UST to the Anchor Protocol yield reserve." The same paragraph records the early-2022 LFG top-up of about $450M. An in-window press account (CoinDesk, Jan 28, 2022) independently records the 70M UST injection.
- **Do Kwon's deposits-up/borrowing-down quote: X/U → S, in-window.** The tweet of Jan 28, 2022 ("Recently as leverage started to wind down from crypto markets, deposits have gone up a lot and borrowing down", tweet 4/) is quoted verbatim in an in-window publication (CoinDesk, Jan 28, 2022). The later Coinmonks citation is kept as secondary.
- **$2.88M/day net-loss figure: S/U → retired as non-load-bearing.** The dead-link snapshot is preserved as reported and labelled not load-bearing. The structural deficit it illustrated now rests on in-window sources: the reserve fell about 1.25M UST/day over four weeks to roughly 35M UST (CoinDesk, Jan 28, 2022, from Terra.Engineer data and the Anchor app), and the founder said in-window that "The yield reserve has been running at a deficit to maintain the deposit yield". T1's numeric note on §8.1's 3× threshold (about 2.6×, scoring *leaning*) still depends on that snapshot. It stays as a calibration-only illustration, consistent with Terra being permanently ineligible to test the numeric thresholds.

No U items remain. The concentration item is M pending P (Addendum 21). The release-pass blockers registered under R5 are closed.

---
## Addendum 23 — November 29, 2026: release pass, R5 re-verification of the paper's current-state figures

Rule R5 requires the paper's current-state figures to be verified against Tier 1–2 sources at release. They sit in the introduction and in §5.4, the layer-2 case; every other case is historical. Each was checked against its cited source today:

- **Base's DeFi TVL rose from $3.1B in January 2025 to a peak above $5.6B, roughly 46.6% of L2 DeFi TVL.** Confirmed verbatim in The Block's 2026 Layer 2 Outlook (Dec 23, 2025): "TVL on Base rose from $3.1B in January to a peak above $5.6B in October", and "Base (46.58%)". Status S, unchanged.
- **Base led the field in 2025 (the introduction's "most used Ethereum layer-2 network").** Confirmed in the same source: "Base emerged as the clear leader across TVL, users, and activity in 2025."
- **Attribution error found and fixed.** The clause "the top three networks consolidated about 90% of L2 transactions" was cited to The Block, which does not contain it. The figure comes from a 21Shares report as reported by CryptoNews: by late 2025 Base, Arbitrum and Optimism "together processed nearly 90% of all L2 transactions". The paper now cites that source (status S, attributed). The adjacent claim that most other rollups saw usage collapse after incentive cycles is confirmed in The Block and now cited to it.
- **Attribution error found and fixed.** The late-September 2024 Base–Arbitrum TVL flip was attributed to "IntoTheBlock data reported by CoinGape". CoinGape (Dec 17, 2024) states the flip, and its IntoTheBlock attribution covers only the start-of-2024 figures. The paper now attributes each figure to its actual source.
- **Terra concentration wording.** Paper §5.2 said "roughly 70% of UST deposits sat in Anchor". The quantity is a share of UST supply. The sentence now reads "over 70% of UST supply sat in Anchor by end-March 2022", consistent with Addendum 21's 73.6%.

Two attribution defects were found and fixed. No figure changed value.

---
## Addendum 24 — November 29, 2026: §2.5 checked against the book's final print text and approved for freeze

The author's book records checked the rewritten §2.5 against the final print text of *The Architecture of Money*. Both quotations are exact and correctly paged: "The framework is diagnostic, not predictive" (p. 16), and the forward-commitment sentence (p. 264). All three descriptive claims about the book were judged fair: the span from Rome's third-century debasement to Bitcoin, stablecoins and CBDCs; the book's constraints; and cultural legibility as a society-level construct ("the collective ability of a society…", p. 25). One optional tightening was adopted so that the paragraph uses the book's own terms: "constraints that limit nominal claim creation" now reads "constraints that limit the expansion of nominal claims" (Ch. 5; p. 46). The reference entry was confirmed. The paragraph is approved to freeze. "Forthcoming" is correct because the paper releases before the book; any revision after the book's publication should replace it with the year.

---
## Addendum 25 — November 29, 2026: release artifacts built, battery frame frozen, abstract wording settled, reviews filed

**Random-sample battery frame (§8.13(b)).** The registered commitment was "~10 protocols drawn blind from a 2019–2021 listing snapshot". It is now fixed:
- **Frame:** the CoinMarketCap historical snapshot of January 3, 2021, ranks 1–200. The names were extracted in page order from two independent fetches of the snapshot (French and Vietnamese editions), which matched name for name and position for position.
- **Exclusions:** five registered categories. E1 stablecoins and asset-backed tokens; E2 wrapped representations; E3 centralized exchange or company platform tokens, except exchange tokens already serving as a public chain's gas token before the snapshot; E4 Bitcoin and Bitcoin-adjacent assets, which extends the registry's existing conflict constraint; E5 cases already narrated in the paper or registered as its counter-case.
- **Uncertain classifications stay eligible**, since exclusion is where frame bias enters. Result: 159 eligible, 41 excluded. `frame.csv` SHA-256 `3f200734…69d4f`.
- **Draw:** `registry/battery/draw.py` is deterministic and independent of the Python version (SHA-256 keys, no language random generator). Its seed is the first Bitcoin block with a timestamp at or after 2026-12-09T00:00:00Z, so the draw is unknowable at freeze.
- **Replacement:** the only rule permits replacement for a demonstrated E1–E5 misclassification, never for data poverty. Under §8.9 PED must call every case, so data-poor cases count against the framework. This closes the frame-construction exploit raised in the terminal audit (D-08) and the re-review (P3-06), so far as a frozen, published, rule-bound frame can.

**Empty-state hashes and deadlines (§8.13(a)).** These are recorded in `registry/RELEASE-ARTIFACTS.md`:
- The forward registry is empty, with manifest hash `e3b0c442…b855`.
- The B6 selection ledger is created empty (`registry/b6-ledger.md`, append-only), hash `754addc1…9c2d`.
- The release-date deadline table puts reader and rater recruitment due **December 8, 2027**. Each event-triggered clock records its start date in the registry when it starts.

**Abstract wording.** "specified in full" now reads "has fully specified failure conditions and decision rules". The earlier wording overstated the state of the measurement instrument, which freezes at Phase 1 registration under §8.14. This was the terminal audit's preference P-08, adopted at the author's discretion.

**Reviews filed.** Every external review from November 7–16 is now in `reviews/` verbatim (R-2026-11-*.md), each headed with the build hash it reviewed and the addendum holding its dispositions. This closes the referee's S19, which found the review archive incomplete. The README's file map now lists them, along with the test suites, the CROSS-EXAMINATION record and the new registry artifacts, which also closes the labeling item in the referee's S18.

---
## Addendum 26 — November 29, 2026: citation metadata corrected before release

`CITATION.cff` declared `version: 2.3-prereg`. The suffix implied a pre-registration that has not happened (§8.14; Phase 1 registration is pending). This is the overclaim already removed from the author's CV line. The repository version is now `1.0.0`, with the paper version stated as v2.3 in the abstract field. The abstract field's "pre-committed validation program" now reads "a fully specified validation program built for public registration", matching the paper's abstract. The author's ORCID iD (0009-0000-6352-2904) is added. `date-released` and the Zenodo DOI are written on release day, once the DOI is reserved.

---
## Addendum 27 — December 2, 2026: release dated by the event, not in advance

Addendum 20 wrote a fixed public release date ("December 8, 2026") into the methodology. Addendum 25 derived calendar dates from it: the battery seed block at 2026-12-09T00:00Z, and reader and rater recruitment due 2027-12-08. The author asked why any release date needs writing in advance. On review, none does:

- **The longstop has no force before release.** The fixed date was added to answer the terminal audit's finding D-01, that nothing compelled release. But a release-by date written inside documents that become public only at release binds nothing before release. Once release occurs, the finding is moot.
- **Each commitment needs a verifiable anchor, not a calendar date.** Every deadline and the draw seed only need an anchor that is fixed, independently timestamped, and unknowable or unmovable by the author once it exists.

All of them are now anchored to **R**, the UTC date on which the v1.0.0 release is published on GitHub and Zenodo, taking the earlier if they differ. Both platforms timestamp R independently, and an OpenTimestamps proof of the released archive corroborates it. Changes:
- METHODOLOGY §8.13's fixed-date paragraph is replaced by the definition of R.
- The battery seed is now the first Bitcoin block at or after 00:00 UTC on R+1 (`SAMPLING-FRAME.md` and `draw.py`).
- The deadline table in `registry/RELEASE-ARTIFACTS.md` is now relative: recruitment is due by R + 12 months.
- The README no longer states a date.

R is appended to the registry, with a timestamp, once the release fixes it. Release metadata (`CITATION.cff`'s `date-released`, the Zenodo publication date and the GitHub tag) records R as a fact on the day. Addenda 20 and 25 stand as the record of the earlier design. The draw script's hash changed with its docstring and is re-recorded in RELEASE-ARTIFACTS. The frame is unchanged.

---
## Addendum 28 — December 3, 2026: final build before release

This is the final pre-release build. Each change below was decided by the author on December 2, 2026, or found in the pre-release audit that night. None touches a rubric, threshold, baseline, failure condition, the battery frame, the draw rule or any deadline. The paper text is the Claude Doc at rev 292.

**Book reference (paper §2.5).** The book publishes in December 2026, but its interior is still being revised, so the page-numbered quotations approved under Addendum 24 (p. 16, p. 264) would not stay accurate. The paragraph is reduced to a disclosure of related work. It says the author has written on related themes for a general audience, the book does not discuss this paper, this paper does not rely on it, and neither validates the other. Its heading is now "The author's related work". The in-text citation reads (Meneses Falconi, 2026), matching the reference entry. The Zenodo relation to the book remains *References*. Addendum 24 stands as the record of the earlier text.

**Disclosure (paper §8, `DISCLOSURE.md`).** The clause on residual dust and NFTs in inactive wallets is removed, because those wallets are empty and no longer accessible (confirmed by the author, December 3, 2026). The disclosure therefore narrows nothing: no residual holding of any kind remains. The sentence now reads: "Bitcoin is his only cryptocurrency holding, and it is not among the assets or protocols analyzed in this work." The author confirmed it true on December 2, 2026. The canonical opening sentence and every specific statement after it are unchanged.

**"Pre-registered" removed where it overclaimed.** Nothing is pre-registered before Phase 1 registration (§8.14). In `analyses/T2`, "Selected as the pre-registered partial-failure case" now reads "Selected as the partial-failure case". In paper §9, "pre-registered weights and cutoffs" now reads "pre-committed weights and cutoffs". METHODOLOGY rule R2, which defines what pre-registration requires, is unchanged.

**Voice.** The paper speaks as "the author" and "this paper" throughout. Its two exceptions now match: §1 "we argue" becomes "this paper argues", and §2.5 "To our knowledge" becomes "To the author's knowledge".

**Dates and status.** The paper byline "Draft v2.3 · November 2026" now reads "Working paper v2.3 · December 2026". The README status line and participation paragraph describe the released state, and the README header lines now break as intended.

**Typos.** A stray space before a period in §6.2 and a missing comma in §6.4.

**BR-01 raw sheet filed.** Run R1's completed scoring sheet and self-report (October 22, 2026) are filed verbatim as `instruments/BR-01/R1-raw-sheet-2026-10-22.md`, as the admin protocol's November 15 note committed. The source is the project conversation record of that date, recovered on December 2 and checked word for word. The grade logged in the admin protocol (PASS, Tier B, pilot) is unchanged; the README file map lists the new file.

**Release metadata.** `CITATION.cff` gains `repository-code`. Its `doi` and `date-released`, the DOI in the README and the DOI in the paper byline are filled on release day, when the DOI is reserved and R is known; no other file changes then. The paper and compilation PDFs now carry title and author metadata.

**Re-verified unchanged:** the `frame.csv` and `draw.py` hashes, both empty-state hashes, and both test suites (24/24 and 6/6).

**Standards pass (December 3, 2026).** The package was checked against external norms: SSRN submission requirements, the AEA disclosure policy, COPE and publisher guidance on AI-use disclosure, the social-science data editors' template README, the Citation File Format 1.2.0 schema and Zenodo's use of it, and Creative Commons marking guidance. The following were applied:
- **Paper title page:** the author's ORCID iD in the byline; the JEL codes (O33, D85, E42, G23, L86, the same as the SSRN submission); a CC BY 4.0 licence notice with its link.
- **Paper tables:** numbered captions (Tables 1–4).
- **Paper wording:** §7 "pending as of this draft" now reads "as of this version".
- **Typesetting:** the publication PDF is typeset in LaTeX (TeX Gyre Pagella with Palatino math, page numbers, running head, clickable links).
- **README:** new sections for requirements and running the checks (Python 3.7+, standard library only, about one second), how to cite, and licences.
- **`CITATION.cff`:** its title now matches the paper; keywords added; a `preferred-citation` for the working paper, so GitHub's citation button cites the paper with its DOI. It validates against schema 1.2.0.
- **`LICENSE`:** links the CC BY 4.0 legal code.

No rubric, threshold, baseline, failure condition, frame, draw rule or deadline changed.

**Author's answers to the standards pass (December 3, 2026).** The three open items are applied in the paper and the repository:
- **AI tool named.** As COPE and publisher policies ask, the tool is now named: "One AI tool, Claude (Anthropic), was used in the program's execution". The scope list of uses is unchanged.
- **Funding, related parties and review rights.** As the AEA disclosure policy requires, the disclosure now states explicitly that the author received no external funding; that no close relative or partner holds an analyzed asset or has a relationship with what is analyzed; and that no party had a right to review the paper before release. The author confirmed all three on December 2, 2026.
- **Contact email.** The author's research address, fmfalconi@protonmail.com, is now on the paper's title page, in the README author line and in `CITATION.cff`. It is a neutral address, so PED's title page carries no link to the book's domain.

**Independent pre-release audit (December 3, 2026).** A fresh reviewer, given only the final files and the author's rules, audited the package. Its verdict was "ready after fixes". It confirmed the tests, the hashes, the draw script, disclosure parity, CITATION.cff validity, the mathematics and cross-file consistency, and found the defects below. All are fixed:
- **Paper §3.5:** "All four are measurable from Tier 1–2 sources before outcomes resolve" repeated the false universal corrected in the rubrics at Addendum 19 (E-03). It now carries the rubrics' corrected wording: capital elasticity is non-evaluable, never decisive, without an observable cut (§8.1).
- **References:** Sockin & Xiong (2023) is now pages 6684–6707, with DOI 10.1287/mnsc.2023.4756. The "fix" recorded in the citation table above reversed a correct range; IDEAS/RePEc lists 6684–6707.
- **Registry clocks:** the battery draw and R are release records, not registry entries. The draw is now filed as `registry/battery/DRAW.md`, outside `registry/entries/`. The F2 clocks in RELEASE-ARTIFACTS now run from the first *forecast* entry in `registry/entries/`, and a note states that release records start no registry clock. This restores the rule of Addendum 8 and `registry/README.md`.
- **"Registered program":** on page 1 of the paper and in the README, "the registered program" now reads "the validation program, to be registered at Phase 1", as Addendum 8 had already required for program-level wording.
- **Paper pointers:**
  - §2.4 now points to the T2 analysis, not to Section 5.
  - The §5.1 Etherscan citation is reworded as a data source.
  - The Section 5 data-source list now prints every URL and adds the 21Shares/CryptoNews and DefiLlama/BscScan/Etherscan series.
  - §6.1 now names the EOS (T4) and scoreboard (T3) analyses it refers to.
- **Bitcoin exclusion:** paper §6.1 states that Bitcoin and Bitcoin-adjacent assets are excluded from the battery frame (rule E4). §6.2 and `DISCLOSURE.md` now say forward predictions *exclude* Bitcoin and Bitcoin-adjacent assets, instead of "avoid Bitcoin-adjacent claims".
- **§3.4 wording on N_crit:** the network gate's half-realization point is where realized benefit rises fastest with *proportional (logarithmic)* network growth. The earlier "with network growth" is false for γ ≠ 1.
- **Typesetting:** the amortization flow in §3.7 is typeset as mathematics.
- **Small edits:** BSC spelled out; "about 47%"; access and re-verification dates for The Block.
- **Methodology pointers:**
  - METHODOLOGY §8.6 now says the OpenTimestamps proof covers the released archive (and the paper PDF), matching §8.13 and the release steps.
  - In the rubrics freeze note, the pointer now reads §8.14 and "named below".
- **Draw seed made unambiguous:** SAMPLING-FRAME.md now fixes the block (lowest height in the best chain at or after 00:00 UTC on R+1, after 6 confirmations) and the hash form (standard big-endian display hex, lower-case). `draw.py` and `frame.csv` are unchanged.
- **Borderline frame classifications documented:** BNB, and the E3 calls for BitTorrent, Chiliz, Pundi X, Revain, Power Ledger, Swipe, Utrust, Uquid Coin and Travala.com. The rationale is written down; no classification and no hash changed.
- **Platform safety:** new `.gitattributes` (byte-exact `frame.csv` and `.py` on every platform, so `draw.py`'s hash check cannot fail on a Windows checkout) and `.gitignore` (`__pycache__`). RELEASE-ARTIFACTS states that the empty-manifest hash excludes `.gitkeep`.
- **Book references superseded:** historical references to the book's markers, expectations or "companion" status (Addenda 9, 17, 19, 20, 24) are superseded. The book is cited in the paper solely as related work.

**Final comprehensive audit (December 3, 2026).** At the author's request, two further fresh reviewers audited the package. One read the whole paper for logic, mathematics, ethics and copy. The other checked all 44 references against publisher, RePEc and arXiv records, the paper's real-world figures against their sources, and the wording about named companies. The repository and release mechanics were re-verified at the same time: tests, hashes, the draw script, every frame row and every file reference. Applied:
- **Method claim (abstract, §5):** the four cases are now described as assessed *directionally* from sourced evidence. Anchored 0–4 scales exist so far only for Cᵢ and Fₛ, so "assessed on anchored ordinal scales" overstated what §5 does. Anchored scoring is reserved for the blinded Phase 1.
- **Attribution of the Solana counter-case (§6.1):** it now reads "arising from the program's review process (repository report IR-01)", not "independent review". The §7 AI-use statement keeps its registered scope list (literature search, data gathering, drafting to the author's direction, computational checks, adversarial stress-testing); the review reports themselves are filed verbatim in `reviews/` with their provenance.
- **Disfavored configuration (i), §3.8:** this now uses the registered threshold, Z ≤ −ln 4 (P ≤ 0.2), with the launch-time condition R ≤ 1 − V·ln 4/(Fₛ + Cᵢ/τ). The earlier "Z < 0 / R < 1" did not match METHODOLOGY §8.2's P ≤ 0.2.
- **Paper consistency:**
  - "registered" is defined on page 1 (recorded in the public repository methodology; not third-party pre-registration).
  - "two phases", not three.
  - Tipping and lock-in wording made consistent with assumption A9.
  - No overclaim about specification tests (§3.7).
  - The non-existent "ex-ante subsidy measurement" is removed from §3.8.
  - V is no longer used directionally in §5.1 (A11).
  - §5.1's Solana reading is reconciled with the counter-case's blinding.
  - Terra is no longer called a registered test.
  - Cross-references in §2.2, §3.2 and §3.8 corrected.
  - "hardest case", not "hardest test".
  - F1 says "strictly outperform each" and F2 matches METHODOLOGY (Brier skill, unresolved entries).
  - The §6.2 trigger and clock now read "Following Phase 1 registration" and "first forecast entry".
  - §8 states the Bitcoin exclusion it is cited for, and the dates of trading and of the analyses are disambiguated.
  - P(t) is named once; the ideology evidence is assigned once (§5.1).
  - "the leading share of smart-contract DeFi value" (§1).
  - "ten protocols (with a fixed reserve sequence)".
  - Tables 1–4 are cited in the text.
- **Facts corrected to their sources:**
  - §1 failure census: CoinGecko, 53.2% of coins and tokens listed on GeckoTerminal from mid-2021 to end-2025 had failed.
  - Base described as "then without a token".
  - 2021 fee levels at peaks.
  - Ethereum's DeFi share: a low of about 55% in early 2022, then a partial recovery.
  - Anchor's yield was funded largely from reserve top-ups and subsidies.
  - V2 launch convention given in the past tense.
  - "$2.9B in TVL".
  - Base's October 2025 peak, and The Block's 46.6% share.
  - "newer" rollups; "are becoming the primary drivers".
  - Arbitrum's position stated as The Block reports it.
- **References:**
  - Daian et al. and Werner et al. formatted as proceedings (Werner with DOI).
  - Liu, Makarov & Schoar now cites the published version: *Journal of Financial Economics* 184, 104359 (2026), with the NBER working paper noted.
  - Zhao et al.: pages and handle.
  - Abadi & Brunnermeier: NBER DOI and the initial "M. K.".
  - Xu et al.: stray period removed.
  - URLs for Buterin, Nakamoto and Monegro; DOIs for the three arXiv papers.
  - Access dates on every data source.
- **Repository:**
  - METHODOLOGY's rule R2 is relabelled "Pre-commitment", matching its content.
  - METHODOLOGY's F2 clock runs from the "first forecast entry".
  - The deadline publication is described as a "dated release record".
  - `DISCLOSURE.md` has the same date wording as §8.
  - T4's wording about Block.one's investment programme and EOS's reputation is attributed and softened.
  - SAMPLING-FRAME records why Litecoin, Dogecoin, Ren and xDai (STAKE) stay eligible.
- **PDF:** the document language is set, and the title page carries no running head.

**Author's final trims (December 3, 2026).** Approved by the author; wording only, no change of content:
- §5.1: the parenthetical "(the ideological evidence is assigned once: …)" is removed. The assignment it described now stands in the text itself: anti-venture framing under challenger Fₛ, and U credited with "deep community attachment" (formerly "deep ideological and community attachment"), so the ideology evidence is counted once.
- §5.1: the doubled phrase "during 2021 congestion, at 2021 congestion peaks" now reads "at 2021 congestion peaks".
- §6.1: the parenthetical on Solana is shortened to "which covers Solana's 2020–21 rise rather than the 2021–22 outages noted in Section 5.1". The raters' blinding to Section 5 is stated in the next sentence.

**Second independent pre-release audit (December 3, 2026).** A further fresh reviewer audited an earlier build (paper and repository compilation PDFs, and the Release-Day Kit). It confirmed the mathematics, the claims discipline, the bias and limitations statements, the disclosure and AI-use statements, the presentation of the PDF, and more than ten factual claims and fifteen references against their sources. Its findings were checked against the current files. Applied:
- **Book wording (this addendum):** "The book makes no forecasts concerning PED, and neither work depends on the other" now reads "The book is cited in the paper solely as related work."
- **Paper §1, scale of launches:** "tens of thousands of cryptocurrency protocols have launched" now reads "thousands of cryptocurrency protocols and millions of tokens have launched". The millions of tokens are those of the cited CoinGecko census, which is now also listed with its URL under the paper's data sources (retitled "Data sources cited in Sections 1 and 5").
- **Paper §1, Ethereum:** the share-and-fees sentence now points to its evidence in Section 5.1, and its period is "2021–2022", the period that section documents. "(Buterin, 2014)" identifies Ethereum; it was never the source of the figures.
- **Paper §1, Base:** "with no claimed technical edge over its rivals … to become the most used Ethereum layer-2 network" now reads "built on Optimism's own OP Stack … to lead Ethereum layer-2 networks across value locked, users, and activity (Section 5.4)". The measures are those of The Block's 2026 Layer 2 Outlook cited there; the uncited evaluative phrase is replaced by a fact.
- **Reference, Zhao et al.:** the cited HICSS-57 (2024) paper is correct and is the version whose short post-attack window and outcome variable the paper describes. Its extended journal version is now noted in the same entry: *Journal of Operations Management*, 71(7), 1036–1067 (2025), doi 10.1002/joom.1343. The in-text year stays 2024, because the paper's description of the design was verified against the conference version. A stray italic parenthesis in the entry is fixed.
- **METHODOLOGY §8.13, release date R:** the publication dates on GitHub and Zenodo establish R. The OpenTimestamps proof now has its exact role: it shows that the archive existed unchanged no later than the attesting Bitcoin block, not when it was published.
- **Release-Day Kit:**
  - the R-date rule now follows the definition of R (the earlier of the two publication dates);
  - a rebuild requires new timestamp proofs;
  - SSRN's AI-disclosure requirement is noted (the statement is in the paper, §7 and §8), and SSRN posting is not assumed;
  - Step 7 says that release records are filed outside `registry/entries/` and start no registry clock.

**Not applied, with reasons.**
- The audit's proposed deletion of the §1 failure census and of the Ethereum sentence. Both claims are sourced in the current text, so they are corrected rather than removed.
- A new Binance Research reference for Base. The Block, already cited for §5.4, supports the corrected wording.
- Re-citing Zhao et al. as 2025. This would attach the paper's description of the design to a version whose design was not checked.
- The audit's statement that SSRN lists "frameworks" as out of scope. This could not be found in SSRN's published guidance.

**Reproducibility.** The audit could not run the code, because it received the compilation PDF rather than the zip. The same checks were run independently on December 2, 2026, by the author in Google Colab on the pre-DOI zip: both test suites passed, the frame hash matched, the draw ran, and a modified `frame.csv` was refused (exit code 2). Nine symbolic proofs of the model's stated properties also passed.

**Disclosure completed to the AEA categories (December 3, 2026).** The second audit noted that the AEA disclosure policy also names significant financial or in-kind support from interested parties within the past three years, and officer, director or board positions with relevant organizations. The author confirmed on December 3, 2026 that neither applies. Paper §8, `DISCLOSURE.md` and the SSRN pack now add, word for word: "In the past three years the author has received no significant financial or in-kind support from any party with a financial, ideological, or political stake in this work, and holds no paid or unpaid officer, director, or board position with any relevant organization."

**Third and fourth independent pre-release audits (December 3, 2026).** Two further fresh reviewers audited the final pre-DOI archive. Both ran the code and confirmed both test suites (24 and 6), the three release-artifact hashes, the draw script and its refusal of a modified frame, the frame counts (200 rows; 159 eligible; 41 excluded under E1–E5), the 23 review files, the deadlines, the disclosure parity including the interested-party and board-position statement, the AI statement, the mathematics, and more than ten factual claims and fifteen references. One returned "ready after fixes" with a single finding; the other returned "not ready" on one release-procedure finding. Applied:
- **Paper §6.3, F2:** "are show negative Brier skill" now reads "show negative Brier skill" (found by both).
- **Release procedure (Kit, Step 2):** the final paper PDF's SHA-256 and the final release hash are recorded in a new release addendum (Addendum 29), not inserted into this one. The "Claude Doc at rev N" pointer above therefore stays as the record of the final pre-DOI text.
- **Paper §5.1, fees:** the Etherscan archives support the Ethereum side only. The cross-chain side now has its own source, a contemporaneous BSC fee figure: "about $0.10 for a simple token transfer on BSC" (ForkLog, March 16, 2021, from BscScan gas data; Tier 3). The uncited finality comparison is removed.
- **Paper §5.1, the outage and speculative demand:**
  - The unsourced "repeated … outages … speculative demand, which peaked after the longest outage" now cites the Solana Foundation's report of the 17-hour halt of September 14, 2021.
  - It also cites SOL's then-record price of $250 on November 5, 2021, seven weeks later (ForkLog, November 5, 2021).
  - All three sources are added to the paper's data-source list.
- **Paper §5.2, Terra concentration:** the wording no longer reads as a completed on-chain calculation. It now gives "about 73.6% from published end-March figures, with UST market capitalization as the supply proxy", and states that the direct on-chain recomputation is outstanding in T1, as T1 and Addendum 21 already record.
- **`CITATION.cff` licences:** in CFF 1.2.0, a list of licences means *either* licence. The repository's `license` is now MIT (the software). The paper, its `preferred-citation`, now carries its own CC-BY-4.0, and the message states the split. The file validates against schema 1.2.0, tested with a sample DOI and date filled in.
- **Kit:**
  - **SSRN scope:** SSRN's submission guidelines (Elsevier support, "get started" page, updated November 12, 2026) do list "Frameworks" among content types typically outside its scope, and state that rejection decisions are final. The Kit now says so and treats SSRN as a separate submission that may not post.
  - **SSRN AI statement:** the AI-disclosure statement now goes with the abstract in the form, as those guidelines require, as well as in the PDF.
  - **About box:** the Website field uses the declared XXXXXXX placeholder.
- **Correction to the second audit's record above:** it says the "frameworks" statement "could not be found in SSRN's published guidance". That check was made on a different SSRN page. The statement is in SSRN's current guidelines, and the second auditor was right.

**Not applied, with reasons.** The proposed Xu et al. detail "Article 238, 1–50" could not be confirmed against an ACM or Crossref record from here (the October 30 check above also left the page range unconfirmed). The reference keeps its verified DOI, which identifies the article.


---
## Addendum 29 — December 4, 2026: public release (R = 2026-12-03) and the battery draw

**Release.** PED v1.0.0 was published on December 3, 2026. The GitHub release v1.0.0 (tag at commit 2bb8374) and the Zenodo record (DOI 10.5281/zenodo.24798915; concept DOI 10.5281/zenodo.24798914) both went public that day, so **R = 2026-12-03**. The release-day facts are recorded here, as the release procedure requires. Addendum 28 and all earlier text are unchanged; its "Claude Doc at rev 292" pointer stays as the record of the final pre-DOI text.

**Final release files**, identical on GitHub and Zenodo (verified against the build: GitHub's displayed SHA-256 values and Zenodo's MD5 values both match):
- `ped-repo-v1.0.0.zip`: SHA-256 `da146215d29acc23c24eec327cdb40e18c0b6d911b90440ccd945c73ba84a871`, 51 files.
- `PED_Main_Paper_v2.3.pdf`: SHA-256 `a452879592738798b45f35a6b9df205241dc6e243d42067aac6d7a1a6f034c11`, 23 pages.

**The release build.** It filled only the DOI and date slots: `CITATION.cff` (`doi`, `date-released: 2026-12-03`), the README and the paper byline. In the paper's source (the Claude Doc, rev 293), the byline phrase "Independent release — repository and archival DOI at publication" now reads "DOI: 10.5281/zenodo.24798915 · Repository: github.com/fmfalconi/protocol-evolution-dynamics". No other text changed. Before publication:
- both test suites passed (24 and 6);
- the frame and draw hashes were unchanged;
- `CITATION.cff` validated against CFF 1.2.0.

**OpenTimestamps.** Proofs for the zip and the paper PDF were created on December 3, checked to contain the files' SHA-256 values, and attached to the GitHub release. The Bitcoin-confirmed proofs are added to the repository when available.

**Release-day corrections and settings:**
- **GitHub About box.** Before the repository was made public, its description was found to read "pre-registered validation program". That is the claim this program does not make before Phase 1. It was replaced with: "a six-dimensional framework for cryptocurrency protocol adoption, with its validation program and reproducibility repository".
- **GitHub release immutability** was enabled after publication.
- **`registry/entries/.gitkeep`.** GitHub's web upload skips empty files, so it was added in a second commit.
- **Zenodo.** A keyword typo ("netowrk effects") was corrected before publication. The book's ISBN is displayed by Zenodo as `979-8--98261190-1`; that is Zenodo's own hyphenation of a 979-8 ISBN, and the identifier is 9798982611901.
- **SSRN submission:** deferred (Addendum 28).

**Deadlines.** The computed dates are published in `registry/RELEASE-RECORD.md`, as §8.13's provability rule requires. Reader and rater recruitment is due **2027-12-03**.

**The battery draw (R+1).**
- **Seed block:** under `registry/battery/SAMPLING-FRAME.md`, it is Bitcoin block **978677**, hash `000000000000000000016d2779c608b2f8645cb13edf85db662850f6f685f26e`, timestamp 2026-12-04 00:00:44 UTC. Blocks 978662–978676 are all timestamped before midnight, and the block had well over 6 confirmations when read.
- **The draw:** `draw.py` was run from the released archive after verifying the frozen frame hash. The battery, the full reserve sequence and the rule check are published verbatim in `registry/battery/DRAW.md`, a release record outside `registry/entries/` that starts no registry clock.
- **Order of events:** the seed was confirmed under the rule before the result was shown to the author.
