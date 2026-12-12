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
```

## Estado

Versión **v0.1** (borrador). Pendiente: validación piloto y calibración de la rúbrica de comprensión.

## Cómo citar

> epilefelipe. *UMAI: Unidad Métrica de Avance de IA (Unit Metric AI)*, v0.1. 2026.
