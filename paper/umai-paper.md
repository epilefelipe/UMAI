# UMAI: A Standard Unit for Measuring Comprehension Debt, the Gap Between AI Progress and Human Understanding

**Author:** Felipe Antonio Abarzúa Herrera — Independent researcher, Chile

**ORCID:** [0009-0009-2060-8287](https://orcid.org/0009-0009-2060-8287) · **Contact:** felipe.abarzuah@gmail.com

**Version:** v0.2.0 (draft) — December 2026

**Previous version:** v0.1.0, DOI [10.5281/zenodo.25133223](https://doi.org/10.5281/zenodo.25133223) (*"UMAI: A Unit Metric for Verifiable and Comprehensible AI Progress"*)

**License:** CC BY 4.0

**Availability:** https://github.com/epilefelipe/UMAI

## Abstract

AI capability is measured constantly; what humans understand of it is not. We propose **UMAI** (*Unit Metric AI*), a unit, with symbol **um**, intended to work for AI progress and human understanding the way the centimetre works for length: a fixed definition, a realization procedure, a reference standard, traceability and a stated uncertainty. The unit measures one thing, the **comprehension debt**: the gap between what an AI advance verifiably does (`C`) and what a person demonstrably understands of it (`E`, a teach-back explanation scored on an anchored 0–4 rubric). For one person and one advance, the counted advance is `A = min(C, E)` and the debt is `D = C − E`; a negative value is a comprehension surplus, and the debt proper is `D⁺ = max(0, D)`. The debt of a population (up to "humanity's") is defined as the expected `D⁺` over a stated target population and is estimated from a representative sample of individually measured people, with a confidence interval; summed over a sequence of advances it gives a curve of AI progress against human understanding. This is an aggregate of individual measurements, not a team metric.

The paper is a proposal, and its central problem is unsolved: **there is no reference standard for E yet**. E depends on the rater, the rubric is an ordinal scale, and the term "comprehension debt" already has prior informal and qualitative uses in software engineering (Section 2.2), which we do not claim to have originated. A synthetic simulation (seed 20261212) serves only as an internal-consistency check; it is not evidence of validity. AI-assisted code changes are the first and most measurable application, and a pilot protocol with 20–30 real changes and two blind raters is specified. **The pilot has not been run and no pilot results exist yet.**

**Keywords:** comprehension debt, unit of measurement, metrology, human comprehension, AI progress, teach-back, reference standard, AI-assisted programming.

## 1. Introduction

We measure AI progress carefully: benchmarks report what systems can do, and the numbers move every month. There is no comparable measure of the other side of the ledger, which is how much of that progress any human actually understands. The two quantities can drift apart, and when they do, the distance between them is a debt: capability the world has acquired and cannot explain, check or govern.

The idea of this paper is to give that gap a unit. The analogy is deliberate. A centimetre is not a theory of space; it is an agreed, reproducible way to say "this much" about length, so that different people in different places can compare results. UMAI asks whether the same can be done for a different pair of quantities, the capability of an AI advance and a person's comprehension of it, so that "how far ahead of human understanding is this advance?" has a numerical answer, with an uncertainty, in a unit (the **um**) that means the same thing everywhere.

The central concept is **comprehension debt**, `D = C − E`, the amount by which verified capability exceeds verified comprehension. It is the headline contribution of the paper: a measurable quantity, defined for one person and one advance, aggregated over a population with standard survey-sampling tools, and summed over a sequence of advances into a curve that plots AI progress against human understanding over time. A decision lock turns the debt into a governance signal (advance, pause, reject).

We are explicit about what is and is not established.

- The **term** "comprehension debt" is not new; it has informal and early qualitative uses in software engineering (Section 2.2). The contribution here is to define it as a quantity with a unit, a measurement procedure and an uncertainty, not to coin the name.
- The **unit** is a proposal. Today E depends on the evaluator, the rubric is ordinal, and no reference standard exists (Section 7). The paper presents the path to a standard and says plainly that it is unsolved.
- The **evidence** is limited to an internal-consistency simulation. The first real application, AI-assisted code changes, is specified as a pilot whose results are pending.

Our contributions are:

1. A metrological definition of the **um** as a unit of verified capability and verified comprehension, with the centimetre analogy, its limits and an uncertainty framework for E based on the GUM (Sections 3–4).
2. **Comprehension debt** as the central quantity, with its properties, accumulation, pay-down, relation to technical debt, and use as a governance signal (Section 5).
3. A **humanity-level reading**: the population debt `D_H` estimated from a representative sample with a confidence interval, and cumulative debt over a sequence of advances (Section 6).
4. A frank statement of the **central open problem**, the reference standard for E, with a proposed path: anchors, inter-rater calibration and a published reference set of calibrated advances (the *patrón*) (Section 7).
5. A first, honest **application and validation design** for AI-assisted code, with a simulation as consistency check and a pilot protocol with results pending (Sections 8–9).

## 2. Related Work

### 2.1 Metrology

We borrow the vocabulary and the discipline of metrology. The SI Brochure (BIPM, 2019) defines the units of the International System; for example, the metre is defined by fixing the numerical value of the speed of light in vacuum, and the brochure distinguishes the *definition* of a unit from its practical realization (*mise en pratique*). The centimetre is the metre with the decimal prefix centi (10⁻²). The International Vocabulary of Metrology (JCGM 200:2012, "VIM") defines the concepts we use: measurement unit (1.9), ordinal quantity (1.26), measurement reproducibility (2.25), measurement uncertainty (2.26), calibration (2.39), metrological traceability (2.41), measurement standard (5.1) and reference material (5.13). The Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008, "GUM") gives the framework we use for E: Type A and Type B evaluation of standard uncertainty, combined and expanded uncertainty. Its Supplement 1 (JCGM 101:2008) covers propagation of distributions by Monte Carlo simulation, which is relevant because D⁺ is a non-linear function of E (Section 5.2). Importantly, the VIM defines an ordinal quantity as one for which no algebraic operations among values exist, and defines the measurement unit for non-ordinal quantities; this is the first reason why a unit for E is a proposal and not a given (Section 7).

### 2.2 Prior uses of "comprehension debt"

The term and the underlying idea predate this paper. We searched the public web for prior uses (searches run in December 2026; not a systematic review). We found the following, in chronological order of publication date as we could establish it:

- **Kosmyna et al. (2025)** introduced "cognitive debt" for the effects of LLM-assisted essay writing, in a 54-participant EEG and behavioural study. The term is related but not identical and the domain is not code.
- **Gorman (2025)**, in a blog post dated 30 September 2025, wrote that when teams produce code faster than they can understand it, "it creates what I've been calling 'comprehension debt'", and described the debt as the extra time it takes to understand generated code before changing it. This is the earliest use of the exact term we found; we do not claim it is the earliest that exists.
- **Thiessen (2026)**, in a blog post dated 27 January 2026, reports an exchange in which a user asked Andrej Karpathy whether agentic coding accumulates "comprehension debt" and Karpathy replied that he loved the word and had not encountered it so far. We did not inspect the original posts, and we make no claim about who first used the term.
- **Storey (2026)**, in a blog post dated 9 February 2026, argues that "cognitive debt", "a term gaining traction recently", lives in the heads of developers rather than in the code.
- **Osmani (2026)**, in a blog post dated 14 March 2026, defines comprehension debt as "the growing gap between how much code exists in your system and how much of it any human being genuinely understands".
- **Ahmad (2026)**, in an arXiv preprint (April 2026, formatted for EASE 2026), studies comprehension debt in an undergraduate software engineering project through 621 reflective diaries from 207 students, and defines it as the growing gap between what a development team knows about its codebase and what it needs to understand to maintain it. The paper argues that it resides in the collective cognition of teams rather than in the code.
- **Shen and Tamkin (2026)** report randomized experiments in which developers learning a new library with AI assistance showed impaired conceptual understanding, code reading and debugging, which is empirical evidence that the comprehension side of the gap can be measured and can fall behind.

What these sources share is a qualitative or conceptual notion of a gap, usually at the level of a codebase or a team. What we have not found in them is a defined unit, an individually measured and uncertainty-bearing quantity, or an aggregation to a population with confidence intervals. UMAI is a proposal for that formalization; it relies on these works for the concept and the name. [CHECK: the search was not exhaustive and covered mostly blog posts and one arXiv paper; we have not found a peer-reviewed measurement-theoretic treatment, but one may exist. An ACM Queue article titled "From Technical Debt to Cognitive and Intent Debt" appeared in search results; we could not open it and have not cited it. The exact date and authorship of the earliest use of the term, and the byline of the Codemanship post (which we attribute to its author, Jason Gorman, from the site's about page; the page also shows a later date, 14 April 2026, presumably an update), are unconfirmed.]

### 2.3 Technical debt

The debt metaphor was introduced by Cunningham (1992): shipping immature code is like going into debt, acceptable only if repaid by rewriting. Kruchten et al. (2012) argue for treating technical debt as a managed quantity, relating it to deferred investment and risk. Comprehension debt borrows the metaphor but not the object: technical debt is a property of the code, its structure and its future cost of change, and it is repaid by changing the code; comprehension debt is a property of a person (and, aggregated, of a population) relative to an advance, and it is repaid by changing what people understand. The two interact, since poorly understood code is plausibly costlier to change, but they are different quantities measured in different places.

### 2.4 Evidence from AI-assisted programming

Vaithilingam et al. (2022) found that participants preferred Copilot but had trouble understanding, debugging and correcting generated code in a 24-participant study. Barke et al. (2023) described, through grounded theory with 20 programmers, acceleration and exploration modes in which the programmer evaluates and validates what the model suggests. Pearce et al. (2022) found about 40% of Copilot suggestions vulnerable in their scenarios, and Perry et al. (2023) found, in a 47-participant study, that participants with an assistant wrote significantly less secure code and were more likely to believe it secure. Shen and Tamkin (2026), above, add experimental evidence on understanding. These studies motivate the problem; none proposes a unit-based, per-person, per-advance measure of the gap. [CHECK: based on abstracts and public summaries; the "none proposes" claim needs a systematic search.]

### 2.5 Program comprehension, code review and teach-back

Program comprehension is a long-standing research area (Storey, 2006), and Xia et al. (2018) measured it in a field study with professional developers. Bacchelli and Bird (2013) found that understanding is the central challenge of modern code review. Teach-back, in which a person restates in their own words what was explained, comes from health communication: Schillinger et al. (2003) found that checking patients' recall or comprehension was rare and associated with better glycaemic control, and Talevski et al. (2020) reviewed implementation and impacts. Using teach-back to measure a person's comprehension of an AI advance, and of code in particular, is to our knowledge untested.

### 2.6 Scales, agreement and sampling

Stevens (1946) distinguished nominal, ordinal, interval and ratio scales, and the distinction matters because a 0–4 rubric is ordinal by construction. Rasch (1960) models responses to test items so that person ability and item difficulty are placed on a common interval-like scale, a candidate route for E (Section 7). Cohen (1960) introduced kappa and Cohen (1968) its weighted form for ordinal ratings. For estimating a population mean from a sample, we rely on standard survey sampling (Cochran, 1977; Lohr, 2021).

### 2.7 Other measures of AI progress

Capability benchmarks such as GSM8K (Cobbe et al., 2021) and MATH (Hendrycks et al., 2021) have objective answers and are natural sources for C outside code. Technology Readiness Levels (Mankins, 1995) are a precedent for an ordinal maturity measure. Interpretable ML argues for rigorous evaluation of explanations (Doshi-Velez and Kim, 2017), human-AI guidelines ask that systems support understanding (Amershi et al., 2019), and governance frameworks call for documentation and oversight (NIST, 2023; European Parliament and Council, 2024). UMAI complements these; it does not replace any of them and does not certify compliance with them.

## 3. The um as a Unit of Measurement

### 3.1 Quantities and scale

UMAI concerns two quantities of the same kind, expressed on one bounded scale from 0 to 100:

- **Verified capability `C`:** what an AI advance verifiably does, with respect to its specified goal. It does not depend on who is measured.
- **Verified comprehension `E`:** how well a given person understands that advance. It depends on the person.

**Definition (proposed).** The **um** is one hundredth of the interval between two reference states defined for every advance: the null state (0 um) and the complete state (100 um). For `C`, the null state is "no specified verification passes" and the complete state is "all verifications of the specified goal pass". For `E`, the null state is "the person cannot explain the advance at all" and the complete state is "the person reproduces the advance from scratch and anticipates its failures and edge cases" (rubric level 4). The intermediate rubric levels are anchored at 25, 50 and 75 um (Section 4.2). The symbol is **um**, written in lower case with a space after the number, as in "75 um".

The structure parallels the centimetre, which is one hundredth of the metre. The difference is that the metre is defined by a physical constant, whereas the um is defined by a convention over reference states and anchors; this is permitted (the VIM defines a measurement unit as defined and adopted by convention) but it makes the realization the weak point (Section 7). [CHECK: the symbol "um" is commonly typed in plain text for the micrometre (µm); a final symbol may need to differ to avoid ambiguity.]

### 3.2 What a metrological standard requires

Table 1 sets out the analogy and, in the last column, where UMAI stands today.

**Table 1.** The centimetre and the um.

| Element | Centimetre (SI) | um (proposal) | Status for the um |
|---|---|---|---|
| Quantity | length | verified capability and comprehension, dimension one, bounded 0–100 | defined (Section 3.1) |
| Definition | the metre is fixed by the speed of light; 1 cm = 10⁻² m | 1 um = 1/100 of the interval between two reference states, by convention | proposed |
| Realization (*mise en pratique*) | rulers, interferometry | verification suite for C; teach-back plus rubric for E | protocol specified, not validated |
| Reference standard | national and international measurement standards | a published reference set of calibrated advances (the *patrón*) | **does not exist** |
| Traceability | an unbroken calibration chain to the SI | a chain from a rater's scores to the *patrón* | **not established** |
| Reproducibility | the same length is obtained anywhere | the same E for the same person and advance across raters and sites | only simulated |
| Uncertainty | evaluated per the GUM | E uncertainty budget (Section 4.4) | framework only, no estimates |

### 3.3 Where the analogy breaks

Three differences must be kept in view. First, the measurand of E is the state of a person, and the instrument is, in part, another person (the rater); a length does not change when it is measured, but a person's comprehension can change during teach-back. Second, the VIM treats ordinal quantities as ones for which no algebraic operations exist; the rubric levels are ordinal, and mapping them to 0, 25, 50, 75 and 100 um, averaging raters and subtracting `E` from `C` all assume equal intervals. That assumption is part of the proposal and has not been validated (Section 7). Third, summing um across different advances (Section 6.4) assumes that advances are commensurable in weight; this is also unresolved.

## 4. The Measurement Act: One Human, One Advance

Every measurement in UMAI concerns exactly one person and one advance. Every individual score belongs to one person and one advance, and scores must not be pooled across people except through the aggregation of Section 6.

### 4.1 Capability

1. Freeze the advance as an immutable artifact (for code, a commit hash or patch).
2. Run the verification (tests, commands, observable results).
3. Set `C` to the percentage of verifications that pass; for flaky tests run three times and use the worst run.
4. Record the command and its output as evidence.

`C` is only as meaningful as the verification suite; weak tests inflate it, which is a validity problem and not an uncertainty one.

### 4.2 Comprehension: teach-back and rubric

The person being measured explains the advance with no AI assistant and no help; an interviewer asks follow-up questions; the person restates it in their own words; the session is recorded; two or more independent raters, blind to `C`, score it on the 0–4 rubric. The score of one rater is `25 × level`, and `E` is the mean over raters.

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 um | Does not explain the advance. |
| 1 | 25 um | Names what was done, but not where or why. |
| 2 | 50 um | Explains partially and needs help. |
| 3 | 75 um | Explains fully and without help: what, where and why. |
| 4 | 100 um | Reproduces it from scratch and anticipates failures or edge cases. |

Anchors, one worked example per level, are published so that raters share a reference. For "add email validation to a form": level 0 says "I don't know what changed"; level 1 says "a validation was added" with no location or reason; level 2 explains it only with guiding questions; level 3 points to the file, function and reason unaided; level 4 rewrites it from scratch and mentions edge cases such as uppercase letters or invalid domains.

### 4.3 The advance and the debt

For person `p` and advance `a`:

```
A(p, a) = min( C(a), E(p, a) )
D(p, a) = C(a) − E(p, a)
```

`D` is signed. Section 5 defines the debt proper, `D⁺`, and the surplus. The record of one measurement (Appendix A) stores the diff, the verification, the explanation, the levels from each rater, `E`, `A` and `D`.

### 4.4 Uncertainty of E (GUM framework)

Following the GUM, the result is stated as a value with a standard uncertainty, not as a bare number. For one measurement of `E`, we model the measurand as the person's comprehension of the advance and list the uncertainty components:

1. **Rater variability (Type A):** the spread of the `R` raters' scores, `u_A = s / √R`, where `s` is the sample standard deviation of the `25 × level` scores. With two raters this has a single degree of freedom and is itself very uncertain, so we use it as a per-measurement indication and rely on the pooled weighted kappa across measurements for the reliability claim.
2. **Resolution (Type B):** the levels are integers, so the mean of `R` raters moves in steps of `25/R` um. Treating the true value as uniformly distributed in a rectangular interval of half-width `12.5/R` um (GUM, rectangular distribution), the standard uncertainty is `u_res = 12.5 / (R √3)`. For `R = 2`, `u_res ≈ 3.6 um`. This is a lower bound, since it ignores everything else.
3. **Interviewer and session effects (Type A or B):** different interviewers, different days, fatigue, rehearsal. Estimated only from repeated sessions, which the pilot does not yet include.
4. **Anchor drift and rater calibration bias (Type B):** the part of the error shared by all measurements made with the same raters, which does not average out across people. It can only be bounded by calibration against a reference standard (Section 7).

If the components are uncorrelated, the combined standard uncertainty is `u_c(E) = √(Σ u_i²)`, and the expanded uncertainty is `U = k · u_c` with coverage factor `k = 2` as a conventional approximation to about 95% coverage, which the GUM treats with care when degrees of freedom are small. For the debt, if `C` and `E` are independent, `u²(D) = u²(C) + u²(E)`, where `u(C)` is declared by the verification protocol. Because `D⁺` is a non-linear function (a clamp), its distribution should be propagated by the Monte Carlo method of JCGM 101:2008 rather than by the linear formula near zero. **No estimate of these components exists yet;** this section is a framework, not a result.

## 5. Comprehension Debt

### 5.1 Definition

For person `p` and advance `a`, the **comprehension debt** is the part of verified capability that the person cannot account for:

```
D+(p, a) = max( 0, C(a) − E(p, a) )        [um, 0 to 100]
S(p, a)  = max( 0, E(p, a) − C(a) )        [um, comprehension surplus]
D(p, a)  = C(a) − E(p, a) = D+(p, a) − S(p, a)
```

We write `D⁺` for the debt proper and `D` for the signed gap. The signed form is kept for reporting, because a surplus is informative: a person who understands more than the verification warrants points to a weak verification suite or to an advance that is smaller than it looks.

**Why clamp.** Understanding one advance does not pay the debt of another, so a surplus on advance `a` must not offset a debt on advance `b`. For that reason accumulation, population estimates and the decision lock use `D⁺`, not `D`. The clamp has a statistical cost: when the true debt is near zero, measurement noise on `E` makes the mean of `D⁺` biased upwards, so reports should give both the signed mean and the clamped mean and use Monte Carlo propagation for intervals near zero (Section 4.4).

### 5.2 Properties

1. **Bounded and in um.** `0 ≤ D⁺ ≤ 100` um, with `D⁺ = 0` if and only if `E ≥ C`.
2. **Monotone.** `D⁺` does not decrease when `C` rises and does not increase when `E` rises.
3. **No capability, no debt.** If `C = 0`, then `D⁺ = 0`: an advance that does nothing creates no debt.
4. **Identity.** `A = min(C, E) = C − D⁺`, so the counted advance is capability minus debt. A person has understood exactly the part of the advance that is not debt.
5. **Additive over advances for one person**, `Σ_k D⁺(p, a_k)`, subject to the commensurability caveat of Section 3.3.
6. **Not a property of the code.** It is defined by a person's explanation, not by the code's structure, and it can change without any change to the code (Section 5.4).

### 5.3 How it accumulates

Debt is incurred when an advance is adopted faster than people understand it: `C` jumps at release while `E` grows only through reading, teaching, use and explanation. Over a sequence of advances the debt of a person (and, in Section 6, of a population) is the sum of the outstanding debts. Whether understanding of earlier advances makes later ones easier (the analogue of repaying principal reduces interest) or whether debt compounds is a hypothesis; we do not model it here. Understanding can also decay; this is an untested assumption of the pay-down definition below, which requires re-measurement.

### 5.4 Paying it down

Paying down the debt of an advance means raising `E` for that advance, measured again with the same protocol: education, documentation, explanations, tutoring, interpretability tools, or reading and reproducing the work. The pay-down of person `p` on advance `a` between times `t₀` and `t₁` is `D⁺(p, a; t₀) − D⁺(p, a; t₁)`. To avoid rewarding memorization of the rubric, re-measurement should use an alternative form of the criterion questions (Section 8). Debt can also be reduced by lowering `C` (not deploying the advance), which is what the decision lock does.

### 5.5 Difference from technical debt

Technical debt is a property of the code and is repaid by changing the code (Cunningham, 1992; Kruchten et al., 2012). Comprehension debt is a property of a person relative to an advance and is repaid by changing what the person understands. A codebase can have no technical debt and large comprehension debt, which is the "clean code, green tests, nobody understands it" situation described by practitioners (Section 2.2), and the reverse is possible too.

### 5.6 Use as a governance signal: the decision lock

Before an advance is accepted by a person, UMAI applies four conditions, and all must hold:

1. **Necessary:** it solves a real, current problem.
2. **Implementable:** the environment, dependencies, permissions and time exist.
3. **Comprehensible:** it can be explained step by step, and the person can restate it in their own words.
4. **Reversible:** if it fails, it can be undone without harm.

The lock issues one of three verdicts: **advance** (all four conditions hold and the measured debt is within a tolerance `τ`), **pause** (information is missing or `D⁺ > τ`: list what is missing and pay down the debt first), **reject** (not necessary, or not implementable or comprehensible now). The tolerance `τ` is a policy parameter, not a measured one; an illustrative default is one rubric level, `τ = 25 um`. At the population level, the same logic can gate a broader release: for instance, to pause adoption of an advance while the upper confidence limit of `D_H` (Section 6) exceeds a threshold set by whoever is responsible for the decision. These are candidate uses; none has been tested.

## 6. Humanity-Level Reading

### 6.1 From one person to a population

"Humanity's comprehension debt" for an advance is the expected debt over the people for whom the advance matters. We define it for a stated **target population** `Π_a` of size `N` (for example, "adult professional software developers in a given country"); "humanity" is the limiting case and no real estimate will be for all people. The **population comprehension debt** is

```
D_H(a) = (1/N) Σ_{p in Π_a} D+(p, a)
```

and similarly `A_H(a)` and `E_H(a)`. This is an aggregate of individual measurements. It is not a measure of a team and it is not defined by a team's collective cognition.

### 6.2 Estimation from a sample

Draw a sample of `n` people from the target population with a documented sampling frame. Under simple random sampling the estimator is the sample mean

```
d̂ = (1/n) Σ_i D+(p_i, a)
SE(d̂) = (s / √n) · √(1 − n/N)
CI 95% = d̂ ± t(n−1, 0.975) · SE(d̂)
```

where `s` is the sample standard deviation of `D⁺` and the last factor is the finite-population correction (negligible for large `N`). For stratified or otherwise complex designs the weighted estimators and variance formulas of Cochran (1977) and Lohr (2021) apply. The sampling interval covers the variability between people, including their independent measurement noise. It does not cover errors shared across all measurements, such as rater calibration bias or anchor drift. These are added as a systematic component `u_sys` estimated from calibration against the reference standard (Section 7), giving `u_c²(d̂) = SE² + u_sys²`. Reports should also give the share of the population with `D⁺ > τ` as a proportion with its interval.

As an illustration of the required sample size: if the standard deviation of `D⁺` were 30 um (assumed, not estimated) and the desired half-width of the 95% interval were 5 um, about `(1.96 × 30 / 5)² ≈ 139` people would be needed, before any adjustment for non-response or design effects.

### 6.3 Measurement burden and representativeness

Every person in the sample must be measured on the same advance with the same protocol, and the measurement takes a recorded teach-back session scored by raters. That is expensive, and the representativeness of the sample is a design problem in its own right (non-response, self-selection, rater capacity). The estimate is only as good as the frame, and it is valid only for the target population stated.

### 6.4 Cumulative debt over a sequence of advances

Let `a₁, …, a_T` be advances released in order. Define the cumulative capability, the cumulative human-understood progress and the cumulative debt of the population by

```
C_cum(t) = Σ_{k<=t} C(a_k)
A_cum(t) = Σ_{k<=t} A_H(a_k)
D_cum(t) = Σ_{k<=t} D_H(a_k) = C_cum(t) − A_cum(t)
```

The identity follows from `A = C − D⁺` for each person and the linearity of the expectation. Plotting `C_cum` and `A_cum` against time gives a curve of AI progress against human understanding, and the distance between the curves is the cumulative comprehension debt (Figure 1). We distinguish *incurred* debt, measured when the advance is released, from *outstanding* debt at time `t`, measured with the most recent re-measurement, so that education that pays debt down shows up as a narrower gap. Summing across advances treats each advance's full scale as equal weight; whether advances can be weighted commensurably is unresolved (Section 3.3).

![Schematic: capability curve above the human-understanding curve; the gap is the cumulative comprehension debt. Hypothetical shapes, not data.](fig-debt-curve.png)

**Figure 1.** Schematic of the proposed curve. The shapes are hypothetical and no data underlie them.

## 7. The Central Open Problem: A Reference Standard for E

A centimetre gives the same length everywhere because every ruler can be traced to a common standard. E does not yet have this property. **This is the central unsolved problem of the proposal.** It has four parts.

1. **Rater dependence.** The same explanation can receive different levels from different raters, interviewers or sites. Weighted kappa measures this (Cohen, 1968); we adopt quadratic-weighted kappa on the 0–4 levels with a working reliability threshold of 0.7, which is a convention and not a proof of reproducibility. Agreement between two raters from one lab does not establish agreement between labs.
2. **Ordinal scale.** The rubric yields an ordinal quantity (VIM 1.26; Stevens, 1946). Treating the levels as equally spaced in um is an assumption. A candidate route is to estimate person and item parameters from many responses to standardized comprehension questions on a common scale with item-response models such as the Rasch model (Rasch, 1960), and to check whether the levels are equally spaced on that scale.
3. **Anchors.** Published worked examples at each level reduce rater variation but are examples, not a standard.
4. **No reference standard and no traceability.** Metrological traceability requires a calibration hierarchy back to a reference (VIM 2.41, 5.1). We have none.

**Proposal: a published reference set, the *patrón*.** The path to a standard that we propose is a public, versioned set of **calibrated advances**: for each reference advance, its frozen artifact and verification suite (fixing `C`), a standard set of criterion questions with answer keys, and a bank of recorded teach-back explanations whose levels were established by a panel of expert raters, with the dispersion of the panel's scores published. The set would play the role of a reference material (VIM 5.13): raters and sites calibrate by scoring the *patrón* and report their bias and spread relative to it; their uncertainty budgets (Section 4.4) then include a calibration term; and agreement between sites is checked by having each score the same reference explanations. This would give an operational meaning to traceability and to a shared definition of 25, 50, 75 and 100 um. We do not claim that this is sufficient, that the construct will survive the exercise, or that a stable standard is attainable. The *patrón* does not exist, the panel has not been convened, and whether human comprehension can support a unit at all is an empirical question.

## 8. First Application: AI-Assisted Code Changes

Software changes written with an AI assistant are the first and most measurable application, and the setting of the pilot. They are measurable because `C` is objective (tests), the advance is a frozen artifact, the person who accepted it is identifiable, and a body of evidence shows the gap exists (Section 2.4). The unit is not restricted to code; Section 13 lists other domains.

### 8.1 Hypotheses

- **H1, reliability:** two independent raters score `E` consistently (quadratic-weighted kappa ≥ 0.7).
- **H2, discriminant validity:** `A` separates changes that the person being measured does understand from those the person does not better than `C` alone (higher AUC), against an independent criterion.
- **H3, added value:** `D⁺` identifies changes that `C` overcounts (high `C`, low comprehension).

### 8.2 Simulation as an internal-consistency check

We simulate 400 changes per scenario with a fixed seed (20261212). Each change has a latent comprehension state that determines a true rubric level; two synthetic raters observe that level with independent noise and `E` is the mean of their scores. In the **coupled** scenario capability depends on the true level; in the **decoupled** scenario it is independent of it. The simulation checks that the arithmetic of `A` and `D`, the quadratic kappa and the AUC code behave as expected on data of known structure. It cannot validate the unit, for two reasons that follow from its construction: the latent label is read almost directly by `E`, and in the decoupled scenario `C` is independent of the label by design, so the AUC values are properties of the generator. It uses the signed `D`; it does not simulate the population estimator of Section 6.

### 8.3 Independent criterion and the pilot protocol

A real validation needs a comprehension measure that is not the teach-back score itself, or H2 and H3 would be circular. The pilot, specified in the repository under `pilot/`, is the **first calibration study**:

- **Sample:** 20–30 real AI-assisted code changes from at least 3 developers and 2 repositories or domains, with the code owner's consent, including some changes with failing verifications so that `C` is not constant (if every `C = 100`, AUC(C) is 0.5 by construction).
- **Raters and blinding:** two raters score every recorded teach-back independently, blind to `C`, to the criterion result and to each other; the interviewer is not a rater.
- **Criterion:** someone other than the person and the raters writes five behaviour-prediction questions about the change, with an answer key, before the sessions; the change is labelled *understood* if at least 4 of 5 answers are correct, a threshold fixed in advance.
- **Analysis (`pilot/analyze.py`):** quadratic-weighted kappa between raters (H1); AUC of `C`, `E` and `A` for the criterion with bootstrap intervals (H2); share of criterion-negative changes with `C ≥ 75` that `A` does not count (H3); and the distribution of `D` and `D⁺`.
- **Decision rules:** if kappa < 0.7, recalibrate the anchors and repeat; if AUC(A) does not exceed AUC(C), or `E` does not predict the criterion, the unit must be redesigned.

The pilot is a convenience sample used to calibrate the rubric. It does not estimate a population debt (Section 6) and, with 20–30 changes, it is exploratory with wide intervals.

### 8.4 Math scaffold

The repository includes a scaffold for a math pilot (ten original verified problems and twenty GSM8K problems, Cobbe et al., 2021) with an interactive scoring assistant. Every solution is correct (`C = 100`), so only `E` varies. No ratings have been collected; the evaluations file is an empty template.

## 9. Results

### 9.1 Simulation (consistency check)

Table 2 reports the simulation, which checks internal consistency and is not evidence of validity. The simulated inter-rater kappa exceeds 0.85 in both scenarios, as expected from the noise level chosen. Under decoupling `C` has AUC 0.477 and `A` 0.985; under coupling the two are comparable (0.988 and 0.983). In the decoupled scenario 62.0% of non-comprehended changes had `C ≥ 75` and `A` stopped counting 99.0% of them; in the coupled scenario the figures were 23.0% and 89.5%. These are properties of the generator.

**Table 2.** Simulation results (N = 400 per scenario, seed 20261212; reproduced with `validation/simulate.py`, output identical to the v0.1.0 files).

| Scenario | kappa(E) | AUC(C) | AUC(A) | C overcount | Corrected by A |
|---|---|---|---|---|---|
| Decoupled | 0.859 | 0.477 | 0.985 | 62.0% | 99.0% |
| Coupled | 0.862 | 0.988 | 0.983 | 23.0% | 89.5% |

### 9.2 Real pilot

**Pending.** No pilot has been run and no pilot data exist.

| Quantity | Result |
|---|---|
| Number of changes | pending |
| Weighted kappa between raters (H1) | pending |
| AUC(C), AUC(E), AUC(A) for the criterion (H2) | pending |
| Share of overcounted changes corrected by A (H3) | pending |
| Uncertainty budget for E (Section 4.4) | pending |
| Population debt `D_H` with confidence interval (Section 6) | not attempted |

### 9.3 Illustrative case (hypothetical)

Consider two people and one AI-generated change that passes its tests (`C = 100 um`). Person 1 explains it at level 4 (`E = 100 um`) and person 2 at level 1 (`E = 25 um`). Then `A = 100` and `D⁺ = 0` for person 1, and `A = 25` and `D⁺ = 75` for person 2. If these were the only two people sampled, the sample mean debt would be 37.5 um, with an interval too wide to be useful at that sample size. The numbers are invented to show the computation and are not data.

## 10. Discussion

The proposal reframes progress as a pair of quantities and gives their difference a name and a unit, so that the question "how far ahead of human understanding is this advance, and is the gap growing?" can in principle be answered with a number and an uncertainty. If a reference standard for E can be built, three things follow: debts of different advances and different populations become comparable; education and explanation get an explicit measure of effect (pay-down); and governance has a signal grounded in measurement rather than in opinion.

The proposal also has costs and risks. The measurement is expensive (a recorded session per person per advance). The unit may turn out to be unattainable if comprehension cannot be measured on an interval scale. And a number invites use: a debt figure can be gamed, used to rank people, or used to argue that an advance is "understood" because a sample is trained to pass the test. The simulation does not address any of these. A practical variant in which the person explains the change to a reviewer as part of the pull request is a candidate for later study.

## 11. Limitations and Threats to Validity

- **No empirical validation.** The only numbers are from a simulation that encodes the framework's premise.
- **Unsolved standard.** E has no reference standard, no traceability and no uncertainty estimates (Sections 4.4 and 7).
- **Ordinal rubric.** Mapping to um, averaging and subtraction assume equal intervals.
- **Circularity risk.** If the criterion is close to the teach-back, a positive result would be partly tautological; hence the third-party criterion.
- **Gaming and rehearsal.** Teach-back can be gamed by memorization or rehearsed explanations, and a fluent explanation may not reflect the ability to modify the code.
- **Capability depends on tests.** `C` is only as strong as the verification suite.
- **Commensurability.** Summing um across advances assumes comparable weights.
- **Sampling.** Population estimates need a defined target population, a sampling frame and handling of non-response; none is built.
- **Small pilot.** 20–30 changes give wide intervals.
- **Prior art and related work.** The search for prior uses of "comprehension debt" and the related work are not systematic reviews (see the [CHECK] notes).

## 12. Ethics, Consent and Privacy

UMAI measures an individual human's comprehension, so its scores concern identifiable people. **Individual scores must not be used to rank, evaluate, rate or punish people**; they exist to measure the gap and to guide education and governance of advances. Measuring people, whether in a pilot or in a population sample, requires **informed consent**: participants must be told what is measured, who sees the recorded sessions and scores, how long they are kept, and that they may withdraw. **Privacy:** recordings and scores are personal data; they should be pseudonymized, access restricted, retention limited, and published only in aggregate or with explicit consent. A population estimate must not allow re-identification of individuals, which needs particular care for small or distinctive populations. Code from third parties or employers must only be used with permission. Raters and analysts should see disaggregated results only as far as the analysis requires. UMAI does not certify safety or compliance: it measures whether an advance is verified and understood, which is necessary but not sufficient for responsible deployment.

## 13. Future Work

The next steps are, in order: run the pilot of Section 8.3 and report the results whatever they are; test whether the rubric levels are equally spaced on a Rasch-type scale; build and publish a first version of the *patrón* and run an agreement study across raters and sites; estimate the uncertainty budget for E; and design and run a small population sample for a single code-change advance with the estimator of Section 6.

Beyond code, the same construct could in principle apply to other advances for which capability can be verified and understanding can be elicited, for example scientific results, medical AI systems or public-policy uses of AI. We make no claims about these domains here; they would each need their own verification protocol for `C`, their own anchors, and their own target populations. The original ambition of v0.1.0, a general unit of AI progress that counts an advance only when it is verifiable and comprehensible, is the long-term goal of which this paper is a first, partial step.

## References

Ahmad, M. O. (2026). Comprehension Debt in GenAI-Assisted Software Engineering Projects. *arXiv:2604.13277* (preprint; the paper lists the 30th International Conference on Evaluation and Assessment in Software Engineering, EASE 2026, as its venue). https://arxiv.org/abs/2604.13277

Amershi, S., Weld, D., Vorvoreanu, M., et al. (2019). Guidelines for Human-AI Interaction. *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*.

Bacchelli, A., and Bird, C. (2013). Expectations, Outcomes, and Challenges of Modern Code Review. *Proceedings of the 35th International Conference on Software Engineering (ICSE 2013)*. https://doi.org/10.1109/ICSE.2013.6606617

Barke, S., James, M. B., and Polikarpova, N. (2023). Grounded Copilot: How Programmers Interact with Code-Generating Models. *Proceedings of the ACM on Programming Languages (OOPSLA)*. https://doi.org/10.1145/3586030

BIPM (2019). *The International System of Units (SI)*, 9th edition (SI Brochure; version 4.01 revised June 2026). Bureau International des Poids et Mesures. https://doi.org/10.59161/AUEZ1291

Cobbe, K., Kosaraju, V., Bavarian, M., et al. (2021). Training Verifiers to Solve Math Word Problems. *arXiv:2110.14168*.

Cochran, W. G. (1977). *Sampling Techniques* (3rd ed.). New York: John Wiley & Sons.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46.

Cohen, J. (1968). Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit. *Psychological Bulletin*, 70(4), 213–220. https://doi.org/10.1037/h0026256

Cunningham, W. (1992). The WyCash Portfolio Management System (Experience Report). *Addendum to the Proceedings of OOPSLA '92*. https://doi.org/10.1145/157709.157715

Doshi-Velez, F., and Kim, B. (2017). Towards a Rigorous Science of Interpretable Machine Learning. *arXiv:1702.08608*.

European Parliament and Council (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (AI Act).

Gorman, J. [Codemanship's Blog] (2025, 30 September). Comprehension Debt: The Ticking Time Bomb of LLM-Generated Code. https://codemanship.wordpress.com/2025/09/30/comprehension-debt-the-ticking-time-bomb-of-llm-generated-code/

Hendrycks, D., Burns, C., Kadavath, S., et al. (2021). Measuring Mathematical Problem Solving With the MATH Dataset. *arXiv:2103.03874*.

JCGM 100:2008. *Evaluation of measurement data: Guide to the expression of uncertainty in measurement* (GUM 1995 with minor corrections). Joint Committee for Guides in Metrology. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

JCGM 101:2008. *Evaluation of measurement data: Supplement 1 to the "Guide to the expression of uncertainty in measurement": Propagation of distributions using a Monte Carlo method*. https://www.bipm.org/en/doi/10.59161/jcgm101-2008

JCGM 200:2012. *International vocabulary of metrology: Basic and general concepts and associated terms (VIM)*, 3rd edition (2008 version with minor corrections). https://doi.org/10.59161/jcgm200-2012

Kosmyna, N., Hauptmann, E., Yuan, Y. T., Situ, J., Liao, X.-H., Beresnitzky, A. V., Braunstein, I., and Maes, P. (2025). Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task. *arXiv:2506.08872*. https://arxiv.org/abs/2506.08872

Kruchten, P., Nord, R. L., and Ozkaya, I. (2012). Technical Debt: From Metaphor to Theory and Practice. *IEEE Software*, 29(6), 18–21. https://doi.org/10.1109/MS.2012.167

Lohr, S. L. (2021). *Sampling: Design and Analysis* (3rd ed.). Chapman and Hall/CRC. https://doi.org/10.1201/9780429298899

Mankins, J. C. (1995). Technology Readiness Levels: A White Paper. NASA.

NIST (2023). Artificial Intelligence Risk Management Framework (AI RMF 1.0). *NIST AI 100-1*.

Osmani, A. (2026, 14 March). Comprehension Debt - the hidden cost of AI generated code. https://addyosmani.com/blog/comprehension-debt/

Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., and Karri, R. (2022). Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions. *2022 IEEE Symposium on Security and Privacy*. https://arxiv.org/abs/2108.09293

Perry, N., Srivastava, M., Kumar, D., and Boneh, D. (2023). Do Users Write More Insecure Code with AI Assistants? *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS '23)*. https://doi.org/10.1145/3576915.3623157

Rasch, G. (1960). *Probabilistic Models for Some Intelligence and Attainment Tests*. Copenhagen: Danmarks Pædagogiske Institut.

Schillinger, D., Piette, J., Grumbach, K., et al. (2003). Closing the Loop: Physician Communication With Diabetic Patients Who Have Low Health Literacy. *Archives of Internal Medicine*, 163(1), 83–90. https://doi.org/10.1001/archinte.163.1.83

Shen, J. H., and Tamkin, A. (2026). How AI Impacts Skill Formation. *arXiv:2601.20245*. https://arxiv.org/abs/2601.20245

Stevens, S. S. (1946). On the Theory of Scales of Measurement. *Science*, 103(2684), 677–680. https://doi.org/10.1126/science.103.2684.677

Storey, M.-A. (2006). Theories, tools and research methods in program comprehension: past, present and future. *Software Quality Journal*, 14(3), 187–208. https://doi.org/10.1007/s11219-006-9216-4

Storey, M.-A. (2026, 9 February). How Generative and Agentic AI Shift Concern from Technical Debt to Cognitive Debt. https://margaretstorey.com/blog/2026/02/09/cognitive-debt/

Talevski, J., Wong Shee, A., Rasmussen, B., Kemp, G., and Beauchamp, A. (2020). Teach-back: A systematic review of implementation and impacts. *PLoS ONE*, 15(4), e0231350. https://doi.org/10.1371/journal.pone.0231350

Thiessen, R. (2026, 27 January). Comprehension Debt. https://reubenthiessen.com/2026/01/27/comprehension-debt.html

Vaithilingam, P., Zhang, T., and Glassman, E. L. (2022). Expectation vs. Experience: Evaluating the Usability of Code Generation Tools Powered by Large Language Models. *Extended Abstracts of the 2022 CHI Conference on Human Factors in Computing Systems (CHI EA '22)*. https://doi.org/10.1145/3491101.3519665

Xia, X., Bao, L., Lo, D., Xing, Z., Hassan, A. E., and Li, S. (2018). Measuring Program Comprehension: A Large-Scale Field Study with Professionals. *IEEE Transactions on Software Engineering*, 44(10), 951–976. https://doi.org/10.1109/TSE.2017.2734091

## Appendix A. Record Example

```json
{
  "id": "umai-2026-0001",
  "date": "2026-12-12T10:00:00Z",
  "change": "Add email validation to the sign-up form",
  "diff": "commit:abc1234",
  "verification": { "command": "npm test -- signup", "result": "pass", "C": 100 },
  "explanation": [
    "A function was added that checks the email format before submitting.",
    "It is called from the form when the user tries to sign up.",
    "If the email is invalid, a message is shown and the form is not submitted."
  ],
  "teach_back": { "level": 3, "evaluator": "evaluator-1", "E": 75 },
  "A": 75,
  "D": 25,
  "notes": "Understands the flow; does not yet anticipate edge cases."
}
```

This is an illustrative example, not pilot data. The record belongs to one person and one advance.

## Appendix B. Notation

| Symbol | Meaning |
|---|---|
| um | the unit (Section 3) |
| `C(a)` | verified capability of advance `a`, 0–100 um |
| `E(p, a)` | verified comprehension of person `p` about advance `a`, 0–100 um |
| `A(p, a)` | `min(C, E)` |
| `D(p, a)` | `C − E` (signed) |
| `D⁺(p, a)` | `max(0, C − E)`, the comprehension debt |
| `S(p, a)` | `max(0, E − C)`, the comprehension surplus |
| `Π_a`, `N` | target population for advance `a` and its size |
| `D_H(a)` | population comprehension debt, mean of `D⁺` over `Π_a` |
| `C_cum`, `A_cum`, `D_cum` | cumulative capability, understood progress and debt over a sequence of advances |
| `τ` | debt tolerance of the decision lock (policy parameter) |

## Appendix C. Changes from v0.1.0

- The unit is now presented as a proposed metrological standard (um) for the gap between AI progress and human understanding; comprehension debt is the central concept.
- New: formal definition of the um, the centimetre analogy and its limits, GUM-based uncertainty framework for E, the humanity-level reading (population debt, sampling and cumulative curve), and the reference-standard problem with the proposed *patrón*.
- AI-assisted code changes are the first application and the pilot setting, not the scope. The general framing is long-term future work.
- The simulation is an internal-consistency check, not evidence of validity; all numbers are unchanged and were reproduced.
- Related work extended with verified references, including prior uses of "comprehension debt".
- Pilot protocol (`pilot/`) kept as the first calibration study; results pending.
- Individual scores belong to one person and one advance; the population estimate is an aggregate of individual measurements, not a team metric.
