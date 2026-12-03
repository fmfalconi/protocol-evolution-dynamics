# T2 — SushiSwap Directional Retrodiction (the partial-failure test)

**Type:** Directional retrodiction of a *non*-migration — tests whether the framework predicts failure-to-displace, not just success
**Conducted:** October 6, 2026 · **Ported from:** the Preliminary Evaluation (canonical record)

## 1. Case and selection rationale

SushiSwap's 2020 "vampire attack" on Uniswap: an incentive-driven liquidity raid that moved enormous capital and failed to durably displace the incumbent. Selected as the partial-failure case (paper §6.1, designated from v2 onward; current: v2.3): a framework that only explains winners explains nothing.

## 2. Pre-commitments

- **Question:** at the moment of the attack (late August 2020), with only then-available information, does PED predict limited durable displacement — and does it say anything the one-line baselines don't?
- **Criteria:** frozen U-durability table; directional vocabulary per the rubrics.

## 3. The record (sourced)

SushiSwap launched August 28, 2020 as a Uniswap fork offering SUSHI emissions — initial rates as high as ~1000% APR — to Uniswap LPs ([Phemex](https://phemex.com/academy/what-are-vampire-attacks-in-crypto)). The September 9 migration moved over $800M of liquidity (contemporaneous reporting; estimates on broader measures ranged to ~$1.27B), cutting Uniswap's TVL by about half ([Gemini](https://www.gemini.com/cryptopedia/sushiswap-uniswap-vampire-attack); [CryptoGloss](https://cryptogloss.io/glossary/sushiswap/)). Uniswap responded within days with the UNI airdrop and regained much of the liquidity; industry analyses put the recovery at roughly three months ([Dexola](https://dexola.com/blog/vampire-attacks-in-defi-battles-for-liquidity-and-how-to-survive-the-suck/)). A second drain followed in November 2020 when Uniswap's own rewards expired ([Cointelegraph](https://cointelegraph.com/news/attack-of-the-vampires-uniswap-loses-57-tvl-as-rivals-up-rewards)) — capital following emissions in both directions. SushiSwap survived as a significant DEX (briefly approaching Uniswap's TVL in early 2021) but never durably displaced it on volume or liquidity leadership.

## 4. PED's pre-event read and verdict

The attacking capital bore the full mercenary-U signature at the moment of attack — adoption driven by emissions at extreme APRs, zero organic revenue base, concentration in incentivized pools. Forbidden-outcome (ii) therefore predicts the drained liquidity does not durably stay once relative emissions compress — and it reversed when Uniswap countered with its own token, then reversed *again* in November when Uniswap's emissions lapsed. The framework's distinctive content is the *texture*: temporary flight, bidirectional emission-chasing, and a survival floor for Sushi only to the extent durable U (a real community) later formed. **Direction: correct.**

## 4b. Literature note (added November 5, 2026 — append-only)

A quasi-experimental study of this attack (Zhao, Li, Wan, Zang & Cheng, 2024, HICSS-57) finds **no statistically significant deposit-side displacement** of Uniswap's attacked pools against synthetic controls over a short (~1-week) post-attack window, and a significant *increase* in Uniswap's volume. This is in tension with the raw TVL narrative cited in §3 (industry post-mortems describing a ~50% TVL drop and three-month recovery): the two are reconcilable — raw TVL moved, but attacked pools did not underperform constructed counterfactuals, and the window and outcome variables differ — but the tension is recorded here rather than resolved, per R1. Consequence for this retrodiction's status: it is outcome-aware and now also partially literature-answered; the paper (§6.1) reduces its novelty claim accordingly and scores it as confirmatory, not discovery. It is **not** a replication of Zhao et al.'s design (different window, different outcome variable).

## 5. Baseline comparison (honest)

B1 (liquidity leader retains) and B3 (incumbent retains) also call this case correctly, with zero machinery. B4 (momentum continues) fails — Sushi's September momentum did not continue. B2 is uninformative (distribution was near-identical). **On this case alone, PED matches the best baselines rather than beating them**; its added value is explaining *why* the flight reversed and *what would have made it stick* — which B1/B3 cannot express, and which matters across the full scoreboard (T3), where B1 and B3 fail elsewhere.

## 6. Sensitivity

Multi-anchored (emissions rate, zero revenue, pool concentration); the directional verdict does not flip under any single-point perturbation.

## 7. Circularity statement

Pre-event read uses the attack-moment record; the unfolding course (recovery, November reversal) is outcome-side and used only for scoring the verdict, not for setting it. Analyst-knowledge and selection limits as declared in the program's circularity audit.


---
*Disclosures and conflict statement: [/DISCLOSURE.md](../DISCLOSURE.md). Nothing in this analysis is investment, financial, or trading advice.*
