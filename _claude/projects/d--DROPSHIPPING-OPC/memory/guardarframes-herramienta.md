---
name: guardarframes-herramienta
description: "Herramienta GuardarFrames-OPC del usuario (descarga reels + capturas); ubicación, cambios hechos y estado del problema con Instagram"
metadata:
  node_type: memory
  type: project
  originSessionId: 4da8a1a2-b20e-48a3-94ea-f077e58dcf50
  modified: 2026-11-21T22:48:50.416Z
---

Herramienta en `D:\DropShipping Dylan\GuardarFrames-OPC\GuardarFrames-OPC\` (ABRIR.bat → capturas.py, cookies.txt junto al script).

2026-11-21: Instagram falla con el reel Df7xU7fhRjz (yt-dlp "Failed to parse JSON" con sesión, "empty media response" sin sesión; gallery-dl redirect/401). La sesión de su cuenta principal quedó limitada (en normal no ve 2 cuentas de referencia, en incógnito sí). Se modificó capturas.py: prueba yt-dlp con/sin sesión y gallery-dl con/sin sesión; acepta un .mp4 local arrastrado. ABRIR.bat actualiza yt-dlp/gallery-dl/curl_cffi al abrir. Backups: capturas.bak.py, ABRIR.bak.bat, cookies.bak.txt.

**Why:** el usuario quiere seguir usando SU herramienta, no webs externas.
**How to apply:** si vuelve a fallar, primero actualizar y probar con cookies de una cuenta secundaria. Desde mi entorno el ffmpeg.exe está bloqueado (WinError 4551), así que no puedo verificar la extracción de frames aquí.
