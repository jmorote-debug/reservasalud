# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

<!-- CIERRE_BC_GENERADO: revisa y personaliza las respuestas antes de publicar -->
### B.1 y B.2 — Puesta en marcha y reserva

La aplicación se arrancó en Docker con `make entorno` y `make arrancar`. Se verificaron los tres servicios: PostgreSQL, FastAPI (`18000`) y Mailpit (`18025`). Se reservaron citas ficticias de dermatología (30 min) y cardiología (45 min), se consultó el historial y llegaron dos avisos al buzón de Mailpit.

**Evidencia:** [E3 — API, reservas y SMS](evidencias/lab2/E3_20261211T175739Z.txt).

### B.3 — Reglas de negocio (guía factual para revisar y expresar con tus palabras)

| Operación / regla | HTTP | Mensaje o efecto observado en el código original |
|---|---:|---|
| Reservar con especialidad desconocida | 422 | `Especialidad desconocida` |
| Reservar sin nombre o teléfono | 422 | `Faltan datos del paciente` |
| Reservar con teléfono inválido | 422 | `Teléfono no válido` |
| Reservar con fecha ISO inválida | 422 | `Fecha no válida` |
| Reservar en el pasado | 422 | `No se puede reservar en el pasado` |
| Reservar en fin de semana | 422 | `La consulta no abre en fin de semana` |
| Reservar fuera de un cuarto de hora | 422 | `Las citas empiezan cada 15 minutos` |
| Reservar antes de las 08:00 o después de las 19:30 | 422 | `Fuera del horario de consulta` |
| Reservar sin profesional libre a esa hora de inicio | 409 | `No hay profesionales libres` |
| Cancelar ID inexistente | 404 | `La cita no existe` |
| Cancelar cita ya cancelada | 409 | `La cita ya estaba cancelada` |
| Cancelar cita pasada | 409 | `La cita ya ha pasado` |
| Cancelar faltando menos de 24 horas | 409 | `Solo se puede cancelar con 24 horas de antelación` |
| Reservar correctamente | 201 | Devuelve id, profesional, inicio y fin; se manda aviso |
| Cancelar correctamente | 204 | Se marca cancelada y se manda aviso |

**Tres rechazos comprobados:** [B3_respuestas_api.txt](evidencias/lab2/B3_respuestas_api.txt). Las demás reglas proceden de la lectura de `servicio_citas.py` y no se presentan como peticiones ya ejecutadas.

### B.4 — Mapa de componentes (esquema editable; redacta una explicación personal)

```mermaid
flowchart TD
  Cliente[Navegador o curl] --> API[FastAPI · main.py]
  API --> SC[ServicioCitas]
  SC --> DB[(PostgreSQL)]
  SC --> SMTP[Servidor SMTP / Mailpit]
  SC --> RELOJ[Reloj del sistema · datetime.now]
  linkStyle 2,3,4 stroke:#dc2626,stroke-width:3px;
```

**Guía para tu explicación:** hay tres dependencias marcadas desde ServicioCitas: base de datos, mensajería SMTP y hora real. PostgreSQL y Mailpit requieren servicios externos; la hora del sistema hace que el resultado de las reglas temporales cambie. Tras el refactor se podrán sustituir estas dependencias por dobles de prueba.

### C.1 — Línea base SonarQube Cloud (main)

Proyecto: `jmorote-debug_reservasalud` (público).

| Indicador | Valor |
|---|---:|
| Líneas de código | 622 |
| Deuda técnica (SQALE) | 89 minutos |
| Ratio de deuda reportado | 0.5 % |
| Mantenibilidad | A |
| Vulnerabilidades | 9 |
| Security Hotspots | 0 |
| Duplicación | 0.0 % |

**Evidencia:** [E4 — API de métricas](evidencias/lab2/E4_20261213T142010Z.txt).

### C.2 — Complejidad ciclomática (Ruff)

- `crear_tablas`: V(G) = 3.
- `reservar`: V(G) = **13**.
- `cancelar`: cuatro condiciones `if`; P = 4, luego **V(G) = P + 1 = 5**.
- `historial`: V(G) = 2.

**Guía para tu interpretación:** propone un límite orientativo de V(G) ≤ 5 en nuevas funciones, para evitar unidades como `reservar` que necesitan más caminos de prueba. El comportamiento de cancelación a menos de 24 horas depende del reloj real y es difícil de reproducir con precisión sin inyectar una hora fija.

### C.3 — Historial, hotspots y bus factor

| Archivo | Cambios del historial inicial | Suma V(G) (métodos/funciones) | Cambios × V(G) |
|---|---:|---:|---:|
| `src/citas_api/servicio_citas.py` | 10 | 24 | 240 |
| `src/citas_api/main.py` | 3 | 5 | 15 |

- En `servicio_citas.py`, el autor principal concentra 8 de 10 cambios (80 %).
- Mensajes de Git que cumplen el patrón *Conventional Commits*: **4 de 15** en el historial original (`lab2-inicio`).

**Guía para interpretar:** `servicio_citas.py` concentra complejidad y modificaciones. El riesgo de *bus factor* consiste en que el conocimiento está concentrado y una ausencia dificulta mantenerlo. Esta puntuación es una aproximación docente, no una métrica estándar de SonarQube.

### C.4 — Ratio de deuda técnica

**Cálculo:** 89 min / (30 min/línea × 622 líneas) × 100 = 0.477 % ≈ 0.5 %.

Se corresponde, tras el redondeo, con la calificación **A** de SonarQube. **Guía para tu conclusión:** la nota A en mantenibilidad no garantiza bajo riesgo global: no incorpora plenamente dependencias externas, reloj real ni concentración del conocimiento.

### C.5 — Riesgo de inyección SQL (no publicar el ataque)

En la implementación heredada, `historial` construye la condición del teléfono mediante interpolación en una cadena SQL. **Riesgo:** acceso indebido a datos de pacientes. La corrección, en un PR de seguridad separado, será parametrizar la consulta. La gravedad propuesta es **alta**, por la exposición potencial de información sanitaria; el plazo de referencia sería **7 días** para alta o **48 horas** si se clasifica como crítica. La evidencia Sonar inicial registra **9 vulnerabilidades**, pero **sin comprobar los hallazgos individuales no se puede afirmar que identificara este defecto concreto**. Debe documentarse en un *Security Advisory privado*, no en un Issue público.

**Revisión personal requerida:** contrasta el diagnóstico y reformula tus interpretaciones antes del PR. No incluyas teléfonos reales ni una cadena de ataque funcional en documentación pública.

## Sesión 2 (Partes D a F)

### E — Pruebas de caracterización

Se ejecutaron las pruebas de caracterización sobre la implementación
heredada de ReservaSalud, utilizando PostgreSQL y Mailpit en Docker.

**Resultado:** 33 pruebas superadas, 0 fallidas, en 4,73 segundos.

Se comprobaron reservas, cancelaciones, restricciones horarias,
asignación de profesionales, historial, validaciones y avisos.

Ruff confirmó que los archivos de pruebas cumplen las reglas de
análisis estático y formato configuradas.

La ejecución constituye una línea base de comportamiento para
comparar posteriores refactorizaciones. No implica una cobertura
del 100 % ni acredita la ausencia de vulnerabilidades.

**Evidencia:** [E6](evidencias/lab2/E6_caracterizacion.txt).

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
