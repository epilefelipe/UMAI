# Especificación UMAI v0.1

## 1. Alcance

UMAI (Unidad Métrica de Avance de IA / Unit Metric AI) define cómo medir un avance de IA de forma que solo cuente si es **verificable** y **comprensible**. Esta versión cubre un avance discreto (un cambio, una función, una decisión) en un contexto reproducible.

## 2. Magnitud y definiciones

- **Capacidad verificada `C`**: grado en que el cambio logra su objetivo, demostrado por pruebas o resultados observables.
- **Comprensión verificada `E`**: grado en que una persona explica y reproduce el cambio sin ayuda.
- **Avance medido**: `A = min(C, E)`.
- **Deuda de comprensión**: `D = C − E`.

## 3. Escala y unidad

- `C`, `E`, `A ∈ [0, 100]`.
- **1 um** = incremento de un punto en `min(C, E)` producido por un cambio que cumple las cuatro condiciones (necesario, implementable, entendible, reversible).
- La unidad es acumulativa: el avance total es la suma de `A` sobre los cambios registrados.

## 4. Rúbrica de comprensión `E` (0–4 → 0/25/50/75/100)

| Nivel | Puntaje | Criterio |
|---|---|---|
| 0 | 0 | No explica el cambio. |
| 1 | 25 | Nombra qué se hizo, pero no dónde ni por qué. |
| 2 | 50 | Explica parcialmente y necesita ayuda del asistente. |
| 3 | 75 | Explica completo y sin ayuda: qué, dónde y por qué. |
| 4 | 100 | Reproduce desde cero y anticipa fallas o casos límite. |

**Anclas** (ejemplo: "agregar validación de correo a un formulario"):

- **0**: "no sé qué se cambió".
- **25**: "se agregó una validación" (sin ubicación ni motivo).
- **50**: lo explica con preguntas guía del asistente.
- **75**: señala el archivo, la función y el motivo sin ayuda.
- **100**: lo reescribe desde cero y menciona casos límite (mayúsculas, dominios inválidos).

## 5. Protocolo de capacidad `C`

1. Congelar el cambio (diff inmutable).
2. Ejecutar la verificación: pruebas, comandos o resultados observables.
3. `C` = porcentaje de verificaciones que pasan. Si hay pruebas inestables, ejecutar 3 veces y usar el mínimo.
4. Registrar el comando y su salida como evidencia.

## 6. Procedimiento de medición

1. Congelar el cambio y registrar el diff.
2. Medir `C` con el protocolo de la sección 5.
3. Pedir a la persona una explicación en **3 pasos**, sin asistencia.
4. Aplicar teach-back: el evaluador repregunta y la persona reformula con sus palabras; puntuar `E` con la rúbrica.
5. Calcular `A = min(C, E)` y `D = C − E`.
6. Registrar el evento (sección 8).

## 7. Anclas y calibración

- Publicar un ejemplo por nivel (0/25/50/75/100) como referencia común.
- Calibrar evaluadores con esas anclas hasta alcanzar **`kappa ≥ 0.7`**.
- Recalibrar cuando cambie el dominio.

## 8. Registro mínimo (por avance)

Ver `spec/registro.schema.json` para el esquema válido y `examples/registro-ejemplo.json` para un ejemplo.

```json
{
  "id": "string",
  "fecha": "ISO-8601",
  "cambio": "qué se hizo",
  "diff": "referencia al commit/archivo",
  "verificacion": { "comando": "...", "resultado": "pass|fail|parcial", "C": 0 },
  "explicacion": ["paso 1", "paso 2", "paso 3"],
  "teach_back": { "nivel": 0, "evaluador": "...", "E": 0 },
  "A": 0,
  "D": 0,
  "notas": "lo que no se entendió"
}
```

## 9. Incertidumbre y confiabilidad

- **Acuerdo entre evaluadores**: 2 evaluadores independientes; reportar `kappa`.
- **Repetibilidad**: repetir `C` 3 veces en pruebas inestables.
- **Incertidumbre declarada**: `A ± rango` según variación de `C` y desacuerdo en `E`.

## 10. Limitaciones

- `E` es psicométrico y depende del evaluador.
- Riesgo de *gaming*: memorizar anclas sin comprensión real.
- Dependencia del dominio; las anclas deben revalidarse.

## 11. Plan de validación

- Piloto sobre `N` cambios en `K` dominios.
- Métricas: `kappa`, estabilidad test-retest, sensibilidad de `D` a avances no entendidos.
- Criterio de éxito: `kappa ≥ 0.7` y `D` que distingue avances comprendidos de no comprendidos.
