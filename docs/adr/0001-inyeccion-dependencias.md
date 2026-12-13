# ADR-0001: Separar la lógica de citas de infraestructura mediante interfaces e inyección de dependencias

- **Estado:** propuesta (pendiente de revisión y aceptación en PR)
- **Fecha:** 2026-12-13
- **Decisores:** mantenedor y revisor técnico del proyecto

## Contexto

La clase heredada `ServicioCitas` combina reglas de negocio, conexiones SQLAlchemy/PostgreSQL, entrega de avisos SMTP y lectura directa de `datetime.now()`. Esta mezcla dificulta aislar errores, reproducir pruebas temporales y simular fallos de servicios externos. La sesión 1 documentó complejidad ciclomática 13 en `reservar` y un hotspot docente de 240 para `servicio_citas.py` (véanse [`bitácora`](../lab2-bitacora.md) y [`E5`](../evidencias/lab2/E5_20261213T140844Z.txt)).

La API observable debe conservarse durante el cambio: reglas, mensajes, códigos de estado y formatos de respuesta existentes, salvo decisión específica posterior. Las pruebas de caracterización son la referencia para comparar comportamiento.

## Opciones consideradas

1. **Separar reglas de negocio e inyectar dependencias:** exponer contratos pequeños para persistencia, notificaciones y tiempo; incorporar adaptadores reales y dobles de prueba.
2. **Mantener la clase monolítica y añadir mocks en pruebas:** menos cambios iniciales, pero las pruebas dependen del detalle de implementación y el acoplamiento permanece.
3. **No intervenir:** elimina el coste inmediato pero conserva riesgos de mantenimiento, pruebas y seguridad.

## Decisión

Se **propone** la opción 1. La coordinación de reservas/cancelaciones usará abstracciones explícitas para repositorio de citas, envío de notificaciones y reloj. Los adaptadores concretos mantendrán PostgreSQL y SMTP en ejecución real. La composición de dependencias quedará fuera del dominio. La extracción será incremental y acompañada de pruebas de caracterización; primero se validará la compatibilidad, después se activarán nuevos tests unitarios.

La decisión no implica que la refactorización esté ya implementada ni que exista cobertura adecuada. La corrección del SQL dinámico en `historial` se tramitará por separado con carácter prioritario y pruebas de no regresión, sin incluir ejemplos explotables públicos.

## Consecuencias

- **Positivas:** pruebas deterministas con reloj fijo; aislamiento de red y base de datos en pruebas unitarias; responsabilidades más claras; menor coste de cambio.
- **Negativas:** más interfaces y adaptadores que mantener; coste inicial de refactorización; riesgo de modificar accidentalmente el contrato de la API; necesidad de decidir el tratamiento de fallos de notificación posteriores a la escritura en BD.
- **Cómo detectar una decisión equivocada:** si las pruebas de caracterización revelan cambios inesperados en los códigos, mensajes o respuestas, bloquear el merge y revisar el diseño; si persisten llamadas directas al reloj, SQL o SMTP en la lógica de dominio después de la refactorización, considerar que el aislamiento no se ha conseguido.

## Seguimiento

Aprobar o modificar esta propuesta en PR. Registrar tareas de implementación y métricas antes/después en la bitácora del Lab 2. No declarar el ADR como aceptado hasta que el equipo tome la decisión.
