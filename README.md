# Deepracer-rewards

Repositorio personal para documentar avances de AWS DeepRacer y versionar funciones de recompensa antes de copiarlas al entorno de entrenamiento.

## Objetivo

- Diseñar y mejorar `reward_function.py` con enfoque en racing line.
- Documentar decisiones, resultados y siguientes pasos para compartirlos públicamente.
- Mantener un flujo seguro: este repo es el laboratorio; el copy/paste al entorno de entrenamiento se hace manualmente.

## Flujo de trabajo

1. Editar y probar lógica en este repositorio.
2. Mantener la función final en `reward_function.py`.
3. Copiar manualmente el contenido a `deepracer-for-cloud/custom_files/reward_function.py`.
4. Ejecutar entrenamiento en `deepracer-for-cloud`.
5. Registrar resultados en `EXPERIMENTOS.md` y `PROGRESO.md`.

## Estado actual

- Track base: `reinvent_base`.
- Reward principal: `reward_function.py`.
- Formato de racing line: `[x, y, speed, time]`.
- Velocidad objetivo inicial: `0.6 m/s` (estable para simulador).

## Referencias usadas (para seguir el mismo camino)

- DeepRacer for Cloud (entrenamiento local):
  - https://github.com/aws-deepracer-community/deepracer-for-cloud
- K1999 Race Line (base conceptual de línea óptima):
  - https://github.com/cdthompson/deepracer-k1999-race-lines

También se usan estas copias locales como consulta:
- `/home/chuchel/deepracer-for-cloud`
- `/home/chuchel/deepracer-k1999-race-lines`

## Archivos de documentación

- `PROGRESO.md`: bitácora de cambios importantes.
- `EXPERIMENTOS.md`: plantilla y registro de entrenamientos.
- `ROADMAP.md`: próximos hitos técnicos.

## Nota para publicación

Si vas a subir este repositorio a GitHub:
- agrega capturas de métricas por entrenamiento,
- añade videos cortos de comportamiento en simulador,
- evita incluir archivos sensibles (tokens, credenciales, llaves).
