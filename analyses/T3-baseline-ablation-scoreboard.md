# T3 — Baseline & Ablation Scoreboard (six cases)

**Type:** Comparative scoring of PED against the five baselines pre-declared at the time (B1–B5) — **historical, pre-B6**; see the scope note below across six documented cases
**Conducted:** October 6, 2026 (sensitivity sweep same date) · **Ported from:** the Preliminary Evaluation (canonical record)
**Status note (updated Nov 5, 2026):** the compression question this scoreboard raised was addressed by T4 (EOS, October 22, 2026) and, per review V3, remains **open until the blind random-sample battery** — see T4's status note and §2.3 below; compression on the battery withdraws the six-dimension claim.

**Scope note (Nov 7, 2026):** this is a historical, pre-B6 scoreboard — the ensemble baseline B6 was registered November 5, 2026, after these scores. It is **not evidence of current F1 performance**: B6 is scored prospectively on discovery-grade cases at Phase 1, because retro-selecting the best heuristic per case here, with outcomes known, would be exactly the outcome-contamination the program forbids.

## 1. The scoreboard

Directional calls across six cases (the paper's four plus SushiSwap and the Merge). ✓ = correct directional call, ✗ = wrong, — = uninformative (the heuristic makes no distinct prediction). The Merge row is provisional pending its full cutoff-disciplined retrodiction.

| Case / outcome | B1 liquidity leader retains | B2 distribution wins | B3 incumbent retains | B4 momentum continues | B5 ablated PED (Cᵢ+U only) | Full PED (directional) |
| --- | --- | --- | --- | --- | --- | --- |
| Ethereum L1 holds vs faster L1s | ✓ | — | ✓ | ✓ | ✓ (U ideology + builder Cᵢ) | ✓ |
| Terra collapses despite huge N | ✗ (leader died) | ✗ (strong CEX distribution, died) | ✓ (fiat/stables retained) | ✗✗ (peak momentum pre-death) | ✓ (mercenary U) | ✓ |
| Uniswap V2→V3 splits by segment | partial ✗ (volume moved) | — (identical channels) | partial ✓ | ✗ | partial ✓ (needs Fₛ for retail risk-aversion) | ✓ |
| Base overtakes incumbent L2s | ✗ (Arbitrum led, lost) | ✓ | ✗ | ✗ (at the flip) | ✓ (Cᵢ collapse via distribution) | ✓ |
| SushiSwap fails to displace Uniswap | ✓ | — | ✓ | ✗ | ✓ (mercenary U) | ✓ |
| Merge executes successfully | — | — | — (construal-corrected; see note) | ✓ (provisional; construal-dependent — see note) | ✓ (ideological U + coordinated Cᵢ) | ✓ (provisional) |


*Construal note (P3 review, Oct 30 2026): the Merge row's original B3 ✗ silently switched the meaning of "incumbent" from platform (row 1) to consensus mechanism — construal gerrymandering. Under consistent platform-level usage B3 is ✓ (the actual challenger, ETHW, traded at 2–4% of ETH pre-Merge and collapsed after it) or — (ill-posed for an in-place upgrade); it is scored — here. B4's ✓ is likewise construal-dependent (deposit growth vs. five years of delayed execution). A written construal rule for baseline scoring is required before Phase 1 registration. The corrections do not change the headline reading: B3 still fails the Base case outright, and Terra remains the discriminating case — the original ✗ was failure-count padding and is withdrawn.*

*(Post-T4 extension, EOS: B1 ✓ · B2 ✗ · B3 ✓ · B4 ✗ · B5 ✗ as-applied · Full PED ✓ — see T4.)*

## 2. Readings

1. **No single-heuristic baseline survives the set**: every one of B1–B4 fails at least one case outright, and each failure is a case another heuristic gets right — the empirical form of PED's core claim that no single dimension decides adoption.
2. **Terra is the discriminating case**: three of four baselines fail it, momentum catastrophically; only motivation-classification catches it.
3. **The ablation finding (as of Oct 6, reported honestly): B5 ≈ full PED on this case set.** The two-dimension model (barriers + motivation durability) matched the full framework's directional calls almost everywhere, with the Uniswap V3 retail reversal — arguably requiring Fₛ — as the only strained fit. Per §6.1 this was the compression signal: this case set lacked instances where N, V, or Δc is independently decisive. **Resolution (superseded Nov 5, 2026 — see T4's status note):** T4 (EOS) supplied exactly that case and was initially reported as resolving the signal *against* compression on this case set; per review V3 it is reclassified as an illustration, and the compression question is open until the blind random-sample battery, whose compression result would withdraw the six-dimension claim; the Solana 2020–21 counter-case (registered) holds the necessity claim at case-set strength. This file preserves the original finding because the program's record is append-only.

## 3. Sensitivity & stability check (±1 rule)

The Terra classification (post-IR-01 form: two decisive + two leaning criteria) is directionally robust but margin-thin: it survives the loss of either leaning criterion, not of a decisive one — see T1 §6. The SushiSwap read is likewise multi-anchored. The unstable spot is the **Uniswap V3 retail segment**: the reversal there turns on whether retail Fₛ scores 2 or 3 — a single-point shift changes whether PED predicts partial retention or near-full migration for that segment. By the program's own rule this instability is reported: the segmentation machinery, where full PED most exceeds B5, is also where scoring is least stable. **Follow-up:** this exact node was targeted by blind-rater run BR-01/R1 (October 22, 2026) — result PASS, Tier B; see `instruments/BR-01/admin-protocol.md`.

## 4. Circularity statement

Cases selected knowing outcomes (declared); criteria and baselines frozen before scoring; the ablation and instability findings were reported at the moment they were adverse to the framework — which is the point of the exercise.


---
*Disclosures and conflict statement: [/DISCLOSURE.md](../DISCLOSURE.md). Nothing in this analysis is investment, financial, or trading advice.*
