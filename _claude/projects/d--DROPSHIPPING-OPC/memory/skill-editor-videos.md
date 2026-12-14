---
name: skill-editor-videos
description: Para editar/montar vídeos usar la skill editor-videos-virales instalada en el proyecto; estado de dependencias
metadata:
  node_type: memory
  type: project
  originSessionId: eef519b3-cb3e-4d04-9944-041e6aed0d6b
  modified: 2026-11-18T21:59:00.586Z
---

El 2026-11-18 se instaló la skill `editor-videos-virales` en D:\DROPSHIPPING-OPC\.claude\skills\editor-videos-virales (proyecto, no en C: — ver [[no-usar-disco-c]]). Cuando el usuario diga "vamos a editar el vídeo", "monta el vídeo", etc., cargar esa skill y seguirla.

Configurada y probada el 2026-11-18 (comprobar.py → "Todo listo"; RIFE probado OK). Config del usuario en D:\DROPSHIPPING-OPC\edicion_config.md: leerla siempre al empezar (el producto cambia según lo que se esté testeando — GlintRun es solo el actual; confirmar producto y CTA en cada vídeo; 30 fps con --sin60, duración según clips, música = sonido de la referencia o propuesta mía, entorno Windows).
- Python: D:\DROPSHIPPING-OPC\.venv-img\Scripts\python.exe (todas las librerías). El global no las tiene.
- ffmpeg copiado en <skill>\herramientas\ffmpeg (no está en el PATH del sistema; el clasificador bloqueó cambiar el PATH de usuario): anteponerlo a $env:PATH en cada comando.
- TEMP/TMP a D:\DROPSHIPPING-OPC\_tmp y PYTHONIOENCODING=utf-8 y PYTHONUTF8=1 (si no, UnicodeEncodeError en cp1252; montar_escenas.py escribe el .tramos.json sin encoding).
- Windows sin runtime VC++: soxr (librosa/ritmo.py) fallaba con "DLL load failed"; arreglado el 2026-11-18 copiando sklearn\.libs\msvcp140.dll a site-packages\soxr\ del venv. Si vuelve a fallar tras reinstalar, repetir.
- montar_escenas.py corta con -t antes de fps=30 → con clips de 24 fps los cortes se desplazan 1-2 fotogramas y no admite velocidad. Para réplicas donde el corte debe caer en el beat exacto, usar el montaje a fotograma exacto de D:\DROPSHIPPING-OPC\GlintRun\concepto1\edicion\scripts\montar_exacto.py (filter_complex con trim=end_frame + concat) y luego keyframes/poner_textos/pulir de la skill.

**Why:** el usuario quiere que esta skill sea la referencia siempre que editemos vídeo.
**How to apply:** relacionado con [[glintrun-concepto1-estado]] y [[replicar-accion-exacta-video]] (la skill edita, no genera clips).
