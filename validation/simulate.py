#!/usr/bin/env python3
"""UMAI v0.1 - Validation simulation.

Evaluates whether the UMAI unit (A = min(C, E), D = C - E) behaves as expected:

  H1 (reliability): two evaluators of E agree (quadratic kappa >= 0.7).
  H2 (discriminant validity): A separates comprehended from non-comprehended
      advances better than C alone (AUC).
  H3 (added value): D = C - E detects advances that C overcounts.

WARNING: this is a SIMULATION to verify the internal consistency and
discrimination of the design. It does NOT replace a pilot with human raters.
"""

import csv
import json
import random
from pathlib import Path

SEED = 20261212
N = 400
OUT = Path(__file__).resolve().parent / "results"


def clip(x, lo, hi):
    return max(lo, min(hi, x))


def auc(scores, labels):
    """Area under the ROC curve via pairwise comparisons."""
    pos = [s for s, l in zip(scores, labels) if l == 1]
    neg = [s for s, l in zip(scores, labels) if l == 0]
    if not pos or not neg:
        return float("nan")
    wins = 0.0
    for p in pos:
        for n in neg:
            if p > n:
                wins += 1.0
            elif p == n:
                wins += 0.5
    return wins / (len(pos) * len(neg))


def quadratic_kappa(a, b, k=5):
    """Cohen's kappa with quadratic weights for levels 0..k-1."""
    n = len(a)
    obs = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        obs[x][y] += 1
    hist_a = [0] * k
    hist_b = [0] * k
    for x in a:
        hist_a[x] += 1
    for y in b:
        hist_b[y] += 1
    w = [[((i - j) ** 2) / ((k - 1) ** 2) for j in range(k)] for i in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            expected = hist_a[i] * hist_b[j] / n
            num += w[i][j] * obs[i][j]
            den += w[i][j] * expected
    return 1 - num / den if den else float("nan")


def generate(scenario, n=N, seed=SEED):
    rng = random.Random(seed)
    rows = []
    for i in range(n):
        understood = 1 if rng.random() < 0.6 else 0
        true_level = rng.choice([3, 4, 4]) if understood else rng.choice([0, 1, 2])

        if scenario == "decoupled":
            c = rng.uniform(55, 100)
        else:  # coupled: capability correlates with comprehension
            base = {0: 50, 1: 65, 2: 75, 3: 90, 4: 97}[true_level]
            c = clip(rng.gauss(base, 7), 0, 100)

        def rater():
            return int(clip(round(true_level + rng.gauss(0, 0.6)), 0, 4))

        r1, r2 = rater(), rater()
        e_meas = ((r1 + r2) / 2) * 25
        a = min(c, e_meas)
        d = c - e_meas
        rows.append(
            dict(
                i=i,
                understood=understood,
                true_level=true_level,
                C=round(c, 2),
                r1=r1,
                r2=r2,
                E=round(e_meas, 2),
                A=round(a, 2),
                D=round(d, 2),
            )
        )
    return rows


def analyze(rows):
    labels = [r["understood"] for r in rows]
    c_scores = [r["C"] for r in rows]
    a_scores = [r["A"] for r in rows]

    understood = [r for r in rows if r["understood"] == 1]
    not_understood = [r for r in rows if r["understood"] == 0]

    overcounted = [r for r in not_understood if r["C"] >= 75]
    corrected = [r for r in overcounted if r["A"] < 75]

    return {
        "n": len(rows),
        "kappa_E": round(quadratic_kappa([r["r1"] for r in rows], [r["r2"] for r in rows]), 3),
        "auc_C": round(auc(c_scores, labels), 3),
        "auc_A": round(auc(a_scores, labels), 3),
        "mean_A_understood": round(sum(r["A"] for r in understood) / len(understood), 2),
        "mean_A_not_understood": round(sum(r["A"] for r in not_understood) / len(not_understood), 2),
        "mean_D_understood": round(sum(r["D"] for r in understood) / len(understood), 2),
        "mean_D_not_understood": round(sum(r["D"] for r in not_understood) / len(not_understood), 2),
        "overcount_C": len(overcounted),
        "overcount_C_pct": round(100 * len(overcounted) / len(not_understood), 1),
        "corrected_by_A": len(corrected),
        "corrected_by_A_pct": round(100 * len(corrected) / len(overcounted), 1) if overcounted else 0.0,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    all_results = {}
    for scenario in ("decoupled", "coupled"):
        rows = generate(scenario)
        all_results[scenario] = analyze(rows)
        with open(OUT / f"records-{scenario}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    with open(OUT / "results.json", "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    print("UMAI v0.1 - Validation simulation")
    print(f"Seed={SEED}  N per scenario={N}\n")
    for scenario, r in all_results.items():
        print(f"[{scenario}]")
        print(f"  H1 reliability: kappa(E) = {r['kappa_E']}  (target >= 0.7)")
        print(f"  H2 discrimination: AUC(C) = {r['auc_C']}  AUC(A) = {r['auc_A']}")
        print(f"  mean A: understood={r['mean_A_understood']}  not understood={r['mean_A_not_understood']}")
        print(f"  mean D: understood={r['mean_D_understood']}  not understood={r['mean_D_not_understood']}")
        print(f"  H3 C overcount: {r['overcount_C']} advances ({r['overcount_C_pct']}% of not understood)")
        print(f"     corrected by A (A<75): {r['corrected_by_A']} ({r['corrected_by_A_pct']}%)\n")


if __name__ == "__main__":
    main()
