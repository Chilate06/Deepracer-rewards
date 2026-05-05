# Roadmap

## Fase 1: Base estable (actual)

- [x] Implementar reward con racing line `[x, y, speed, time]`.
- [x] Mantener velocidad fija `0.6 m/s` para estabilidad inicial.
- [x] Documentar arquitectura y criterios de tuning.

## Fase 2: Optimización en simulador

- [ ] Crear versión alternativa "rápida" de configuración (más exigente en ritmo).
- [ ] Comparar 2-3 corridas con cambios de pesos en `self.config`.
- [ ] Registrar resultados con evidencia en `EXPERIMENTOS.md`.

## Fase 3: Preparación para coche físico

- [ ] Definir velocidades objetivo por tramo (recta/curva).
- [ ] Recalcular `time_from_prev` con nueva columna de velocidad.
- [ ] Ajustar tolerancias de heading/steering para ruido real.

## Fase 4: Publicación

- [ ] Subir repositorio a GitHub.
- [ ] Agregar README con resultados comparativos y contexto.
- [ ] Publicar video o GIF de comportamiento del modelo entrenado.
