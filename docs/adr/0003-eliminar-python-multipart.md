# ADR-0003: Retirar la dependencia python-multipart no utilizada

- **Estado:** propuesta
- **Fecha:** [REDACTA FECHA]
- **Decisores:** [REDACTA]

## Contexto
[REDACTA usando E13a y los avisos REALES de Trivy y Dependabot; cita las CVE verificadas, no supongas que son exactamente 4 si cambió el resultado. Comprueba con grep si existen `Form`/`UploadFile` en src.]

## Opciones consideradas
1. Actualizar a una versión sin las CVE.
2. Eliminar si no hay usos del paquete.
3. Aceptar temporalmente el riesgo y documentar excepción formal.

## Decisión
[REDACTA por qué tu equipo elige eliminar la dependencia no utilizada.]

## Consecuencias
- Positivas: [menos superficie de ataque, cierre de CVE].
- Negativas/riesgos: [si un nuevo endpoint usa formularios, habrá que reintroducir el paquete con versión segura].
- Indicador: [G1 Trivy verde, tests en verde y Dependabot actualizado].
