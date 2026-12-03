# Release verifiability artifacts (METHODOLOGY §8.13)

Published with the public release. **R** is the release date: the UTC date on which the v1.0.0 release is published on GitHub and its Zenodo record is published, taking the earlier if they differ. Both platforms timestamp it independently. Each artifact below is fixed at release, so later entries can be checked against it.

## (a) Empty-state hashes

- **Forward registry, `registry/entries/`:** empty at release. SHA-256 of its sorted entry-name manifest, excluding the placeholder `.gitkeep` (empty string): `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- **B6 selection ledger, `registry/b6-ledger.md`:** empty at release. SHA-256: `754addc15bf23e79def936e98139ea7432a6da3e5c0718eff3976f47b04a9c2d`

## (b) Random-sample battery

- **Sampling frame, `registry/battery/frame.csv`:** 200 entries, 159 eligible. SHA-256: `3f200734053bedae54b7d07176a327df0ee2b1a04bc532e0db02df95b2e69d4f`. Source, eligibility rules, draw and replacement rule: `registry/battery/SAMPLING-FRAME.md`.
- **Draw script, `registry/battery/draw.py`:** SHA-256 `9d158ce60aaddaf5f9d21ee0ce3340ade6d3f5c1697a0d3b189e02829ee3fa9f`. Seed: the hash of the first Bitcoin block with a header timestamp at or after 00:00:00 UTC on R+1.

## (c) Evidence-pack construction logs

None exist at release, because no case has been scored. Each scored case's source inventory, inclusion/exclusion log and sealed-pack hash are appended to this registry before that case is scored (§8.13(c), §8.14).

## Deadlines (§8.13). Every clock is relative to a timestamped event; none needs a calendar date in advance

| Clock | Starts | Deadline | Consequence if missed |
|---|---|---|---|
| Reader (§8.6) and raters (§8.7) recruited | R | **R + 12 months** | Phase 1 non-initiation declaration, with the same prominence as a failure |
| Phase 1 registration | Date both gates are satisfied | That date + 60 days | Same non-initiation declaration |
| First forward-registry entry | Phase 1 registration | That date + 6 months | F2 non-evaluability publishes immediately |
| Stage 1, Stage 2 and F3 scoring published | Phase 1 registration | That date + 6 months | Breach enters the provability regime |
| F2 volume, ≥10 eligible forecasts | First forecast entry in `registry/entries/` | That date + 36 months | F2 non-evaluable, published as an adverse status |
| F2 first evaluation | First forecast entry in `registry/entries/` | No later than that date + 60 months | Evaluation runs regardless of resolution count |

When R is fixed by the release, and whenever an event-triggered clock starts, the date is appended to this registry with a timestamp, so every deadline can be computed by anyone. Any reader may publish a breach declaration the author has not (§8.13, deadline provability).

**Release records are not registry entries.** R, the battery draw (`registry/battery/DRAW.md`) and the OpenTimestamps proofs are dated release records, filed outside `registry/entries/`. They start no clock that runs from a "first registry entry"; those clocks start only with the first forecast entry in `registry/entries/`.
