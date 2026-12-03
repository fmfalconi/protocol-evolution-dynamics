# P6 — Stranger Reproduction Log: T1 Terra U-Durability Kill Test

**Reproducer:** independent session with no project context, using only `/home/claude/ped-repo/` and the public web.
**Date of reproduction:** October 30, 2026.
**Target:** `analyses/T1-terra-u-durability-kill-test.md` (post-IR-01 revision, dated Oct 30 2026).
**Protocol:** (1) establish the binding rules from `methodology/`; (2) follow every citation in T1 and confirm/disconfirm each number as stated; (3) independently re-apply the four U-durability criteria; (4) run the sensitivity logic the methodology requires.

---

## Step 1 — Rules established from the repository

Read: `methodology/METHODOLOGY.md`, `methodology/rubrics-and-anchors.md`, `README.md` (Ordinal Rule), `templates/retrodiction-template.md`, `reviews/IR-01-referee-report.md`, `analyses/VERIFICATION-LOG.md`, `analyses/README.md`, `DISCLOSURE.md`.

Rules I take as binding on T1:

- **R1:** every number carries a named source and date, or is labeled an assumption. "There is no third category."
- **R2:** criteria and cutoffs frozen before outcomes examined. T1's declared cutoff (post-IR-01): facts publicly knowable **on or before March 31, 2022**.
- **R3/Ordinal Rule:** ordinal scores are directional only; no arithmetic on them.
- **Data-tier table:** Tier 1–2 preferred; Tier 2 load-bearing figures "cross-check two aggregators"; Tier 3 (media) usable with caveats; Tier 4 never load-bearing.
- **U-durability rubric:** four observables (revenue-to-emissions, adoption concentration, capital elasticity, tenure distribution), each with a mercenary vs durable signature. "All four are measurable from Tier 1–2 sources before outcomes resolve. Classification requires at least two decisive criteria; mixed evidence is reported as mixed."
- **Sensitivity rule (METHODOLOGY §4):** "±1 perturbation sweep: each ordinal score is shifted by one point individually; a directional conclusion that flips under any single-point perturbation is reported as unstable and feeds F3."

**Rule-level gaps found at this step (before touching any evidence):**

1. **"Decisive" is defined nowhere.** The classification bar is "at least two decisive criteria," but no file defines what makes a criterion decisive rather than "leaning" or "circumstantial." T1 asserts two criteria are "unambiguous" and treats that as decisive; I cannot verify that mapping against any written standard. I had to guess that "decisive = evidence cleanly matching one signature column with no plausible read in the other column." My guess happens to agree with T1's usage, but it is a guess.
2. **The frozen instrument lives outside the repo.** T1 says the criteria are "frozen in Paper v2 §3.5" and the verdict invokes "the paper's forbidden-outcome (ii) (§3.8)." The paper is not in the repository (`README.md`: "preprint link added at release"). §3.8's forbidden-outcome (ii) — the thing the verdict formally triggers — is **not reproducible from the repo**; I can only take T1's one-line paraphrase on faith.
3. **No git history.** The repo copy has no `.git` directory. `README.md` claims predictions and freezes are "tamper-evidently timestamped by git history"; the template asks pre-commitments to "link the commit." T1 links no commit. The claim that the criteria predate the data pull is therefore **unverifiable** here — I note the rubric text is generic (not Terra-shaped), which is weak internal evidence of priority, nothing more.
4. **Template applicability is ambiguous.** `templates/retrodiction-template.md` is "the required structure for any retrodiction"; T1 is labeled a "kill test." T1 omits template sections (segments, MIGRATE/SPLIT/RETAIN vocabulary, full B1–B5 scoring — deferred to T3, no rubric-version commit link). Whether that is a violation or an allowed different genre is not stated anywhere. I had to guess it is allowed.
5. **U magnitude missing.** The rubric says U magnitude (0–4) is scored "always jointly with the durability classification... A magnitude score without a durability classification is incomplete." T1 gives the classification with **no magnitude score**. The rubric does not say the reverse (classification without magnitude) is complete; as written, T1 appears to apply half the U instrument. Not fatal to the kill test's question, but a stranger cannot tell if this is sanctioned.

## Step 2 — Citation-by-citation verification

T1 contains 8 distinct URLs plus 2 substantive uncited claims. Each was fetched live (Oct 30, 2026); dead links were searched for mirrors.

### Criterion 1 (revenue-to-emissions)

| # | Citation as given in T1 | Resolves? | Verdict on the claim as T1 states it |
|---|---|---|---|
| 1 | The Block, "Terra's dominant DeFi protocol may need another bailout soon" — cited (jointly with #2) for "reserve burn at ~$0.6M/day through December 2021–January 2022, accelerating past $1M/day into February" | Yes | **Wrong article for the claim, and post-cutoff.** The article is dated **May 6, 2022** — five weeks past the declared March 31 cutoff (T1's table header says "all public before the collapse," which May 6 technically satisfies, but §2's cutoff it does not). It contains **no daily or monthly burn figure at all** (it reports reserve $503M Feb 19 → $194M May 5). It does confirm the 19.5% rate, collapsed borrowing (14B deposited vs 3B borrowed), and the ~$70M TFL injection "the previous July." The Block likely published a January 2022 piece with this headline sense carrying the $17.5M/month figure (IR-01 implies so), but **this URL is not it**. |
| 2 | Cointelegraph, "Terra injects 450M UST into Anchor reserve days before protocol depletion" | Yes | **Confirmed, Feb 18 2022.** Reserve "as low as $6.56M"; ~$35M lost "beginning of December to late January"; depletion rate "about $17.5M per month" (≈$0.58M/day) — this supports T1's "~$0.6M/day Dec–Jan." It does **not** contain "$1M/day into February"; that figure is actually in the Yahoo piece (#3), which T1 attaches to a different sub-claim. Numbers right, citations shuffled. |
| 3 | Yahoo Finance, Feb 10 2022, "Terra LFG commit 450 million" | Yes | **Confirmed.** $450M commitment; reserve $12.6M; down almost 80% in a month; losing $1–1.6M/day "since December"; 19–20% APY. Supports "$12.6M," "~80%," "19–20%," and the ">$1M/day" (February) figure. (Note IR-01 already established the "$1–1.6M/day since December" framing overstates Dec–Jan; T1's revised two-phase wording is the defensible synthesis — but it is a synthesis across sources, not a figure found as-stated in either cited one.) |
| 4 | BeInCrypto, Feb 20 2022, "Luna Foundation adds 450M" | Yes | **Confirmed.** $450M added; reserve ~$503M post-top-up; February 2022. |
| 5 | alanauch.medium.com deep-dive, "Mar 2022" — cited for "~$1.8M/day revenue against a $2.88M/day net loss" | **NO — dead link** (client error). Not recoverable via search; no mirror found. | **Unverifiable.** The $2.88M/day and $1.8M/day figures, and the "March 6, 2022" date, cannot be confirmed by a stranger at all. The repo's own `VERIFICATION-LOG.md` already flags this as single-source with no independent recomputation; as of today the single source is gone. Mitigation I found myself: the Fundstrat DeFi Digest PDF (Mar 18, 2022, live, pre-cutoff) independently shows the same structure — ~$0.68B/yr revenue-side vs ~$2.05B/yr owed to depositors, reserve $500M→$420M in ~4 weeks (≈$2.9M/day net drain, consistent with $2.88M/day). The structural claim survives; the specific cited numbers do not reproduce. |
| 6 | BeInCrypto, Feb 10 2022 — "akin to marketing expenses in bootstrapping" | Yes | **Confirmed verbatim** (LFG spokesperson "n3mo": "akin to marketing expenses in bootstrapping an integral component of the Terra network"), Feb 10 2022. T1's post-IR-01 framing (offered as a bull defense, classified mercenary anyway) matches the source's context. |
| — | "Terraform Labs injected ~$70M in July 2021 (date per contemporaneous coverage)" — **no link given** | n/a | **Fact confirmed, citation absent.** Cointelegraph's July 2021 LUNA-rally piece confirms TFL committed ~70M UST (via 50M SDT) on July 7, 2021; The Block's May 2022 piece corroborates. But "date per contemporaneous coverage" names no source — under R1 ("named source and date... no third category") this is a violation a stranger must repair with their own search. |

### Criterion 2 (adoption concentration)

| # | Citation | Resolves? | Verdict |
|---|---|---|---|
| 7 | Xangle research /detail/659, "Apr 2022" — cited for "~67% of all UST deposits sat in the single Anchor contract after the February top-up" | Yes (published **April 13, 2022**) | **Number present, denominator ambiguous, publication post-cutoff.** The article says "the average of UST deposits on anchor is sitting at 67%" — but in the same piece gives "$12B of UST locked on Anchor = 65% of Anchor's TVL" and "nearly 20% of the UST market cap moved to Anchor" in 48 days, so what 67% is a percentage *of* is genuinely unclear from the source itself. Independent cross-checks make T1's reading plausible-to-conservative: Decrypt Apr 23 (12.67B/17.84B ≈ 71%, per the repo's own log) and The Block May 6 (14B deposits vs mid-teens-B supply ≈ 75%). **Cutoff issue:** the figure as published was not publicly available on March 31 (article is Apr 13); only the underlying on-chain state was "knowable." T1's §2 revision note admits "April-published analysis" of late-March facts — honest, but it means the restated cutoff still does not cleanly cover the evidence as cited, and a stranger cannot confirm the 67% was knowable by Mar 31 without on-chain archaeology the repo does not provide. |
| 8 | Coinmonks (Medium), "Feb 2022" — cited for UST demand "a consequence of" the subsidized rate + Do Kwon quote | Yes | **Mis-dated, post-cutoff, and the quoted phrase is misapplied.** The article's byline is **April 14, 2022**, not Feb 2022 (internal references to "9.4.22" confirm April; page metadata even says 2023). The Do Kwon quote "deposits have gone up a lot and borrowing down" **is** in the article (when Kwon said it is not established — plausibly pre-cutoff, but unverifiable from here). The phrase "a consequence of," however, appears in the source as: "total deposits are a consequence of **UST's market cap growth**" — the source makes deposits a function of market-cap growth; T1 renders it as "UST demand was... 'a consequence of' the subsidized rate." That reverses what the quoted words attach to. The proposition T1 wants (demand driven by the subsidy) is amply supported elsewhere (Fundstrat, The Block's 14B-vs-3B), but **this quotation, as cited, does not say it**. |

### Criterion 3 (capital elasticity)

| # | Citation | Resolves? | Verdict |
|---|---|---|---|
| 7 (again) | Xangle — cited for "semi-dynamic rate... adopted in late March 2022," "depletion projections still gave the reserve ≤5 months," "post-top-up outflows averaging $3.6M/day" | Yes | **Two of three sub-claims confirmed in the source; one is not in it.** Confirmed: depletion "in no more than five months" (scenarios 3–5 months); outflows "$3.625M/day average over 48 days" (Feb 18 → Apr 7 — note this averaging window itself runs a week past the cutoff). **Not in the source (per my fetch):** the late-March adoption date and the monthly-stepping mechanics — Xangle mentions semi-dynamic rates only prospectively. I verified the fact independently: news.bitcoin.com, **March 25, 2022** — governance vote passed ~March 24, rate adjusts monthly, capped at 1.5pp/move; The Block confirms the 1.5-point step and 15% floor. So the fact is true and **inside the cutoff**, but the citation given does not carry it. |

### Criterion 4 (tenure)

| # | Citation | Resolves? | Verdict |
|---|---|---|---|
| — | "leveraged yield-loop products recycling UST deposits for amplified Anchor exposure were a documented inflow channel in early 2022" — **no citation at all** | n/a | **Fact verifiable, but only by my own research.** The Defiant, Oct 26 2021, covers Abracadabra's cross-chain leveraged yield farming on Anchor (the "Degenbox" UST strategy); it was a documented channel pre-cutoff. R1 violation as written: an evidence claim with no named source. Also note this is evidence about capital *type*, not a tenure *distribution* — T1's own "partially assessable" hedge is the right call. |

### Citation-check scoreboard

- **Links that resolve:** 7 of 8. **Dead:** 1 (alanauch Medium — load-bearing for the criterion-1 precise figures).
- **Numbers confirmed as stated somewhere in T1's source cluster:** $450M (Feb 18); $6.56M / $12.6M / ~80%; 19–20%; ~$0.6M/day Dec–Jan; $1–1.6M/day Feb; $503M post-top-up; "marketing expenses" quote; ~$70M TFL Jul 2021; 67% (with denominator ambiguity); ≤5 months; $3.6M/day; Do Kwon quote; 1.5pp/month semi-dynamic rate.
- **Numbers not confirmable at all:** $1.8M/day revenue, $2.88M/day net loss, "March 6" date (dead single source).
- **Citation-to-claim mismatches:** 4 (The Block cited for a burn figure it doesn't contain; Cointelegraph/The Block cited for the February ">$1M/day" that actually lives in Yahoo; Xangle cited for the Prop-20 adoption timing it doesn't state; Coinmonks "a consequence of" attached to the wrong antecedent).
- **Date errors:** 1 outright (Coinmonks "Feb 2022" → actually Apr 14, 2022). Post-cutoff-published sources used as evidence: The Block (May 6), Xangle (Apr 13), Coinmonks (Apr 14) — three of eight citations, on a file whose §2 declares a March 31 knowability cutoff and whose §3 header says "pre-event sources only."
- **Uncited claims:** 2 (TFL July 2021; yield-loop channel) — both true, both found only by leaving the repo.

**Interpretive note a stranger must make (and I flag it as a guess):** T1's cutoff governs when the *facts* were knowable, not when the *citations* were published — the §2 revision note says as much for two criteria. Under that charitable reading, every underlying fact I checked except the Xangle outflow-averaging tail (Apr 1–7) and The Block's May reserve path is pre-cutoff. Under a strict reading (evidence = published, datable documents within the cutoff), criterion 2's headline figure (67%, Apr 13 publication) and part of criterion 3's are not pre-cutoff evidence. The file chooses the charitable reading and discloses it; the methodology never defines which reading is correct. That is a rule I could not apply without guessing.

## Step 3 — Independent re-application of the four criteria

Using only evidence I verified above as knowable ≤ March 31, 2022 (Cointelegraph Feb 18; Yahoo Feb 10; BeInCrypto Feb 10/20; Cointelegraph Jul 2021; Fundstrat Mar 18; news.bitcoin.com Mar 25; The Defiant Oct 2021; plus the on-chain-knowability allowance for concentration):

1. **Revenue-to-emissions.** Mercenary signature: "incentive payouts exceed organic protocol revenue by multiples; yield funded from treasury or seigniorage." Verified pre-cutoff record: 19–20% paid on ~$10.5B deposits vs ~$2.7B borrowed at ~12%; Fundstrat's figures imply payouts ≈ 3× revenue sources; reserve drained $17.5M/month (Dec–Jan) accelerating to $1–1.6M/day (Feb), then ~$2.9M/day (post-top-up, Fundstrat); yield sustained only by two treasury injections (~$70M Jul 2021, $450M Feb 2022). This matches the mercenary signature on every clause, with no reading matching the durable column. **My score: Mercenary — decisive.** (Matches T1, and does so without the dead Medium source.)
2. **Adoption concentration.** Mercenary signature: "usage concentrated in one subsidized contract or pool." A majority of all circulating UST (67–75% across Xangle/Decrypt/The Block readings) sat in the single subsidized Anchor Earn contract; borrowing side a small fraction of deposits. Even at the most conservative reading the Xangle piece supports (and Kwon's own acknowledgment), concentration in one subsidized contract is overwhelming. **My score: Mercenary — decisive**, with the caveat that the *published* numbers I can reach are April/May documents and I am trusting the (undemonstrated) claim that the figure was recomputable from public dashboards by March 31. (Matches T1.)
3. **Capital elasticity to yield.** The rubric's observable is "liquidity exits sharply on marginal reductions in APR." Verified: no rate reduction occurred before the cutoff (semi-dynamic rate voted Mar 24, first step May 2022), so the observable was never observed in-window. The $450M-to-avoid-a-rate-cut and the ≤5-month depletion projections are evidence about *beliefs and flows at constant rate*, not elasticity. **My score: Not assessable pre-cutoff; circumstantial lean mercenary.** (Matches post-IR-01 T1 exactly; the pre-revision "decisive" version IR-01 describes would have been an overreach, and the file now says so.)
4. **Tenure distribution.** Rubric requires quality-filtered (R4) tenure data. None published pre-event; the verified Degenbox/leverage-loop channel indicates extractive capital mix but is not a tenure distribution. **My score: Not assessable; weak-to-moderate lean mercenary.** (Matches T1's "partially assessable — leans mercenary"; I'd call T1's wording marginally stronger than the uncited evidence warrants, but directionally identical.)

**My independent classification: MERCENARY — 2 criteria decisive-mercenary, 2 not-assessable-leaning-mercenary, 0 pointing durable.** Under the rubric's "at least two decisive criteria" bar, the classification is attained. **This matches T1's post-IR-01 verdict exactly (2 decisive + 2 leaning).** It would NOT have matched the pre-revision verdict (3 decisive) that IR-01 describes; the revision was necessary for reproducibility.

Also reproduced: §5's baseline sketch is consistent with METHODOLOGY B1/B2/B4 definitions (UST was top-tier by size/distribution and had peak momentum pre-collapse, so B1/B2/B4 all mis-classify; only the U instrument flags it). Full baseline scoring lives in T3, which I did not audit.

## Step 4 — Sensitivity (±1) per METHODOLOGY §4

**The rule as written cannot be executed on T1.** METHODOLOGY §4 defines the sweep over *ordinal scores* ("each ordinal score is shifted by one point individually"). T1 contains **no ordinal scores** — the U-durability instrument outputs categorical reads (decisive / leaning / untested), and no 0–4 U-magnitude was assigned. To run anything, I had to invent a mapping; this is the largest single guess in the reproduction:

*My construction:* treat each criterion's read as a rung on an ordered ladder (decisive-durable … mixed … leaning-mercenary … decisive-mercenary) and perturb each criterion one rung toward "durable," one at a time:

- Demote criterion 1 (decisive → leaning): 1 decisive remains → classification bar (≥2 decisive) fails → output degrades from "MERCENARY" to "mixed, lean mercenary." **Flip of the classification, not of the direction.**
- Demote criterion 2: same result.
- Demote/promote criteria 3 or 4: no effect on the bar.
- No single-rung perturbation produces a *durable* read (that needs ≥2 criteria to cross the whole ladder).

So: the **direction** (mercenary-lean) is stable under every single perturbation; the **binary classification** (bar met / not met) flips under 2 of 4 single perturbations. Whether METHODOLOGY §4's "directional conclusion that flips" means the former (stable, no F3 feed) or the latter (unstable, feeds F3) is not defined anywhere in the repo. T1's §6 reports exactly the structure I found — "robust to the loss of either leaning criterion, but flipping either decisive criterion would drop the read below the two-decisive bar" — so the *substance* of my sweep matches the file's. But T1 never says whether this counts as "unstable" under §4 or whether it feeds F3, and it silently substitutes criterion-level flip logic for the prescribed score-level ±1 sweep. A stranger reproduces the file's sensitivity *conclusion* but cannot reproduce it *as an application of the written rule*.

## Matched / Not matched summary

**Matched:** the verdict (MERCENARY, 2 decisive + 2 leaning); every headline dollar figure except two; the "marketing expenses" quote verbatim; the Prop-20 timeline; the $3.6M/day and ≤5-month figures; the sensitivity structure (narrow margin, rests on both decisive criteria); the file's own disclosed limitations (outcome-aware selection, cutoff restatement, elasticity demotion) are all accurate as disclosed.

**Not matched / not reproducible:**
- $1.8M/day revenue and $2.88M/day net loss (dead single source; structure, not figures, independently corroborated via Fundstrat).
- The Block citation does not contain its claimed figure and is post-cutoff.
- Coinmonks date wrong (Feb → Apr 2022) and its "a consequence of" quote attaches to market-cap growth, not the subsidized rate.
- Xangle does not state the Prop-20 adoption timing attributed to it.
- Paper §3.5 (frozen criteria) and §3.8 (forbidden-outcome (ii)) unavailable; freeze unverifiable (no git history in this copy).
- The rubric's promise that all four observables "are measurable from Tier 1–2 sources" is not honored by T1 itself: every cited source is Tier 3 (media, Medium posts); no Tier 1 on-chain query or Tier 2 aggregator appears, and the "cross-check two aggregators" rule for load-bearing figures was never exercised in-file (the repo's VERIFICATION-LOG partially compensates, but with media sources, not aggregators).

## Friction list (every point where a stranger must stop, search, or guess)

1. Dead load-bearing link (alanauch Medium) — two precise figures permanently unverifiable.
2. The Block citation: wrong article for the claim; post-cutoff date.
3. Coinmonks citation: mis-dated by two months; post-cutoff; quote's antecedent misrepresented.
4. Xangle citation carries two of its three attributed sub-claims; its 67% has an ambiguous denominator in the source itself.
5. Two uncited factual claims (TFL $70M; yield-loop channel) requiring independent search — R1 non-compliance inside the analysis file.
6. "Decisive" undefined; classification bar not operationalized (and tie/conflict behavior — e.g., 2 decisive each way — unspecified).
7. "Facts knowable by cutoff" vs "sources published by cutoff" never adjudicated in the methodology; three of eight citations are post-cutoff publications.
8. Sensitivity rule defined only for ordinal scores; T1 has none; the sweep cannot be run as written and T1's §6 does not state whether its narrow margin is "unstable"/feeds F3.
9. Paper v2 (frozen criteria §3.5; forbidden-outcome (ii) §3.8) absent from the repo; verdict's formal trigger unverifiable.
10. No git history in the distributed copy; all freeze/timestamp claims rest on trust.
11. Template-vs-kill-test applicability unstated; U magnitude score absent despite the rubric's "always jointly" language.
12. Tier-1/2 measurability promise vs all-Tier-3 practice.

## Final verdict

**REPRODUCIBLE WITH FRICTION.**

The core result reproduces: applying the four written criteria to independently verified pre-cutoff evidence, I reach MERCENARY on the same 2-decisive + 2-leaning pattern as the file, and the file's disclosed weaknesses (narrow margin, untested elasticity, outcome-aware selection, cutoff restatement) are candidly and accurately disclosed — the post-IR-01 revision did real work, and the verdict survives the loss of its one dead source because the structural deficit is multiply corroborated by sources I could still reach (Fundstrat Mar 18 2022; Cointelegraph Feb 18 2022; Yahoo Feb 10 2022).

But the reproduction required: one load-bearing source that no longer exists, four citation-to-claim mismatches, one two-month date error on a post-cutoff source presented as pre-cutoff, two uncited claims repaired by my own searching, one undefined load-bearing term ("decisive"), one sensitivity rule that cannot be executed as written, and a verdict whose formal trigger (§3.8) lives in a document the repository does not contain. None of these flipped the conclusion; several of them could have, and a less charitable stranger could defensibly stop at friction items 1–3 and declare criterion 1's precise accounting unreproducible. Honesty requires recording that my agreement with T1's classification rests partly on interpretive choices (the knowability reading of the cutoff; the meaning of "decisive"; the sensitivity mapping) that the repository forced me to make rather than made for me.
