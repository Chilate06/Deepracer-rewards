# Progreso del proyecto

## 2026-05-05

### Implementación
- Se migró `reward_function.py` a una arquitectura basada en clase (`Reward`).
- Se adoptó formato de racing line `[x, y, speed, time]`.
- Se generó `time` por segmento con la fórmula `distancia / speed`.
- Se dejó `speed = 0.6 m/s` para todos los puntos, priorizando estabilidad.

### Lógica de reward
- Cálculo de los dos puntos de racing line más cercanos.
- Distancia perpendicular al segmento ideal.
- Cálculo de diferencia de heading contra dirección ideal del tramo.
- Estimación de tiempo proyectado de vuelta para evaluar ritmo.
- Combinación ponderada de línea, velocidad, heading, ritmo y progreso.
- Penalizaciones por salida de pista, reversa y maniobras agresivas.

### Documentación
- Se creó `README.md` en español con guía funcional y plan de evolución.
- Se añadieron docstrings en español para las funciones principales.
- Se inicializó repositorio Git local para versionar avances.
- Se añadieron `EXPERIMENTOS.md` y `ROADMAP.md` para trazabilidad pública.

## Próximos hitos

1. Ajustar velocidades por tramo cuando esté disponible el coche físico.
2. Comparar configuración "estable" vs "rápida" con sesiones cortas de entrenamiento.
3. Publicar historial de experimentos (hiperparámetros, resultados, capturas de tiempos) para trazabilidad pública.
