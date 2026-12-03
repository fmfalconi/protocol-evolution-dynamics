# P5 — Pre-Publication Legal Screening

**Documents screened:**
- `/home/claude/paper-export/PED_Main_Paper_v2.1.md` ("the paper")
- `/home/claude/ped-repo/analyses/T1-terra-u-durability-kill-test.md` ("T1")
- `/home/claude/ped-repo/analyses/T4-eos-hostile-selection-retrodiction.md` ("T4")
- `/home/claude/ped-repo/DISCLOSURE.md`
- `/home/claude/ped-repo/registry/README.md`

**Status:** This is an editorial pre-publication screening pass by a media-law-aware editor. It is **NOT legal advice**, it creates no attorney–client relationship, and it does not substitute for review by qualified counsel in the author's jurisdiction(s) before release. Severity ratings are editorial risk triage, not legal conclusions. Per the screening brief, this pass errs toward over-flagging.

**Preliminary notes:**
- Brendan Blumer is **not named** anywhere in the five screened documents. The word "fabricated" also does not appear in them. Both were listed in the screening brief; if they appear in other repo files (e.g., the Preliminary Evaluation that T1/T4 are "ported from," or `reviews/IR-01-referee-report.md`), those files need their own pass — they were outside this one's scope.
- Named real parties that do appear: Block.one, Do Kwon, Terraform Labs, Luna Foundation Guard (LFG), Coinbase (and Base), Anchor, SushiSwap/Uniswap teams by protocol name, EOS block producers and ECAF (unnamed individuals), and one unnamed-but-identifiable chain ("the fastest competitor" = Solana).
- Context that lowers (but does not remove) risk: Do Kwon's U.S. criminal case and the SEC's civil judgment against Terraform Labs are matters of public record, and much of the Terra material restates contemporaneous published reporting. Risk is higher for Block.one/LFG-related claims (solvent, well-resourced potential claimants; common-law claimant-friendly fora) and for any statement of **intent, motive, or promise-breaking** that goes beyond the cited source.

---

## 1. DEFAMATION SURFACE

### D1 — HIGH — Block.one "promised to fund" / "disengaged" (T4 §4)

> "the regulatory overhang resolved in Block.one's **$24M SEC settlement** (September 2019); Block.one disengaged from the ecosystem it had promised to fund, the community ultimately split from it, and industry retrospectives record the project as the largest-funded failure in crypto history"

- **Risk:** "disengaged from the ecosystem it had promised to fund" asserts, as fact, a broken promise by a named, well-resourced company — a classic reputation-harming reading (bad faith / abandonment of commitments). The cited sources (securities.io, an AiCoin retrospective) are opinion/retrospective pieces, not primary evidence that Block.one made an enforceable "promise" or that it "disengaged"; the $1B figure elsewhere in T4 is described as a "promised **$1B ecosystem fund** (EOS VC)" — "announced" is what the record supports. Block.one is Cayman-registered and Hong Kong-operated; both are claimant-friendly defamation venues. This is the single highest-risk sentence in the screened set.
- **Minimal defensible rewording:** "the regulatory overhang resolved in Block.one's $24M SEC settlement (September 2019), in which Block.one neither admitted nor denied the findings; Block.one's ecosystem investment activity declined sharply from the levels it had announced at launch, according to contemporaneous community criticism and later retrospectives [cite specific reporting]; the community ultimately forked away from Block.one's stewardship, and industry retrospectives characterize the project as the largest-funded disappointment in crypto history."

### D2 — HIGH — "the largest unregistered securities sale in history" stated as fact (T4 §3, V read)

> "**V — 3.** The 2018 bear market was underway, and the largest unregistered securities sale in history sat under obvious regulatory overhang."

- **Risk:** (a) Asserts a legal conclusion — that the EOS ICO **was** an unregistered securities sale — as the author's own fact. Block.one settled SEC charges in 2019 **without admitting or denying** the findings; no court adjudicated the question. (b) It is also an internal-methodology breach: the sentence sits inside the ≤ Sept 30, 2018 evidence window, when no SEC action existed — the very anachronism IR-01 supposedly corrected ("SEC settlement moved outcome-side"). The legal conclusion survived in the V read.
- **Minimal defensible rewording:** "The 2018 bear market was underway, and the largest token sale in history — uncapped, year-long, and conducted without U.S. registration — sat under obvious regulatory uncertainty." (Keep the settlement, with a neither-admit-nor-deny qualifier, strictly in §4's outcome side.)

### D3 — MEDIUM — "violating its constitution" (T4 §3, Fₛ read)

> "then, days after launch, **producers unanimously froze seven user accounts before and without the network's own arbitration body**, violating its constitution; a second freeze of 27 accounts followed days later on an ECAF order executed by producers"

- **Risk:** "violating its constitution" is the author's own quasi-legal conclusion about the conduct of identifiable parties (the 21 launch block producers, several of them named exchanges/companies in the cited coverage). The EOS "constitution" was an interim, contested document; whether the freeze "violated" it was disputed at the time. The surrounding criticism quotes are attributed; this clause is not.
- **Minimal defensible rewording:** "…froze seven user accounts before and without the network's own arbitration body — an action widely criticized at the time as contrary to the network's interim constitution [existing cites]…"

### D4 — MEDIUM — SEC settlement without "neither admitted nor denied" (T4 §4 and §5; paper indirectly)

> "the regulatory overhang resolved in Block.one's **$24M SEC settlement** (September 2019)"

- **Risk:** Reporting the settlement is accurate and safe in itself, but paired with D2's "unregistered securities sale" framing, the combination implies adjudicated wrongdoing. Standard protective practice when naming a settling party is to add the neither-admit-nor-deny posture.
- **Minimal defensible rewording:** "…Block.one's $24M SEC settlement (September 2019), resolving charges that the ICO was an unregistered securities offering, which Block.one settled without admitting or denying the findings."

### D5 — MEDIUM — LFG/governance intent asserted as fact (T1 §3, capital-elasticity row)

> "The system's own governance behaved as if elasticity were extreme: the entire $450M bailout existed to avoid testing a rate cut"

- **Risk:** "existed to avoid testing a rate cut" states the **purpose/motive** of a named entity's (LFG's) $450M decision as fact. LFG's own stated purpose (quoted earlier in T1) was bootstrapping/"marketing expenses." The row's own caveat two sentences later concedes the point ("reveals governance's *belief*… not elasticity itself") — the lead sentence overclaims relative to the caveat that follows it.
- **Minimal defensible rewording:** "The system's own governance behaved as if elasticity were extreme: the $450M top-up was deployed in preference to an immediate rate cut, which is consistent with a belief that deposits were highly rate-sensitive."

### D6 — MEDIUM — "coordinated" liquidity exits (T1 §4)

> "the proximate trigger was a peg run driven by large coordinated liquidity exits, not the rate glide itself"

- **Risk:** "coordinated" asserts orchestration — i.e., a deliberate attack by unnamed but potentially identifiable actors. Several trading firms were publicly accused of "attacking" UST in May 2022 and publicly denied it; no source is cited here, and the coordination question was never established. Defamation can attach to a small identifiable class even without names.
- **Minimal defensible rewording:** "the proximate trigger was a peg run driven by large, closely timed liquidity exits, not the rate glide itself."

### D7 — MEDIUM — Unlinked factual claim about Terraform Labs (T1 §3)

> "This was the *second* bailout — Terraform Labs injected ~$70M in July 2021 (date per contemporaneous coverage; an earlier draft said May 2021, corrected under IR-01)."

- **Risk:** Two issues. (a) The $70M July 2021 injection is the only load-bearing factual claim about Terraform Labs in T1 with **no hyperlink** — "per contemporaneous coverage" names no source, breaching the project's own R1 rule and leaving the claim unsupported if challenged. (b) "bailout" (used twice here and in "forcing a $450M bailout from the Luna Foundation Guard") is a characterization; the cited sources say "injection"/"top-up"/"commit." "Bailout" is defensible as commentary on disclosed facts, but it is doing rhetorical work.
- **Minimal defensible rewording:** "This was the second reserve injection — Terraform Labs added ~$70M in July 2021 ([named source with link])." And: "…prompting a $450M injection from the Luna Foundation Guard on Feb 18."

### D8 — MEDIUM — Do Kwon quote sourced only to a Medium blog (T1 §3)

> "with Do Kwon publicly acknowledging \"deposits have gone up a lot and borrowing down\" ([Coinmonks, Feb 2022](https://medium.com/coinmonks/breaking-down-anchors-20-apy-on-ust-7479253013bb))"

- **Risk:** A direct quotation attributed to a named individual, sourced only to a third-party Medium post (Tier 3 at best under the paper's own hierarchy). Misquotation of a named person is an independent defamation vector, and republishing a third party's possibly-inaccurate quote does not immunize the republisher. (Kwon's 2025 guilty plea lowers practical risk on Terra subject matter generally, but quote accuracy is still the author's burden.)
- **Minimal defensible rewording:** Locate and cite the primary source (the original tweet/interview) or convert to indirect attribution: "with Do Kwon publicly acknowledging that deposits had risen while borrowing had fallen (as quoted in [Coinmonks, Feb 2022])."

### D9 — MEDIUM — "socially suppressed within the community" (paper §5.2)

> "Fₛ among informed observers was high — algorithmic-stablecoin skepticism was explicit and public before the collapse — but was socially suppressed within the community."

- **Risk:** "suppressed" implies active silencing of criticism by the Terra community and, by reasonable implication, its leadership (Kwon's public mockery of critics is presumably the referent, but no source is given). Unsourced intent/conduct claim.
- **Minimal defensible rewording:** "…but gained little traction within the community, where prominent critics were publicly dismissed [cite examples], " or simply "…but was not reflected in community sentiment."

### D10 — MEDIUM — "EOS claimed millions of TPS and delivered trade-offs" (T4 §1 and §5)

> "claimed technical superiority (\"millions of TPS,\" feeless transactions)"
> "**Δc-discipline** (Base claimed little and delivered; EOS claimed millions of TPS and delivered trade-offs that became resistance)"

- **Risk:** Attributing a specific marketing claim ("millions of TPS") to EOS/Block.one and framing it as overpromise-and-underdelivery is a reputational accusation that must be pinned to a primary source (the claim is real and documentable — Block.one/Larimer statements and the EOS.IO technical white paper's scaling claims — but the only citation here is "via Wikipedia" and securities.io, which is weak support for a quoted marketing claim).
- **Minimal defensible rewording:** Keep the sentence but cite the primary artifact: "…EOS marketing claimed the potential for 'millions of transactions per second' (EOS.IO white paper / [primary statement, date]) and delivered trade-offs that became resistance."

### D11 — LOW — Unnamed-but-identifiable Solana characterization (paper §5.1)

> "Fₛ ran strongly against challengers: repeated network outages on the fastest competitor converted claimed efficiency into security resistance, and ideological resistance framed venture-concentrated chains as untrustworthy."

- **Risk:** "The fastest competitor" is identifiable as Solana; defamation does not require naming. The outages are extensively documented (truth defense strong), and "framed… as untrustworthy" is attributed to third-party ideological resistance, not asserted. Low, but add a source for the outages since the sentence is factual in form.
- **Minimal defensible rewording:** "…repeated, widely reported network outages on the fastest competitor [cite, e.g., the chain's own status/incident history] converted claimed efficiency into security resistance…"

### D12 — LOW — Coinbase/Base strategy and motive glosses (paper §5.4)

> "Its corporate backing lowered perceived Fₛ for mainstream users while raising ideological Fₛ only in segments it did not need."

- **Risk:** "segments it did not need" lightly attributes a strategic calculation to Coinbase/Base. It is flattering-neutral rather than harmful, so risk is minimal; flagged only because it states a motive without a source.
- **Minimal defensible rewording:** "…while raising ideological Fₛ mainly in segments that were not its target market."

### D13 — LOW — "Mercenary — unambiguous" labels (T1 §3–4; paper §5.2)

> "**Mercenary — unambiguous**" (T1 scoring column); "the motivation structure sustaining it was dominated by yield-seeking — mercenary rather than durable U — payable only from subsidies and seigniorage rather than from external revenue." (paper §5.2)

- **Risk:** "Mercenary" describes the *adoption base/capital*, not a named person or company, and is a defined framework term (§3.5 table) applied to disclosed, sourced facts — a strong opinion-on-disclosed-facts posture in U.S. law. Risk rises only if the label drifts onto named entities ("Terraform Labs' mercenary scheme" — it does not, currently). Keep the defined-term anchoring visible wherever the label is used standalone.
- **Minimal defensible rewording:** None required; ensure every standalone use reads "mercenary (as defined in §3.5)" or sits near the definition.

### D14 — LOW — Attributed "failure"/"disappointment" characterizations (T4 §1, §4)

> "a record **$4.1–4.2B raised in a year-long uncapped ICO**"; "industry retrospectives record the project as the largest-funded failure in crypto history ([securities.io]…; [AiCoin retrospective]…)"

- **Risk:** The fundraise figures are documented; "largest-funded failure" is attributed to named retrospectives, which is the correct posture. Note only that EOS's successor community (Vaulta) is live, so "failure" should stay attributed, not adopted as the author's own factual verdict elsewhere.
- **Minimal defensible rewording:** None required if attribution is retained.

### D15 — LOW — "gambling- and bot-dominated" EOS usage; "~85–86% of network RAM held by speculators" (T4 §3)

> "what the activity record then shows is heavily subsidized, concentration-skewed usage (gambling- and bot-dominated)"

- **Risk:** Describes an ecosystem, not a named party, and matches well-known analytics findings — but the "(gambling- and bot-dominated)" clause carries no citation while sitting in a sourced paragraph. The RAM/speculator figures are cited. Add a source (e.g., the 2019 AnChain/dapp-analytics reports — note those are outcome-side, so place accordingly).
- **Minimal defensible rewording:** "…usage that contemporaneous and later analytics characterized as gambling- and bot-dominated [cite]."

---

## 2. INVESTMENT-ADVICE SURFACE

### I1 — HIGH (coverage gap, trivial fix) — The exported paper carries no "not investment advice" statement

The repo's `DISCLOSURE.md` contains the right language:

> "**Not investment advice:** nothing in this research program — the paper, analyses, or any registry entry — is investment, financial, or trading advice. The registry exists to test a framework, not to recommend positions."

But `/home/claude/paper-export/PED_Main_Paper_v2.1.md` — the standalone artifact that will actually be uploaded to SSRN/Mirror — has a **Disclosures** section covering holdings, trading history, and AI use, and **no not-advice sentence anywhere**. The repo disclaimer does not travel with the export. A platform or regulator reads the document in front of them.
- **Fix:** Append the DISCLOSURE.md "Not investment advice" paragraph verbatim to the paper's Disclosures section.

### I2 — MEDIUM (coverage gap) — T1 and T4 carry no disclaimer and would circulate standalone

T1 references `DISCLOSURE.md` only for AI assistance ("Analyst: F. Meneses Falconi (with AI assistance; see DISCLOSURE.md)"); T4 does not reference it at all. Analysis files shared as individual links (GitHub renders them as standalone pages; Mirror posts are standalone by design) carry no disclaimer, no conflict disclosure, and — in T4's case — no pointer to one.
- **Fix:** One footer line in every `analyses/*.md` file: "Disclosures and conflict statement: /DISCLOSURE.md. Nothing in this analysis is investment, financial, or trading advice."

### I3 — MEDIUM — The Rationality Ratio framed as a "decision heuristic" (paper §3.7)

> "A static summary of the same structure, useful as a decision heuristic when the network term is near unity, is the Rationality Ratio"
> "R > 1 indicates that annualized benefits exceed annualized costs of switching"

- **Risk:** This is the one passage where the paper offers its apparatus as a tool for making *decisions* rather than for analyzing outcomes. The decision in question is protocol adoption/migration, not asset purchase — but protocol migration in DeFi is capital allocation (moving liquidity between tokenized venues), and a platform or regulator skimming for advice-like language will stop here. The disclaimers (once added per I1) help; the framing can also be hardened cheaply.
- **Minimal defensible rewording:** "A static summary of the same structure, useful as an analytical shorthand when the network term is near unity, is the Rationality Ratio… R > 1 indicates a configuration in which annualized benefits exceed annualized costs of switching."

### I4 — MEDIUM — The forward registry publishes probabilities on unresolved, token-linked competitions (paper §6.2; registry README)

> "the framework will be applied to at least one unresolved protocol competition, with the full analysis — parameters, probability, resolution criterion, and resolution date — published and timestamped (repository commit or preprint version) before resolution." (paper §6.2)

- **Risk:** A timestamped, dated, numeric probability about a live protocol competition is the closest thing in the program to a "prediction" a platform could treat as a forecast about assets (TVL/user-share outcomes move token prices). Mitigating structure is already good: the registry conflict rule ("No entry may concern assets in which the author holds a position"), append-only scoring, and DISCLOSURE.md's registry sentence. Gap: registry README **rule 2** enumerates what every "registry-grade" entry must specify — metric, source, threshold, date, adjudication, current state, author disclosure — but **not a per-entry not-advice statement**, and entries are the single most shareable artifact in the program.
- **Fix:** Add to registry README rule 2: "…· the author's disclosure as of registration **· the standard not-investment-advice notice**." Also apply I1's paper-level disclaimer so §6.2 is covered in the export.

### I5 — LOW — No price predictions or recommendations found

No screened document names a price target, a buy/sell/hold recommendation, an expected return, or a solicitation. §5 case analyses are retrospective; the registry is explicitly empty ("The registry is empty at Gate A by design"). The forbidden-outcomes list (§3.8) and failure conditions (§6.3) are framework-falsification language, not market calls. With I1–I4 fixed, the advice surface is modest. One residual: the registry README's opening line — "The registry is the framework's skin in the game" — is harmless but could be misread as the *author's* financial stake; "the framework's accountability mechanism" would be cleaner. LOW.

---

## 3. QUOTATION / LICENSING

### Q1 — MEDIUM — The paper's "fourth structural claim" is substantively The Block's published conclusion (paper §5.4) — the reproduced-claim-as-own-framing instance

> "The Block's own retrospective conclusion — that distribution and strategic partnerships, not technical differentiation, became the primary drivers of L2 growth — is, in PED's vocabulary, the statement that Cᵢ and N dominated Δc once Δc converged. The case anchors the fourth structural claim: when efficiency converges across competitors, adoption is decided by barriers, distribution, and network position"

- **Risk:** This is the one place the paper reproduces another work's analytical claim as its own framing. The first sentence attributes correctly; the second then installs the same proposition as PED's own "fourth structural claim," which the Conclusion (§9) and §3.8 repeat with no further attribution. Not a copyright problem (ideas aren't protected; the paraphrase is the author's) — it is an attribution/academic-integrity exposure and, on SSRN, a plagiarism-complaint surface, because The Block's 2026 Layer 2 Outlook is likely paywalled proprietary research whose signature conclusion is being adopted wholesale.
- **Minimal defensible rewording:** "The case anchors the fourth structural claim — reached here through the framework's decomposition and stated independently in The Block's retrospective: when efficiency converges across competitors, adoption is decided by barriers, distribution, and network position." (And ensure §9's restatement doesn't present the L2 conclusion as uniquely PED's.)

### Q2 — LOW — Short quotations: within fair use/fair dealing, verify accuracy

All direct quotes in the set are short (one clause to one sentence), attributed, and used for analysis — comfortably fair use (US) / fair dealing for criticism-review (UK, HK, SG): LFG's "akin to marketing expenses in bootstrapping" (BeInCrypto), Do Kwon per D8, TNW's "why have the ECAF or a 'constitution' if that's how things are done?", CryptoSlate's "may decide to abandon EOS and move to other platforms", CNBC's "without a live product." The licensing risk is negligible; the **accuracy** risk (misquote republication) is the live one — verify each against the primary page before release, especially the two sourced through intermediaries (Do Kwon via Coinmonks/Medium; CNBC "via Wikipedia").

### Q3 — LOW — Data figures from The Block, IntoTheBlock/CoinGape, Xangle, Huobi Research, Medium analyses

Individual facts and figures ($2.9B/$0.8B/$0.39B baselines; $3.1B→$5.6B, 46.6%, ~90%; 67% Anchor concentration; $2.88M/day net loss; ~715 EOS/MB; ~$0.6M–$1M/day burn) are unprotectable facts, cited with sources — fine. No table, chart, or figure is reproduced wholesale; the paper's own tables (dimension definitions, U-durability signatures, tier hierarchy, Phase-1 case table) are original. Two hygiene notes: (a) the string of figures in paper §5.4 drawn from The Block's paywalled 2026 Layer 2 Outlook stays on the right side of the line only while it remains a handful of data points — do not expand it into a reconstructed version of their dataset; (b) "via Wikipedia" (T4 §1, §3) is citation-laundering — cite the underlying CNBC piece and the primary fundraise documentation directly.

### Q4 — MEDIUM — Internal citation that does not resolve (paper §2.4)

> "the historical record, examined in Section 5, is that most such attacks produce temporary capital flight and little durable migration"

- **Risk:** Section 5 does **not** examine vampire attacks; the SushiSwap case appears only as a *planned* Phase-1 retrodiction in §6.1. As published, the paper asserts an empirical generalization ("most such attacks…") supported by neither a citation nor the promised internal section — a borrowed community-consensus claim wearing the paper's own authority. Reputational/accuracy exposure rather than legal, but it touches a named protocol (SushiSwap).
- **Minimal defensible rewording:** "…the historical record — to be examined under the Section 6 retrodiction program — suggests that such attacks often produce temporary capital flight and little durable migration [or add a citation]."

---

## 4. JURISDICTIONAL / PLATFORM-POLICY LANDMINES

### J1 — HIGH — Mirror publication is effectively permanent and uneditable

Mirror posts are written to Arweave: they cannot be retracted, corrected, or deleted once published. Every flag above becomes irreversible there, and the project's own ethos (append-only, "no silent edits") compounds this by design. **Sequence recommendation:** publish to GitHub/SSRN first (both allow corrected versions — SSRN supports revised uploads, Git supports visible corrections consistent with the append-only rule), let the text stabilize post-counsel-review, and treat Mirror as the final, frozen mirror — after D1/D2/D5/D6 are resolved, not before.

### J2 — HIGH (contextual) — Likely claimants sit in claimant-friendly common-law venues

Block.one (Cayman/Hong Kong) and Luna Foundation Guard (Singapore) are the entities most adversely characterized here that remain solvent and litigation-capable. Hong Kong and Singapore defamation law lack the U.S. actual-malice and robust opinion protections; England & Wales (where SSRN/GitHub content is accessible) requires serious-harm but remains claimant-friendly on presumed falsity. An independent researcher with no institution behind them bears defense costs personally. This is the practical reason D1 and D2 are rated HIGH rather than academic. Truth and honest-opinion defenses exist in all these venues — they work best when every characterization is either (a) sourced to the primary record or (b) clearly framed as opinion on stated, sourced facts, which is exactly what the D-item rewordings do.

### J3 — MEDIUM — Republication rule

Citing CoinGape, Medium posts, BeInCrypto, Bitcoinist, crypto.news, etc. does not immunize the author: a republisher is generally liable for repeating a defamatory statement, and several load-bearing claims rest on Tier 3-grade crypto media (by the paper's own hierarchy, "usable… with quality caveats"). For every sentence that characterizes a named party's conduct, prefer the primary record (SEC order text, on-chain data, the party's own statements) over secondary crypto press — this aligns the legal posture with the project's own R1/Tier discipline.

### J4 — MEDIUM — EU/UK financial-promotion and market-abuse regimes around the forward registry

- **UK:** the FSMA financial-promotion regime covers crypto since 2023, but catches *invitations or inducements to engage in investment activity* — genuine research with no recommendation and no commercial interest sits outside it; keep it that way (no referral links, no token-gated access, no paid tiers attached to registry entries).
- **EU:** MiCA's market-abuse title and recommendation-disclosure norms could touch public, dated forecasts about specific crypto assets if the author held or took positions around them. The registry's conflict rule and the January-2026 trading cessation are strong mitigations; the commitment "Any change in holdings during the life of the prediction registry will be disclosed on affected registry entries" should be kept scrupulously, because it is the kind of representation regulators and platforms hold one to.
- **Practical point:** the "not advice" disclaimer does not immunize in any regime; the substantive protections are (a) no recommendations, (b) no positions, (c) disclosed conflicts — all currently satisfied on the face of the documents.

### J5 — LOW — Platform policies

- **SSRN:** requires genuine scholarly work and conflict disclosure — the Disclosures section satisfies this once I1's not-advice line is added; the AI-use disclosure (§7, §8) matches Elsevier/SSRN's current AI-disclosure expectations and is a strength. The self-reported data-error narrative (§5.5) is unusual but policy-compliant.
- **GitHub:** no AUP issue; the DMCA surface is negligible given Q3's posture. Keep third-party figures as cited excerpts, never bulk-copied datasets, in `registry/` artifacts.
- **Mirror:** no meaningful content moderation — which is the J1 problem restated: the author is the only reviewing layer there.

### J6 — LOW — Do Kwon / Terraform Labs litigation context

Kwon's U.S. criminal disposition and the SEC's civil fraud judgment against Terraform Labs/Kwon make truth-based defenses on Terra-collapse subject matter strong, and T1's claims generally track the adjudicated and contemporaneous record. Residual care: do not let the adjudicated-fraud halo license *specific* unsourced claims (D5–D8) — a claimant need only pick the one sentence that goes beyond the record. TFL's bankruptcy wind-down estate technically retains litigation capacity.

---

## 5. SUMMARY TABLE

| # | File | Item | Severity |
|---|------|------|----------|
| D1 | T4 §4 | Block.one "disengaged from the ecosystem it had promised to fund" | HIGH |
| D2 | T4 §3 | "largest unregistered securities sale in history" as fact, inside evidence window | HIGH |
| D3 | T4 §3 | "violating its constitution" as author's conclusion | MEDIUM |
| D4 | T4 §4/§5 | SEC settlement without neither-admit-nor-deny qualifier | MEDIUM |
| D5 | T1 §3 | "$450M bailout existed to avoid testing a rate cut" (LFG motive as fact) | MEDIUM |
| D6 | T1 §4 | "coordinated liquidity exits" | MEDIUM |
| D7 | T1 §3 | Unlinked TFL $70M claim; "bailout"/"forcing" characterizations | MEDIUM |
| D8 | T1 §3 | Do Kwon direct quote sourced only to Medium | MEDIUM |
| D9 | Paper §5.2 | "socially suppressed within the community" | MEDIUM |
| D10 | T4 §1/§5 | "millions of TPS" claim attribution via Wikipedia | MEDIUM |
| D11 | Paper §5.1 | Identifiable-Solana outage sentence, unsourced | LOW |
| D12 | Paper §5.4 | Coinbase/Base motive gloss "segments it did not need" | LOW |
| D13 | T1/Paper | "Mercenary" labels — keep defined-term anchoring | LOW |
| D14 | T4 §4 | Attributed "largest-funded failure" | LOW |
| D15 | T4 §3 | "gambling- and bot-dominated" uncited | LOW |
| I1 | Paper | No not-investment-advice statement in the export itself | HIGH |
| I2 | T1, T4 | Analyses carry no disclaimer/disclosure pointer | MEDIUM |
| I3 | Paper §3.7 | Rationality Ratio as "decision heuristic" | MEDIUM |
| I4 | Paper §6.2 / registry README | Forward probabilities; rule 2 lacks per-entry disclaimer | MEDIUM |
| I5 | Registry README | "skin in the game" phrasing; otherwise clean | LOW |
| Q1 | Paper §5.4/§9 | The Block's conclusion adopted as the "fourth structural claim" | MEDIUM |
| Q2 | All | Short quotes fine; verify against primaries | LOW |
| Q3 | Paper §5.4, T1, T4 | Third-party figures as facts — fine; don't expand paywalled data | LOW |
| Q4 | Paper §2.4 | "examined in Section 5" citation does not resolve | MEDIUM |
| J1 | — | Mirror/Arweave permanence — publish there last | HIGH |
| J2 | — | HK/Cayman (Block.one), Singapore (LFG) venue exposure | HIGH (contextual) |
| J3 | — | Republication liability despite citation | MEDIUM |
| J4 | — | UK financial-promotion / EU MiCA posture for the registry | MEDIUM |
| J5 | — | SSRN/GitHub/Mirror policy fit | LOW |
| J6 | — | Do Kwon/TFL litigation context | LOW |

**Top five actions before any public release:** (1) reword D1 and D2; (2) add the not-advice paragraph to the paper export (I1) and a footer to each analysis file (I2); (3) soften the three motive/intent assertions (D5, D6, D9); (4) fix the unresolved and second-hand citations (D7, D8, D10, Q4, the two "via Wikipedia" cites); (5) hold Mirror publication until after the above and a counsel pass (J1).

*Prepared as a pre-publication editorial screening. Not legal advice; consult qualified media counsel, ideally with Hong Kong/Singapore defamation exposure in mind, before release.*
