# ADR-0002: Verificar la arquitectura mediante contratos automáticos de importación

- **Estado:** propuesta (pendiente de revisión en PR)
- **Fecha:** 2026-12-13
- **Decisores:** equipo de desarrollo y responsable de revisión técnica

## Contexto

ReservaSalud ha sido refactorizado siguiendo una arquitectura de puertos y adaptadores, conforme al ADR-0001. El sistema separa cuatro módulos principales: API, adaptadores, aplicación y dominio.

Aunque esta separación facilita el mantenimiento y las pruebas, futuras modificaciones podrían introducir dependencias indebidas, por ejemplo, importando SQLAlchemy desde el dominio o utilizando SMTP directamente desde los casos de uso.

Es necesario comprobar automáticamente que estas restricciones se mantienen.

## Opciones consideradas

1. **Revisión manual de importaciones.** No requiere nuevas herramientas, pero depende de la atención del revisor y puede pasar por alto dependencias indirectas.
2. **Contratos automáticos mediante import-linter.** Permiten detectar violaciones de las reglas arquitectónicas y ejecutar la comprobación de forma repetible.
3. **No incorporar controles adicionales.** Evita esfuerzo de configuración, pero aumenta el riesgo de degradación de la arquitectura.

## Decisión

Se propone adoptar **import-linter** como mecanismo de verificación automática de la arquitectura.

Se definen tres contratos en `pyproject.toml`:

1. Respetar la jerarquía de capas: API, adaptadores, aplicación y dominio.
2. Impedir que el dominio importe frameworks o componentes de infraestructura.
3. Impedir que la aplicación dependa directamente de tecnologías externas como FastAPI, SQLAlchemy o SMTP.

La comprobación se ejecuta mediante `lint-imports`.

Estos controles complementan las pruebas unitarias y de caracterización, pero no las sustituyen.

## Evidencias de validación

La comprobación inicial analizó **24 archivos y 32 dependencias**, con los tres contratos cumplidos.

- **E11a:** prueba de fuego con violaciones introducidas deliberadamente. El analizador detectó las infracciones y terminó con código 1.
- **E11b:** comprobación con la arquitectura correcta. Los tres contratos se cumplieron y el comando terminó con código 0.

Evidencias disponibles en `docs/evidencias/lab2/`.

## Consecuencias

### Positivas

- Detección temprana de dependencias entre capas no permitidas.
- Protección de la independencia del dominio.
- Verificación repetible durante las revisiones del código.
- Mayor trazabilidad de las decisiones arquitectónicas.

### Negativas

- Es necesario mantener los contratos cuando evolucione la arquitectura.
- Se añade una herramienta de análisis al proceso de calidad.
- Los contratos comprueban dependencias de importación, pero no garantizan por sí solos la corrección del diseño ni del comportamiento funcional.

## Indicadores y criterios de aceptación

- **Objetivo:** tres contratos cumplidos y cero contratos rotos.
- **Comprobación:** ejecutar `lint-imports`.
- **Criterio de aceptación:** código de salida 0.
- **Ante una infracción:** corregir la dependencia o justificar y revisar explícitamente un cambio arquitectónico mediante un nuevo ADR.

La decisión se considerará aceptada cuando la Pull Request correspondiente sea revisada y fusionada.
