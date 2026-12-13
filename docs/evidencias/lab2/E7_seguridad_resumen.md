# E7 — Corrección de seguridad del historial

Laboratorio 2 · ReservaSalud

## Diagnóstico
Se identificó un riesgo de inyección SQL en una consulta
del historial de pacientes.

## Corrección
Se sustituyó la construcción dinámica de SQL por una
consulta parametrizada mediante SQLAlchemy.

## Validación
- Prueba de seguridad previa: fallida, como se esperaba.
- Prueba de seguridad posterior: superada.
- Regresión completa: 34 pruebas superadas.
- Ruff: sin errores nuevos respecto al código original.

## Evidencias detalladas
Los registros E7a y E7b completos se conservan
localmente y no se publican en el repositorio.
