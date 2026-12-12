# Math-Problem Pilot

Solved math problems are the ideal corpus for validating UMAI:

- **C is objective:** the answer is either correct or not (no ambiguity).
- **E is measurable:** the person explains the procedure and it is scored with the rubric.

## Why this pilot demonstrates the unit

Every problem in `problems.json` has a verified answer, so `C = 100` for all of them. Therefore **`C` alone cannot distinguish them** — it adds no signal. The only information that separates one advance from another is `E`. If `A = min(C, E)` orders the problems differently according to comprehension, the unit **adds value where `C` is blind**.

## Files

- `problems.json` — 10 original problems with answers and step-by-step solutions.
- `gsm8k/problems.json` — 20 GSM8K problems (attribution in `gsm8k/LICENSE-ATTRIBUTION.md`).
- `verify.py` — independently recomputes each original answer.
- `evaluate.py` — terminal assistant that shows each problem and saves the 0–4 level (resumable).
- `evaluations.csv` — manual template (`id,evaluator,level`).
- `score.py` — computes `A`, `D`, `kappa`, and orders by debt.

## How to run

1. Verify the original answers:

```bash
python3 validation/math/verify.py
```

2. Each evaluator scores with the assistant (it resumes where it stopped if interrupted):

```bash
# original corpus
python3 validation/math/evaluate.py --evaluator ana

# GSM8K corpus
python3 validation/math/evaluate.py --evaluator ana \
  --problems validation/math/gsm8k/problems.json \
  --output validation/math/evaluations-ana.csv
```

The assistant shows the reference solution and asks for the 0–4 level (0 = does not explain, 4 = reproduces and anticipates failures).

3. Compute the unit by combining the sheets of both evaluators:

```bash
python3 validation/math/score.py \
  --evaluations validation/math/evaluations-ana.csv \
                validation/math/evaluations-luis.csv
```

## Interpretation

- High `A` and low `D` → problem comprehended.
- Low `A` and high `D` → solved but not understood: **comprehension debt**.
- `kappa ≥ 0.7` → evaluators are consistent.

## Warning

With `C` fixed at 100, this pilot measures **discrimination by comprehension**, not the capability/comprehension relationship. For that, use problems where some solutions fail (`C < 100`); `score.py` accepts `--C` or can be extended to a per-problem results CSV.
