# Errores que no se repiten

Fallos vistos al editar cientos de vídeos cortos de producto. Cada fila es una regla fija. Se lee ENTERO antes de editar
y se pasa completo a cualquier subagente al arrancar. Cuando el usuario corrija algo nuevo, se añade aquí al final
(fallo visto → regla) en el mismo turno.

Lo peor nunca fue el error en sí, sino dar por bueno un vídeo que no lo estaba. Quien monta no se aprueba a sí mismo
"porque está casi": la revisión escrita (`revision.md`) decide.

## Montaje y cortes
| Fallo visto | Regla |
|---|---|
| La persona se queda 1-2 s quieta enseñando el producto antes de que pase nada | El vídeo arranca ya en acción: inicio medido con `analizar_clip.py`, nunca a ojo. |
| Manos paradas sujetando algo antes de abrirlo o encenderlo | Sin tiempo muerto dentro de ningún plano: se entra cuando el movimiento ya ha empezado. |
| Un solo plano largo en el que un dedo señala el producto | Planos cortos y variados (0,6-1,2 s), un encuadre distinto en cada uno. |
| Planos que sobran (el canto de la caja, el producto de pie sin más, una palma encima) | Fuera. Si la secuencia funciona sin un plano, se quita. |
| De la tienda/el gancho se salta directamente al resultado | En productos que se usan, se enseña el proceso en planos cortos (preparar → detalle → encender → funcionando). |
| Un fotograma de otro plano colado en un corte (destello) | `detectar_flashes.py` tiene que dar 0 en cada MP4. Si se monta por fotogramas, `ajustar_tramos.py --aplicar` antes. |
| Clip acelerado o ralentizado para que el corte caiga en el beat | Nunca. Se mueve el inicio de la canción o el largo del plano anterior. |
| Fundido a negro o del audio al final | Final seco: la última escena se corta y ya. |
| El producto cambia de forma, de tamaño o de lado entre planos (típico en clips de IA) | Revisar el tramo fotograma a fotograma y usar solo el tramo bueno; si solo un tramo mira al otro lado, `hflip`. |
| Imagen fija con zoom usada como escena | Todo plano es vídeo real. |

## Keyframes
| Fallo visto | Regla |
|---|---|
| Zoom que se va hacia una esquina y tiembla | Solo `keyframes.py`/`zoom_suave.py` (subpíxel, centro fijo). Nunca `scale=…:eval=frame` + `crop` de ffmpeg. |
| Zoom exagerado que marea | 1,5-6 %, lento y lineal, alternando OUT/IN. |
| Zoom encima del momento importante | Los planos de "pago" (el producto funcionando, el revelado) van sin keyframe: `--saltar`. |
| Destellos de 1 fotograma después de los keyframes | El script ya respeta los cortes; si aparecen, revisar con `detectar_flashes.py` y avisar. |

## Texto
| Fallo visto | Regla |
|---|---|
| Texto largo que llega a los bordes: Instagram lo recorta | Nunca toca los laterales: 66 % del ancho como estándar (82 % máximo). Si no cabe, 3 líneas y letra un 20 % más pequeña. |
| Texto pegado arriba, debajo de la hora | Parte superior en y=0.15, nunca por encima de 0.12. Comprobar con `fotogramas.py --zona_segura`. |
| Emojis en una línea aparte que caen sobre la cara | Emojis al final de la última línea; si la cara está en la zona del texto, texto más pequeño. |
| Texto sin emojis | Todo texto termina con 1-2 emojis (nicho + emoción). |
| Letra copiada del vídeo de referencia (fina, con sombra) | Siempre la letra de la casa (Inter 700 blanca con borde negro). |
| Texto descriptivo inventado | Solo fórmulas de `textos.md`, cambiando nicho, tienda o comprador. |
| CTA desde la mitad del vídeo | El CTA entra en la última escena. |
| Hubo que cambiar un texto y se rehízo todo | Texto al final con `poner_textos.py` (y música con `cambiar_musica.py`): se corrigen en segundos. |

## Audio
| Fallo visto | Regla |
|---|---|
| Clip con música propia que choca con la canción | Escuchar cada clip; silenciar o bajar ese tramo. |
| Escena muda | Mantener el sonido real del clip por debajo de la música; si no tiene, que lo tape la canción, nunca silencio. |
| Pistas genéricas de librería | Canción famosa que pegue (`musica.md`). |
| Salto brusco de volumen al acabar el gancho | Rampa de 0,8 s (la hace el script). |
| La música "se para y vuelve" | Ganancia fija + limitador; nada de normalizaciones dinámicas encadenadas. |

## Técnico
- **zsh:** `P="--a 1 --b 2"; cmd $P` no parte palabras ("unrecognized arguments") → los lotes van en un `.sh` con `bash`.
  En `filter_complex`, `"[0:v]$V[a]"` se interpreta como array: escribir `${V}`.
- **Python sin librerías** ("No module named PIL/cv2/numpy"): `python3 -m pip install -r <SKILL>/requirements.txt`
  (con `--user` o `--break-system-packages` si pip se queja), o usar otro python3 que las tenga.
- **macOS bloquea RIFE** ("desarrollador no identificado"): `instalar_rife.py` ya quita la cuarentena; si vuelve a pasar,
  `xattr -dr com.apple.quarantine <carpeta de rife>`.
- **Windows:** si `python3` no existe, usar `python` o `py`; si ffmpeg no aparece tras instalarlo, reiniciar Claude Code.
- **Nunca `minterpolate`** de ffmpeg para los 60 fps (deforma): siempre `pulir_60fps.py` con RIFE.

## Correcciones del usuario
| Fallo visto | Regla |
|---|---|
| Letra Inter 700 a 90 px con borde gordo: "muy gorda y muy grande" (2026-11-18) | Estilo por defecto = "Sistema" de CapCut: Inter opsz 14, peso 600, ~64 px, borde negro fino (4,5 % del tamaño), emoji al 95 % de la letra. Ya está en `montar_video.py` (PESO_TEXTO, OPSZ_TEXTO, BORDE_TEXTO, EMOJI_TEXTO, TAM_TEXTO). En réplicas, medir tamaño y altura de cada texto en el vídeo de referencia y copiarlos. |
| Emoji cambiado por otro parecido (🟢 en vez de 🤢) | En réplicas, los textos y emojis se copian EXACTOS de la referencia (mirando el fotograma a resolución completa), incluidos espacios, comillas tipográficas “ ” y saltos de línea. |
| El emoji quedaba más alto que el texto: se pegaba a la línea de ascendentes, no a la altura de las letras (2026-11-21) | El emoji va centrado en vertical con las mayúsculas (del alto de la "H" a la línea base). Ya está en `text_png` de `montar_video.py` (`cap_mid`). Comprobarlo en la hoja de fotogramas: emoji a media altura del texto. |

- (27-11, LoopCradle) La frase final se partía en 2 líneas y tapaba la cabeza en el último plano: frases de remate en UNA línea (bajar a ~62 px y ANCHO_TEXTO=0.86) y comprobarlo en el fotograma donde la cabeza está más arriba.
- (27-11) El borde del texto posicionado (textos_capa.py) era gordo (0,085): ahora es ajustable con BORDE_CAPA; para el estilo CapCut de las referencias usar BORDE_CAPA=0.045.
- (28-11, LoopCradle) Con `--tramo A B` y `--tramo B C` el fotograma justo en B lleva los DOS textos a la vez (enable incluye los dos extremos). Terminar cada tramo medio fotograma antes del corte (p. ej. 3.885 si el corte es 3.9) y empezar el siguiente en el corte exacto medido con scene-detect; revisar los fotogramas n-2…n+2 de cada corte.
- (28-11) El CTA de la referencia entraba a mitad de un plano: en nuestra versión el texto cambia en el corte real más cercano (medido), no en el segundo exacto de la referencia.

- **Texto interpolado a 60 fps (29-11-2026):** si se pasa por RIFE/Flowframes un vídeo que ya lleva texto, en el cambio de texto sale un fotograma fantasma con los dos textos mezclados. Regla: interpolar el vídeo SIN texto y pintar los textos encima del de 60 fps.

- **08-12-2026 (DoxieBun V05):** `textos_capa.py` traía el borde al 8,5 % del tamaño (≈7 px a 84 px) y el usuario lo vio «muy gordo». Regla: borde fino de la casa = 4,5 % (≈4 px a 84 px), igual que `montar_video.py`. Ya cambiado por defecto en `textos_capa.py`.
