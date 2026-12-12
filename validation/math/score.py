#!/usr/bin/env python3
"""Math pilot for UMAI.

Every problem in problems.json has a correct answer, so C = 100 for each one.
Therefore C alone CANNOT distinguish them: the only signal that separates one
advance from another is comprehension E.

Reads one or more evaluations CSVs (id,evaluator,level) with levels 0-4, and computes:
  E = mean(level) * 25
  A = min(C, E)
  D = C - E
It reports kappa (with exactly 2 complete evaluators) and the table sorted by debt.
"""
import argparse
import csv
import json
from pathlib import Path


def quadratic_kappa(a, b, k=5):
    n = len(a)
    obs = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        obs[x][y] += 1
    ha = [a.count(i) for i in range(k)]
    hb = [b.count(i) for i in range(k)]
    w = [[((i - j) ** 2) / ((k - 1) ** 2) for j in range(k)] for i in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            num += w[i][j] * obs[i][j]
            den += w[i][j] * ha[i] * hb[j] / n
    return 1 - num / den if den else float("nan")


def main():
    base = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--problems", default=str(base / "problems.json"))
    ap.add_argument("--evaluations", nargs="+", default=[str(base / "evaluations.csv")])
    ap.add_argument("--C", type=float, default=100.0)
    args = ap.parse_args()

    problems = json.loads(Path(args.problems).read_text(encoding="utf-8"))
    ids = [p["id"] for p in problems]

    by_evaluator = {}
    for path in args.evaluations:
        ev = Path(path)
        if not ev.exists():
            continue
        with open(ev, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if not row.get("id") or row.get("level", "") == "":
                    continue
                by_evaluator.setdefault(row["evaluator"], {})[row["id"]] = int(row["level"])

    if not by_evaluator:
        raise SystemExit(
            "No evaluation data. Fill evaluations.csv "
            "(columns: id,evaluator,level) and run again."
        )

    print(f"Problems: {len(ids)} | Fixed C = {args.C} (correct answers)\n")
    print(f"{'id':7} {'levels':16} {'E':>5} {'A':>6} {'D':>6}")
    rows = []
    for pid in ids:
        levels = [m[pid] for m in by_evaluator.values() if pid in m]
        if not levels:
            continue
        e = sum(levels) / len(levels) * 25
        a = min(args.C, e)
        d = args.C - e
        rows.append((pid, levels, e, a, d))
        print(f"{pid:7} {str(levels):16} {e:>5.1f} {a:>6.1f} {d:>6.1f}")

    rows.sort(key=lambda r: r[4], reverse=True)
    print("\nSorted by debt D (highest first):")
    for pid, _, e, a, d in rows:
        print(f"  {pid}: A={a:.0f} um, D={d:.0f}")

    if rows:
        mean_a = sum(r[3] for r in rows) / len(rows)
        mean_d = sum(r[4] for r in rows) / len(rows)
        print(f"\nMean A = {mean_a:.1f} um | Mean D = {mean_d:.1f}")
        print("C is constant: it does not distinguish; A does, because it depends on E.")

    complete = [ev for ev, m in by_evaluator.items() if all(i in m for i in ids)]
    if len(complete) == 2:
        a = [by_evaluator[complete[0]][i] for i in ids]
        b = [by_evaluator[complete[1]][i] for i in ids]
        print(f"\nkappa({complete[0]}, {complete[1]}) = {quadratic_kappa(a, b):.3f} (target >= 0.7)")
    else:
        print("\nkappa: exactly 2 evaluators with all problems are required.")


if __name__ == "__main__":
    main()
