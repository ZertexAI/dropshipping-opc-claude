---
name: paquete-portatil-drive
description: "Paquete para trabajar desde otro portátil en G:\\Mi unidad\\CLAUDE CODE PORTATIL; última actualización 12-12-2026 (memoria, skills, scripts a _claude)"
metadata:
  node_type: memory
  type: project
  originSessionId: 3ce96e77-4def-41b1-bf72-e31e39550af0
  modified: 2026-12-12T16:44:44.356Z
---

Paquete en `G:\Mi unidad\CLAUDE CODE PORTATIL` (hecho 04-12-2026, actualizado 12-12-2026): `LEEME_PRIMERO.md`, tres .bat/.ps1 (instalar en portátil, guardar cambios, recuperar en PC), `_claude_usuario\` (memoria, settings.json, requirements_venv.txt) y copia del proyecto en `DROPSHIPPING-OPC\`. El 12-12 los scripts pasaron a usar `CLAUDE_CONFIG_DIR = D:\DROPSHIPPING-OPC\_claude` (ver [[cachés-y-datos-en-d]]) y excluyen `_claude`, `_cache` y `_descargas_viejas` de la copia del proyecto, porque `_claude` lleva `.credentials.json`.

**Why:** el usuario trabaja a veces desde otro portátil y pide «actualizar la memoria del Drive» cuando han cambiado reglas o workflow.
**How to apply:** al actualizar: robocopy /MIR de la memoria a `_claude_usuario\memory`, /E /XO de `.claude\skills`, settings.json, `pip freeze` de `.venv-img`, y reescribir la sección «Qué ha cambiado» del LEEME. 12-12: tiendas antiguas (GlintRun, LoopCradle) quitadas del paquete; SofaRoll-Teckel copiado entero (5,3 GB) tras vaciar él la papelera de Drive; Drive de 15 GB va justo: mirar espacio libre de G: antes de copiar carpetas grandes (lo borrado cuenta hasta vaciar la papelera). Distinto de [[proyecto-claude-app-movil]] (archivo para claude.ai).
