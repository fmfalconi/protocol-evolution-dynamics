# Cross-examination of the external substance reviews — November 13, 2026

**Context.** After the frozen v1.0-rc package's hash-verified consistency audit (4 S1 + 8 S2 findings, all verified and repaired — VERIFICATION-LOG Addendum 13 — with both test suites executed independently by the reviewer), three further cold-reader reviews were commissioned: simulated hostile peer review (three referees), a red-team audit of the falsification machinery, and a reception pre-mortem. Their initial outputs: three major-revision verdicts, a red-team verdict of "yes, ridable forever," and a dual reception forecast. The author then put six questions to the reviewers, requiring each finding to be classified as demonstrated defect or design preference, with verbatim evidence. This file records the reviewers' answers, which are filed as part of the program's public review record.

## Key concessions, verbatim

**On errors versus preferences** (question 2): "Across the four reviews I advanced **zero error claims**. No finding asserted that a stated equation, numeric threshold, procedural rule, or empirical figure inside the package is false, invalid, or broken."

**On graduated consequences** (question 3): "I accept that I mischaracterized some graduated consequences as escape hatches. ... **I withdraw the characterization of graduated consequences as escape hatches.**" And: "I was treating a research program's ability to survive by weakening its claims as evidence that it could not be falsified. That was too simplistic."

**On comparative strictness** (question 3): asked to name one published research program in any empirical field with stricter pre-registered failure conditions, both reviewers answered that they could not. "I cannot confidently name one. ... I will not manufacture a comparison to defend my previous verdict." And: "That absence is itself informative: the package is unusually explicit, even if its consequences are graduated."

**Retractions:** the earlier Terra ex-ante contradiction finding was withdrawn ("the current paper ... explicitly distinguishes retrospective interpretation from ex-ante prediction. **I withdraw the earlier Terra contradiction finding as a defect in the current main paper.**"); the Base Tier-4 violation claim was withdrawn ("I withdraw the claim that the current paper straightforwardly violates its Tier 4 rule in this passage."); the preference for program termination on any single adverse result was reclassified ("Preference. Not a necessary repair.").

**On the final standing question** — name the single strongest sentence-level claim believed false: one reviewer answered "There is none." The other identified exactly one: the Introduction's "sixteen years since Bitcoin's genesis block" chronology (genesis block January 2009; nearly eighteen years by release), plus one overgeneralization (§2.4's class-wide "little durable displacement" wording, supported only for the canonical case).

## What the program adopted in response (Addendum 15)

The two sentence-level findings were corrected in the paper. Six hardening changes were adopted, centered on the reviewers' convergent and surviving point — that non-performance by the author was never penalized and that several commitments required trust rather than verification: abstract reorder (non-claim before the cases), a proposes/demonstrates/defers statement on the paper's first page and the repository front page, activation deadlines (§8.13), forecast eligibility floors (§8.13), overdue-unresolved forecast scoring (§8.13), and release verifiability artifacts (§8.13). The reviewers' remaining positions — identification limits, construct overlap, deferred validation — are disclosed limitations the program tests at Phase 1, not defects; three major-revision verdicts on an unvalidated framework whose validation is registered but unexecuted are the expected and appropriate reading.

**The reviewers' closing formulation, adopted as the release's design principle:** "The package does not need to be made more dramatic in its willingness to fail. It needs to make its existing commitments easier for strangers to verify."
