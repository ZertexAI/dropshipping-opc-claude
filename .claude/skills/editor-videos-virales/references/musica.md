# Música

## Reglas
1. **Todo vídeo entregado lleva canción.** Los scripts fallan si no se pasa una (salvo `--sin_musica` para pruebas).
2. **Canción famosa que pegue** con el producto, el nicho o el personaje, elegida a propósito: producto de una película o
   un artista → su canción más conocida; producto de temporada → la canción típica de esa época; si no hay ninguna
   obvia, la canción por defecto del config. Las pistas genéricas de librería suenan a anuncio y funcionan peor.
3. **Derechos:** el usuario decide y responde de las canciones que usa (licencias, música de la propia plataforma…).
   La skill no trae canciones.
4. **Dentro de una tanda**, canciones distintas entre vídeos cuando se pueda.
5. Si un clip trae música propia que choca con la canción, se baja o se silencia ese audio. Los sonidos reales del clip
   (voz, golpes, papel) se mantienen por debajo de la música.

## Conseguir la canción y el trozo exacto
- Si el usuario da un enlace y te autoriza: `yt-dlp -x --audio-format m4a -o "musica/%(title)s.%(ext)s" "<url>"`
  (yt-dlp: `brew install yt-dlp` o `python3 -m pip install yt-dlp`).
- **El estribillo o la frase más reconocible**: busca el segundo exacto con la letra sincronizada de lrclib:
  `curl "https://lrclib.net/api/search?artist_name=<artista>&track_name=<tema>"` → campo `syncedLyrics` con `[mm:ss.xx]`.
  Ese segundo va en `--musica_inicio` (`montar_escenas.py`). Para `montar_video.py`, recorta antes la canción:
  `ffmpeg -ss <seg> -i cancion.m4a -t 20 -c copy _trabajo/trozo.m4a`.
- El golpe fuerte de la canción (el drop) cae en el momento fuerte del vídeo (`acabado-pro.md` §3, `ritmo.py`).

## Mezcla
- `montar_video.py`: durante el gancho voz ×1,6 y música al 35 %; rampa 0,8 s; después música 100 % y clips 25 %.
- `montar_escenas.py`: `--vol_musica` 0.3-0.45 si importan la voz o los sonidos, 1.0 si manda la canción; `--vol_clips`
  1.2-1.3; loudnorm -14 LUFS.
- Cambiar la canción de un vídeo ya terminado: `cambiar_musica.py` (no rehace keyframes) y normaliza a -14 LUFS.
- Final seco: el audio termina con el último plano, sin fundido largo.
