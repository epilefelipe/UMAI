# UMAI: A Unit Metric for Human Comprehension of AI-Assisted Changes

**Author:** Felipe Antonio Abarzúa Herrera — Independent researcher, Chile

**ORCID:** [0009-0009-2060-8287](https://orcid.org/0009-0009-2060-8287) · **Contact:** felipe.abarzuah@gmail.com

**Version:** v0.2.0 (draft) — December 2026

**Previous version:** v0.1.0, DOI [10.5281/zenodo.25133223](https://doi.org/10.5281/zenodo.25133223) (*"UMAI: A Unit Metric for Verifiable and Comprehensible AI Progress"*)

**License:** CC BY 4.0

**Availability:** https://github.com/epilefelipe/UMAI

## Abstract

Developers increasingly accept code written by AI assistants, and user studies report that people have trouble understanding and debugging that code and can be more confident in it than its security warrants. Passing tests shows that a change works; it does not show that the person who accepted it understands it. We present **UMAI** (*Unit Metric AI*), a unit that measures how well **an individual human** understands each AI-assisted code change. For each code change, UMAI records verified capability (C, the share of verifications that pass) and verified comprehension (E, that person's teach-back explanation of the change, scored by independent raters on a 0–4 rubric mapped to 0–100). Each score belongs to one person and one change. The counted advance is `A = min(C, E)`, the difference `D = C − E` is that person's *comprehension debt* for the change, and a decision lock issues one of three verdicts: advance, pause or reject. We specify the measurement protocol, the per-change record and the four conditions behind the lock (necessary, implementable, comprehensible, reversible).

Evidence is limited, and we say so. A synthetic simulation (seed 20261212, N = 400 per scenario) is used only as an internal-consistency and sanity check of the metric's arithmetic and of the kappa and AUC code. It is not evidence of validity: the simulated non-comprehension is read almost directly by E, so a high AUC for A when capability is independent of comprehension (0.985 vs. 0.477 for C) follows from the construction. In the coupled scenario A and C discriminate about equally (0.983 vs. 0.988), and the simulated inter-rater kappa is 0.859 and 0.862. We therefore specify a pilot with 20–30 real AI-assisted code changes, two blind raters and an independent comprehension criterion. **The pilot has not been run and no pilot results exist yet.** The general idea of measuring AI progress by what an individual human can verify and understand is kept as future work.

**Keywords:** human comprehension, AI-assisted programming, comprehension debt, program comprehension, teach-back, code review, human-in-the-loop, verification.

## 1. Introduction

AI coding assistants are widely used to write code that developers then commit. The assistants are useful, but their output is accepted under a specific risk: the developer may not understand what was accepted. Studies of assistants report that programmers had difficulty understanding, debugging and correcting generated code (Vaithilingam et al., 2022), that programmers must actively validate what the model suggests (Barke et al., 2023), that participants with an assistant wrote significantly less secure code while being more likely to believe it was secure (Perry et al., 2023), and that a large share of generated code in security-relevant scenarios was vulnerable (Pearce et al., 2022). A change can pass its tests and still be one that the person who accepted it cannot explain.

The usual signals do not capture this. Tests and benchmarks answer *does it work?*. Code review is, in practice, mostly an exercise in understanding the change (Bacchelli and Bird, 2013), but it rarely produces a recorded, comparable measure of how well the person who accepted the change understands it. Technical debt (Cunningham, 1992; Kruchten et al., 2012) describes the future cost of expedient design decisions, not the gap between what the code does and what the person who accepted it can explain.

This paper proposes **UMAI** (*Unit Metric AI*, originally *Unidad Métrica de Avance de IA*), a unit that counts a code change only when it is both verified and understood by the person being measured. UMAI measures the comprehension of **one individual human about one change**; it does not measure the comprehension of a team or an organization. For a change and a person, `C` is verified capability and `E` is that person's verified comprehension; the counted advance is `A = min(C, E)` and the *comprehension debt* is `D = C − E`. The symbol of the unit is `um`. A decision lock turns the measurement into a verdict (advance, pause, reject).

Version v0.1.0 presented UMAI as a general measure of AI progress. In v0.2.0 we narrow the scope to the case where the construct is concrete and measurable today: **the individual human's comprehension of each change in AI-assisted software development**. The broader framing is kept in Section 12 as future work.

Our contributions are:

1. A per-change, per-person unit with two axes and a minimum-based combination, plus a decision lock with explicit verdicts.
2. A measurement protocol that combines automated verification with teach-back scored by independent raters on an anchored rubric.
3. An honest validation design: a simulation used as a consistency check, and a pre-specified pilot protocol with real changes, blind raters and an independent comprehension criterion.

Section 2 reviews related work, Section 3 presents the framework, Section 4 defines the unit, Section 5 specifies the measurement protocol, Section 6 the validation design, Section 7 the pilot protocol, Section 8 the results (simulation only; the pilot is pending), and Sections 9–12 discuss implications, limitations, ethics and future work.

## 2. Related Work

### 2.1 Developers and AI-generated code

Vaithilingam et al. (2022) compared GitHub Copilot with ordinary code completion in a 24-participant study and found that, although participants preferred Copilot, they had trouble understanding, debugging and correcting the generated code. Barke et al. (2023) used grounded theory with 20 programmers and described two interaction modes with code-generating models, acceleration and exploration, in which the programmer evaluates and validates what the model suggests. On security, Pearce et al. (2022) found that about 40% of Copilot's suggestions in their scenarios were vulnerable, and Perry et al. (2023), in a user study of 47 participants, found that those with an assistant wrote significantly less secure code and were more likely to believe it was secure. These studies motivate the problem; none of them proposes a per-change, recorded measure of the developer's comprehension, which is what UMAI adds. [CHECK: this is based on our reading of the abstracts and public summaries of these papers; the claim that none of them proposes such a measure should be confirmed with a systematic search before publication.]

### 2.2 Technical debt

The debt metaphor was introduced by Cunningham (1992): shipping immature code is like going into debt, and it is acceptable only if it is repaid by rewriting. Kruchten et al. (2012) argue for treating technical debt as a managed quantity and relate it to deferred investment and risk. UMAI borrows the metaphor but not the object: technical debt concerns the code's structure and its future cost of change, whereas *comprehension debt* concerns the gap, for one specific change, between verified capability and verified human understanding. The two are related, since poorly understood code is plausibly costlier to change, but they are not the same quantity. [CHECK: the term "comprehension debt" may already be in informal or grey-literature use; we have not run a systematic search and make no claim of having coined it.]

### 2.3 Program comprehension and code review

Program comprehension has a long research tradition, surveyed by Storey (2006), who reviews cognitive theories, tools and evaluation methods. Xia et al. (2018) measured program comprehension in a field study with professional developers, which supports comprehension as something that can be measured in practice. Bacchelli and Bird (2013) found that understanding the change is the central challenge of modern code review and that reviewers who lack familiarity with the code give shallower feedback. UMAI differs from review in that it asks the individual person being measured to explain the change, scores the explanation on a fixed rubric and records the result alongside the test evidence.

### 2.4 Teach-back

Teach-back, in which a person restates in their own words what they were told, comes from health communication. Schillinger et al. (2003) found that physicians checked patients' recall or comprehension in only a minority of visits, and that this "closing the loop" strategy was associated with better glycemic control. A systematic review by Talevski et al. (2020) reports that teach-back improved outcomes in most included studies, but that implementation strategies were poorly reported. We adopt teach-back as the elicitation method for E; its use to assess a developer's understanding of code is, to our knowledge, untested, which is part of what the pilot is for.

### 2.5 Measurement of agreement

Comprehension scores depend on raters, so reliability must be reported. Cohen (1960) introduced kappa for agreement between raters and Cohen (1968) its weighted form, which gives partial credit to near-misses on ordinal scales. UMAI uses a quadratic-weighted kappa for the 0–4 rubric and treats `kappa ≥ 0.7` as the reliability threshold.

### 2.6 Other measures of progress and governance

Capability benchmarks such as GSM8K (Cobbe et al., 2021) and MATH (Hendrycks et al., 2021) have objective answers and are a natural source of the capability axis in non-code domains. Technology Readiness Levels (Mankins, 1995) are a structured ordinal precedent for measuring maturity. Work on interpretable ML argues for rigorous evaluation of human-facing explanations (Doshi-Velez and Kim, 2017), and human-AI interaction guidelines ask that systems support understanding and control (Amershi et al., 2019). The NIST AI RMF (NIST, 2023) and the EU AI Act (European Parliament and Council, 2024) call for documentation and human oversight. UMAI's per-change record is compatible with these aims but does not itself certify compliance with them.

## 3. The UMAI Framework

### 3.1 Four conditions

Before accepting an AI-generated change, UMAI applies four conditions. All must hold, or the change is not counted.

1. **Necessary:** it solves a real, current problem.
2. **Implementable:** the environment, dependencies, permissions and time exist to do it here and now.
3. **Comprehensible:** it can be explained step by step, without black boxes, and the developer can restate it in their own words.
4. **Reversible:** if it fails, it can be undone without harm.

### 3.2 Decision lock and verdicts

- **Advance:** all four conditions hold; explain the flow and merge.
- **Pause:** information is missing or something is unclear; list what is missing and wait.
- **Reject:** the change is not necessary, or it is not implementable or comprehensible now; explain why and propose the simplest alternative.

The lock encodes a simple rule: do not merge because the assistant can produce it; merge only if it is needed, feasible and understood. When in doubt, pause.

## 4. The Unit

### 4.1 Axes

For a code change `a`, each axis lies on a 0–100 scale:

- **Verified capability `C(a)`:** the degree to which the change achieves its goal, shown by tests or observable results.
- **Verified comprehension `E(a)`:** the degree to which the individual person being measured explains and reproduces the change without help. Typically this is the developer who accepted the change.

### 4.2 Measured advance and debt

```
A(a) = min(C(a), E(a))
D(a) = C(a) − E(a)
```

The minimum is a deliberate and conservative choice: a change is only as real as its weakest axis. A correct but unexplained change cannot be maintained or defended; an understood but non-working change is not progress. A large positive `D` flags a change that tests accept but that the person being measured does not understand; a negative `D` means that the person understands more than the tests verify, which points to a weak test suite.

### 4.3 Scale and the um

`C`, `E` and `A` lie in [0, 100]. One unit, **1 um**, is one point of `min(C, E)` produced by a change that meets the four conditions. For one person, the advance and debt across that person's recorded changes can be summed (the sum of `A` and of `D`); every score remains a score of that individual about one change. Like a physical unit, the um is defined by a reproducible procedure, published anchors and declared uncertainty (Section 5), not by a stored object.

## 5. Measurement Protocol

### 5.1 Capability

1. Freeze the change as an immutable diff (commit hash or patch).
2. Run the verification: tests, linters, commands or observable results.
3. Set `C` to the percentage of verifications that pass. For flaky tests, run three times and use the minimum.
4. Record the command and its output as evidence.

`C` is only as good as the verification suite; weak tests inflate it (Section 10).

### 5.2 Comprehension rubric

The person being measured (typically the developer who accepted the change) explains it with no AI assistant and no help. A 0–4 level is mapped to 0/25/50/75/100.

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 | Does not explain the change. |
| 1 | 25 | Names what was done, but not where or why. |
| 2 | 50 | Explains partially and needs help. |
| 3 | 75 | Explains fully and without help: what, where and why. |
| 4 | 100 | Reproduces it from scratch and anticipates failures or edge cases. |

Anchors, one worked example per level, are published so that raters share a reference. For "add email validation to a sign-up form": level 0 says "I don't know what changed"; level 1 says "a validation was added", with no location or reason; level 2 explains it only with guiding questions; level 3 points to the file, function and reason unaided; level 4 rewrites it from scratch and mentions edge cases such as uppercase letters or invalid domains.

### 5.3 Procedure

1. Freeze the change and record the diff.
2. Measure `C` as in Section 5.1.
3. Ask the developer for a three-step explanation, without assistance.
4. Apply teach-back: an interviewer asks follow-up questions and the developer restates the change in their own words. The session is recorded.
5. Two independent raters score the session on the rubric; `E` is the mean level × 25.
6. Compute `A = min(C, E)` and `D = C − E`, and issue the verdict.
7. Store the record with the schema in Appendix A.

### 5.4 Record

Each change yields a machine-readable record: identifier, date, description, diff reference, verification command and result, `C`, a three-step explanation, rubric level and `E`, rater identities, and the derived `A` and `D`. The schema is published in the repository (`spec/record.schema.json`).

### 5.5 Calibration

Two independent raters score the same sessions. Agreement is reported with a quadratic-weighted kappa on the 0–4 levels; the threshold is `kappa ≥ 0.7`, below which the anchors are recalibrated. Raters must not see `C` or the comprehension-criterion result when scoring `E`, to avoid anchoring.

## 6. Validation Design

### 6.1 Hypotheses

- **H1, reliability:** two independent raters score `E` consistently (`kappa ≥ 0.7`).
- **H2, discriminant validity:** `A` separates changes that the person being measured does understand from those that the person does not, better than `C` alone (higher AUC).
- **H3, added value:** `D` identifies changes that `C` overcounts (high `C`, low comprehension).

### 6.2 Simulation as a sanity check

We simulate 400 changes per scenario with a fixed seed (20261212). Each change has a latent comprehension state that determines a true rubric level; two synthetic raters observe that level with independent noise, and `E` is the mean of their scores. In the **coupled** scenario capability depends on the true level; in the **decoupled** scenario it is drawn independently of it.

The purpose of the simulation is limited. It checks that the arithmetic of `A` and `D`, the quadratic kappa and the AUC code behave as expected on data whose structure is known. It cannot validate the metric, for two reasons that follow from the construction. First, the latent non-comprehension label is measured almost directly by `E`, because the raters read the very level that defines the label. Second, in the decoupled scenario `C` is independent of the label by design, so an AUC near 0.5 for `C` and a high AUC for `A` are consequences of the generator, not findings. Whether real changes behave this way is an empirical question for the pilot.

### 6.3 Independent comprehension criterion

A real validation needs a measure of comprehension that is not the teach-back score itself. The pilot uses a criterion task prepared by a third party before the sessions (Section 7.4). Without it, H2 and H3 would be circular in the same way as the simulation.

### 6.4 Math scaffold

The repository also includes a scaffold for a math pilot with ten original verified problems and twenty GSM8K problems (Cobbe et al., 2021), with an interactive scoring assistant. Because every solution is correct (`C = 100`), capability is constant and only `E` can vary. No human ratings have been collected for it; the evaluations file is an empty template.

## 7. Real Pilot Protocol (not yet run)

The complete protocol, with templates and analysis script, is in the repository under `pilot/`. This section summarizes it.

### 7.1 Sample

20–30 real AI-assisted code changes (commits or pull requests) in which an AI assistant wrote a substantial part of the diff. The changes come from at least 3 developers and 2 repositories or domains, with the code owner's consent. Sampling should include changes with and without failing verifications, so that `C` is not constant (if every change has `C = 100`, AUC(C) is 0.5 by construction and H2 reduces to whether `E` predicts the criterion).

### 7.2 Raters and blinding

Two raters score every recorded teach-back session independently. They are blind to `C`, to the criterion result and to each other's scores. The interviewer is not a rater.

### 7.3 Measurements per change

`C` from verification (Section 5.1); rubric level from each rater; the criterion label (Section 7.4); and covariates: AI tool, lines changed, domain and time since acceptance.

### 7.4 Criterion

For each change, someone other than the developer and the raters writes five behaviour-prediction questions about the diff, with an answer key, before the sessions (for example, "what does the function return for input X?" or "what happens when the call fails?"). The developer answers them after the teach-back, without the assistant. The change is labelled *understood* if at least 4 of 5 answers are correct. The threshold is fixed before data collection.

### 7.5 Analysis

Computed with the repository scripts: quadratic-weighted kappa between raters (H1); AUC of `C`, `E` and `A` for the criterion label, with bootstrap 95% intervals (H2); share of criterion-negative changes with `C ≥ 75` that `A` does not count (H3); and the distribution of `D`. With 20–30 changes the intervals will be wide, so the pilot is exploratory and cannot establish effect sizes.

### 7.6 Decision rules

If `kappa < 0.7`, recalibrate the anchors and repeat. If AUC(A) does not exceed AUC(C), or if `E` does not predict the criterion, the unit must be redesigned. Disagreements between raters are reported, not averaged away.

## 8. Results

### 8.1 Simulation (consistency check)

Table 1 reports the simulation. We stress again that it checks internal consistency and is not evidence of validity. The simulated inter-rater kappa exceeds 0.85 in both scenarios, as expected from the noise level chosen. Under decoupling, `C` has AUC 0.477 and `A` 0.985, and under coupling the two are comparable (0.988 for `C` and 0.983 for `A`). In the decoupled scenario 62.0% of non-comprehended changes had `C ≥ 75` and `A` stopped counting 99.0% of them; in the coupled scenario the figures were 23.0% and 89.5%. These percentages are likewise properties of the generator.

**Table 1.** Simulation results (N = 400 per scenario, seed 20261212; reproduced with `validation/simulate.py`, output identical to the v0.1.0 files).

| Scenario | kappa(E) | AUC(C) | AUC(A) | C overcount | Corrected by A |
|---|---|---|---|---|---|
| Decoupled | 0.859 | 0.477 | 0.985 | 62.0% | 99.0% |
| Coupled | 0.862 | 0.988 | 0.983 | 23.0% | 89.5% |

### 8.2 Real pilot

**Pending.** No pilot has been run and no pilot data exist. This section will report kappa, AUC(C), AUC(E), AUC(A) with intervals, the H3 share and the distribution of `D` once the protocol of Section 7 has been executed.

| Quantity | Result |
|---|---|
| Number of changes | pending |
| Weighted kappa between raters (H1) | pending |
| AUC(C), AUC(E), AUC(A) for the criterion (H2) | pending |
| Share of overcounted changes corrected by A (H3) | pending |

### 8.3 Illustrative case (hypothetical)

Consider two AI-generated changes that both pass their tests (`C = 100`). A rater scores the developer's teach-back at level 4 for the first (`E = 100`) and level 1 for the second (`E = 25`). UMAI gives `A = 100` and `D = 0` for the first, and `A = 25` and `D = 75` for the second, which the lock would send to *pause*. These numbers are invented to show the computation. They are not data.

## 9. Discussion

UMAI reframes acceptance of AI-generated code as a two-axis quantity, with three consequences.

First, it makes debt visible. For a given person, `D` shows, change by change, when what the person accepted with an AI assistant is ahead of what that person can explain.

Second, it changes decisions. The lock turns measurement into action: a change with high debt is paused, not merged. That is a deliberately conservative stance, and it has a cost in speed that the pilot does not measure.

Third, it makes subjectivity explicit. Comprehension is measured, not assumed, and disagreement between raters is reported. The rubric, anchors and kappa threshold make the construct auditable, though not yet validated.

The simulation does not show that these benefits exist in practice. Whether teach-back scores track real understanding of code, whether developers can game them, and whether the extra effort per change is acceptable are open questions for the pilot and for later work. A practical variant, in which the developer explains the change to the assistant or to a reviewer as part of the pull request, is a candidate for later study.

## 10. Limitations and Threats to Validity

- **No empirical validation yet.** The only numbers in this paper come from a simulation that encodes the framework's premise.
- **Circularity risk.** If the comprehension criterion is too close to the teach-back, a positive result would again be partly tautological; hence the separate, third-party criterion in Section 7.4.
- **Rater dependence.** `E` depends on raters, domain and anchors. Teach-back can be gamed by memorization or rehearsed explanations, and a fluent explanation may not reflect ability to modify the code.
- **Capability depends on tests.** `C` is only as strong as the verification suite.
- **Conservative combination.** The minimum may understate progress where capability and comprehension are tightly coupled.
- **Small pilot.** 20–30 changes give wide intervals; the pilot is exploratory.
- **Generalization.** Developers' skill, the AI tool and the codebase all vary; results from a small sample will not transfer automatically.
- **Related-work coverage.** The related work has not been produced with a systematic review (see the [CHECK] notes in Section 2).

## 11. Ethics and Governance

UMAI measures an individual human's comprehension, so its scores concern identifiable people. It is intended to support human judgment, not replace it. It should not be used to rank, evaluate or penalize the person measured; the pilot uses consented participants, and scores should be kept private to the study and the person concerned. Code from third parties or employers must only be used with permission. UMAI does not certify safety or compliance: it measures whether a change is verified and understood, which is necessary but not sufficient for responsible deployment.

## 12. Conclusion and Future Work

We presented UMAI as a per-change measure of an individual human's comprehension debt in AI-assisted software development, and we corrected the previous version's presentation of a synthetic simulation as validation. The next step is to run the pilot of Section 7 and report the results, whatever they are.

Beyond that, the original ambition of v0.1.0 remains as future work: a general unit for AI progress that counts an advance only when it is verifiable and comprehensible. This would require extending the construct beyond code changes (for example to model capabilities or research results), and integrating the record with governance workflows. None of this is supported by evidence yet.

## References

Amershi, S., Weld, D., Vorvoreanu, M., et al. (2019). Guidelines for Human-AI Interaction. *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*.

Bacchelli, A., and Bird, C. (2013). Expectations, Outcomes, and Challenges of Modern Code Review. *Proceedings of the 35th International Conference on Software Engineering (ICSE 2013)*. https://doi.org/10.1109/ICSE.2013.6606617

Barke, S., James, M. B., and Polikarpova, N. (2023). Grounded Copilot: How Programmers Interact with Code-Generating Models. *Proceedings of the ACM on Programming Languages (OOPSLA)*. https://doi.org/10.1145/3586030 (arXiv:2206.15000)

Cobbe, K., Kosaraju, V., Bavarian, M., et al. (2021). Training Verifiers to Solve Math Word Problems. *arXiv:2110.14168*.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46.

Cohen, J. (1968). Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit. *Psychological Bulletin*, 70(4), 213–220. https://doi.org/10.1037/h0026256

Cunningham, W. (1992). The WyCash Portfolio Management System (Experience Report). *Addendum to the Proceedings of OOPSLA '92*. https://doi.org/10.1145/157709.157715

Doshi-Velez, F., and Kim, B. (2017). Towards a Rigorous Science of Interpretable Machine Learning. *arXiv:1702.08608*.

European Parliament and Council (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (AI Act).

Hendrycks, D., Burns, C., Kadavath, S., et al. (2021). Measuring Mathematical Problem Solving With the MATH Dataset. *arXiv:2103.03874*.

Kruchten, P., Nord, R. L., and Ozkaya, I. (2012). Technical Debt: From Metaphor to Theory and Practice. *IEEE Software*, 29(6), 18–21. https://doi.org/10.1109/MS.2012.167

Mankins, J. C. (1995). Technology Readiness Levels: A White Paper. NASA.

NIST (2023). Artificial Intelligence Risk Management Framework (AI RMF 1.0). *NIST AI 100-1*.

Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., and Karri, R. (2022). Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions. *2022 IEEE Symposium on Security and Privacy*. https://arxiv.org/abs/2108.09293

Perry, N., Srivastava, M., Kumar, D., and Boneh, D. (2023). Do Users Write More Insecure Code with AI Assistants? *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS '23)*. https://doi.org/10.1145/3576915.3623157 (arXiv:2211.03622)

Schillinger, D., Piette, J., Grumbach, K., et al. (2003). Closing the Loop: Physician Communication With Diabetic Patients Who Have Low Health Literacy. *Archives of Internal Medicine*, 163(1), 83–90. https://doi.org/10.1001/archinte.163.1.83

Storey, M.-A. (2006). Theories, tools and research methods in program comprehension: past, present and future. *Software Quality Journal*, 14(3), 187–208. https://doi.org/10.1007/s11219-006-9216-4

Talevski, J., Wong Shee, A., Rasmussen, B., Kemp, G., and Beauchamp, A. (2020). Teach-back: A systematic review of implementation and impacts. *PLoS ONE*, 15(4), e0231350. https://doi.org/10.1371/journal.pone.0231350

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

This is an illustrative example, not pilot data.

## Appendix B. Comprehension Rubric

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 | Does not explain the change. |
| 1 | 25 | Names what was done, but not where or why. |
| 2 | 50 | Explains partially and needs help. |
| 3 | 75 | Explains fully and without help. |
| 4 | 100 | Reproduces from scratch and anticipates failures. |

## Appendix C. Changes from v0.1.0

- Scope narrowed from general AI progress to per-change measurement in AI-assisted software development; new title centred on human comprehension; the general framing moved to future work.
- Framing clarified: UMAI measures one individual human's comprehension of each change, not that of a team or an organization; team-level wording removed.
- The simulation is now presented as an internal-consistency check, not as evidence of validity; all numbers are unchanged and were reproduced.
- Related work extended with verified references on technical debt, AI-assisted programming, program comprehension, code review and teach-back.
- New Section 7 and the `pilot/` directory: a real-pilot protocol with an independent criterion; results marked as pending.
- Author line, ORCID and version corrected.
