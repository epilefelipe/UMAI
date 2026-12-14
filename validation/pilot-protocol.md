> **Superseded in v0.2 by [`../pilot/README.md`](../pilot/README.md)**, which adds an independent comprehension criterion, blind raters and an analysis script. Kept for history.

# UMAI Pilot Protocol (real-world validation)

This protocol produces empirical evidence that the `um` unit works. The simulation (`simulate.py`) shows internal consistency; **this pilot shows real validity**.

## Objective

Verify that UMAI (a) is reliable across evaluators, (b) separates comprehended from non-comprehended advances, and (c) corrects the overcounting of capability-only metrics.

## Hypotheses

- **H1 (reliability):** two independent evaluators score `E` with `kappa ≥ 0.7`.
- **H2 (discriminant validity):** `A` separates comprehended from non-comprehended advances better than `C` (higher AUC).
- **H3 (added value):** `D = C − E` identifies advances that `C` overcounts (high `C` with low comprehension).

## Sample

- **10–20 real advances** (commits, scripts, configurations) from 2–3 domains.
- Each advance is frozen with an immutable `diff`.
- Each advance is recorded with the `spec/record.schema.json` schema.

## Procedure per advance

1. Freeze the change and record the `diff`.
2. Measure `C` with the protocol in section 5 of the specification (tests; 3 repetitions if unstable; use the minimum).
3. The person explains the change in **3 steps**, without help.
4. **Two evaluators** run teach-back and score `E` with the 0–4 rubric.
5. Compute `A = min(C, E)` and `D = C − E`.
6. Record the event.

## Metrics and success criteria

| Hypothesis | Metric | Success |
|---|---|---|
| H1 | Quadratic kappa between evaluators | `≥ 0.7` |
| H2 | AUC of `A` vs `C` for predicting real comprehension | `AUC(A) > AUC(C)` |
| H3 | % of advances with `C ≥ 75` and low comprehension that `A` does not count | `≥ 80%` |
| Stability | Test–retest of `C` on flaky tests | variation `≤ 5` points |

## Analysis

- Report `kappa`, `AUC(C)`, `AUC(A)`, and the distribution of `D`.
- If `AUC(A) ≤ AUC(C)`, the unit adds nothing and must be redesigned.
- If `kappa < 0.7`, recalibrate the anchors before continuing.

## Ethics and bias

- Evaluators blind to the expected outcome.
- Do not reveal `C` to the `E` evaluator (avoids anchoring).
- Record disagreements; do not average them without analysis.
