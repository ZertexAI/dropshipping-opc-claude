---
name: wan3-guia-max-12s
description: "Wan 3.0 References falla («Something went wrong») con guía de vídeo de 16 s; todas las que funcionaron duraban ≤12,6 s → partir en tramos por los cortes"
metadata:
  node_type: memory
  type: project
  originSessionId: 0318219a-2fbd-4d66-9106-c354b25df512
  modified: 2026-12-05T14:01:02.390Z
---

05-12-2026, DoxieBun: tres lanzamientos de Wan 3.0 References de 16 s con la guía gris de 16 s (a 1080 y a 720, 10 imágenes) fallaron con «Something went wrong» (créditos devueltos). Todas las guías que habían funcionado (LoopCradle) duraban entre 3 y 12,6 s, con 10 imágenes incluso.

**Why:** casi seguro el límite está en la duración del vídeo de referencia / del clip con referencias.
**How to apply:** si la referencia pasa de ~12 s, partir la guía en dos por un corte de plano real (mismo coste total por segundo) y lanzar un clip por tramo, cada uno con sus frames. Ver [[wan3-modo-referencias]].
