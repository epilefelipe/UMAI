# Protocolo del piloto UMAI (validación real)

Este protocolo produce evidencia empírica de que la unidad `um` sirve. La simulación (`simulate.py`) demuestra consistencia interna; **este piloto demuestra validez real**.

## Objetivo

Comprobar que UMAI (a) es fiable entre evaluadores, (b) distingue avances comprendidos de no comprendidos y (c) corrige el sobreconteo de las métricas de capacidad.

## Hipótesis

- **H1 (fiabilidad):** dos evaluadores independientes puntúan `E` con `kappa ≥ 0.7`.
- **H2 (validez discriminante):** `A` separa avances comprendidos de no comprendidos mejor que `C` (mayor AUC).
- **H3 (valor añadido):** `D = C − E` identifica avances que `C` sobrecuenta (casos con `C` alto y comprensión baja).

## Muestra

- **10–20 avances reales** (commits, scripts, configuraciones) de 2–3 dominios.
- Cada avance se congela con un `diff` inmutable.
- Cada avance se registra con el esquema `spec/registro.schema.json`.

## Procedimiento por avance

1. Congelar el cambio y registrar el `diff`.
2. Medir `C` con el protocolo de la sección 5 de la especificación (pruebas; 3 repeticiones si hay inestabilidad; usar el mínimo).
3. La persona explica el cambio en **3 pasos**, sin ayuda.
4. **Dos evaluadores** aplican teach-back y puntúan `E` con la rúbrica 0–4.
5. Calcular `A = min(C, E)` y `D = C − E`.
6. Registrar el evento.

## Métricas y criterios de éxito

| Hipótesis | Métrica | Éxito |
|---|---|---|
| H1 | Kappa cuadrática entre evaluadores | `≥ 0.7` |
| H2 | AUC de `A` vs `C` para predecir comprensión real | `AUC(A) > AUC(C)` |
| H3 | % de avances con `C ≥ 75` y comprensión baja que `A` no cuenta | `≥ 80%` |
| Estabilidad | Test-retest de `C` en pruebas inestables | variación `≤ 5` puntos |

## Análisis

- Reportar `kappa`, `AUC(C)`, `AUC(A)` y distribución de `D`.
- Si `AUC(A) ≤ AUC(C)`, la unidad no aporta y debe rediseñarse.
- Si `kappa < 0.7`, recalibrar anclas antes de continuar.

## Ética y sesgos

- Evaluadores ciegos al resultado esperado.
- No revelar `C` al evaluador de `E` (evita anclaje).
- Registrar desacuerdos, no promediarlos sin análisis.
