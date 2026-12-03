# Forward-Prediction Registry (append-only)

The registry is the framework's accountability mechanism. Rules:

1. **Append-only.** Entries are never edited after registration except to append resolution results and disclosure updates. Git history is the audit trail; a force-push voids the registry's credibility by definition.
2. **Registry-grade entries only.** Every entry must specify: the competition · the named metric(s) · the named data source(s) · the sybil-filtering method (R4) · a numeric threshold · a single resolution date · an adjudication rule covering metric conflicts · the current state at registration, cited with access dates (R5) · the author's disclosure as of registration · the standard not-investment-advice notice.
3. **Registered before publicized.** The commit timestamp must precede any public discussion of the prediction.
4. **Scored whatever happens.** At resolution: outcome, Brier score, calibration bookkeeping, and a plain-language verdict are appended. Failures publish with the same prominence as successes (F2 watches this registry).
5. **Conflict rule.** No entry may concern assets in which the author holds a position (see /DISCLOSURE.md). Holdings changes during an entry's life are disclosed on that entry.

Entries live in `entries/`, one file each, named `YYYY-MM-DD-short-slug.md`. The registry is empty at release by design; its first entry is registered after Phase 1 registration (the reader gate, METHODOLOGY §8.6, and the rater requirement, §8.7), per the paper §6.2's Phase 1 conditionality. Each entry cites the repository commit hash current at its registration **and is externally anchored at registration time (OpenTimestamps proof of the entry commit)** — git history alone is not the tamper-evidence claim; the external anchors are.
