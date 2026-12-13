# Índice de evidencias · Lab 2 · E047

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo | [E1_20261211T172632Z.txt](E1_20261211T172632Z.txt) | `65f3e26` |  |
| E2 | Push directo a main rechazado por el ruleset | [E2_20261211T172735Z.txt](E2_20261211T172735Z.txt) | `5bb8a31` |  |
| E2b | Ruleset activo en el repositorio | [E2b_20261211T172849Z.txt](E2b_20261211T172849Z.txt) | `65f3e26` |  |
| E3 | Reserva creada, historial y SMS en Mailpit | [E3_20261211T175739Z.txt](E3_20261211T175739Z.txt) | `a4b743d` |  |
| E5 | Hotspots y bus factor del historial; V(G) con Ruff | [E5_20261213T140844Z.txt](E5_20261213T140844Z.txt) | `a4b743d` |  |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261213T142010Z.txt](E4_20261213T142010Z.txt) | `a4b743d` |  |
| E6 | 33 pruebas de caracterización superadas con pytest | [E6_caracterizacion.txt](E6_caracterizacion.txt) | Pendiente de commit | PR pendiente |
| E7 | Corrección y regresión de seguridad | [Resumen](E7_seguridad_resumen.md) | Pendiente | Pendiente |
| E9 | Refactorización por pasos y caracterización en verde sin el servicio heredado | [E9_20261213T151652Z.txt](E9_20261213T151652Z.txt) | `aa8bc63` |  |
| E10a | Medición: cinco ejecuciones de cada suite | [E10a_20261213T152550Z.txt](E10a_20261213T152550Z.txt) | `310085b` |  |
| E10b | Pruebas unitarias en verde con Docker de ReservaSalud parado | [E10b_20261213T152610Z.txt](E10b_20261213T152610Z.txt) | `310085b` |  |
| E11a | Prueba de fuego: contratos de importación rotos | [E11a_20261213T153420Z.txt](E11a_20261213T153420Z.txt) | `18ee7de` |  |
| E11b | Tres contratos de arquitectura cumplidos | [E11b_20261213T153421Z.txt](E11b_20261213T153421Z.txt) | `18ee7de` |  |
| E12a | G0: Gitleaks bloquea un secreto falso | [E12a_20261213T155747Z.txt](E12a_20261213T155747Z.txt) | `9415f3d` |  |
| E12b | G0: import-linter bloquea un import prohibido | [E12b_20261213T155748Z.txt](E12b_20261213T155748Z.txt) | `9415f3d` |  |
| E12b | G0: import-linter detecta importacion prohibida | [E12b_20261213T155912Z.txt](E12b_20261213T155912Z.txt) | `9415f3d` |  |

> **Nota E12b:** la primera ejecución `E12b_20261213T155748Z.txt` fue bloqueada por Ruff; la evidencia válida del bloqueo de arquitectura es `E12b_20261213T155912Z.txt`, donde import-linter detecta dos contratos incumplidos.

### E13 - Integracion continua

E13a: no se produjo fallo real de Trivy; Dependabot habia actualizado previamente la dependencia.

E13b: [E13b_20261213T161734Z.txt](E13b_20261213T161734Z.txt) - cuatro jobs de CI superados en PR #23.
| E8 | Revisión estructural y auditoría de IA | [E8_revision-ia.md](E8_revision-ia.md) | Ver PR de cierre | [Auditoría](../../revision-estructural.md) |

### E14 - Estado real de G1/G2/G3

[E14_20261213T162957Z.txt](E14_20261213T162957Z.txt): comprobación de checks y revisión. No sustituye los ensayos de rechazo exigidos por E14a/b/c.

### E15 - Entrega final

[E15_20261213T163533Z.txt](E15_20261213T163533Z.txt): Release [v1.0.0](https://github.com/jmorote-debug/reservasalud/releases/tag/v1.0.0), paquete y suma SHA-256 verificados.
