---
name: flowframes-integrado
description: "Flowframes integrado en el ordenador: pasa vídeos a 60 fps con RIFE (el mismo motor que Flowframes) directamente desde Claude Code, sin descargar ni abrir la aplicación. Funciona en Mac y en Windows. Interpola 2x desde 30 fps (y lo que haga falta desde 24/25 fps), respeta los cortes de plano (no inventa fotogramas mezclando dos planos), conserva el audio y saca H.264 de máxima calidad. Corre en prioridad baja para no frenar el ordenador. Úsala siempre que digan «pásalo por Flowframes», «a 60 fps», «interpola», «más fluido», «suavízalo», «Flowframes sin aplicación», o como último paso antes de entregar cualquier vídeo."
---

# Flowframes integrado (sin aplicación)

Hace exactamente lo mismo que la app Flowframes (motor **RIFE v4.6**), pero con un script desde la terminal. Claude lo lanza solo y lo encadena con el resto del trabajo: no hay que abrir nada, ni arrastrar vídeos, ni tocar ajustes.

## 1. Cuándo se usa
- Es **el ÚLTIMO paso** antes de entregar un vídeo: generar → revisar → validar → upscale → montar → **Flowframes** → entregar.
- **Nunca antes de montar.** Se monta a 30 fps y se interpola el montaje final: así los cortes quedan limpios.
- Siempre sobre la versión de máxima calidad (la del upscale), nunca sobre una copia comprimida.
- Si el vídeo ya está a 60 fps, el script lo salta solo.

## 2. Instalación (una vez por ordenador, la hace Claude)
1. **Python 3** con `numpy` y `Pillow`: `python -m pip install numpy pillow`
2. **ffmpeg** en el PATH:
   - Mac: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg` (cerrar y abrir la terminal después)
3. **RIFE:** `python scripts/instalar_rife.py`
   - Descarga la versión oficial `rife-ncnn-vulkan 20221029` de GitHub (nihui/rife-ncnn-vulkan) para tu sistema y la deja en `~/tools/`.
   - En Mac la desbloquea sola (quita la cuarentena de macOS).
   - Si ya lo tienes en otra carpeta, indícala con la variable `RIFE_DIR` o cópiala dentro de `bin/` de la skill.
4. Comprobación: pasar un vídeo corto de prueba (sección 5).

## 3. Uso
```bash
python scripts/flowframes.py <vídeo o carpeta> <carpeta de salida>
```
Opciones:
- `--rapido` → prioridad normal (va más rápido, pero usa más el ordenador). Por defecto va en prioridad baja: puedes seguir trabajando sin notarlo.
- `--fps 60` → fps de salida (60 por defecto).
- `--modelo rife-v4.6` → modelo de RIFE (el de Flowframes por defecto).

Salida:
- `<nombre> (2x 60fps).mp4` desde 30 fps, o `<nombre> (60fps).mp4` desde 24/25 fps.
- H.264 crf 14, preset slow, yuv420p, audio AAC 192k: máxima calidad para subir a Instagram/TikTok.
- Con una carpeta procesa todos los vídeos de uno en uno (usa la GPU). Si la salida ya existe, la salta: se puede relanzar sin repetir trabajo.
- Tiempo orientativo: un vídeo 1080x1920 de 15-30 s tarda 1-4 min en un ordenador normal.

## 4. Cómo funciona (para que el resultado sea igual que Flowframes)
1. Extrae todos los fotogramas del vídeo.
2. **Detecta los cortes de plano:** un salto de imagen grande y AISLADO. Un movimiento rápido no cuenta, porque también sube la diferencia de los fotogramas vecinos.
3. Interpola cada plano por separado con RIFE. **En los cortes no inventa fotogramas mezclando dos planos** (el típico «fantasma» entre clips); repite el último del plano anterior.
4. Redondea sobre el acumulado de fotogramas para que la imagen nunca se desfase del audio.
5. Vuelve a montar a 60 fps con el audio original intacto.

## 5. Comprobación rápida (Claude la hace siempre antes de entregar)
```bash
ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate,nb_frames -of csv=p=0 "<salida>"
```
- Tiene que dar `60/1` y el doble de fotogramas que el original (desde 30 fps).
- La duración tiene que ser la misma que la del original (±0,05 s) y el audio tiene que seguir ahí.
- Mirar 2-3 cortes de plano fotograma a fotograma: ninguno con imagen fantasma mezclada.

## 6. Reglas
- Solo se pasan vídeos ya validados por la persona: no se pierde tiempo interpolando algo que se va a rehacer.
- Si algo falla (no encuentra ffmpeg, RIFE o librerías), el script dice exactamente qué instalar: Claude lo instala y repite.
- Los archivos temporales se crean dentro de la carpeta de salida y se borran al terminar.

## 7. Configuración en este PC (Windows, D:\DROPSHIPPING-OPC)
- Original del mentor intacto en `references/original/`. El script no está modificado.
- Python: `D:\DROPSHIPPING-OPC\.venv-img\Scripts\python.exe` (tiene numpy y Pillow; el Python global NO).
- ffmpeg/ffprobe: `D:\DROPSHIPPING-OPC\.claude\skills\editor-videos-virales\herramientas\ffmpeg\` → anteponer al PATH de la sesión.
- RIFE: `bin\rife-ncnn-vulkan-20221029-windows` es un enlace (junction) a la carpeta de RIFE de la skill de edición. NO ejecutar `instalar_rife.py` (lo bajaría a C:, y no se usa el disco C).
- Antes de lanzar: `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, `TEMP`/`TMP` = `D:\DROPSHIPPING-OPC\_tmp`.
- Probado el 26-11-2026 con un montaje de 12,67 s y 12 planos: salida 60/1, 760 fotogramas, misma duración, con audio, en 116 s.
- Sustituye al paso de 60 fps de `pulir_60fps.py` de la skill de edición. Si se quiere el toque de color y nitidez, primero `pulir_60fps.py --sin60` y después esta skill.
