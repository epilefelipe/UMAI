#!/usr/bin/env python3
"""Piloto de matematicas para UMAI.

Todos los problemas de problems.json tienen respuesta correcta, por lo que
C = 100 para cada uno. Entonces C sola NO puede distinguirlos: la unica
senal que diferencia un avance de otro es la comprension E.

Lee evaluaciones.csv (id,evaluador,nivel) con niveles 0-4, calcula:
  E = media(nivel) * 25
  A = min(C, E)
  D = C - E
y reporta kappa (si hay 2 evaluadores) y la tabla ordenada por deuda.
"""
import argparse
import csv
import json
from pathlib import Path


def kappa_quadratica(a, b, k=5):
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
    ap.add_argument("--problemas", default=str(base / "problems.json"))
    ap.add_argument("--evaluaciones", nargs="+", default=[str(base / "evaluaciones.csv")])
    ap.add_argument("--C", type=float, default=100.0)
    args = ap.parse_args()

    problemas = json.loads(Path(args.problemas).read_text(encoding="utf-8"))
    ids = [p["id"] for p in problemas]

    por_evaluador = {}
    for ruta in args.evaluaciones:
        ev = Path(ruta)
        if not ev.exists():
            continue
        with open(ev, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if not row.get("id") or row.get("nivel", "") == "":
                    continue
                por_evaluador.setdefault(row["evaluador"], {})[row["id"]] = int(row["nivel"])

    if not por_evaluador:
        raise SystemExit(
            "Sin datos de evaluacion. Completa evaluaciones.csv "
            "(columnas: id,evaluador,nivel) y vuelve a ejecutar."
        )

    print(f"Problemas: {len(ids)} | C fija = {args.C} (respuestas correctas)\n")
    print(f"{'id':7} {'niveles':18} {'E':>5} {'A':>6} {'D':>6}")
    filas = []
    for pid in ids:
        niveles = [m[pid] for m in por_evaluador.values() if pid in m]
        if not niveles:
            continue
        e = sum(niveles) / len(niveles) * 25
        a = min(args.C, e)
        d = args.C - e
        filas.append((pid, niveles, e, a, d))
        print(f"{pid:7} {str(niveles):18} {e:>5.1f} {a:>6.1f} {d:>6.1f}")

    filas.sort(key=lambda r: r[4], reverse=True)
    print("\nOrdenado por deuda D (mayor primero):")
    for pid, _, e, a, d in filas:
        print(f"  {pid}: A={a:.0f} um, D={d:.0f}")

    if filas:
        a_media = sum(r[3] for r in filas) / len(filas)
        d_media = sum(r[4] for r in filas) / len(filas)
        print(f"\nA medio = {a_media:.1f} um | D medio = {d_media:.1f}")
        print("C constante: no distingue; A si, porque depende de E.")

    completos = [ev for ev, m in por_evaluador.items() if all(i in m for i in ids)]
    if len(completos) == 2:
        a = [por_evaluador[completos[0]][i] for i in ids]
        b = [por_evaluador[completos[1]][i] for i in ids]
        print(f"\nkappa({completos[0]}, {completos[1]}) = {kappa_quadratica(a, b):.3f} (meta >= 0.7)")
    else:
        print("\nkappa: se necesitan exactamente 2 evaluadores con todos los problemas.")


if __name__ == "__main__":
    main()
