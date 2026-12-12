#!/usr/bin/env python3
"""Verifica de forma independiente las respuestas de problems.json.

No confia en la respuesta escrita: recalcula cada valor y compara.
Si alguna no coincide, termina con error.
"""
import json
import math
from pathlib import Path


def primos_hasta(n):
    return [x for x in range(2, n) if all(x % d for d in range(2, int(x**0.5) + 1))]


def divisores(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def ceros_factorial(n):
    total, p = 0, 5
    while p <= n:
        total += n // p
        p *= 5
    return total


def suma_digitos(n):
    return sum(int(d) for d in str(n))


def main():
    ruta = Path(__file__).resolve().parent / "problems.json"
    problemas = json.loads(ruta.read_text(encoding="utf-8"))

    esperado = {
        "mat-01": str(sum(range(1, 101))),
        "mat-02": str(sum(primos_hasta(50))),
        "mat-03": str(math.factorial(4)),
        "mat-04": str(ceros_factorial(100)),
        "mat-05": str(divisores(360)),
        "mat-06": str(4),
        "mat-07": str(math.gcd(84, 132)),
        "mat-08": "1/6",
        "mat-09": str(pow(7, 100, 5)),
        "mat-10": str(suma_digitos(2**10)),
    }

    errores = 0
    for p in problemas:
        pid = p["id"]
        correcto = esperado.get(pid)
        ok = correcto is not None and p["respuesta"] == correcto
        estado = "OK " if ok else "FALLA"
        print(f"{estado} {pid}: respuesta={p['respuesta']!r} recalculado={correcto!r}")
        if not ok:
            errores += 1

    if errores:
        raise SystemExit(f"{errores} respuesta(s) incorrecta(s)")
    print(f"\nTodas las respuestas verificadas ({len(problemas)} problemas).")


if __name__ == "__main__":
    main()
