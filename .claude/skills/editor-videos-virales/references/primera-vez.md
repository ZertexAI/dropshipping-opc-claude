# Primera vez: instalación y configuración

Todo lo que el usuario elige vive en UN archivo, `edicion_config.md`, en la carpeta del proyecto (donde abre Claude Code),
no dentro de la skill: así, al actualizar la skill no pierde nada.

## 1. Comprobar e instalar (tú lo haces, él solo da permiso)
1. Ejecuta `python3 <SKILL>/scripts/comprobar.py` (Windows: `python` o `py` si no existe `python3`).
2. Si falta algo, explícale en una línea qué es y para qué sirve, y pide permiso UNA vez para instalarlo todo:
   - **Python 3** (si no hay): macOS `brew install python` o python.org · Windows `winget install Python.Python.3.12`.
   - **ffmpeg** (el motor que corta y monta): macOS `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` ·
     Linux `sudo apt install ffmpeg`. En Mac, si no hay Homebrew, instálalo antes desde brew.sh (pide permiso).
   - **Librerías de Python:** `python3 -m pip install -r <SKILL>/requirements.txt`
     (si da error de "externally-managed-environment", añade `--user`; si sigue, `--break-system-packages`).
   - **RIFE** (para los 60 fps, solo si los quiere): `python3 <SKILL>/scripts/instalar_rife.py`.
3. Vuelve a ejecutar `comprobar.py` hasta que diga "Todo listo." En Windows, si ffmpeg no aparece tras instalarlo,
   dile que cierre y vuelva a abrir Claude Code (hay que recargar el PATH).

## 2. Las 6 preguntas (en UN solo mensaje, con la recomendada marcada)
1. **¿Qué vendes y a quién?** (producto y nicho; p. ej. "una lámpara para fans del fútbol, la compran madres").
2. **Idioma de los textos del vídeo:** inglés para EE. UU. (recomendado en dropshipping orgánico) · español · otro.
3. **CTA del final:** `Comment "PALABRA" if you want one 👇` (recomendado, con su palabra) · "Link in bio" · otro.
4. **Canción por defecto:** que la deje en la carpeta `musica/` (o pegue un enlace de YouTube y la bajas con yt-dlp si te
   lo autoriza). Pregunta también si quiere que le propongas canciones famosas que peguen con cada vídeo.
5. **60 fps:** sí (recomendado: se ve más fluido, instalo RIFE gratis) · no.
6. **Duración de los vídeos:** 13-16 s (recomendado) · más cortos (8-12 s) · lo que pidan los clips.

Si responde "lo que recomiendes", usa las recomendadas. Si el sistema no se ve claro por el entorno, pregúntalo también
(macOS / Windows / Linux).

## 3. Guardar y preparar
- Copia `<SKILL>/assets/config_plantilla.md` a la carpeta del proyecto como `edicion_config.md` y rellénalo.
- Crea las carpetas `clips/`, `musica/` y `salidas/` (y `_trabajo/` para pruebas) si no existen.
- Termina con un mensaje corto así:
  > Listo. Mete tus clips en la carpeta **clips** y tu canción en **musica**, y dime "edita mis vídeos".
  > Puedes cambiar cualquier cosa cuando quieras diciéndomelo ("quita los 60 fps", "cambia el CTA a TOY").

## Cómo afecta cada respuesta
| Config | Qué cambia |
|---|---|
| Idioma | Textos y CTA en ese idioma, con las mismas fórmulas adaptadas. |
| 60 fps = no | Se salta `pulir_60fps.py` (o `--sin60` para dar solo el toque de color y nitidez). |
| Duración | `--max_total` en la receta A; en la B, la suma de tramos. |
| Clips de baja calidad (720p o menos) | Avisa una vez de que se verán algo blandos y sugiere exportarlos a 1080p desde su herramienta. |
