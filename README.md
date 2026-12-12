# UMAI — Unidad Métrica de Avance de IA

**UMAI** (*Unidad Métrica de Avance de IA* / *Unit Metric AI*) es una unidad de medida para el progreso de la IA que solo cuenta un avance cuando es **verificable** y **comprensible** por una persona.

## Idea central

El progreso de la IA suele medirse solo por capacidad. UMAI añade una segunda condición: si el humano no puede explicar ni reproducir el avance, ese avance no suma. Así se evita el progreso que no puede implementarse o no puede entenderse.

- Capacidad verificada: `C`
- Comprensión verificada: `E`
- Avance medido: `A = min(C, E)`
- Deuda de comprensión: `D = C − E`
- Unidad: `1 um = 1 punto de min(C, E)` producido por un cambio que cumple las cuatro condiciones (necesario, implementable, entendible, reversible).

## Estructura

```
paper/
  00-resumen.md              Resumen del paper
  01-especificacion-v0.1.md  Definición de la unidad, rúbrica y protocolo
spec/
  registro.schema.json       Esquema JSON del registro de avances
examples/
  registro-ejemplo.json      Ejemplo de registro válido
validation/
  README.md                  Validación interna y resultados
  simulate.py                Simulación reproducible (H1–H3)
  protocolo-piloto.md        Protocolo del piloto con evaluadores humanos
  results/                   Resultados generados por simulate.py
  math/                      Piloto con problemas matematicos (C objetivo)
```

## Validación

La unidad se evalúa con tres hipótesis falsables: fiabilidad entre evaluadores (`kappa`), validez discriminante (`A` vs `C`) y valor añadido (`D`). La simulación reproducible ya muestra que `A` discrimina cuando la capacidad crece sin comprensión (`AUC` 0.985 frente a 0.477 de `C`). La prueba empírica definitiva es el piloto descrito en `validation/protocolo-piloto.md`.

## Estado

Versión **v0.1** (borrador). Validación interna completa; pendiente el piloto con evaluadores humanos y la calibración de la rúbrica de comprensión.

## Cómo citar

> epilefelipe. *UMAI: Unidad Métrica de Avance de IA (Unit Metric AI)*, v0.1. 2026.
