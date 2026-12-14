#!/usr/bin/env python3
"""UMAI real-pilot analysis (v0.2 draft).

Reads pilot/scores.csv (copy of pilot/scores-template.csv, filled in by hand)
and reports, using the same kappa and AUC code as validation/simulate.py:

  H1  quadratic-weighted kappa between the two raters (levels 0-4)
  H2  AUC of C, E and A for the independent comprehension criterion
      (bootstrap 95% intervals, fixed seed)
  H3  share of criterion-negative changes with C >= 75 that A does not count
      (A < 75), and the distribution of D = C - E

Derived per change:
  C = 100 * verifications_passed / verifications_total
  E = mean(rater1_level, rater2_level) * 25
  A = min(C, E),  D = C - E (signed),  D+ = max(0, D) (comprehension debt proper)
  understood = 1 if criterion_correct / criterion_total >= --threshold (default 0.8)

Rows with any empty required field are skipped and counted. With no complete rows
the script prints a message and exits: it never produces numbers without data.

Usage:  python3 pilot/analyze.py [--csv pilot/scores.csv] [--threshold 0.8] [--boot 2000]
"""
import argparse
import csv
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "validation"))
from simulate import auc, quadratic_kappa  # noqa: E402  (same code as the simulation)

REQUIRED = [
    "verifications_passed", "verifications_total", "rater1_level",
    "rater2_level", "criterion_correct", "criterion_total",
]


def load(path, threshold):
    rows, skipped = [], 0
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if not (r.get("change_id") or "").strip():
                continue
            if any((r.get(k) or "").strip() == "" for k in REQUIRED):
                skipped += 1
                continue
            try:
                passed = float(r["verifications_passed"])
                total = float(r["verifications_total"])
                l1, l2 = int(r["rater1_level"]), int(r["rater2_level"])
                ok, ct = float(r["criterion_correct"]), float(r["criterion_total"])
            except ValueError:
                raise SystemExit(f"Non-numeric value in row {r.get('change_id')}")
            if not (total > 0 and ct > 0 and 0 <= passed <= total and 0 <= ok <= ct
                    and l1 in range(5) and l2 in range(5)):
                raise SystemExit(f"Out-of-range value in row {r.get('change_id')}")
            c = 100.0 * passed / total
            e = (l1 + l2) / 2 * 25
            rows.append(dict(id=r["change_id"], C=c, E=e, A=min(c, e), D=c - e,
                             l1=l1, l2=l2, y=1 if ok / ct >= threshold else 0))
    return rows, skipped


def boot_ci(rows, key, n_boot, seed=20261214):
    rng = random.Random(seed)
    vals = []
    for _ in range(n_boot):
        s = [rng.choice(rows) for _ in rows]
        labels = [r["y"] for r in s]
        if len(set(labels)) < 2:
            continue
        vals.append(auc([r[key] for r in s], labels))
    if len(vals) < 20:
        return None
    vals.sort()
    return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=str(ROOT / "pilot" / "scores.csv"))
    ap.add_argument("--threshold", type=float, default=0.8)
    ap.add_argument("--boot", type=int, default=2000)
    args = ap.parse_args()

    if not Path(args.csv).exists():
        raise SystemExit(f"{args.csv} not found. Copy pilot/scores-template.csv to pilot/scores.csv and fill it in.")
    rows, skipped = load(args.csv, args.threshold)
    if not rows:
        raise SystemExit(f"No complete rows ({skipped} incomplete). Nothing to analyze.")

    n = len(rows)
    pos = sum(r["y"] for r in rows)
    print(f"Complete changes: {n} (skipped incomplete: {skipped}); criterion-understood: {pos}, not: {n - pos}")
    if n < 20:
        print("WARNING: fewer than 20 changes; the protocol asks for 20-30.")

    k = quadratic_kappa([r["l1"] for r in rows], [r["l2"] for r in rows])
    print(f"\nH1  quadratic-weighted kappa between raters = {k:.3f}  (target >= 0.7)")

    if pos == 0 or pos == n:
        print("\nH2/H3: the criterion has only one class; AUC is undefined.")
    else:
        print("\nH2  AUC for the criterion label (95% bootstrap interval):")
        for key in ("C", "E", "A"):
            a = auc([r[key] for r in rows], [r["y"] for r in rows])
            ci = boot_ci(rows, key, args.boot)
            ci_s = f"[{ci[0]:.3f}, {ci[1]:.3f}]" if ci else "n/a"
            print(f"    AUC({key}) = {a:.3f}  {ci_s}")
        if len({r["C"] for r in rows}) == 1:
            print("    NOTE: C is constant, so AUC(C) = 0.5 by construction; H2 is not informative.")

        neg = [r for r in rows if r["y"] == 0]
        over = [r for r in neg if r["C"] >= 75]
        corr = [r for r in over if r["A"] < 75]
        print("\nH3  overcounting by C among criterion-negative changes:")
        print(f"    C >= 75: {len(over)} of {len(neg)}; not counted by A (A < 75): {len(corr)}"
              + (f" ({100 * len(corr) / len(over):.1f}%, target >= 80%)" if over else ""))

    d = [r["D"] for r in rows]
    qs = statistics.quantiles(d, n=4) if len(d) >= 2 else [d[0]] * 3
    print(f"\nD = C - E: mean {statistics.mean(d):.1f}, min {min(d):.1f}, "
          f"quartiles {qs[0]:.1f} / {qs[1]:.1f} / {qs[2]:.1f}, max {max(d):.1f}")
    dp = [max(0.0, x) for x in d]
    sur = sum(1 for x in d if x < 0)
    print(f"D+ = max(0, D): mean {statistics.mean(dp):.1f}; changes with a surplus (E > C): {sur} of {n}")
    print("\nDisagreements (|r1 - r2| >= 2), report them, do not average them away:")
    dis = [r["id"] for r in rows if abs(r["l1"] - r["l2"]) >= 2]
    print("    " + (", ".join(dis) if dis else "none"))


if __name__ == "__main__":
    main()
