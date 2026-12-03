# Random-sample battery: sampling frame (frozen at release)

This file fixes, before any draw, the population the random-sample retrodiction battery is drawn from, the eligibility rules, the draw procedure and the replacement rule (METHODOLOGY §8.13(b)). Its purpose is to address survivorship bias. The frame is a historical listing, so it contains protocols that later failed or were delisted, and no protocol may be removed from it for any reason not stated here.

## Source

- **Listing:** the CoinMarketCap historical snapshot for **January 3, 2021**, ranks 1–200: <https://coinmarketcap.com/historical/20210103/>.
- **Why this snapshot:** the registered commitment is a draw "from a 2019–2021 listing snapshot". January 3, 2021 falls within that range, and CoinMarketCap's dated historical snapshots are public and stable. Every listed asset is fixed as it stood that day, including those that later collapsed.
- **Extraction (Nov 29, 2026):** the 200 names were extracted in page order from two independent fetches of the snapshot, the French and Vietnamese editions of the same date. The two fetches matched name for name and position for position. The page gives market caps for ranks 1–20 only; ranks 21–200 are fixed by page order. Anyone can check `frame.csv` against the live snapshot page.

## Eligibility

An entry is **eligible** unless it falls in one of five registered exclusion categories. Each excluded row in `frame.csv` names its category:

| Code | Excluded category | Why |
|---|---|---|
| E1 | Stablecoins and asset-backed tokens | Their adoption is a peg or reserve question, not a protocol-coordination transition |
| E2 | Wrapped or bridged representations | They duplicate an underlying asset |
| E3 | Tokens issued by a centralized exchange or company as a platform or loyalty token | Their "adoption" is a firm's customer base. Exchange tokens that were already the gas token of a public chain launched before the snapshot date (e.g. BNB, HT) stay eligible |
| E4 | Bitcoin and Bitcoin-adjacent assets (forks, sidechains and layers) | The author holds bitcoin; this extends the registry's existing constraint against Bitcoin-adjacent claims |
| E5 | Cases already narrated in the paper or registered as its counter-case | They are calibration-grade or already registered (Ethereum, EOS, Uniswap, SushiSwap, Terra/TerraUSD, Solana) |

Where classification was uncertain, the entry was kept **eligible**. **Recorded borderline calls (clarified before release, Addendum 28):** BNB (rank 9) is eligible under the explicit E3 carve-out; Binance Smart Chain appears in the paper only as a challenger inside the Ethereum case (§5.1), not as a narrated case, so E5 does not apply. BitTorrent (63), Chiliz (110), Pundi X (172), Revain (33) and Power Ledger (176) are eligible because at the snapshot date each token ran a multi-party token ecosystem rather than a single firm's loyalty or payment points; Swipe, Utrust, Uquid Coin and Travala.com were single-company platform tokens and are excluded under E3. Under E4, only Bitcoin, its chain forks (Bitcoin Cash, Bitcoin SV, Bitcoin Gold, Bitcoin Diamond) and its sidechains and layers (RSK, Blockstack/Stacks) are excluded; Litecoin and Dogecoin are separate chains that reuse Bitcoin-derived code, and Ren is a multi-asset cross-chain bridge network, so all three stay eligible. Under E1, "xDai" (rank 190) is the xDai chain's STAKE token, not the xDai stable unit, so it stays eligible. These classifications were made at extraction (November 29, 2026), before any draw. Their rationale is written down here before release, prompted by the pre-release audit; no classification is changed. Exclusion is where selection bias enters a frame, so it is used only on clear cases. Result: **159 eligible, 41 excluded.**

## Draw

- **Seed:** the hash of the first Bitcoin block whose header timestamp is at or after **00:00:00 UTC on R+1**, the day after the release date R (METHODOLOGY §8.13). It cannot be known when this frame is frozen. **Precisely (clarified before release, Addendum 28):** the block of lowest height in the best chain whose header timestamp is at or after 00:00:00 UTC on R+1, read after at least 6 confirmations; its hash is taken in the standard display form (big-endian hex, as returned by `bitcoin-cli getblockhash` and shown by block explorers), lower-case.
- **Procedure:** `draw.py`. It checks the frozen frame hash, keys every eligible row by SHA-256(seed + ":" + rank), and sorts. The first **10** rows are the battery; the rest, in order, form the reserve sequence. It does not use any language-version-dependent random generator, so anyone can reproduce the draw exactly.
- The draw result is published as a dated release record, `registry/battery/DRAW.md`, with the seed block's height and hash. It is not a forecast entry in `registry/entries/` and starts no registry clock.

## Replacement rule (the only one)

A drawn case is replaced by the next reserve entry **only** if it is found, with a logged reason, to fall within E1–E5 after all (a misclassification). It is **never** replaced for poor data, an obscure or failed outcome, or difficulty in scoring. Per METHODOLOGY §8.9, PED must call every battery case, so a data-poor case counts against the framework rather than being dropped. Each case's outcome window and construal are fixed under §8.14 before any outcome is inspected.

## Frozen hash

`frame.csv` SHA-256: `3f200734053bedae54b7d07176a327df0ee2b1a04bc532e0db02df95b2e69d4f`
