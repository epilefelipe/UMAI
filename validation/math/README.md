# Piloto con problemas matemáticos

Los problemas matemáticos resueltos son el corpus ideal para validar UMAI:

- **C es objetivo:** la respuesta es correcta o no (sin ambigüedad).
- **E es medible:** la persona explica el procedimiento y se puntúa con la rúbrica.

## Por qué este piloto demuestra la unidad

Todos los problemas de `problems.json` tienen respuesta verificada, así que `C = 100` en todos. Entonces **`C` sola no puede distinguirlos** — no aporta señal. La única información que diferencia un avance de otro es `E`. Si `A = min(C, E)` ordena los problemas de forma distinta según la comprensión, la unidad **aporta valor donde `C` es ciega**.

## Archivos

- `problems.json` — 10 problemas con respuesta y solución paso a paso.
- `verificar.py` — recalcula cada respuesta de forma independiente (garantiza que la clave es correcta).
- `evaluaciones.csv` — plantilla para puntuar `E` (columnas `id,evaluador,nivel`).
- `score.py` — calcula `A`, `D`, `kappa` y ordena por deuda.

## Cómo ejecutar

1. Verifica las respuestas:

```bash
python3 validation/math/verificar.py
```

2. Pide a dos personas que, para cada problema, expliquen la solución **sin ayuda** y puntúen con la rúbrica 0–4 (0 = no explica, 4 = reproduce y anticipa fallas). Registra en `evaluaciones.csv`:

```csv
id,evaluador,nivel
mat-01,ana,4
mat-01,luis,3
mat-02,ana,3
mat-02,luis,3
```

3. Calcula la unidad:

```bash
python3 validation/math/score.py
```

## Interpretación

- `A` alto y `D` bajo → problema comprendido.
- `A` bajo y `D` alto → resuelto pero no entendido: **deuda de comprensión**.
- `kappa ≥ 0.7` → los evaluadores son consistentes.

## Advertencia

Con `C` fija en 100 este piloto mide **discriminación por comprensión**, no la relación capacidad/comprensión. Para eso, usa problemas donde algunas soluciones fallen (`C < 100`); `score.py` acepta `--C` o se puede extender a un CSV de resultados por problema.
