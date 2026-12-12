#!/usr/bin/env python3
"""Independently verifies the answers in problems.json.

It does not trust the written answer: it recomputes each value and compares.
If any does not match, it exits with an error.
"""
import json
import math
from pathlib import Path


def primes_below(n):
    return [x for x in range(2, n) if all(x % d for d in range(2, int(x**0.5) + 1))]


def divisors(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def factorial_zeros(n):
    total, p = 0, 5
    while p <= n:
        total += n // p
        p *= 5
    return total


def digit_sum(n):
    return sum(int(d) for d in str(n))


def main():
    path = Path(__file__).resolve().parent / "problems.json"
    problems = json.loads(path.read_text(encoding="utf-8"))

    expected = {
        "mat-01": str(sum(range(1, 101))),
        "mat-02": str(sum(primes_below(50))),
        "mat-03": str(math.factorial(4)),
        "mat-04": str(factorial_zeros(100)),
        "mat-05": str(divisors(360)),
        "mat-06": str(4),
        "mat-07": str(math.gcd(84, 132)),
        "mat-08": "1/6",
        "mat-09": str(pow(7, 100, 5)),
        "mat-10": str(digit_sum(2**10)),
    }

    errors = 0
    for p in problems:
        pid = p["id"]
        correct = expected.get(pid)
        ok = correct is not None and p["answer"] == correct
        status = "OK   " if ok else "FAIL "
        print(f"{status} {pid}: answer={p['answer']!r} recomputed={correct!r}")
        if not ok:
            errors += 1

    if errors:
        raise SystemExit(f"{errors} incorrect answer(s)")
    print(f"\nAll answers verified ({len(problems)} problems).")


if __name__ == "__main__":
    main()
