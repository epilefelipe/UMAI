# Validación de UMAI

Para decir que la unidad "sirve" hay que definir **qué** debe demostrar. UMAI se valida contra tres hipótesis falsables:

- **H1 — Fiabilidad:** dos evaluadores independientes puntúan `E` de forma consistente (`kappa ≥ 0.7`).
- **H2 — Validez discriminante:** `A = min(C, E)` distingue avances comprendidos de no comprendidos mejor que `C` sola (mayor AUC).
- **H3 — Valor añadido:** `D = C − E` detecta avances que `C` sobrecuenta (`C` alto con comprensión baja).

## Dos niveles de evidencia

| Nivel | Qué prueba | Herramienta |
|---|---|---|
| Interno | Consistencia y discriminación del diseño | `simulate.py` |
| Real | Validez empírica con personas | `protocolo-piloto.md` |

## Cómo ejecutar la simulación

```bash
python3 validation/simulate.py
```

Genera `validation/results/resultados.json` y un CSV por escenario. Semilla fija (`20261212`, `N=400`), por lo que es reproducible.

## Resultados de la simulación

| Escenario | kappa(E) | AUC(C) | AUC(A) | Sobreconteo de C | Corregido por A |
|---|---|---|---|---|---|
| Desacoplado | 0.859 | 0.477 | **0.985** | 62.0% | 99.0% |
| Acoplado | 0.862 | 0.988 | 0.983 | 23.0% | 89.5% |

- **H1:** se cumple en ambos escenarios (`kappa > 0.7`).
- **H2:** cuando la capacidad no garantiza comprensión (*desacoplado*), `C` es casi azar (`AUC 0.477`) mientras `A` discrimina casi perfecto (`AUC 0.985`). Cuando van juntas (*acoplado*), `A` no empeora a `C`.
- **H3:** la mayoría de los avances no comprendidos tenían `C ≥ 75`; `A` deja de contarlos en el 89–99% de los casos.

## Advertencia

La simulación **codifica la premisa** del marco (la capacidad puede crecer sin comprensión). Verifica que la lógica interna funciona y que la unidad aporta señal exactamente en el caso para el que fue diseñada, pero **no demuestra** la prevalencia real de ese caso. Esa prueba es el piloto con evaluadores humanos: ver `protocolo-piloto.md`.

## Próximo paso

Ejecutar el piloto con 10–20 avances reales y dos evaluadores. Si `AUC(A) ≤ AUC(C)` o `kappa < 0.7`, la unidad debe rediseñarse o recalibrarse.
