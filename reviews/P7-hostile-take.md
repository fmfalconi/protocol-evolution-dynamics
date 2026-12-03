# P7 — Hostile Take: "Protocol Evolution Dynamics" (Meneses Falconi, Oct 30 2026)

Day-one critique thread, as posted. Every claim below anchors to a real sentence, number, or structural fact in the paper (`PED_Main_Paper_v2.1.md`) or the repo (`ped-repo/`).

---

## The Thread

**1/**
New "falsifiable framework for crypto adoption" dropped today: Protocol Evolution Dynamics, 60 pages, six Greek letters, a validation program, a prediction registry.

One author. No institution. No peer review. Zero predictions. Zero completed validation — their words, not mine.

And the "independent referee" is the same AI family that wrote it. 🧵

**2/**
Start with the abstract, which does my job for me: the paper "reports no completed empirical validation and claims none."

That's not a framework. That's an IOU for a framework. The entire scientific content is scheduled for later. What shipped today is the press release.

**3/**
The headline math — a logistic adoption model, Z(t), a "Rationality Ratio" — has never been run on a single real case. Can't be. The repo's own ORDINAL RULE: "Addition, subtraction, and division are not defined operations on ordinal data."

Their calculator literally *refuses* their own rubric scores as input. The equations are costume. Every actual analysis in this project is 0–4 vibes-scoring with footnotes.

**4/**
"But the retrodictions!" All four were done knowing the outcomes. Terra was selected "*because* its outcome is known." EOS was "hostile by design." Their own circularity statement concedes the whole game: "cutoffs constrain data, not cognition."

And the scoreboard? Full PED goes 6-for-6 on six cases the author picked. Flawless record, zero surprises. Retrodiction with the answer key on the desk.

**5/**
It gets better. The author's OWN ablation test (T3) found that a gutted two-dimension version of the model matched the full six-dimension framework on essentially the whole case set. The six dimensions were saved by exactly one case — EOS — which was hand-picked to save them.

And their own referee flagged the kill shot: Solana 2020–21 has the same adverse profile as EOS (hostile positioning, no EVM, new toolchain, mercenary capital, outages) and *won*. Quote from their own review file: "a referee must suspect the reads are fitted to known outcomes... the single most damaging objection." It remains unanswered. "Registered as a future extension" = we'll get back to you.

**6/**
The Terra "kill test" is the showcase result, so look at what happened to it. The data cutoff was declared ("before March 2022"), then violated — two criteria used late-March/April data — then quietly moved to fit the data and relabeled "restated honestly." Freezing a cutoff and re-dating it when inconvenient is precisely the researcher degree of freedom pre-registration exists to kill. Their referee said exactly that.

Post-fix, the verdict survives on 2 decisive criteria out of 4 — the exact minimum the rubric requires. Their own sensitivity note: flip either one and the framework's flagship result dies. That's the margin the whole edifice stands on.

**7/**
Now the governance. The "independent referee report" (IR-01)? Direct quote from the file: "a fresh AI agent session... Caveat: same model family as the project's drafting pipeline."

The model reviewed its own family's homework. Commissioned Oct 30. Delivered Oct 30. Corrections applied Oct 30. Released Oct 30. A full peer-review cycle in one day, with zero humans. The promised human reader is, like everything else here, "planned."

**8/**
Same story for the "blind rater" test (BR-01) that supposedly validates inter-rater reliability. One rater. Also an AI. Also same model family. Not blind — graded "Tier B": it recognized the case AND its outcome, and self-flagged that recognition may have influenced "exactly the borderline cells."

Logged result: PASS. The run log's own open item admits what's missing: "one Tier A run (outcome-naive rater, preferably human)." So: n=1, non-blind, same-family AI, pass. That's the entire inter-rater evidence base.

**9/**
Why does the AI provenance matter? Because this pipeline already fabricated data once. §5.5: an earlier draft shipped a market snapshot that was flat wrong — it "'predicted' events that had already occurred and one of which... was already false when written." AI-drafted, never verified.

The disclosed AI role here isn't copyediting: "literature search, data gathering, drafting... computational checks, and adversarial stress-testing." Oh — and they were still fixing hallucinated reference pages on release day (Sockin & Xiong, wrong page numbers, "fixed earlier today" per their own log). The paper's header says Draft v2.0; the file and citation metadata say v2.1. Tight ship.

**10/**
The forward-prediction registry — described in the repo as "the framework's skin in the game" — contains, as of publication, one file: `.gitkeep`.

Empty. Zero predictions. "Empty at Gate A by design." The falsifiability is the marketing; the falsifiable content is TBD. You are being asked to engage with a framework whose only testable commitments don't exist yet.

**11/**
Conflicts. The author holds BTC, traded "various cryptocurrency assets" through the research's "early conceptual phase," last trade January 2026 — all self-attested, no addresses, no attestation, nothing verifiable in the one industry where proof-of-holdings is trivial. A verifiability-first research program whose own disclosure is "trust me."

And the mitigation — "forward predictions avoid Bitcoin-adjacent claims" — is cute. This is crypto. Everything is Bitcoin-adjacent.

**12/**
Follow the incentives: the paper cites, in its own reference list, the author's book — *The Architecture of Money*, "forthcoming December 2026." A full paragraph in §2 manages the brand relationship ("companion work," "strict division of labor").

A technical-looking preprint, released six weeks before the author's book launch, citing the book. The validation program resolves in years; the book ships in December. Draw your own conclusion about which deadline shaped the release date.

**13/**
And the flagship "detection"? That Terra/Anchor was subsidy-dependent and fragile was front-page DeFi news months before the collapse — their own referee lists The Defiant, The Block, Decrypt, and a Fundstrat note all calling it "unsustainable" pre-event. PED's contribution was to re-score the consensus take on a 0–4 scale four years later and call it a kill test. A framework that "predicts" what crypto twitter was shouting at the time has not yet predicted anything.

**14/**
To be fair — and this is the strange part — most of this thread is sourced from the paper's own confessions. It discloses the AI fabrication, archives the hostile review verbatim, flags its own single-source claims, and pre-registers the conditions for its own death. It is the most honest unvalidated paper I've read.

But honesty about having no evidence is not evidence. Here's the test that matters: registry entry #1, a real forward prediction with a date, a threshold, and a human being anywhere in the loop. Until it exists and resolves, PED is a beautifully documented promise — reviewed by its own ghostwriter, validated on an empty folder, and shipping just in time for the book.

/end

---

## Attack-by-Attack Audit: Does the paper/repo already contain the answer?

| # | Attack | Answered in docs? | Where |
|---|---|---|---|
| 1 | "No completed validation" — paper is an IOU | **YES** — fully self-disclosed and framed as deliberate | Abstract ("reports no completed empirical validation and claims none"); §1.3; §6 defines the program |
| 2 | Formal model is decorative; equations never run on real data; ordinal scores barred from them | **PARTIAL** — the ordinal/cardinal split is explicit and principled (README "ORDINAL RULE"; `tools/rationality_ratio.py` guard; paper §4.3 says numeric calibration "is the job of the validation program"), but nothing rebuts the core point: no cardinal run of the headline model exists anywhere in the project | `ped-repo/README.md`; `tools/rationality_ratio.py`; paper §4.3 |
| 3 | All case analyses outcome-aware; 6/6 scoreboard is hindsight | **PARTIAL** — outcome-aware selection is declared everywhere ("selected *because* its outcome is known," T1 §1; "cutoffs constrain data, not cognition," T1 §7; paper §5 "retrospective, hypothesis-generating"), and the forward registry is the stated remedy — but the remedy hasn't run, so the declaration acknowledges rather than answers | Paper §5, §6; `analyses/T1` §7; `analyses/T3` §4; `analyses/T4` §7 |
| 4 | Ablation shows 2 dims ≈ full PED; Solana counterexample unanswered | **PARTIAL** — T3 reports the compression signal "honestly," T4 argues B5 needs smuggled full-PED machinery, and Solana is registered as a counter-case with the necessity claim explicitly demoted to "case-set strength" — but the Solana retrodiction does not exist, so the referee's "most damaging objection" stands open by the project's own admission | `analyses/T3` §2; `analyses/T4` §5; `reviews/IR-01` §3; paper §6.1 |
| 5 | Terra cutoff violated then re-dated; verdict now at the exact 2-decisive minimum | **YES (as disclosure), NO (as rebuttal)** — the violation, restatement, demotion, and razor-thin margin are all documented in the files themselves; there is no counterargument, only confession | `analyses/T1` §2 revision note, §4, §6; `analyses/VERIFICATION-LOG.md` IR-01 addendum; `reviews/IR-01` §1(a) |
| 6 | "Independent" referee is same-model-family AI; one-day review cycle | **PARTIAL** — the same-family caveat is stated in the report header ("supplements, and does not replace, the planned human reader"), but no human review exists, and nothing addresses the commissioned/applied/shipped-same-day timeline | `reviews/IR-01` header; `analyses/README.md` IR-01 row. Same-day cycle: **NO** — dates (all Oct 30 2026) are visible but unaddressed |
| 7 | Blind-rater test: n=1, non-blind (Tier B), same-family AI, graded PASS | **PARTIAL** — contamination tiering was frozen pre-run, Tier B is honestly logged, the rater's self-flagged recognition bias is recorded, and the open item ("one Tier A run... preferably human") is admitted — but the headline PASS and the F3 closure claim rest entirely on this one compromised run | `instruments/BR-01/admin-protocol.md`; `analyses/T3` §3 |
| 8 | AI wrote/gathered/checked substantially; pipeline previously fabricated data | **YES** — unusually fully disclosed, including the fabrication incident and the resulting rule R5; paper explicitly tells readers to "weigh the single-author, self-reviewed pipeline" skeptically | Paper §5.5, §7 (Provenance), §8, Disclosures; `DISCLOSURE.md`; `methodology/METHODOLOGY.md` R5 |
| 9 | Registry is empty — falsifiability as branding | **YES (as framing)** — "The registry is empty at Gate A by design: the first entry is registered as part of the release"; registry rules are detailed and strict. But the fact itself is undeniable and the first entry did not ship with this release | `registry/README.md`; `registry/entries/.gitkeep` |
| 10 | BTC holding + trading history; self-attested, unverifiable; "Bitcoin-adjacent" carve-out is porous | **PARTIAL** — holdings, trading timeline, and cessation date are disclosed; registry rule 5 bars entries on held assets; but no on-chain or third-party verification is offered, and the BTC-adjacency of all crypto outcomes is not engaged | Paper Disclosures; `DISCLOSURE.md` (Financial; Registry constraints); `registry/README.md` rule 5 |
| 11 | Book cross-promotion / release timing | **PARTIAL** — the relationship is disclosed at length and a "strict" division of labor claimed ("share no text, no terminology, and no formal apparatus"); the timing incentive (paper 6 weeks before book launch, book in its own reference list) is not addressed anywhere | Paper §2.5 ("Relation to a companion work"), Disclosures, References (Meneses Falconi 2026) |
| 12 | Terra fragility was contemporaneous public consensus; PED adds nothing | **PARTIAL** — T1 itself leans into this: the fragility "was *contested publicly at the time* and is exactly what the framework claims to detect"; the defense is that PED systematizes the detection ex ante. Whether a rubric restating known analysis is a contribution is left to the reader; IR-01 §1 supplies the hostile ammunition | `analyses/T1` §7; `reviews/IR-01` §1 |
| 13 | Release-day reference fixes; v2.0/v2.1 version mismatch | **PARTIAL / NO** — the reference errors are self-logged with fixes (Sockin & Xiong pages, Xu et al.); the "Draft v2.0" header vs. v2.1 filename/CITATION.cff mismatch is nowhere acknowledged | `analyses/VERIFICATION-LOG.md` (Reference-details check); paper byline vs. `CITATION.cff` version "2.1-prereg" |
| 14 | Single author, no institution, no human peer review anywhere in pipeline | **YES (disclosed), NO (remedied)** — §7 names it and asks readers to demand the artifacts; but as of release no human other than the author has reviewed any part of the program | Paper §7 (Provenance); `reviews/IR-01` header caveat |

---

## The attack most likely to stick

**"The AI that wrote it also reviewed it" (posts 7–9).**

Reasons:

1. **It's memetic and one sentence long.** The Solana gap (post 5) is the strongest *technical* attack — their own referee called it "the single most damaging objection," and it genuinely threatens the paper's only novel empirical finding (six-vs-two necessity). But it takes three paragraphs to explain. "Same model family reviewed its own paper, same day, zero humans" fits in a quote-tweet and requires no crypto knowledge.

2. **It's fully verifiable from the project's own files** — the IR-01 header states the same-family caveat verbatim, the BR-01 log states Tier B and same-family, and every date is Oct 30 2026. No fabrication risk; the defense cannot call it a misreading.

3. **It compounds with a documented prior.** The pipeline already produced fabricated market data once (§5.5) and wrong citation pages on release day (verification log). "The entity with a documented fabrication record is also the only reviewer" is a self-sealing attack: every disclosure the author offers was itself produced by the same pipeline.

4. **It cannot be answered from inside the repo.** Most other attacks hit things the paper already concedes and routes to the validation program (the registry answers the no-validation attack eventually; the Solana retrodiction answers the compression attack eventually). The self-review attack has no scheduled remedy: the human reader is merely "planned," nothing in the program commits to external human review, and no future git commit can retroactively make the Oct 30 release human-reviewed. It is the one hole the project's otherwise impressive honesty machinery papers over with a one-line caveat — and caveats don't survive contact with a quote-tweet.
