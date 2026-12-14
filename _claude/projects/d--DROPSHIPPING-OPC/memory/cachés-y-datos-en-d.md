---
name: caches-y-datos-en-d
description: "Todas las carpetas de datos y cachés de las herramientas están redirigidas a D: con variables de entorno (hecho 2026-12-10)"
metadata:
  node_type: memory
  type: project
---

El 2026-12-10 se sacó de C: todo lo que generaban las herramientas. Variables de usuario ya puestas:

- `CLAUDE_CONFIG_DIR` = `D:\DROPSHIPPING-OPC\_claude` (historial de conversaciones, skills, plugins, memoria)
- `HF_HOME` = `D:\DROPSHIPPING-OPC\_cache\huggingface` (modelos de Whisper)
- `PIP_CACHE_DIR` = `D:\DROPSHIPPING-OPC\_cache\pip`
- caché de npm = `D:\DROPSHIPPING-OPC\_cache\npm` (`npm config set cache`)
- `settings.json` lleva `cleanupPeriodDays: 10` para que el historial se autoborre

Descargas antiguas rescatadas de C:\Users\dylan\Downloads: `D:\DROPSHIPPING-OPC\_descargas_viejas`.

**Why:** el historial de conversaciones crecía ~2 GB al mes en C: y los modelos de Whisper ocupaban 3,5 GB ahí; el usuario no quiere nada de este trabajo en el disco del sistema. Ver [[no-usar-disco-c]].
**How to apply:** si un proceso ya arrancado vuelve a escribir en C: (pasó con los modelos de Whisper), fijar la variable también en la sesión (`$env:HF_HOME=...`) antes de lanzarlo. Nunca descargar nada a `Downloads`: pasar la ruta de D: directamente.
