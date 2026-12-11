He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E047

## Entrada 1
- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** vamos con este de calidad
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos Bash utilizados para las evidencias E1, E2 y E2b:

  ```bash
  bash scripts/evidencia.sh E1 "Versiones del equipo" bash -c 'python3 --version; git --version; docker --version; docker compose version; make --version | head -1'

  git switch main
  git commit --allow-empty -m "prueba: push directo a main"
  bash scripts/evidencia.sh E2 "Push directo a main rechazado por el ruleset" git push origin main
  git reset --soft origin/main
  git switch docs/ia-y-evidencias

  bash scripts/evidencia.sh E2b "Ruleset activo en el repositorio" gh api repos/jmorote-debug/reservasalud/rulesets
  ```
- **Dónde lo usé (parte, archivo o pregunta):** Partes 0 y A del Laboratorio 2.
- **Propósito (para qué lo necesitaba):** Seguir la guía del profesor, comprobar el entorno y preparar las primeras evidencias.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los comandos revisan las herramientas, configuran GitHub y registran las evidencias. E2 muestra que no se puede subir directamente a main y E2b identifica la regla que lo impide.
- **Evidencia de ejecución:** docs/evidencias/lab2/E1_20261211T172632Z.txt; docs/evidencias/lab2/E2_20261211T172735Z.txt; docs/evidencias/lab2/E2b_20261211T172849Z.txt
