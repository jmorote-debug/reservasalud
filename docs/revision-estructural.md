# Revisión estructural y auditoría de IA · Lab 2

## F.1 Revisión del código heredado

Referencia: `b01c79b`, antes de la refactorización.

| Problema | Ubicación | Gravedad | Comentario propio |
|---|---|---|---|
| SRP | `servicio_citas.py:29` | Alta | `issue (blocking):` Separar casos de uso, persistencia y notificaciones. Una sola clase concentra responsabilidades con diferentes motivos de cambio. |
| DIP | `servicio_citas.py:35` | Alta | `issue (blocking):` Inyectar repositorio, notificador y reloj mediante puertos, para facilitar las pruebas. |
| SQL dinámico | `servicio_citas.py:182` | Alta | `issue (blocking):` Parametrizar la consulta de historial. La interpolación de valores no es aceptable en SQL. |
| DRY | `servicio_citas.py:122` | Media | `suggestion (non-blocking):` Centralizar la construcción y el envío de avisos en un adaptador. |

## F.2 y F.3 Auditoría de la revisión de ChatGPT

La revisión original se conserva en `docs/evidencias/lab2/E8_revision-ia.md`.
Las ubicaciones se han obtenido del código heredado, no de la versión refactorizada.

| Comentario IA | Clasificación | Ubicación comprobada | Justificación |
|---|---|---|---|
| 1 | Confirmado | `servicio_citas.py:29` | La clase concentra validación, SQL y notificación. |
| 2 | Confirmado | `servicio_citas.py:35` | El constructor instancia infraestructura directamente. |
| 3 | Confirmado | `servicio_citas.py:182` | La consulta del historial interpolaba el teléfono. |
| 4 | Confirmado | `servicio_citas.py:122` | Existe duplicación de la composición y envío de mensajes. |
| 5 | Confirmado | `servicio_citas.py:70` | La lógica de negocio conoce excepciones HTTP. |
| 6 | Confirmado | `servicio_citas.py:88` | La duración se decide con una condición en lugar del catálogo. |
| 7 | Confirmado | `servicio_citas.py:80` | Las reglas temporales utilizan el reloj del sistema. |
| 8 | Confirmado | `servicio_citas.py:186` | El historial consulta el profesional por cada fila. |
| 9 | Discutible | `servicio_citas.py:103` | Detectar solapamientos sería una mejora funcional, no un refactor neutro. |

## Reflexión

La revisión automática ayudó a identificar la concentración de responsabilidades,
el acoplamiento a la infraestructura, la repetición de notificaciones, el uso del
reloj real y la construcción insegura de SQL. La comprobación humana fue necesaria
para distinguir los problemas técnicos de los cambios funcionales no autorizados.

En particular, corregir inmediatamente la detección de solapamientos durante una
refactorización habría alterado el comportamiento observado. Primero correspondía
caracterizarlo y preservar los resultados; la mejora funcional debe estudiarse y
aprobarse por separado. Del mismo modo, un posible problema N+1 necesita medición
antes de afirmar cuál será el beneficio real de optimizarlo.

Esta auditoría corresponde a una revisión de ChatGPT, no a una aprobación de
otro desarrollador ni a una revisión humana independiente.
