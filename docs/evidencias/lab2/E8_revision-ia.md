Herramienta: ChatGPT · Fecha: 2026-12-13 · Canal: chat del Laboratorio 2 · alumno=E047 · código revisado: servicio_citas.py (versión heredada 0.9)

# Revisión IA original de `src/citas_api/servicio_citas.py`

Instrucción de revisión (del enunciado): «Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo».

**Advertencia de la revisión:** las líneas definitivas dependen del commit y deben comprobarse con `nl -ba`; no se asigna falsamente ningún número de línea.

1. **SRP / alta / clase `ServicioCitas`:** `issue (blocking):` La clase valida solicitudes, consulta y modifica PostgreSQL, elige profesionales, envía SMS y traduce errores HTTP. Son responsabilidades con razones de cambio distintas. Propuesta: separar reglas del dominio, casos de uso y adaptadores.
2. **DIP / alta / `ServicioCitas.__init__`:** `issue (blocking):` La clase construye su `Engine` e identifica configuración SMTP, por lo que las pruebas no pueden sustituir estas dependencias fácilmente. Propuesta: inyectar un repositorio, un notificador y un reloj por protocolos.
3. **SQL injection / alta / `ServicioCitas.historial`:** `issue (blocking):` Interpola el teléfono dentro de un f-string SQL. Propuesta: sentencia SQL fija con `:t` y diccionario de parámetros; añadir regresión roja/verde. No difundir el ataque en un Issue público.
4. **DRY / media / `reservar` y `cancelar`:** `suggestion (non-blocking):` Ambos montan `EmailMessage` y abren conexión SMTP con código muy parecido. Propuesta: un adaptador `Notificador` reutilizable.
5. **Acoplamiento al framework / media / excepciones en `reservar` y `cancelar`:** `suggestion (non-blocking):` Las reglas de negocio conocen `HTTPException`. Propuesta: errores de dominio y traducción única en `api/app.py`.
6. **OCP y coherencia / media / duración de cardiología:** `question (non-blocking):` El diccionario `DURACIONES` es fuente de verdad para el catálogo, pero el cálculo de fin usa `if esp == "cardiologia"`. Propuesta: derivar la duración del diccionario.
7. **Testabilidad / alta / `datetime.now()` en reserva y cancelación:** `issue (blocking):` Las comprobaciones de pasado y 24 horas dependen del reloj real; las pruebas pueden fallar según día y hora. Propuesta: puerto `Reloj` e implementación fija en tests.
8. **Posible rendimiento / media / `historial`:** `thought (non-blocking):` Por cada cita se consulta de nuevo el nombre del profesional (N+1). Se podría reemplazar por un `JOIN`, pero conviene medir el impacto en un laboratorio de rendimiento y no mezclar con el refactor.
9. **Cambio propuesto controvertido / media / asignación de profesional:** `suggestion (non-blocking):` Sería deseable cambiar de inmediato la comprobación `inicio = :i` por detección de intervalos solapados, para evitar dos citas simultáneas. **Auditar esta sugerencia:** aunque parece una mejora correcta, modificaría el comportamiento actual del sistema y rompería su caracterización. Es una sugerencia discutible para este momento del proceso.
