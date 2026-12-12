# UMAI: A Unit Metric for Verifiable and Comprehensible AI Progress

**Author:** epilefelipe (ORCID to be added)  
**Version:** v0.1.0 — December 2026  
**DOI:** 10.5281/zenodo.25133223  
**License:** CC BY 4.0  
**Availability:** https://github.com/epilefelipe/UMAI

## Abstract

AI progress is usually measured by capability alone: what a system manages to do. That metric ignores two failures that appear in practice: advances that cannot be implemented in the real context, and advances that the human does not understand. As a result, progress accumulates without people being able to follow or govern it.

We present **UMAI** (Unit Metric AI), a unit that counts an advance only when it is simultaneously verifiable and intelligible. UMAI models each advance on two axes — verified capability (C) and verified comprehension (E) — and defines the advance as `min(C, E)`; the difference `C − E` constitutes a comprehension debt that activates a decision lock with verdicts of advance, pause, or reject. We describe the measurement protocol (automated verification plus teach-back), the minimum record per advance, and the four-condition framework (necessary, implementable, comprehensible, reversible).

We evaluate the design with a reproducible simulation against three falsifiable hypotheses. In the decoupled scenario, where capability grows without comprehension, capability alone discriminates at chance level (AUC 0.477) while UMAI discriminates almost perfectly (AUC 0.985); in the coupled scenario, UMAI does not degrade capability-based discrimination (AUC 0.983 vs. 0.988). We propose UMAI as a complementary metric to capability evaluations and as a basis for responsible-progress policies: progress that cannot be implemented or understood does not count and is halted.

**Keywords:** progress measurement, AI evaluation, human comprehension, human-in-the-loop, verification, AI governance.

## 1. Introduction

The dominant narrative of AI progress is one of capability. Benchmarks report what models can do: solve grade-school problems, pass professional exams, write code, or answer questions. These measurements are valuable and increasingly rigorous. Yet they answer a single question — *can the system do it?* — and leave two others unanswered: *can this be implemented where it is needed?* and *can a human understand what was done?*

The gap matters. An advance that cannot be deployed in the real environment is not progress in practice, even if it scores well in a laboratory. An advance that no one can explain or reproduce is not governable: it becomes a black box that accumulates faster than the organization's ability to reason about it. When capability and comprehension diverge, capability-only metrics overcount progress and hide a growing debt.

This paper proposes a unit of measure that makes that debt explicit. The unit, **UMAI** (*Unit Metric AI*, originally *Unidad Métrica de Avance de IA*), counts an advance only when it is verifiable and comprehensible. The symbol is `um`. The central quantity is `A = min(C, E)`, where `C` is verified capability and `E` is verified comprehension. The difference `D = C − E` is a *comprehension debt* that triggers a decision lock.

Our contributions are:

1. A four-condition decision framework (necessary, implementable, comprehensible, reversible) with explicit verdicts.
2. A formal unit with two axes, a minimum-based aggregation, and a cumulative scale.
3. A measurement protocol combining automated verification with a teach-back rubric and inter-rater calibration.
4. A falsifiable validation design and a reproducible simulation showing when the unit adds signal.

The rest of the paper is organized as follows. Section 2 reviews related work. Section 3 presents the framework. Section 4 defines the unit. Section 5 specifies the measurement protocol. Section 6 describes the validation design, Section 7 reports results, and Sections 8–11 discuss implications, limitations, ethics, and future work.

## 2. Related Work

### 2.1 Capability benchmarks

Modern evaluation relies on large, standardized benchmarks. In mathematics, GSM8K (Cobbe et al., 2021) provides grade-school word problems with verifiable final answers, and the MATH dataset (Hendrycks et al., 2021) extends this to competition-level problems. These benchmarks are attractive because correctness is objective, which makes them a natural source of the capability axis `C`. UMAI is designed to complement, not replace, such benchmarks: it adds a second axis for comprehension.

### 2.2 Readiness and maturity levels

Technology Readiness Levels (TRL) introduced by NASA (Mankins, 1995) describe the maturity of a technology along a nine-level scale, from basic principles to operational deployment. TRL is a useful precedent for a structured, ordinal measure of progress. UMAI differs in focus: TRL measures the maturity of a technology, whereas UMAI measures whether a specific advance is both verifiable and comprehensible, and it couples the two into a single value.

### 2.3 Interpretability and human-in-the-loop

Work on interpretable machine learning argues for rigorous evaluation of explanations rather than intuitive plausibility (Doshi-Velez and Kim, 2017). Human-AI interaction guidelines emphasize that systems should make their behavior understandable and support user control (Amershi et al., 2019). UMAI operationalizes these principles at the level of individual advances: comprehension is not assumed but measured through teach-back, and the decision lock enforces human oversight before further progress.

### 2.4 Psychometrics and agreement

Comprehension is a psychometric construct, so its measurement must report reliability. Cohen's kappa (Cohen, 1960) is the standard statistic for agreement between raters. UMAI adopts a quadratic-weighted kappa for the 0–4 rubric and treats `kappa ≥ 0.7` as the reliability threshold, making the subjectivity of `E` explicit rather than hidden.

### 2.5 AI governance

Governance frameworks increasingly call for documentation, traceability, and human oversight. The NIST AI Risk Management Framework (NIST, 2023) organizes AI risk work around govern, map, measure, and manage functions. The EU AI Act (European Parliament and Council, 2024) imposes obligations that depend on the ability to document and understand systems. UMAI provides a lightweight, per-advance record that supports these obligations: every advance carries its verification, its explanation, its comprehension score, and its debt.

## 3. The UMAI Framework

### 3.1 Four conditions

Before proposing or implementing an advance, UMAI applies a filter with four conditions. All must hold; if one fails, the advance is not counted.

1. **Necessary** — it solves a real, current problem. If not, it is rejected or postponed.
2. **Implementable** — the environment, dependencies, permissions, and time exist to do it here and now.
3. **Comprehensible** — it can be explained step by step, without black boxes, and a person can restate it in their own words.
4. **Reversible** — if it fails, it can be undone without harm.

### 3.2 Decision lock and verdicts

The conditions drive a decision lock with three verdicts:

- **Advance** — all four conditions hold; explain the flow and execute.
- **Pause** — information is missing or something is unclear; list what is missing and wait.
- **Reject** — it is not necessary, or it is not implementable/comprehensible now; explain why and propose the simplest alternative.

The lock embodies a simple rule: *do not advance because you can; advance only if it is needed, feasible, and understood.* When in doubt, pause.

## 4. The Unit

### 4.1 Axes

UMAI measures an advance `a` on two axes, each on a 0–100 scale:

- **Verified capability `C(a)`** — the degree to which the change achieves its goal, demonstrated by tests or observable results.
- **Verified comprehension `E(a)`** — the degree to which a person explains and reproduces the change without help.

### 4.2 Measured advance and debt

The measured advance is the minimum of the two axes:

```
A(a) = min(C(a), E(a))
```

The comprehension debt is their difference:

```
D(a) = C(a) − E(a)
```

Using the minimum is a deliberate choice: an advance is only as real as its weakest dimension. A correct but incomprehensible change cannot be governed; an understood but non-functional change is not progress. The minimum refuses to let strength on one axis compensate for weakness on the other.

### 4.3 Scale and the um

`C`, `E`, and `A` lie in `[0, 100]`. One unit, **1 um**, is an increment of one point in `min(C, E)` produced by a change that meets the four conditions. The unit is cumulative: total advance is the sum of `A` over recorded changes. Like a physical unit, `um` is defined by a reproducible procedure, anchors, and a declared uncertainty (Section 5), not by a stored object.

### 4.4 Why the minimum

Capability-only metrics can be gamed by producing outputs no one understands, and comprehension-only metrics can reward understanding of work that does not function. The minimum is a conservative aggregator: it preserves the invariant that no advance is counted beyond what is both verified and understood. When the two axes move together, the minimum tracks both; when they diverge, the minimum exposes the gap as debt.

## 5. Measurement Protocol

### 5.1 Capability

1. Freeze the change as an immutable diff.
2. Run verification: tests, commands, or observable results.
3. Set `C` to the percentage of verifications that pass. For flaky tests, run three times and use the minimum.
4. Record the command and its output as evidence.

### 5.2 Comprehension rubric

Comprehension is scored on a 0–4 rubric mapped to 0/25/50/75/100:

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 | Does not explain the change. |
| 1 | 25 | Names what was done, but not where or why. |
| 2 | 50 | Explains partially and needs help. |
| 3 | 75 | Explains fully and without help: what, where, and why. |
| 4 | 100 | Reproduces from scratch and anticipates failures or edge cases. |

Anchors — one worked example per level — are published so evaluators share a reference. For instance, for "add email validation to a form": level 0 says "I don't know what changed"; level 1 says "a validation was added" with no location or reason; level 2 explains it with guiding questions; level 3 points to the file, function, and reason unaided; level 4 rewrites it from scratch and mentions edge cases such as uppercase letters or invalid domains.

### 5.3 Procedure

1. Freeze the change and record the diff.
2. Measure `C` as in Section 5.1.
3. Ask the person for a three-step explanation, without assistance.
4. Apply teach-back: the evaluator asks follow-up questions and the person restates the change in their own words; score `E`.
5. Compute `A = min(C, E)` and `D = C − E`.
6. Record the event with the schema in Appendix A.

### 5.4 Record

Each advance produces a machine-readable record containing: identifier, date, description of the change, diff reference, verification command and result, capability score, a three-step explanation, comprehension level and score, evaluator identity, and the derived `A` and `D`. The schema is published in the repository and an example is included in Appendix A.

### 5.5 Calibration

Two independent evaluators score the same advances. Agreement is reported with a quadratic-weighted Cohen's kappa for the 0–4 levels. The reliability threshold is `kappa ≥ 0.7`; below it, the anchors are recalibrated before proceeding. Evaluators must be blind to the expected outcome and must not see `C` when scoring `E`, to avoid anchoring.

## 6. Validation Design

### 6.1 Hypotheses

UMAI is evaluated against three falsifiable hypotheses:

- **H1 — Reliability:** two independent evaluators score `E` consistently (`kappa ≥ 0.7`).
- **H2 — Discriminant validity:** `A` separates comprehended from non-comprehended advances better than `C` alone (higher AUC).
- **H3 — Added value:** `D` identifies advances that `C` overcounts (high `C` with low comprehension).

### 6.2 Simulation

We simulate 400 advances per scenario with a fixed seed. Each advance has a latent comprehension state; two synthetic raters score `E` with independent noise. In the **coupled** scenario, capability correlates with comprehension, as in a mature, well-understood domain. In the **decoupled** scenario, capability is independent of comprehension, as when models produce correct outputs that people cannot follow. Non-comprehension is operationalized as a latent state; the metric of interest is how well each score predicts it.

### 6.3 Math pilot and GSM8K

Because correctness in mathematics is objective, solved math problems are an ideal corpus for the capability axis. We provide a pilot with ten original, independently verified problems and a deterministic sample of twenty GSM8K problems (Cobbe et al., 2021), together with an interactive scoring assistant and an analysis script. With every solution correct (`C = 100`), capability is constant and cannot discriminate; the pilot therefore isolates the contribution of comprehension `E`.

## 7. Results

### 7.1 Simulation

Table 1 reports the simulation. H1 is met in both scenarios. Under decoupling, capability is near chance (AUC 0.477) while UMAI is almost perfect (AUC 0.985); under coupling, the two are comparable (0.983 vs. 0.988). In the decoupled scenario, 62.0% of non-comprehended advances had `C ≥ 75`, and UMAI stopped counting 99.0% of them; in the coupled scenario the corresponding figures were 23.0% and 89.5%.

**Table 1.** Simulation results (N = 400 per scenario, seed 20261212).

| Scenario | kappa(E) | AUC(C) | AUC(A) | C overcount | Corrected by A |
|---|---|---|---|---|---|
| Decoupled | 0.859 | 0.477 | **0.985** | 62.0% | 99.0% |
| Coupled | 0.862 | 0.988 | 0.983 | 23.0% | 89.5% |

### 7.2 Illustrative math case

To illustrate the mechanics, consider two solutions that are both correct (`C = 100`). Suppose an evaluator scores comprehension at level 4 for the first (E = 100) and level 1 for the second (E = 25). UMAI assigns `A = 100` to the first and `A = 25` to the second, with debts of 0 and 75 respectively. Capability alone cannot distinguish the two; UMAI can. These figures are hypothetical and are shown only to demonstrate the computation; the empirical pilot is the subject of ongoing work.

## 8. Discussion

UMAI reframes progress as a two-axis quantity. This has three consequences.

First, it makes debt visible. Organizations can track `D` over time and see whether capability is outrunning comprehension. A rising debt is an early warning that governance capacity is falling behind.

Second, it changes decisions. The decision lock turns measurement into action: an advance with high debt is paused, not celebrated. This is a conservative stance, deliberately biased against counting progress that cannot be sustained.

Third, it makes subjectivity explicit. Comprehension is measured, not assumed; disagreement between evaluators is reported rather than hidden. The rubric, anchors, and kappa threshold make the construct auditable.

The simulation shows the unit adds signal exactly where it is needed: when capability and comprehension diverge. When they move together, UMAI is not worse than capability alone, so the framework does not penalize well-understood domains.

## 9. Limitations and Threats to Validity

The simulation encodes the premise of the framework and therefore cannot establish the real-world prevalence of decoupling; it validates internal consistency and discrimination, not empirical frequency. Comprehension `E` is psychometric and depends on the evaluator, the domain, and the anchors. Teach-back can be gamed by memorization without understanding, and the rubric must be refreshed across domains. The choice of the minimum is conservative and may understate progress in domains where capability and comprehension are tightly coupled. Finally, `C` itself depends on the quality of the verification suite; weak tests inflate capability.

## 10. Ethics and Governance

UMAI is intended to support, not replace, human judgment. Evaluators should be blind to expected outcomes, and disaggregated results should be reported to avoid hiding disagreement. The unit aligns with documentation and oversight obligations in frameworks such as the NIST AI Risk Management Framework (NIST, 2023) and the EU AI Act (European Parliament and Council, 2024), because it produces a per-advance record of verification, explanation, and comprehension. It does not certify safety; it measures whether an advance is verified and understood, which is a necessary but not sufficient condition for responsible deployment.

## 11. Conclusion and Future Work

We introduced UMAI, a unit that counts AI progress only when it is verifiable and comprehensible. By combining verified capability and verified comprehension through a minimum, UMAI exposes comprehension debt and enforces a decision lock before further progress. A reproducible simulation shows that the unit adds discrimination precisely when capability grows without comprehension, and does not harm discrimination when the two move together.

Future work has three directions. First, run the human-rater pilot on the math corpus and on real software changes, reporting kappa, AUC, and the distribution of debt. Second, extend the framework to team-level and organizational-level aggregation, where debt can accumulate across many advances. Third, integrate the record with existing governance workflows so that debt becomes a first-class signal in deployment decisions.

## References

Amershi, S., Weld, D., Vorvoreanu, M., et al. (2019). Guidelines for Human-AI Interaction. *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*.

Cobbe, K., Kosaraju, V., Bavarian, M., et al. (2021). Training Verifiers to Solve Math Word Problems. *arXiv:2110.14168*.

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46.

Doshi-Velez, F., and Kim, B. (2017). Towards a Rigorous Science of Interpretable Machine Learning. *arXiv:1702.08608*.

European Parliament and Council (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (AI Act).

Hendrycks, D., Burns, C., Kadavath, S., et al. (2021). Measuring Mathematical Problem Solving With the MATH Dataset. *arXiv:2103.03874*.

Mankins, J. C. (1995). Technology Readiness Levels: A White Paper. NASA.

NIST (2023). Artificial Intelligence Risk Management Framework (AI RMF 1.0). *NIST AI 100-1*.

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

## Appendix B. Comprehension Rubric

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 | Does not explain the change. |
| 1 | 25 | Names what was done, but not where or why. |
| 2 | 50 | Explains partially and needs help. |
| 3 | 75 | Explains fully and without help. |
| 4 | 100 | Reproduces from scratch and anticipates failures. |
