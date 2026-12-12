# Piloto con problemas matemáticos

Los problemas matemáticos resueltos son el corpus ideal para validar UMAI:

- **C es objetivo:** la respuesta es correcta o no (sin ambigüedad).
- **E es medible:** la persona explica el procedimiento y se puntúa con la rúbrica.

## Por qué este piloto demuestra la unidad

Todos los problemas de `problems.json` tienen respuesta verificada, así que `C = 100` en todos. Entonces **`C` sola no puede distinguirlos** — no aporta señal. La única información que diferencia un avance de otro es `E`. Si `A = min(C, E)` ordena los problemas de forma distinta según la comprensión, la unidad **aporta valor donde `C` es ciega**.

## Archivos

- `problems.json` — 10 problemas originales con respuesta y solución paso a paso.
- `gsm8k/problems.json` — 20 problemas de GSM8K (atribución en `gsm8k/LICENSE-ATTRIBUTION.md`).
- `verificar.py` — recalcula cada respuesta original de forma independiente.
- `evaluar.py` — asistente por terminal que muestra cada problema y guarda el nivel 0–4 (reanudable).
- `evaluaciones.csv` — plantilla manual (`id,evaluador,nivel`).
- `score.py` — calcula `A`, `D`, `kappa` y ordena por deuda.

## Cómo ejecutar

1. Verifica las respuestas originales:

```bash
python3 validation/math/verificar.py
```

2. Cada evaluador puntúa con el asistente (retoma donde se quedó si se corta):

```bash
# corpus original
python3 validation/math/evaluar.py --evaluador ana

# corpus GSM8K
python3 validation/math/evaluar.py --evaluador ana \
  --problemas validation/math/gsm8k/problems.json \
  --salida validation/math/evaluaciones-ana.csv
```

El asistente muestra la solución de referencia y pide el nivel 0–4 (0 = no explica, 4 = reproduce y anticipa fallas).

3. Calcula la unidad combinando las hojas de los dos evaluadores:

```bash
python3 validation/math/score.py \
  --evaluaciones validation/math/evaluaciones-ana.csv \
                 validation/math/evaluaciones-luis.csv
```

## Interpretación

- `A` alto y `D` bajo → problema comprendido.
- `A` bajo y `D` alto → resuelto pero no entendido: **deuda de comprensión**.
- `kappa ≥ 0.7` → los evaluadores son consistentes.

## Advertencia

Con `C` fija en 100 este piloto mide **discriminación por comprensión**, no la relación capacidad/comprensión. Para eso, usa problemas donde algunas soluciones fallen (`C < 100`); `score.py` acepta `--C` o se puede extender a un CSV de resultados por problema.
