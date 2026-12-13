# Plan de Aseguramiento de la Calidad (ACS) · ReservaSalud · v0.1

| Versión | Fecha | Responsable | Cambios |
|---|---|---|---|
| 0.0 | — | Equipo | Plantilla inicial |
| 0.1 | 2026-12-13 | Equipo de desarrollo (propuesta para revisión) | Alcance, normativa, roles, criterios de terminado, pruebas, gates, riesgos y métricas iniciales del Lab 2 |

> Estado: propuesta para revisión en PR. Los umbrales de este plan son objetivos, no resultados conseguidos. Los controles cuya ejecución no conste en evidencias se consideran pendientes.

## 1. Propósito, alcance y contexto · Lab 2

ReservaSalud es una API de citas médicas implementada con FastAPI, PostgreSQL y un mecanismo de avisos SMS mediante pasarela SMTP. Ofrece consulta de especialidades, reserva, cancelación e historial. Los pacientes y teléfonos de las pruebas son ficticios.

El plan pretende reducir defectos, evitar divulgación de datos y permitir evolución segura del servicio. Características prioritarias (ISO/IEC 25010): seguridad (confidencialidad e integridad), fiabilidad de reservas, adecuación funcional, mantenibilidad y capacidad de prueba. Se exige conservar el contrato observable actual salvo cambio aprobado: validaciones (422), conflictos de disponibilidad/cancelación (409), inexistencia de cita (404) y creación correcta (201).

Objetivos iniciales: ninguna vulnerabilidad crítica o alta nueva sin resolver en código modificado; regresiones funcionales bloqueantes igual a cero antes de fusionar; trazabilidad de cambios mediante issue, PR y evidencia. Son criterios propuestos que deben validarse y automatizarse progresivamente.

## 1.1 Requisitos de calidad medibles · Lab 2

Los valores siguientes son criterios de aceptación; no se consideran
alcanzados sin evidencias de ejecución.

| ID | Requisito | Métrica y umbral | Verificación |
|---|---|---|---|
| RC-1 | Regresión funcional | 0 pruebas fallidas antes de fusionar | `pytest -q` en CI |
| RC-2 | Independencia arquitectónica | 3 contratos cumplidos, 0 rotos | `lint-imports` |
| RC-3 | Seguridad de dependencias | 0 vulnerabilidades HIGH/CRITICAL detectadas bajo los filtros configurados | Trivy en GitHub Actions |
| RC-4 | Seguridad de secretos | 0 secretos detectados en los cambios | Gitleaks en pre-commit |
| RC-5 | Calidad del código | 0 errores Ruff y Quality Gate de Sonar aprobado | Ruff y SonarQube Cloud |

## 2. Marco normativo · Lab 2

- **RGPD y LOPDGDD:** una aplicación que trate datos reales de pacientes requiere base jurídica adecuada, minimización, control de acceso, confidencialidad, retención definida y medidas técnicas y organizativas; la información de salud es una categoría especial del RGPD. El caso académico usa datos ficticios. El despliegue real requiere evaluación jurídica y, cuando proceda, evaluación de impacto.
- **CRA (Reglamento europeo de Ciberresiliencia):** examinar su aplicabilidad según comercialización, naturaleza del producto y calendario de aplicación; no dar por hecho que todo despliegue SaaS quede automáticamente incluido.
- **NIS2:** comprobar el ámbito sectorial, tipo y tamaño de entidad y la transposición nacional; no atribuir obligaciones automáticamente al repositorio docente.
- **ENS:** valorar su exigibilidad cuando se presten servicios sujetos al esquema, por ejemplo a administraciones públicas, conforme a su ámbito de aplicación.
- **Reglamento europeo de IA (AI Act):** si se incorpora una función de recomendación inteligente de huecos, clasificar el sistema y analizar obligaciones según finalidad, riesgos y fechas aplicables antes de ponerlo en uso. Actualmente no se ha verificado tal función en la API heredada.

Esta sección es una identificación preliminar, no un dictamen de cumplimiento.

## 3. Organización y roles · Lab 2

Responsabilidades por **rol**, a confirmar con los integrantes reales del equipo:

| Actividad | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Implementación y pruebas | Desarrollador del cambio | Revisor técnico | Responsable de calidad | Equipo |
| Revisión y fusión del PR | Revisor técnico | Mantenedor del repositorio | Autor | Equipo |
| Seguridad y gestión de vulnerabilidades | Responsable de seguridad designado | Mantenedor | Desarrollador | Equipo (sin detalles explotables) |
| Plan ACS y ADR | Autor de documentación | Mantenedor | Revisor técnico | Equipo |

Un PR no debe considerarse revisado por el mero hecho de estar abierto. La asignación efectiva de CODEOWNERS o revisores y las restricciones del repositorio deben verificarse en GitHub. No se presupone que exista un archivo CODEOWNERS.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error) · Lab 5

Pendiente de definir y medir en el Lab 5.

## 5. Estándares y Definition of Done · Lab 2

Python 3.12 o posterior, estilo definido en `pyproject.toml` (Ruff: E, F, W, I, B y UP; longitud orientativa 100), commits descriptivos con preferencia por Conventional Commits y cambios pequeños y revisables. Todo cambio significativo debe vincularse a un issue o decisión; nunca se incluirán secretos ni datos reales.

**Definition of Done (propuesta):** alcance y criterios de aceptación descritos; pruebas relevantes ejecutadas con resultados registrables; análisis de estilo y seguridad aplicables documentados; impacto en API/arquitectura revisado; evidencias enlazadas; revisión por otra persona cuando las reglas del repositorio lo requieran; PR fusionada únicamente tras satisfacer los controles obligatorios configurados. Una comprobación no ejecutada se declara pendiente, no aprobada.

## 6. Estrategia de pruebas · Lab 2 (inicio) y Lab 3

Pirámide propuesta: pruebas unitarias de reglas puras (sin red ni BD), pruebas de integración de repositorio/SMTP con dobles o contenedores, y un conjunto reducido de pruebas API extremo a extremo. Las pruebas de caracterización del sistema heredado constituyen la referencia de regresión; preservar mensajes y códigos HTTP mientras se refactoriza.

Casos prioritarios: especialidad y teléfono inválidos, fechas pasadas, fines de semana, intervalos de 15 minutos, horarios, disponibilidad, cancelación con menos de 24 horas, historial y avisos. Probar límites temporales con reloj controlable. En Lab 3 se acordarán métricas de cobertura y mutación, que no se dan por alcanzadas hoy.

## 7. Quality Gates · Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio propuesto | Tratamiento | Responsable | Evidencia esperada |
|---|---|---|---|---|
| G0 — trazabilidad | Issue/PR, descripción y revisión disponibles | Obligatorio para cerrar el cambio | Autor y revisor | URL de issue/PR |
| G1 — formato y análisis | Ruff sin errores nuevos en código modificado | Obligatorio cuando esté automatizado; registrar ejecución manual mientras tanto | Autor | Log del comando/CI |
| G2 — pruebas funcionales | Sin fallos en pruebas seleccionadas de regresión | Obligatorio antes de fusionar cambios funcionales | Autor y revisor | Log de pytest |
| G3 — seguridad | Sin hallazgos críticos o altos nuevos sin evaluar; secretos ausentes | Bloqueante ante riesgo confirmado sin excepción aprobada | Responsable de seguridad | Informe privado/resumen no sensible |
| G4 — entrega | Se definirá en Lab 4 | Pendiente | Equipo | Pipeline de entrega |
| G5 — robustez de pruebas | Se definirá en Lab 3 | Pendiente | Equipo | Cobertura y mutación |
| G6 — operación | Se definirá en Lab 5 | Pendiente | Equipo | SLI/SLO |

La tabla documenta criterios previstos, no certifica que los gates estén configurados actualmente. Consultar el ruleset y los workflows efectivos antes de afirmar que un control bloquea la fusión.

## 8. Seguridad y cadena de suministro · Lab 2 y Lab 4

Mantener SAST y análisis de dependencias (SCA) con revisión de resultados, escaneo de secretos y actualización controlada de bibliotecas. El diagnóstico inicial registró **9 vulnerabilidades** en SonarQube Cloud, sin atribuirles aquí severidad concreta ni asegurar equivalencia con un hallazgo específico. El historial heredado concatena un teléfono en una consulta SQL: debe corregirse mediante parámetros vinculados en un cambio de seguridad separado, sin publicar una cadena de explotación. Gestionar información sensible por canales privados.

Plazos objetivo desde confirmación y priorización: crítica, 48 h; alta, 7 días; media, 30 días; baja, próxima iteración planificada. Son compromisos propuestos, sujetos a validación por el equipo, no SLA vigentes. Evaluar accesos a datos sanitarios, gestión de credenciales, registros y dependencia de servicios externos antes de producción real.

## 9. Despliegue y gestión de cambios · Lab 4

Pendiente de desarrollar en Lab 4.

## 10. Observabilidad e incidentes · Lab 5

Pendiente de desarrollar en Lab 5.

## 11. Fiabilidad y resiliencia · Lab 5

Pendiente de desarrollar en Lab 5.

## 12. Métricas e informes · Lab 2 (línea base) y Lab 5

Línea base obtenida en la sesión 1 (no medir de nuevo como si fuese el mismo instante): 622 LOC, 89 minutos de deuda técnica, ratio aproximado 0,477 % (reportado 0,5 %), mantenibilidad A, 9 vulnerabilidades y 0 % de duplicación según evidencia E4. Ruff registró complejidad ciclomática V(G) = 13 en `reservar`; la aproximación docente de hotspots da 240 en `servicio_citas.py` y 15 en `main.py` (evidencia E5). Los límites propuestos y resultados posteriores se registrarán con fecha, rama y comando.

Fuentes internas: [`docs/lab2-bitacora.md`](../lab2-bitacora.md), [`E4`](../evidencias/lab2/E4_20261213T142010Z.txt), [`E5`](../evidencias/lab2/E5_20261213T140844Z.txt).

## 13. Riesgos · Lab 2

| Riesgo | Probabilidad estimada | Impacto | Mitigación propuesta |
|---|---|---|---|
| Acceso indebido por SQL dinámico en historial | Alta | Alto | Consulta parametrizada, pruebas de regresión y revisión privada |
| Fallos temporales por reloj real | Media | Alto | Inyección de reloj y pruebas de bordes |
| Reservas incorrectas ante concurrencia | Por evaluar | Alto | Revisar solapamientos, transacciones y restricciones de BD |
| Fallos de SMTP tras persistir una cita | Media | Medio/alto | Separar notificación, definir reintentos y política de errores |
| Conocimiento concentrado en el servicio heredado | Alta | Medio | ADR, revisiones cruzadas, pruebas y modularización |

Las probabilidades son estimaciones cualitativas para priorizar, no resultados estadísticos medidos.

## 14. Mejora continua y revisión · Lab 2

Revisar el plan en cada laboratorio y cuando aparezca un defecto relevante o cambie la arquitectura. Toda modificación se propone por PR, enlaza evidencias y actualiza la tabla de versiones. El mantenedor aprueba el texto tras revisión técnica. Comparar periódicamente las métricas con la línea base, diferenciando hallazgos nuevos, resueltos y pendientes.
