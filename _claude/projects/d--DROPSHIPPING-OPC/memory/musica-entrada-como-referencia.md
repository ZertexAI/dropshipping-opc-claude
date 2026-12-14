---
name: musica-entrada-como-referencia
description: "Al poner la canción, la entrada de la voz debe caer donde en la referencia (intro sin cantar incluida); comprobarlo con espectrograma + transcripción"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 048b7255-7052-4d34-b072-0e00cb09d670
  modified: 2026-11-28T16:02:51.876Z
---

Al poner la música de un vídeo replicado, el arranque tiene que ser como el de la referencia: si en la ref. hay una intro sin voz (p. ej. ~0,95 s de colchón antes de que canten), el nuestro también. No vale empezar a mitad de una palabra para cuadrar un corte con un «golpe».

**Why:** 28-11-2026, LoopCradle caja estantería: el FINAL empezaba la canción en el 3,32 s y la voz sonaba desde el fotograma 0; el usuario lo detectó comparando con la referencia. Además, el sonido de la ref. era otra mezcla ~4 % más lenta, así que la correlación directa no sirvió y la alineación «mismo golpe» que di era falsa.

**How to apply:** antes de entregar, sacar el audio de la ref. y del nuestro, comparar los espectrogramas (PIL + librosa, sin matplotlib en .venv-img) y transcribir con faster-whisper (pasar el audio como array de librosa a 16 kHz: av da error con `metadata_errors`). Cuadrar primero la entrada de la voz y las frases; después, los cortes. Relacionado: [[formato-video-producto]], [[skill-editor-videos]].

**Caso 29-11-2026 (LoopCradle unboxing V02):** la canción descargada por el usuario era la misma que la de la ref., pero con la intro 2,433 s más corta (5 tiempos). Se cuadró alargando la intro instrumental con tiempos repetidos sin voz, cortando en los tiempos y con fundido de 12 ms. Medir el desfase con la correlación de cromagrama del tramo con voz; luego comprobar con espectrograma y whisper.
