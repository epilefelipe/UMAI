# UMAI Real-Pilot Protocol (v0.2 draft): first calibration study

**Status: NOT RUN. There is no pilot data in this repository.** This directory contains the protocol, a blank score sheet and the analysis script. The simulation in `validation/` checks internal consistency only; this pilot is the **first calibration study** of the proposed unit on its first application (AI-assisted code changes) and is what could show real validity. It does not estimate a population comprehension debt (that needs a representative sample, see the paper, Section 6), and it does not establish a reference standard for E (Section 7). It is a convenience sample used to calibrate the rubric.

## Objective

Test, on real AI-assisted code changes, whether UMAI is (H1) reliable across raters, (H2) better than capability alone at separating changes that the individual person being measured understands from those that the person does not, and (H3) able to flag changes that tests accept but that person does not understand. Each score belongs to one person and one change.

## Sample

- **20–30 real code changes** (commits or pull requests) in which an AI assistant wrote a substantial part of the diff.
- At least **3 developers** and **2 repositories or domains**. Each developer explains their own changes; scores are per person and per change.
- Include changes with some failing verifications as well as passing ones, so that `C` is not constant. If every change has C = 100, AUC(C) is 0.5 by construction and H2 is not informative.
- Only use code whose owner has consented to its use in the study (own code or open source).
- Freeze every change as an immutable diff (commit hash) before any session.

## Roles

| Role | Who | Sees C? | Sees criterion result? |
|---|---|---|---|
| Developer | person who accepted the change | n/a | n/a |
| Interviewer | runs the teach-back and records it; **not** a rater | may | no |
| Rater 1, Rater 2 | two independent people | **no** | **no** |
| Criterion author | a third person who writes the 5 questions and answer key | no | n/a |

Raters score independently and do not discuss scores until all are submitted.

## Procedure per change

1. **Criterion (before any session).** The criterion author writes **5 behaviour-prediction questions** about the diff, with an answer key (for example: "what does `f(x)` return when the list is empty?", "what happens if the network call fails?"). Fix the pass threshold before data collection (default: ≥ 4 of 5 correct = *understood*).
2. **Capability C.** Run the verification (tests, commands). Set `verifications_passed` and `verifications_total` in the sheet; C = 100 × passed / total. For flaky tests, run three times and use the worst run.
3. **Teach-back.** Without an AI assistant or notes, the developer gives a three-step explanation; the interviewer asks follow-up questions; the developer restates the change in their own words. Record the session (audio or transcript).
4. **Rubric E.** Each rater scores the recording on the 0–4 rubric (see `paper/umai-paper.md`, Section 5.2 and Appendix B). E = mean of the two levels × 25.
5. **Criterion questions.** After the teach-back, the developer answers the 5 questions, unassisted. Score them against the key. Raters must not see these results before submitting their levels.
6. Fill one row of `scores.csv`.

## Files

- `scores-template.csv`: blank sheet with 30 empty rows and the criterion total preset to 5. Copy it to `pilot/scores.csv` and fill it in. Do not edit the header.
- `analyze.py`: computes the statistics below. It imports `quadratic_kappa` and `auc` from `validation/simulate.py`, so the pilot uses the same code as the simulation.

Columns: `change_id, developer, repo, domain, ai_tool, diff_ref, lines_changed, verifications_passed, verifications_total, rater1_level (0–4), rater2_level (0–4), criterion_correct, criterion_total, notes`. Rows with an empty required field are skipped and counted.

## Analysis

```bash
cp pilot/scores-template.csv pilot/scores.csv   # then fill it in
python3 pilot/analyze.py                        # defaults: criterion threshold 0.8, 2000 bootstrap resamples
python3 pilot/analyze.py --threshold 0.6        # only if fixed in advance
```

Outputs: quadratic-weighted kappa between raters (H1); AUC of C, E and A for the criterion with bootstrap 95% intervals (H2); share of criterion-negative changes with C ≥ 75 that A does not count (H3); the distribution of D (signed) and D+ = max(0, C − E) with the share of changes with a surplus (E > C); and the list of rater disagreements of two or more levels.

For the math scaffold, `validation/math/score.py` still computes A, D and kappa from its own CSV. It has no data either.

## Success criteria

| Hypothesis | Metric | Success |
|---|---|---|
| H1 | Quadratic-weighted kappa between the raters | ≥ 0.7 |
| H2 | AUC(A) vs AUC(C) for the criterion label (and AUC(E) alone) | AUC(A) > AUC(C), interpreted with the intervals |
| H3 | Share of criterion-negative changes with C ≥ 75 that A does not count | ≥ 80% |

With 20–30 changes the intervals will be wide: report the pilot as exploratory. If kappa < 0.7, recalibrate the anchors and repeat. If AUC(A) does not exceed AUC(C), or if E does not predict the criterion, redesign the unit.

## Ethics

- Informed consent from developers; the data must not be used to evaluate or rank individual people.
- Use only code you are allowed to share; pseudonymize developers in the sheet if the data will be published.
- Report all disagreements and all changes, including those that do not support the hypotheses. Do not drop rows after seeing the results.
