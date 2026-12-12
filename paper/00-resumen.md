# Resumen

El progreso de la IA suele medirse solo por capacidad: qué logra hacer un sistema. Esa métrica ignora dos fallas que aparecen en la práctica: avances que no pueden implementarse en el contexto real y avances que el humano no comprende. Como resultado, el progreso se acumula sin que las personas puedan seguirlo ni gobernarlo.

Presentamos **UMAI** (Unidad Métrica de Avance de IA / Unit Metric AI), una unidad que solo cuenta un avance cuando es simultáneamente verificable e inteligible. UMAI modela cada avance en dos ejes —capacidad verificada (C) y comprensión verificada (E)— y define el avance como `min(C, E)`; la diferencia `C − E` constituye una deuda de comprensión que activa un candado de decisión con veredictos de avanzar, pausar o rechazar.

Describimos el protocolo de medición (verificación automática más teach-back), el registro mínimo por avance y el marco de cuatro condiciones (necesario, implementable, entendible y reversible). Proponemos UMAI como métrica complementaria a las evaluaciones de capacidad y como base para políticas de avance responsable: el progreso que no se puede implementar o entender no suma y se frena.

**Palabras clave:** medición de progreso, IA, comprensión humana, human-in-the-loop, verificación, gobernanza de IA.
