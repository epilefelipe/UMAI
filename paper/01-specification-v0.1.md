# UMAI Specification v0.1

## 1. Scope

UMAI (Unit Metric AI) defines how to measure an AI advance so that it counts only if it is **verifiable** and **comprehensible**. This version covers a discrete advance (a change, a feature, a decision) in a reproducible context.

## 2. Quantity and definitions

- **Verified capability `C`**: the degree to which the change achieves its goal, demonstrated by tests or observable results.
- **Verified comprehension `E`**: the degree to which a person explains and reproduces the change without help.
- **Measured advance**: `A = min(C, E)`.
- **Comprehension debt**: `D = C − E`.

## 3. Scale and unit

- `C`, `E`, `A ∈ [0, 100]`.
- **1 um** = an increment of one point in `min(C, E)` produced by a change that meets the four conditions (necessary, implementable, comprehensible, reversible).
- The unit is cumulative: total advance is the sum of `A` over the recorded changes.

## 4. Comprehension rubric `E` (0–4 → 0/25/50/75/100)

| Level | Score | Criterion |
|---|---|---|
| 0 | 0 | Does not explain the change. |
| 1 | 25 | Names what was done, but not where or why. |
| 2 | 50 | Explains partially and needs help from the assistant. |
| 3 | 75 | Explains fully and without help: what, where, and why. |
| 4 | 100 | Reproduces from scratch and anticipates failures or edge cases. |

**Anchors** (example: "add email validation to a form"):

- **0**: "I don't know what changed."
- **25**: "a validation was added" (no location or reason).
- **50**: explains it with guiding questions from the assistant.
- **75**: points to the file, the function, and the reason without help.
- **100**: rewrites it from scratch and mentions edge cases (uppercase, invalid domains).

## 5. Capability protocol `C`

1. Freeze the change (immutable diff).
2. Run verification: tests, commands, or observable results.
3. `C` = percentage of verifications that pass. For flaky tests, run 3 times and use the minimum.
4. Record the command and its output as evidence.

## 6. Measurement procedure

1. Freeze the change and record the diff.
2. Measure `C` with the protocol in section 5.
3. Ask the person for a **3-step** explanation, without assistance.
4. Apply teach-back: the evaluator asks follow-up questions and the person restates it in their own words; score `E` with the rubric.
5. Compute `A = min(C, E)` and `D = C − E`.
6. Record the event (section 8).

## 7. Anchors and calibration

- Publish one example per level (0/25/50/75/100) as a shared reference.
- Calibrate raters with those anchors until reaching **`kappa ≥ 0.7`**.
- Recalibrate whenever the domain changes.

## 8. Minimum record (per advance)

See `spec/record.schema.json` for the valid schema and `examples/record-example.json` for an example.

```json
{
  "id": "string",
  "date": "ISO-8601",
  "change": "what was done",
  "diff": "commit/file reference",
  "verification": { "command": "...", "result": "pass|fail|partial", "C": 0 },
  "explanation": ["step 1", "step 2", "step 3"],
  "teach_back": { "level": 0, "evaluator": "...", "E": 0 },
  "A": 0,
  "D": 0,
  "notes": "what was not understood"
}
```

## 9. Uncertainty and reliability

- **Inter-rater agreement**: 2 independent evaluators; report `kappa`.
- **Repeatability**: repeat `C` 3 times for flaky tests.
- **Declared uncertainty**: `A ± range` based on `C` variation and `E` disagreement.

## 10. Limitations

- `E` is psychometric and depends on the evaluator.
- Gaming risk: memorizing anchors without real comprehension.
- Domain dependence; anchors must be revalidated.

## 11. Validation plan

- Pilot over `N` changes across `K` domains.
- Metrics: `kappa`, test–retest stability, sensitivity of `D` to misunderstood advances.
- Success criterion: `kappa ≥ 0.7` and `D` that separates comprehended from non-comprehended advances.
