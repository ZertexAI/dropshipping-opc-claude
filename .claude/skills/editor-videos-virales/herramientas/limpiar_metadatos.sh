#!/usr/bin/env bash
# Borra TODOS los metadatos de uno o varios vídeos finales, sin tocar la imagen.
# Uso: bash limpiar_metadatos.sh "ruta/video1.mp4" ["ruta/video2.mp4" ...]
# Sustituye cada archivo por su versión limpia (mismo nombre).
# - Vídeo: copia exacta (fotogramas idénticos); quita la cabecera SEI de x264 (ajustes del codificador).
# - Audio: AAC 320k en modo bitexact (sin firma «Lavc»).
# - Contenedor: sin etiquetas (encoder, fechas, títulos, GPS, capítulos), fechas de creación a cero.
set -e
FF="D:/DROPSHIPPING-OPC/.claude/skills/editor-videos-virales/herramientas/ffmpeg/ffmpeg.exe"
for IN in "$@"; do
  TMP="${IN%.*}.__limpio.mp4"
  "$FF" -v error -y -i "$IN" -map 0:v -map 0:a? \
    -c:v copy -bsf:v filter_units=remove_types=6 \
    -c:a aac -b:a 320k -flags:a +bitexact \
    -map_metadata -1 -map_metadata:s -1 -map_chapters -1 \
    -fflags +bitexact -flags:v +bitexact -movflags +faststart "$TMP"
  A=$("$FF" -v error -i "$IN" -map 0:v -f md5 -); B=$("$FF" -v error -i "$TMP" -map 0:v -f md5 -)
  if [ "$A" != "$B" ]; then echo "ERROR: la imagen cambió en $IN, no se sustituye"; rm -f "$TMP"; exit 1; fi
  mv -f "$TMP" "$IN"
  echo "Limpio: $IN"
done
