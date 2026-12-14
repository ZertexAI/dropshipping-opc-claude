# Montaje: medir, cortar y montar

Requisitos: `python3` con Pillow, numpy y opencv, y `ffmpeg`/`ffprobe` en el PATH (`comprobar.py` lo mira).
Salida estándar: 1080x1920, 30 fps, H.264, AAC, faststart (los 60 fps se hacen al final con `pulir_60fps.py`).
Pruebas e intermedios en `_trabajo/`; a `salidas/<fecha>/` solo llegan los vídeos terminados.

## 1. Medir cada clip (nada a ojo)
```
python3 <SKILL>/scripts/analizar_clip.py clips/clip1.mp4
```
Da duración, si trae audio, **cortes de escena**, **dónde empieza el movimiento de verdad**, cola quieta al final y
volumen por tramos. Después mira los fotogramas del tramo que vas a usar:
```
python3 <SKILL>/scripts/fotogramas.py clips/clip1.mp4 --salida _trabajo/f_clip1 --fps 2                     # todo el clip
python3 <SKILL>/scripts/fotogramas.py clips/clip1.mp4 --salida _trabajo/f_tramo --fps 10 --desde 2 --hasta 4  # un tramo dudoso
```
Busca: tiempo muerto al principio o al final, desenfoques, saltos raros, objetos que aparecen o cambian de forma (pasa
mucho en clips de IA), manos de más, logos o marcas de agua, música propia del clip (escúchalo). Lo malo se recorta.

## 2. Reglas de corte
- **Inicio (gancho):** arranca YA en acción, en el segundo que da `analizar_clip.py`. Termina ~1 s después de que se vea
  el producto. Nunca se corta una reacción a la mitad.
- **Desarrollo:** planos cortos (0,6-1,2 s), cada uno con un encuadre distinto; se corta siempre en un cambio de escena,
  nunca a mitad de un movimiento. Si un plano se parece mucho al anterior, se quita.
- **Final:** el plano del "pago" (el producto funcionando, el resultado, el revelado) dura lo suficiente para verlo bien;
  el último plano, con el CTA, ≥1,5 s (si el clip es más corto, el script congela el último fotograma).
- **Duración total:** la del config (13-16 s por defecto). Con canción, nunca más larga que la canción.
- Si solo en un tramo el producto mira al otro lado, se puede voltear ese tramo (`hflip`).
- Empalmes a mano con ffmpeg: todo a 30 fps y audio 48 kHz estéreo. En zsh escribe `${V}` dentro de los filtros y lanza
  los lotes en un `.sh` con `bash`.

## 3. Las dos recetas
### A. Gancho + desarrollo + final — `montar_video.py`
Para el vídeo típico de producto: algo que engancha (3-4 s), el producto en detalle o desembalado (≥4,5 s, muchos
planos cortos) y el final con el producto en su sitio o funcionando, con el CTA.
```
python3 <SKILL>/scripts/montar_video.py --gancho clips/gancho.mp4 --gancho_inicio 0.9 --gancho_fin 4.0 \
  --cuerpo clips/desarrollo.mp4 --final clips/final.mp4 --final_omitir 0 --plano_cuerpo 0.65 \
  --final_primero 1.2 --plano_final 1.0 --final_ultimo 1.8 --max_total 16 \
  --musica musica/cancion.m4a --texto 'Every dog mom NEEDS this… 🐶😍' --cta 'Comment "DOG" if you want one 👇' \
  --sin_texto --salida _trabajo/01_montaje.mp4
```
- Durante el gancho la voz del clip suena alta (×1,6) y la música al 35 %; rampa de 0,8 s; después música al 100 % y clips
  al 25 % (`--voz_gancho`, `--musica_en_gancho`).
- El desarrollo se corta en planos de `--plano_cuerpo` segundos siguiendo los cortes de escena. Falla a propósito si el
  desarrollo queda por debajo de 4,5 s; si los clips del usuario no dan para más, usa `--permitir_cuerpo_corto` y díselo.
- `--texto` y `--cta` van SIEMPRE; con `--sin_texto` no se pintan todavía: se guardan en `<salida>.tramos.json` para
  ponerlos después de los keyframes con `poner_textos.py`.
- `--texto`, `--texto2` (remate que sustituye al texto desde el fin del gancho hasta el CTA), `--cta`, `--texto_y` (0.15;
  nunca <0.12), `--tam_texto` (90).

### B. Escenas sueltas — `montar_escenas.py`
Para todo lo demás: varios clips cortos en orden, réplicas de un reel plano a plano, demostraciones (llenar, montar,
encender…), memes con texto que cambia por escena.
```
python3 <SKILL>/scripts/montar_escenas.py \
  --clip clips/c1.mp4 0 1.3 'Every dog mom NEEDS this… 🐶😍' \
  --clip clips/c2.mp4 0.2 2.5 'Every dog mom NEEDS this… 🐶😍' \
  --clip clips/c3.mp4 0.6 2.7 'Comment "DOG" if you want one 👇' \
  --musica musica/cancion.m4a --musica_inicio 49.2 --vol_musica 0.35 --sin_texto --salida _trabajo/02_montaje.mp4
```
- `--clip ARCHIVO INICIO FIN CAPA`: inicio y fin en segundos del clip original. La capa es el texto de esa escena; con
  `--sin_texto` se guarda en el `.tramos.json` para `poner_textos.py`.
- Capa: `''` (sin texto) · `texto` (centrado arriba) · `"texto|x|y|tam|alin"` (varios con ` ;; `) · `PNG=ruta`.
- `--vol_musica 1.0` si manda la canción; 0.3-0.45 si importan la voz o los sonidos del clip. Aplica loudnorm -14 LUFS.
- `--musica_inicio` = segundo de la canción que suena al empezar el vídeo (con él se cuadra el drop).

## 4. Scripts
| Script | Para qué |
|---|---|
| `analizar_clip.py clip.mp4` | Medir: arranque real, cortes de escena, audio |
| `fotogramas.py vídeo --salida carpeta --fps 2 [--desde --hasta] [--zona_segura t1,t2,t3]` | Hoja de fotogramas; con `--zona_segura` simula el recorte del móvil y tapa en rojo la interfaz |
| `montar_video.py` / `montar_escenas.py` | Las dos recetas (arriba) |
| `ritmo.py cancion.m4a --inicio S --dur 15 --cortes t1 t2…` | Beats, golpes fuertes y a qué beat mover cada corte |
| `keyframes.py montaje.mp4 salida.mp4 [--saltar N…] [--lista]` | Zoom suave y centrado en cada plano |
| `zoom_suave.py` | El motor de los keyframes (también plano a plano) |
| `poner_textos.py --video V --tramos X.tramos.json --salida S` | Pone el texto (y lo corrige sin rehacer nada más) |
| `textos_capa.py capa.png "texto|x|y|tam|alin" …` | Capa PNG con textos sueltos colocados |
| `cambiar_musica.py --video V --salida S -- <comando de montaje con --musica nueva>` | Cambia la canción sin rehacer keyframes |
| `detectar_flashes.py vídeo` | Duración de cada plano; tiene que dar PLANOS COLADOS: 0 |
| `ajustar_tramos.py config.json --aplicar` | Mete cada tramo de un config por fotogramas dentro de un solo plano |
| `check_arranque.py vídeo` | Comprueba que arranca ya en movimiento |
| `medir_zoom.py vídeo t0 t1` | Punto fijo real de un zoom (tiene que salir ~50 %/50 %) |
| `pulir_60fps.py entrada salida [--sin60]` | 60 fps con RIFE + un toque de color y nitidez |
| `instalar_rife.py` / `comprobar.py` | Instalar RIFE / comprobar que no falta nada |

## 5. Notas
- Nombres: `NN_<descripcion>_60fps.mp4` en `salidas/<fecha>/`; montajes, hojas y descartes en `_trabajo/`.
- Cada montaje tarda segundos; el paso a 60 fps, 1-3 minutos por vídeo según el ordenador. Avísalo si son muchos.
- No lances los montajes en segundo plano si el proceso muere al terminar el comando.
