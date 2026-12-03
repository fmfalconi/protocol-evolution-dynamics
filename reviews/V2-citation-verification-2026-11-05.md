# V2 — Citation Verification, 16 References Added October 30 (November 5, 2026)

**Reviewer:** AI verifier, fresh context, zero-trust mandate, web verification of every entry. Part of the November 5 delta-verification cycle. **Scope note:** same-day AI review; not a substitute for the human-reader gate (METHODOLOGY §8.6).

**Disposition:** 14/16 fully verified. Two defects fixed the same day in Draft v2.3: Loesch et al. author order corrected (Loesch, Hindman, Welch, Richardson) and the in-text "positions" corrected to "liquidity providers"; Zhao et al. author initials corrected (Zhao, X., Li, J., Wan, X., Zang, X., & Cheng, H. K.), title corrected, and — the substantive item — the §2.4/§6.1 characterization rewritten: Zhao et al. found **no statistically significant deposit-side displacement** over a ~1-week window, so "temporary capital flight ... established quasi-experimentally" was an overstatement, and the "methods replication" framing was withdrawn (different window and outcome variable). An append-only literature note recording the tension with the raw-TVL narrative was added to `analyses/T2` (§4b). Record: `analyses/VERIFICATION-LOG.md`, Addendum 5.

---

## Report (verbatim)

| # | Reference | Verdict | Notes |
|---|-----------|---------|-------|
| 1 | Abadi & Brunnermeier (2018), NBER WP 25407 | VERIFIED | WP 25407 (Dec 2018) confirmed via RePEc. The 2018 text (CEPR DP13420 twin) explicitly covers forkability: "Blockchains drive down rents by allowing for free entry of record-keepers" and "portability of information to competing 'forks'"; "Fork Competition" is a keyword. Supports the in-text forkability use. (Note: the later revised abstract leads with the Blockchain Trilemma, but fork competition is in the cited 2018 version.) |
| 2 | Akerlof & Kranton (2000), QJE 115(3), 715–753 | VERIFIED | Canonical details correct; identity economics is exactly what the paper cites it for (non-efficiency motivation as signal). |
| 3 | Bansal, Taylor & St. James (2005), JAMS 33(1), 96–115 | VERIFIED | Title, venue, volume, pages correct. It is the push–pull–mooring unifying framework, as used. |
| 4 | Farrell & Saloner (1985), RAND 16(1), 70–83 | VERIFIED | Correct; this is the origin of "excess inertia," matching the in-text use. |
| 5 | Farrell & Saloner (1986), AER 76(5), 940–955 | VERIFIED | Correct; installed base/compatibility, used for the switching-condition lineage — appropriate. |
| 6 | Hirschman (1970), *Exit, Voice, and Loyalty*, Harvard UP | VERIFIED | Correct; cited for loyalty — appropriate. |
| 7 | Huberman, Leshno & Moallemi (2021), REStud 88(6), 3011–3040 | VERIFIED | Confirmed via RePEc. Models Bitcoin's congestion-queueing fee market — matches the "fee-market congestion" use. |
| 8 | Jia & Yin (2022), arXiv:2208.10269 | VERIFIED | "To EVM or Not to EVM: Blockchain Compatibility and Network Effects," Ruizhe Jia (Columbia) & Steven Yin, 2022. Game-theoretic model of EVM-compatibility choice and network effects — matches the use. |
| 9 | Kim & Kankanhalli (2009), MISQ 33(3), 567–582 | VERIFIED | Details correct; status-quo-bias account of user resistance — matches. |
| 10 | Liu, Makarov & Schoar (2023), NBER WP 31160 | VERIFIED | "Anatomy of a Run: The Terra Luna Crash," Jiageng Liu, Igor Makarov, Antoinette Schoar, April 2023. Uses detailed Terra blockchain data tracing individual holders (sophisticated vs. retail exit timing) — the "reconstructed at wallet level" use is fair. |
| 11 | Loesch et al. (2021), arXiv:2111.09192 | DETAIL ERROR (minor) | Paper exists (arXiv, 17 Nov 2021). **Author order wrong in bibliography:** actual order is Loesch, Hindman, **Welch**, **Richardson** — the paper lists "Richardson, M. B., & Welch, N." (last two swapped). The "roughly half" claim is fair: the study of 17 pools (~43% of TVL, May–Sep 2021) found 49.5% of liquidity providers had negative returns vs. HODL, and aggregate IL ($260.1m) exceeded fees ($199.3m). Tiny imprecision: the 49.5% figure is per *LP (wallet)*, not per *position* as the in-text sentence says. |
| 12 | Luther (2016), CEP 34(3), 553–571 | VERIFIED | Confirmed via RePEc; network effects and switching costs for cryptocurrency acceptance — matches. |
| 13 | McFadden (1974), in Zarembka (ed.), *Frontiers in Econometrics*, 105–142 | VERIFIED | Canonical details correct; the conditional-logit scale/dispersion interpretation supports the "precision (noise) scaling in the random-utility sense" use. |
| 14 | Messias, Yaish & Livshits (2023), arXiv:2312.02752 | VERIFIED | "Airdrops: Giving Money Away Is Harder Than It Seems," submitted 5 Dec 2023; authors confirmed. Documents airdrop farmers, rapid dumping (up to ~66% sold quickly, often in the first post-claim transaction), and activity spikes that don't persist — supports "airdrop-chasing, short-tenure capital is a documented phenomenon." |
| 15 | Venkatesh, Thong & Xu (2012), MISQ 36(1), 157–178 | VERIFIED | Correct; UTAUT2 added hedonic motivation as an adoption determinant — matches exactly. |
| 16 | Zhao et al. (2024), HICSS-57 | DETAIL ERROR + partial overstatement | Paper is real at HICSS-57 (2024), Crowd-based Platforms track, quasi-experimental, SushiSwap-on-Uniswap — but **four of five author first-initials are wrong**. Actual: **Xi Zhao, Jian Li, Xiang (Shawn) Wan, Xinyu Zang, Hsing (Kenneth) Cheng** — the bibliography had "Zhao, Y., Li, X., Wan, Y., Zang, D." Correct form: Zhao, X., Li, J., Wan, X., Zang, X., & Cheng, H. K. Exact title is also slightly off: "…Evidence from Vampire Attack on Decentralized Exchange" (no "a … a"). See substance note below. |

### Notes on #16 (substance)

The paper's Section 2.4 sentence read: *"the historical record suggests such attacks typically produce temporary capital flight and little durable migration — a pattern since established quasi-experimentally (Zhao et al., 2024)."*

What Zhao et al. actually find: the attack caused **no significant deposit-side downturn at all** (effects ≈ −0.28/−0.11, insignificant; attacked pools indistinguishable from synthetic controls), and it **significantly increased** Uniswap's exchange-side volume (~60–85%+). So:

- "No durable deposit-side displacement" — consistent with the source, in fact understated (the source finds no significant displacement even short-run; the brief early surge it notes points to an *inflow*, speculatively from returning LPs).
- "Temporary capital flight ... established quasi-experimentally" — **not** what Zhao et al. establish; they find no significant capital flight from Uniswap's attacked pools. Attributing "temporary capital flight" to this source is an overstatement/mischaracterization.
- "Such attacks **typically**..." — overstates: Zhao et al. study one attack with a post-window of about one week; they do not establish a typical pattern across attacks, and explicitly do not measure long-run effects. This also sits awkwardly with the Section 6.1 plan to score "12-month liquidity shares" as a "methods replication" of Zhao — Zhao's window is ~1 week, so a 12-month test would not replicate their design.

### Verdict (verbatim)

14 of 16 fully verified; two have errors — Loesch et al. (author order swapped; "positions" should be "LPs") and Zhao et al. (wrong first initials for four of five authors, slightly wrong title, and the "temporary capital flight ... typically" characterization overstates a one-attack, one-week-window study that actually found no significant deposit flight at all).
