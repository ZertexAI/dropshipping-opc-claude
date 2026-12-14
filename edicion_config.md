# Mi configuración de edición

Puedes cambiar cualquier cosa cuando quieras: díselo a Claude ("quita los 60 fps", "cambia el CTA") o edita este archivo.

## Producto
- El producto CAMBIA según lo que estemos testeando. Antes de editar, confirmar con qué producto es el vídeo; si no está claro, preguntar.
- Producto actual (noviembre 2026): GlintRun — luces LED de talón para zapatillas (pack de 2), para runners y gente que sale a correr/caminar de noche. Mercado EE. UU.
- Idioma de los textos: inglés (EE. UU.), salvo que el producto/mercado diga otra cosa.
- CTA: depende del producto y del vídeo de referencia (Comment "PALABRA" if you need this 👇). Para GlintRun: Comment "RUN" if you need this 👇

## Música
- Canción por defecto: ninguna fija. Normalmente uso el sonido del vídeo viral de referencia que estoy replicando; si no hay, Claude propone una canción famosa que pegue y yo la confirmo o digo otra.
- Proponer canciones famosas que peguen: sí, cuando no venga el sonido de la referencia.

## Acabado
- 60 fps: no → se entrega a 30 fps con `pulir_60fps.py --sin60` (solo el toque de color y nitidez). RIFE queda instalado por si se quiere algún vídeo a 60.
- Letra: estilo "Sistema" de CapCut (blanca, peso medio, borde negro fino, ~64 px, emoji del tamaño de la letra). Nada de letra gorda.
- Duración de los vídeos: lo que pidan los clips (en réplicas, la duración del vídeo de referencia).
- Sistema: Windows

## Entorno (Windows, todo en disco D:)
- Python: `D:\DROPSHIPPING-OPC\.venv-img\Scripts\python.exe` (tiene Pillow, numpy, opencv, librosa). El Python global NO tiene las librerías.
- ffmpeg/ffprobe: `D:\DROPSHIPPING-OPC\.claude\skills\editor-videos-virales\herramientas\ffmpeg\` → añadirlo al PATH de la sesión antes de lanzar scripts.
- RIFE: `...\editor-videos-virales\herramientas\rife\` (instalado y probado).
- Temporales: TEMP/TMP = `D:\DROPSHIPPING-OPC\_tmp` (nada en C:).
- Consola: `PYTHONIOENCODING=utf-8` para que los scripts no fallen al imprimir flechas/emojis.

## Carpetas
- Clips: clips/
- Música: musica/
- Pruebas e intermedios: _trabajo/
- Salidas: salidas/<fecha>/
