<!-- Filed verbatim at release (Nov 29, 2026). Nothing below the rule is edited. -->

**Provenance.** Post-repair substance assessment, model family B (opens with the author's question). Dispositions: Addendum 18.

---

any other mistakes or things that are wrong in PED fundamentally? is this a strong or weak work? what am i trying to accomplish here?

Worked for 8m 1s
Yes. Having now looked beyond the ten repaired defects—particularly at the current paper, methodology, rubrics, rater instrument and validation design—I think there are still important weaknesses.

But I want to distinguish two things: I do not think PED is fundamentally broken as an idea. I do think its current formal model and measurement system are substantially less developed than its research architecture.

My overall assessment is: a serious, promising research program built around a plausible framework, but not yet a strong or validated scientific theory.

1. The biggest remaining weaknesses
1. PED is not yet a genuinely dynamic model
This is probably the most fundamental theoretical issue.

Your main equation is:

P
(
a
d
o
p
t
i
o
n
,
t
)
=
1
1
+
e
−
Z
(
t
)
P(adoption,t)= 
1+e 
−Z(t)
 
1
​
 
But the model explicitly defines this as an instantaneous adoption-pressure index, not the probability that migration will have been completed by time 
t
t.

More importantly, assumption A9 says that network size 
N
N is exogenous. Adoption pressure does not feed back into network size.

That matters because one of the central phenomena you are trying to explain is precisely the feedback loop:

A protocol attracts users.
More users make the protocol more valuable.
Its increased value attracts more users.
The network advantage reinforces itself.
A competing protocol struggles to overcome the incumbent.
Your model currently does not formally describe that process.

Time enters primarily through the exponential decay of implementation costs. For fixed parameters and network size, adoption pressure changes as those costs amortize, but the model does not generate an endogenous adoption trajectory.

The paper actually acknowledges this:

genuine tipping dynamics would require a feedback closure 
N
′
=
f
(
P
,
N
)
N 
′
 =f(P,N) that is not specified here.

That is an honest disclosure, but it creates a gap between the ambition suggested by Protocol Evolution Dynamics and what the formal model currently does.

My recommendation: Either develop the feedback mechanism and make network adoption endogenous, or describe the existing equation more narrowly as an adoption-pressure model that forms one component of a broader theory of protocol evolution.

2. The six-dimensional measurement system is not ready
This is a concrete methodological problem.

Your research program requires independent human raters to evaluate the six dimensions and calculate weighted Cohen's kappa.

However, the current rubrics-and-anchors.md file has complete 0–4 anchors for only two dimensions:

Implementation barriers 
C
i
C 
i
​
 .
Resistance structure 
F
s
F 
s
​
 .
The remaining dimensions are less developed:

Dimension	Current measurement problem
Δc	Ordinal scoring has endpoints, but intermediate scores are not adequately anchored.
N	Uses broad ratio bands against a judgmental 
N
c
r
i
t
N 
crit
​
 .
V	Has endpoints, but insufficient intermediate anchors.
U	Specifies a 0–4 magnitude without a complete scoring scale.
The BR-01 rater instrument also scores only 
C
i
C 
i
​
  and 
F
s
F 
s
​
 , not all six dimensions.

This is important because your F3 reliability test requires agreement across dimension-by-segment scoring cells.

You cannot convincingly establish six-dimensional scoring reliability using a two-dimensional pilot instrument.

There is also a presentation issue: the rubric file is titled frozen, while the methodology says the methodology will not freeze until Phase 1 registration.

I understand that some anchors were frozen for the BR-01 pilot. But the distinction between pilot-frozen anchors and the complete Phase 1 instrument should be unmistakable.

My recommendation: Complete all six scoring systems, establish what constitutes a 0, 1, 2, 3 and 4 for each applicable ordinal dimension, and construct the full six-dimensional rater pack before Phase 1.

This is one of the things I would not proceed without.

3. Your U-durability instrument does not fully measure motivation
I think this is potentially the most interesting contribution of PED, but also one of its most vulnerable.

You want to distinguish durable motivation from mercenary motivation.

Your four observable criteria are:

Revenue relative to incentive emissions.
Adoption concentration.
Capital elasticity following incentive reductions.
Wallet tenure.
These are useful measures of economic persistence and dependence on subsidies.

But they are not necessarily measurements of motivation.

Consider the difference:

A protocol can have long-tenured users because its technology is genuinely useful. Another can have long-tenured users because its community has developed a strong ideological identity. Another can retain users because switching is difficult.

These are different explanations, even if the observable outcome looks similar.

Likewise, a protocol with one dominant contract might be economically sustainable and organically adopted. Its concentration does not necessarily make its adoption mercenary.

There is also a specific operational issue in §8.1:

The qualitative rubric describes concentration in a subsidized contract or pool, whereas the numerical threshold refers to concentration in a single contract or incentive program without consistently requiring that the contract be subsidized.

Those are not equivalent.

And the revenue-to-emissions criterion needs an explicit treatment for cases where both incentive emissions and organic revenue are zero. Otherwise, the durable threshold can become trivially satisfied.

I would narrow the claim slightly:

The current instrument measures observable characteristics associated with incentive dependence and persistence. It has not yet established that it can reliably identify the underlying motivations of protocol participants.

That distinction matters enormously.

4. The six dimensions are not sufficiently independent
This is a structural identification problem.

Consider ideology.

Someone might support an incumbent protocol because of ideological commitment.

You could classify that as:

Positive non-efficiency utility 
U
U for the incumbent.
Resistance structure 
F
s
F 
s
​
  against the challenger.
Both descriptions could be correct, but they could also count the same underlying motivation twice.

Similarly:

Implementation barriers and resistance can overlap.
Network position and motivation can be endogenous to each other.
Technical superiority can generate network growth, rather than simply existing independently of it.
Your formal model assumes parameter independence, A2, while acknowledging that these dimensions are likely correlated.

The paper also acknowledges that Δc and U enter the equation only as a sum. Consequently, U becomes a residual unless Δc can be independently measured.

That is a serious limitation.

The six dimensions may be useful as a diagnostic taxonomy, but the claim that they are six separately measurable explanatory components requires much stronger evidence.

You need explicit coding rules for preventing the same underlying evidence from being attributed to multiple dimensions.

5. Your forward-validation failure condition has a blind spot
This is a particularly important detail in the methodology.

F2 currently fires if:

Brier Skill Score is below zero; or
The overconfidence gap exceeds its registered tolerance.
But consider a forecasting system that simply predicts the historical base rate for every event.

Its Brier Skill Score can be exactly zero. If its forecasts are calibrated, it can also have no overconfidence gap.

Consequently, it could pass F2 without demonstrating any predictive information beyond the base-rate reference.

This does not invalidate F2 as a calibration test. Its stated purpose is substantially about calibration and overconfidence.

But calibration is not the same as predictive skill.

If your ambition is to demonstrate that PED predicts protocol outcomes, you should require positive predictive improvement over the reference model, and ideally demonstrate that improvement is robust rather than merely marginal.

I would also want a power analysis for the relatively small retrodiction battery. Strictly outperforming a baseline by one correct call in a small sample is not necessarily convincing evidence of superiority.

2. Is the underlying idea original?
There is a potentially important distinction here.

The individual components of PED are not new.

Technology-adoption research already incorporates non-financial motivation, habit and perceived value. UTAUT2, for example, explicitly includes hedonic motivation, price value and habit. 

Cryptocurrency research already studies switching costs and network effects. 

There are also established cryptocurrency models involving endogenous adoption, network externalities and feedback between adoption and token prices. Cong, Li and Wang's Tokenomics: Dynamic Adoption and Valuation is an important example. 

Sockin and Xiong have also formally modeled cryptocurrency platform fragility, user participation, network effects and speculative sentiment. 

Therefore, I would not claim that PED discovers the importance of non-economic motivation, network effects or switching costs in cryptocurrency adoption.

That is not where I think its potential originality lies.

I see three possible contributions:

The synthesis: Combining technical efficiency, implementation barriers, resistance, network position, motivation and uncertainty into one crypto-specific diagnostic framework.
The U-durability instrument: Attempting to distinguish adoption supported by sustainable economic and social foundations from adoption dependent on temporary incentives.
The verification architecture: Making the framework publicly reproducible and subjecting it to independently scored, pre-committed tests with explicit conditions for rejection.
The third contribution is particularly interesting. It is not simply a theoretical framework; it is an attempt to create a public research program in which the author cannot quietly redefine success after seeing the results.

That is valuable.

But the empirical program has to demonstrate that the framework actually adds explanatory or predictive power beyond existing models.

3. What is genuinely strong about PED?
I don't want the weaknesses to obscure what you have done well.

There are several things I consider unusually good for an independent research project.

First, the intellectual problem is legitimate.

Technical superiority does not necessarily produce adoption. Ethereum retaining dominance despite expensive transactions, competing protocols struggling despite technical advantages, and heavily incentivized ecosystems producing misleading adoption metrics are all meaningful phenomena to investigate.

Second, you have made your assumptions unusually visible.

You explicitly identify A1–A11, explain where the model is likely to fail, and distinguish what the current specification can establish from what it cannot.

Third, your integrity architecture is serious.

The distinction between ordinal and cardinal data, source hierarchies, pre-event cutoffs, baseline comparisons, blind scoring, sensitivity tests, append-only predictions and failure conditions is good research practice.

Fourth, you have been willing to withdraw claims.

The EOS reclassification, the Terra calibration disclosure and the compression consequences are examples of treating adverse findings as something that must change the research program, not something to explain away.

Fifth, you have not represented computational reproducibility as empirical validation.

That distinction is critical. Passing 50,000 numerical comparisons establishes something about the implementation of the equations. It does not establish that the equations describe actual protocol adoption.

I regard that distinction as one of the strongest aspects of the current work.

4. So, is PED strong or weak?
My assessment of the current November 15, 2026 build:

Dimension	Assessment
Research question	Strong
Conceptual framework	Promising
Literature positioning	Reasonable, but novelty needs precise boundaries
Formal mathematical specification	Internally coherent, but structurally limited
Measurement and operationalization	Underdeveloped
Reproducibility architecture	Strong
Integrity and falsification design	Strong
Empirical validation	Not established
Predictive capability	Unknown
I would describe PED as:

Strong as a research architecture. Promising as a conceptual framework. Weakly established as a formal explanatory model. Currently unvalidated empirically.

That is not a dismissal.

In fact, I think the distinction is important because you have built something that is considerably more developed than a typical speculative framework, but the research has not yet crossed the difficult boundary from a plausible explanation to a demonstrated explanation.

And that boundary cannot be crossed by another round of writing, formatting or mathematical testing.

It requires independent evidence.

5. What are you actually trying to accomplish?
Reading the paper and repository together, I think your underlying objective is quite clear.

You are trying to explain something that conventional cryptocurrency analysis frequently struggles with:

Why does one protocol achieve adoption while another, sometimes technically superior, fails?

You believe that engineering performance alone cannot explain the outcome.

You are proposing that protocol adoption is a coordination problem shaped by six dimensions:

How much better the technology actually is.
How difficult it is to adopt.
What resistance the challenger faces.
How powerful the existing network is.
What motivates participants beyond technical efficiency.
How much uncertainty affects their willingness to commit.
But I think there is an even more important idea underneath the six dimensions.

You are trying to distinguish real adoption from the appearance of adoption.

A protocol might have impressive TVL, transaction activity, liquidity and user numbers because it is subsidizing participation. Another might have slower growth but a more durable user base built around genuine utility, community, economic activity or ideological commitment.

You want to measure that difference before the outcome becomes obvious.

You also want to explain why technically inferior incumbents can survive, why challengers fail to cross critical mass, and when incentive-driven adoption becomes sustainable.

And you are trying to turn that understanding into something more rigorous than a collection of narratives.

The repository is therefore doing something important: it attempts to make the theory answerable to evidence that other people can inspect, challenge, reproduce and ultimately use to reject it.

I would summarize your objective this way:

You are attempting to build an empirically falsifiable theory of cryptocurrency protocol adoption: a framework that explains how technical advantages, switching costs, network effects, resistance and non-financial motivations interact to determine which protocols attract participants, which retain them, and which ultimately fail.

That is a worthwhile research objective.

6. What I would fix before taking PED to independent researchers
I would resist the temptation to add more case studies, equations, appendices or elaborate documentation right now.

There are five things that matter more:

Priority	Required improvement
1	Complete the six-dimensional measurement anchors and independent rater instrument.
2	Establish whether U measures motivation itself or observable incentive dependence and persistence.
3	Define how evidence is allocated between overlapping dimensions, especially U and Fₛ.
4	Decide whether PED will become a genuinely dynamic model or remain an instantaneous adoption-pressure framework.
5	Strengthen F2 so that predictive validation requires demonstrable skill, not merely acceptable calibration.
Then register Phase 1, recruit the independent human raters, and let the results determine whether the six-dimensional framework survives.

There is one principle I would particularly protect:

Do not make PED harder to falsify in order to make it easier to defend.

Its greatest potential contribution may ultimately be a simpler model than the one you currently have. The B5 compression test is important precisely because it allows the evidence to tell you whether six dimensions are necessary.

My honest conclusion: I think you have a worthwhile intellectual project. I do not yet think you have proven the theory. The next stage should be about finding out whether the theory deserves to survive, not making the document more impressive.

