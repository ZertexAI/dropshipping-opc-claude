# Acabado pro: dinamismo, keyframes, ritmo y 60 fps

Lo que separa un vídeo "montado" de uno que parece hecho por un editor. Se aplica a TODOS los vídeos.

## 1. Dinamismo (se decide al elegir los clips y los tramos)
- **Inicio en acción:** desde el fotograma 1 la persona HACE la acción del gancho (lleva el producto a la mesa, tira del
  paño, gira la caja…) y el móvil en mano se mueve. Nunca cámara quieta ni pose "de foto". Comprobar con
  `check_arranque.py` el MP4 final. Si sus clips no arrancan así, empieza donde ya hay movimiento.
- **Un ángulo distinto en cada plano** (de lado, cenital, de cerca, 3/4). Si dos planos seguidos tienen el mismo ángulo,
  separa con otro o quita uno: "mismo fondo y mismo ángulo con un zoom" parece un recorte.
- **1-2 planos macro** en la parte final (detalle del producto, la cara, el efecto).
- **Producto centrado, protagonista y a tamaño parecido** en todos los planos.

## 2. Keyframes de zoom (`scripts/keyframes.py`)
- Zoom lento, lineal y casi imperceptible, del 1,5 al 6 %, alternando OUT e IN entre planos.
- **SIEMPRE hacia el centro**, nunca hacia un lado, y sin temblor: por eso se usa `zoom_suave.py` (subpíxel, centro fijo).
  NUNCA `scale=…:eval=frame` + `crop` de ffmpeg: se clava en una esquina y tiembla.
- Los planos de "pago" (showcases, el producto funcionando, el revelado final) van SIN keyframe: `--saltar`.
- Flujo:
  ```
  python3 <SKILL>/scripts/keyframes.py _trabajo/01_montaje.mp4 --lista          # ver los planos
  python3 <SKILL>/scripts/keyframes.py _trabajo/01_montaje.mp4 _trabajo/01_kf.mp4 --saltar 9 10
  ```
- Comprobación opcional: `medir_zoom.py video t0 t1` da el punto fijo del zoom; en planos sin movimiento propio de
  cámara tiene que salir cerca del 50 %/50 %.

## 3. Ritmo: cortes en el beat y el pago en el drop (`scripts/ritmo.py`, necesita librosa)
- El momento fuerte del vídeo (primer showcase, el revelado, el producto funcionando) entra en el **drop** de la canción.
- Los demás cortes caen en beats:
  ```
  python3 <SKILL>/scripts/ritmo.py cancion.m4a --inicio 56.8 --dur 15 --cortes 4.1 7.4 9.9
  ```
  `--inicio` = segundo de la canción que suena en el t=0 del vídeo. Para cada corte previsto da el beat más cercano.
- Se cuadra **moviendo el inicio de la canción** (`--musica_inicio` en `montar_escenas.py`) o alargando/recortando el plano
  anterior. Nunca se cambia la velocidad de un clip para cuadrar.
- Duraciones equilibradas: ningún plano sobrado ni atropellado.

## 4. Cortes limpios
- **Ni un fotograma de otro plano colado.** En cada MP4 final:
  `python3 <SKILL>/scripts/detectar_flashes.py video.mp4` → tiene que dar `PLANOS COLADOS: 0`.
- Si montas por números de fotograma desde un config (`{"segs": [[archivo, f0, n, …], …]}`), antes de montar:
  `python3 <SKILL>/scripts/ajustar_tramos.py config.json --aplicar` mete cada tramo entero dentro de un plano.
- El texto cambia EXACTAMENTE en el corte.
- **Final seco:** sin fundido de audio ni negro al final. El primer fotograma no es negro y ya suena.

## 5. Audio
- Ganancia fija + limitador; nada de normalizaciones dinámicas que hagan que la canción "se pare y vuelva".
- Efectos de sonido (si los usas): reales, cortos, en el beat y como mucho ~3 dB por encima de la música. Nada de sonidos
  de cosas que no pasan en pantalla.

## 6. Pulido final a 60 fps (`scripts/pulir_60fps.py`)
- Último paso, sobre el MP4 FINAL ya con texto: 60 fps con RIFE v4.6 (el motor de Flowframes), sin interpolar en los
  cortes, saturación ×1,08 y enfoque suave.
  ```
  python3 <SKILL>/scripts/pulir_60fps.py entrega/01.mp4 entrega/01_60fps.mp4
  ```
- Si RIFE no está: `python3 <SKILL>/scripts/instalar_rife.py`. Sin 60 fps (según config): `--sin60` (solo color y enfoque).
- Si en algún corte aparece un fotograma "fantasma" mezclando dos planos: `--cortes` con los fotogramas (a 30 fps) donde
  empieza cada plano.
- Nunca `minterpolate` de ffmpeg (deforma). Si el usuario escala sus clips con otra herramienta, que sea antes de editar.
- El nombre del final lleva `_60fps`. A la carpeta de entrega solo llegan los finales; lo de 30 fps va a `_trabajo/`.

## Orden completo del acabado
montaje `--sin_texto` → `keyframes.py` → `poner_textos.py` → `detectar_flashes.py` + `check_arranque.py`
→ revisión escrita → `pulir_60fps.py` → entrega.
