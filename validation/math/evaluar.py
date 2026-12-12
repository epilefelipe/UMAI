#!/usr/bin/env python3
"""Asistente interactivo para puntuar comprension (E) de UMAI.

Muestra cada problema y su solucion de referencia, pide el nivel 0-4 y
guarda la puntuacion en un CSV. Reanuda: omite los ids ya puntuados.

Uso:
  python3 validation/math/evaluar.py --evaluador ana
  python3 validation/math/evaluar.py --evaluador ana \
      --problemas validation/math/gsm8k/problems.json \
      --salida validation/math/evaluaciones-ana.csv
"""
import argparse
import csv
import json
from pathlib import Path

RUBRICA = {
    0: "no explica",
    1: "nombra, sin donde ni por que",
    2: "parcial, con ayuda",
    3: "completo y sin ayuda",
    4: "reproduce y anticipa fallas",
}


def main():
    base = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--problemas", default=str(base / "problems.json"))
    ap.add_argument("--evaluador", required=True)
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()

    salida = Path(args.salida) if args.salida else base / f"evaluaciones-{args.evaluador}.csv"
    problemas = json.loads(Path(args.problemas).read_text(encoding="utf-8"))

    hechos = set()
    if salida.exists():
        with open(salida, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("nivel", "") != "":
                    hechos.add(row["id"])

    nuevo = not salida.exists()
    with open(salida, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["id", "evaluador", "nivel"])
        for p in problemas:
            if p["id"] in hechos:
                continue
            print("\n" + "=" * 62)
            print(f"[{p['id']}] {p['pregunta']}")
            print("\nSolucion de referencia:")
            for i, s in enumerate(p["solucion"], 1):
                print(f"  {i}. {s}")
            print("\nRubrica: " + " | ".join(f"{k}={v}" for k, v in RUBRICA.items()))
            while True:
                raw = input(f"Nivel 0-4 ({args.evaluador}; Enter omite, q sale): ").strip()
                if raw.lower() == "q":
                    print("Guardado. Saliendo.")
                    return
                if raw == "":
                    break
                if raw in {"0", "1", "2", "3", "4"}:
                    w.writerow([p["id"], args.evaluador, raw])
                    f.flush()
                    break
                print("Valor invalido: usa 0, 1, 2, 3, 4.")
    print(f"\nListo. Puntuaciones en {salida}")


if __name__ == "__main__":
    main()
