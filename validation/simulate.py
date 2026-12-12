#!/usr/bin/env python3
"""UMAI v0.1 - Simulacion de validacion.

Evalua si la unidad UMAI (A = min(C, E), D = C - E) se comporta como se espera:

  H1 (fiabilidad): dos evaluadores de E coinciden (kappa cuadratica >= 0.7).
  H2 (validez discriminante): A distingue avances comprendidos de no
      comprendidos mejor que C por si sola (AUC).
  H3 (valor anadido): D = C - E detecta avances que C sobrecuenta.

ADVERTENCIA: es una SIMULACION para verificar consistencia interna y
discriminacion del diseno. NO sustituye un piloto con evaluadores humanos.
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
    """Area bajo la curva ROC via comparaciones por pares."""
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


def cohen_kappa_quadratic(a, b, k=5):
    """Kappa de Cohen con pesos cuadraticos para niveles 0..k-1."""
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

        if scenario == "desacoplado":
            c = rng.uniform(55, 100)
        else:  # acoplado: la capacidad correlaciona con la comprension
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
        "kappa_E": round(cohen_kappa_quadratic([r["r1"] for r in rows], [r["r2"] for r in rows]), 3),
        "auc_C": round(auc(c_scores, labels), 3),
        "auc_A": round(auc(a_scores, labels), 3),
        "mean_A_entendidos": round(sum(r["A"] for r in understood) / len(understood), 2),
        "mean_A_no_entendidos": round(sum(r["A"] for r in not_understood) / len(not_understood), 2),
        "mean_D_entendidos": round(sum(r["D"] for r in understood) / len(understood), 2),
        "mean_D_no_entendidos": round(sum(r["D"] for r in not_understood) / len(not_understood), 2),
        "sobreconteo_C": len(overcounted),
        "sobreconteo_C_pct": round(100 * len(overcounted) / len(not_understood), 1),
        "corregidos_por_A": len(corrected),
        "corregidos_por_A_pct": round(100 * len(corrected) / len(overcounted), 1) if overcounted else 0.0,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    all_results = {}
    for scenario in ("desacoplado", "acoplado"):
        rows = generate(scenario)
        all_results[scenario] = analyze(rows)
        with open(OUT / f"registros-{scenario}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    with open(OUT / "resultados.json", "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    print("UMAI v0.1 - Simulacion de validacion")
    print(f"Semilla={SEED}  N por escenario={N}\n")
    for scenario, r in all_results.items():
        print(f"[{scenario}]")
        print(f"  H1 fiabilidad: kappa(E) = {r['kappa_E']}  (meta >= 0.7)")
        print(f"  H2 discriminacion: AUC(C) = {r['auc_C']}  AUC(A) = {r['auc_A']}")
        print(f"  A medio: entendidos={r['mean_A_entendidos']}  no entendidos={r['mean_A_no_entendidos']}")
        print(f"  D medio: entendidos={r['mean_D_entendidos']}  no entendidos={r['mean_D_no_entendidos']}")
        print(f"  H3 sobreconteo de C: {r['sobreconteo_C']} avances ({r['sobreconteo_C_pct']}% de no entendidos)")
        print(f"     corregidos por A (A<75): {r['corregidos_por_A']} ({r['corregidos_por_A_pct']}%)\n")


if __name__ == "__main__":
    main()
