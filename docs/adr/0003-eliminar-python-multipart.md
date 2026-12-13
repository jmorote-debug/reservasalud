# ADR-0003: Retirar python-multipart no utilizado

- **Estado:** propuesta
- **Fecha:** 2026-12-13
- **Decisores:** equipo de desarrollo

## Contexto

La dependencia python-multipart se incorporó para una funcionalidad aplazada de subida de justificantes médicos.

No se han encontrado usos de Form, File, UploadFile ni multipart en el código y las pruebas.

Dependabot actualizó la dependencia de la versión 0.0.17 a la 0.0.31 el 11 de diciembre de 2026.

El análisis de Trivy realizado sobre requirements.txt detectó cero vulnerabilidades con los filtros configurados.

Por tanto, el fallo de seguridad previsto en el guion no se reprodujo. No se registra una evidencia E13a ficticia.

## Opciones consideradas

1. Mantener la dependencia actualizada.
2. Retirar la dependencia hasta que la funcionalidad sea necesaria.
3. Aceptar temporalmente vulnerabilidades conocidas mediante una excepción.

## Decisión

Se propone retirar python-multipart porque no se utiliza actualmente.

La retirada reduce dependencias directas y superficie de mantenimiento sin modificar las funcionalidades implementadas.

## Consecuencias

- Positivas: menos dependencias y menor superficie de ataque.
- Negativas: si se implementan formularios multipart, habrá que incorporar nuevamente una versión segura.
- Verificación: pruebas automatizadas, Trivy y Quality Gates en verde.
- Evidencias: historial de Dependabot y ejecución de GitHub Actions #49131353927.
