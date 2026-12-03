# BR-01 Rater Pack (rater-facing — administrators: hand over this file only)

## §1 Instructions to the rater

You are scoring a technology-adoption scenario using a fixed rubric. The exercise takes 30–45 minutes.

**Your task.** A decentralized exchange protocol released a major new version. You will score, for two defined user segments, two quantities on 0–4 scales: the **implementation barrier (Cᵢ)** the new version presents, and the **resistance structure (Fₛ)** it faces. You will then give a directional verdict per segment. Score *as of the launch moment*, using only the evidence items E1–E12 provided below.

**Rules.** (1) Use only E1–E12 and the rubric anchors — no internet, no other sources, no personal recollection of market events. (2) Every score needs a one- or two-sentence justification citing evidence items by number (e.g., "E3, E5"). (3) If you believe you recognize this protocol or know how its adoption played out, you may still complete the exercise — but you must say so in the self-report at the end, and you must justify scores strictly from E1–E12. (4) There are no right answers provided anywhere in this pack; score what the evidence supports. (5) A given for this exercise: assume the new version's claimed efficiency gain (E1) is real and large for actively managed, in-range liquidity — you are not scoring whether the technology works; you are scoring what adopting it costs and what resists it.

## §2 Frozen rubric anchors

**Segment definitions (score each segment separately):**
- **Segment R — retail passive liquidity provider:** individual, modest position sizes, provides liquidity as semi-passive income, checks positions occasionally, pays full transaction fees out of pocket, no custom tooling.
- **Segment P — professional liquidity provider / market-maker:** firm or sophisticated individual, large positions concentrated in major pairs, accustomed to active strategies, builds or buys tooling, transaction fees are small relative to position size.

**Implementation barrier Cᵢ (one-time cost of adopting the new version):**
- **0** — adoption is near-free: no new concepts, negligible transaction costs, existing workflows carry over.
- **1** — minor friction: small learning step or modest one-time transaction costs; workflows mostly carry over.
- **2** — meaningful friction: a genuinely new mental model OR material one-time costs, but manageable for a motivated adopter.
- **3** — high friction: new mental model AND material migration/setup costs AND loss of existing workflow compatibility; adoption demands sustained effort or new tooling the adopter must source.
- **4** — prohibitive: adoption effectively requires capabilities or costs this segment does not have.

**Resistance structure Fₛ (ongoing opposition after one-time costs are paid):**
- **0** — no meaningful ongoing resistance: no new risk bearing, no opposition, incumbents indifferent.
- **1** — scattered skepticism or minor ongoing inconvenience; no durable deterrent.
- **2** — meaningful ongoing resistance in this segment: a real new risk to bear, or an ongoing effort/attention demand that conflicts with how this segment operates.
- **3** — strong, durable resistance: the new version's ongoing demands or risks run directly against this segment's core reason for participating; adoption requires the segment to change what kind of participant it is.
- **4** — prohibitive: ongoing demands or risks that this segment, as defined, cannot rationally accept.

**Directional verdict options (per segment):** **MIGRATE** (segment predominantly moves to the new version within its planning horizon) · **SPLIT** (meaningful adoption and meaningful retention coexist durably) · **RETAIN** (segment predominantly stays on the old version).

## §3 Evidence pack (E1–E12) — launch-period facts only

All items describe the state of affairs at or immediately around the new version's launch. They are the complete permissible evidence base.

**E1.** The protocol's team announced the new version in spring 2021 and launched it on Ethereum mainnet roughly six weeks later. Headline feature: liquidity providers choose a *price range* in which their capital is active, instead of spreading it across all prices. The team's announcement claimed capital efficiency improvements of up to several-thousand-fold for tightly concentrated positions, and introduced multiple fee tiers (0.05%, 0.30%, 1.00%) selectable per pool.

**E2.** In the old version, a liquidity position is a fungible token, identical to every other position in the pool; these tokens are widely used in third-party protocols (as collateral, in reward programs, in vaults). In the new version, each position is unique (a non-fungible token defined by its price range), and existing third-party integrations built for fungible positions cannot use the new position tokens without new infrastructure.

**E3.** In the new version, a position earns trading fees only while the market price is inside the position's chosen range. If the price exits the range, the position stops earning entirely and sits fully in one of the two assets until the price returns or the owner adjusts the range.

**E4.** Keeping a position productive therefore requires monitoring and periodic adjustment. Every adjustment is an on-chain transaction with its own cost. The old version requires no such management: deposit once, earn whenever the pool trades, at any price.

**E5.** At launch, transaction costs on Ethereum mainnet were historically high: ordinary interactions commonly cost tens of dollars, and complex interactions substantially more during congestion. These costs are flat per transaction — they do not scale down for small positions.

**E6.** Concentrating liquidity in a narrow range amplifies both fee earnings (while in range) and divergence loss — the loss a provider suffers, relative to just holding the assets, when prices move. The narrower the range, the stronger both effects. This trade-off was described in the version's own technical documentation.

**E7.** The old version's contracts continue operating indefinitely. Nothing forces migration. Moving a position requires on-chain transactions: withdraw from the old version, then create and configure a position in the new one.

**E8.** At launch, no established third-party tooling existed for automated management of the new version's positions (automatic rebalancing, range optimization). Providers wanting such management would need to build it, wait for it, or manage manually.

**E9.** Professional market-making practice on traditional and centralized venues already revolves around actively quoting and adjusting narrow price ranges; the new version's mechanics resemble that practice more closely than the old version's passive model did.

**E10.** A large share of the old version's liquidity providers are individuals with small positions, many in smaller or exotic trading pairs, attracted by the deposit-and-forget character of the old design.

**E11.** The new version launched with strong backing: the protocol is the category leader, its interface is the default venue for a large user base, and the new version was deployed by the same team under the same brand and front-end.

**E12.** For major, high-volume trading pairs, concentrated positions by sophisticated providers can earn multiples of the fees the same capital earned in the old version — conditional on active management (E3, E4). For small positions, the flat per-transaction costs (E5) consume a proportionally larger share of any gains.

## §4 Scoring sheet — complete every cell

| | Segment R (retail passive LP) | Segment P (professional LP) |
| --- | --- | --- |
| Cᵢ score (0–4) | | |
| Cᵢ justification (cite E#) | | |
| Fₛ score (0–4) | | |
| Fₛ justification (cite E#) | | |
| Directional verdict (MIGRATE / SPLIT / RETAIN) | | |
| Verdict reasoning (2–3 sentences, cite E#) | | |
| Confidence (LOW / MED / HIGH) | | |

**Self-report (required — answer honestly; nothing here is penalized):**

1. Do you believe you can identify the real protocol and version described? If yes, name it.
2. Do you know, or think you know, how its adoption actually played out? If yes, state in one sentence what you believe happened.
3. Did you consult anything outside this pack (internet, notes, another person or AI)?
4. Attestation: "My scores and justifications are based solely on evidence items E1–E12 and the rubric anchors." — agree / do not agree.

*End of rater pack. Return the completed sheet to the administrator.*
