# PED Rubrics and Anchors (frozen)

Anchored 0–4 ordinal scales for dimensions lacking natural cardinal units, plus segment definitions and the U-durability operationalization. **Ordinal scores feed directional analysis only** — see the Ordinal Rule in the repository README. Anchors for Cᵢ and Fₛ below are the ones under which blind-rater run BR-01/R1 was conducted (Oct 2026); changing them starts a new registration.

**Freeze status (clarified Nov 15, 2026):** "frozen" in this file's title means the Cᵢ/Fₛ anchors named below — the BR-01 pilot instrument. The complete six-dimension instrument — full 0–4 anchors for Δc, N, V, and U magnitude, plus the six-dimension rater pack — is completed and frozen at Phase 1 registration (METHODOLOGY §8.14), and that completion is a registered precondition of Phase 1: no discovery-grade scoring occurs on a partial instrument.

---

## Segment definitions (score each segment separately)

- **Retail / passive participant:** individual, modest position or usage size, semi-passive engagement, pays full transaction costs out of pocket, no custom tooling.
- **Professional / active participant:** firm or sophisticated individual, large positions or heavy usage, active strategies, builds or buys tooling; transaction costs small relative to size.
- **Builder / developer:** chooses stacks and deploys; faces toolchain, audit, integration, and resource costs; their adoption drives ecosystem N.

## Implementation barrier Cᵢ (one-time cost of adopting)

- **0** — Near-free: no new concepts, negligible transaction costs, workflows carry over.
- **1** — Minor friction: small learning step or modest one-time costs; workflows mostly carry over.
- **2** — Meaningful friction: a genuinely new mental model OR material one-time costs, manageable for a motivated adopter.
- **3** — High friction: new mental model AND material migration/setup costs AND loss of existing workflow compatibility; demands sustained effort or tooling the adopter must source.
- **4** — Prohibitive: requires capabilities or costs this segment does not have.

## Resistance structure Fₛ (ongoing opposition after one-time costs)

- **0** — No meaningful ongoing resistance; incumbents indifferent.
- **1** — Scattered skepticism or minor ongoing inconvenience; no durable deterrent.
- **2** — Meaningful ongoing resistance in this segment: a real new risk to bear, or an ongoing attention demand that conflicts with how the segment operates.
- **3** — Strong, durable resistance: the ongoing demands or risks run against the segment's core reason for participating; adoption requires the segment to change what kind of participant it is.
- **4** — Prohibitive: demands or risks the segment, as defined, cannot rationally accept.

## Δc, N, V, U — scoring practice

- **Δc (efficiency gradient):** measured in natural units wherever possible (fees per equivalent operation, finality time, throughput under load, capital efficiency). Two disciplines: *claimed ≠ delivered* (benchmarks don't count; sustained real-network performance does, and outages are negative efficiency), and *trilemma pricing* (gains bought with decentralization/security trade-offs are discounted). Ordinal only when natural units are unavailable: 0 = no advantage → 4 = order-of-magnitude, delivered, trade-off-free advantage (rare).
- **N (network position):** quality-filtered adoption measures (rule R4) relative to a category-specific critical-mass judgment N_crit; reported as a ratio band (≪1, <1, ≈1, >1), never a precise ratio unless Tier 1 data supports it.
- **V (environmental uncertainty):** 0 = stable regime → 4 = acute regulatory/market/contagion crisis. Discrete shocks noted explicitly; the continuous treatment is a stated model limitation.
- **U (motivation structure):** magnitude scored 0–4 from Tier 1–3 evidence, **always jointly with the durability classification below.** A magnitude score without a durability classification is incomplete.

## U-durability operationalization (ex ante, falsifiable — the framework's core instrument)

*What this instrument measures (stated Nov 15, 2026): observable incentive-dependence and persistence of the adoption base — the operational face of durability — not participants' inner motivations. Claims about U-durability are claims about what the adoption base does under incentive change, not about why individuals act.*

| Observable | Mercenary signature | Durable signature |
|---|---|---|
| Revenue-to-emissions ratio | Incentive payouts exceed organic protocol revenue by multiples; yield funded from treasury or seigniorage | Organic fee revenue covers or approaches incentive outflows |
| Adoption concentration | Usage concentrated in one subsidized contract or pool | Activity distributed across unsubsidized applications |
| Capital elasticity to yield | Liquidity exits sharply on marginal reductions in APR or emissions | Liquidity and developer activity persist through incentive compression |
| Tenure distribution (quality-filtered, R4) | Short-tenure wallets extracting and exiting | Long-tenure holders; unincentivized contract deployment |

Each criterion is measurable from Tier 1–2 sources, before outcomes resolve, when its observable exists in the window; capital elasticity requires an observable incentive cut or a registered natural experiment, and absent one is non-evaluable — never decisive — per METHODOLOGY §8.1 (corrected Nov 16, 2026 from a false universal formulation). Classification requires at least two decisive criteria; mixed evidence is reported as mixed, with the lean stated.

## Evidence allocation (anti-double-counting rule, registered Nov 15, 2026)

Each evidence item is assigned to exactly **one** dimension per case-segment, with the assignment and a one-line reason logged in the analysis. Where an item could support more than one dimension — canonically, incumbent-side ideological commitment read as U for the incumbent or as Fₛ against the challenger — the analyst assigns it once and records the rejected alternative. The same underlying fact never scores twice.

## Directional verdict vocabulary

Per segment: **MIGRATE** (segment predominantly moves within its planning horizon) · **SPLIT** (meaningful adoption and retention coexist durably) · **RETAIN** (segment predominantly stays). System-level verdicts aggregate segment verdicts and state which segments carry the outcome.
