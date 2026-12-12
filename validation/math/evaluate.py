#!/usr/bin/env python3
"""Interactive assistant to score comprehension (E) for UMAI.

It shows each problem and its reference solution, asks for the 0-4 level,
and saves the score to a CSV. It resumes: it skips ids already scored.

Usage:
  python3 validation/math/evaluate.py --evaluator ana
  python3 validation/math/evaluate.py --evaluator ana \
      --problems validation/math/gsm8k/problems.json \
      --output validation/math/evaluations-ana.csv
"""
import argparse
import csv
import json
from pathlib import Path

RUBRIC = {
    0: "does not explain",
    1: "names it, without where or why",
    2: "partial, with help",
    3: "complete, without help",
    4: "reproduces and anticipates failures",
}


def main():
    base = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--problems", default=str(base / "problems.json"))
    ap.add_argument("--evaluator", required=True)
    ap.add_argument("--output", default=None)
    args = ap.parse_args()

    output = Path(args.output) if args.output else base / f"evaluations-{args.evaluator}.csv"
    problems = json.loads(Path(args.problems).read_text(encoding="utf-8"))

    done = set()
    if output.exists():
        with open(output, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("level", "") != "":
                    done.add(row["id"])

    new_file = not output.exists()
    with open(output, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["id", "evaluator", "level"])
        for p in problems:
            if p["id"] in done:
                continue
            print("\n" + "=" * 62)
            print(f"[{p['id']}] {p['question']}")
            print("\nReference solution:")
            for i, s in enumerate(p["solution"], 1):
                print(f"  {i}. {s}")
            print("\nRubric: " + " | ".join(f"{k}={v}" for k, v in RUBRIC.items()))
            while True:
                raw = input(f"Level 0-4 ({args.evaluator}; Enter skips, q quits): ").strip()
                if raw.lower() == "q":
                    print("Saved. Exiting.")
                    return
                if raw == "":
                    break
                if raw in {"0", "1", "2", "3", "4"}:
                    w.writerow([p["id"], args.evaluator, raw])
                    f.flush()
                    break
                print("Invalid value: use 0, 1, 2, 3, 4.")
    print(f"\nDone. Scores saved to {output}")


if __name__ == "__main__":
    main()
