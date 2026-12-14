---
name: revisar-musica-y-textos-al-terminar
description: "SIEMPRE al terminar un montaje: análisis detallado de la música contra la referencia (letra, golpes, cortes, final) y de cada cambio de texto, antes de entregar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0318219a-2fbd-4d66-9106-c354b25df512
  modified: 2026-12-05T15:28:51.839Z
---

05-12-2026, DoxieBun V01: entregué con el audio de la referencia puesto tal cual desde el 0, sin comprobar que, al ser nuestro unboxing 0,9 s más corto, los cortes ya no caían en los mismos golpes que en la referencia ni que la canción acabara bien. Me dijo: «analiza bien la música, como en el vídeo de referencia, detalladamente, porque siempre suele haber fallos, al igual que los cambios de texto… revísalo siempre que termines… póntelo como memoria para que no tenga que repetírtelo».

**Why:** la música y los cambios de texto son lo que más fallos da y lo que él mira primero.

**How to apply:** al terminar CADA montaje y antes de decir que está listo:
- Música: beats y golpes (librosa) de la ref. y del nuestro; en qué beat cae cada corte en la ref. y en el nuestro; letra con faster-whisper (word_timestamps) para que no se corte una palabra ni se repita/salte una frase; que el final no corte a mitad de palabra. Si nuestros planos duran distinto que los de la ref., recortar/alargar la música por beats enteros (con fundido de ~12 ms) para que cada corte caiga en el mismo golpe que en la ref.
- Textos: tira fotograma a fotograma (±2) en cada corte para comprobar que cada texto entra y sale en el fotograma exacto, y que no tapa caras.
- Dar el resultado de esta revisión por escrito al entregar. Ver [[musica-entrada-como-referencia]], [[mezcla-musica-sonido-cta]], [[texto-gancho-acaba-en-el-corte]].
- Gancho de texto arriba, a y=0.15 como siempre (no a la altura exacta de la ref. si queda bajo).
- CTA final también ARRIBA (y=0.15), no abajo aunque la ref. lo tenga abajo: «abajo queda un poquito raro» (05-12, DoxieBun V03).
- No recortar ni alargar la música de la ref. («se escucha raro»): si nuestro plano dura distinto, se ajusta el VÍDEO para que cada corte caiga en el mismo segundo que en la ref.
