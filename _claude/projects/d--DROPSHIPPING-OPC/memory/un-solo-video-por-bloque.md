---
name: un-solo-video-por-bloque
description: El usuario quiere cada bloque generado en un único vídeo; no proponer regenerar planos sueltos para empalmarlos
metadata:
  node_type: memory
  type: feedback
  originSessionId: 18dd2fc9-4e19-48b8-a763-84e80d59ed5c
  modified: 2026-11-21T16:38:31.422Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** un vídeo = dos generaciones: el gancho (Prime con start_image) y el resto de una (~15 s). Si una toma sale vacía o mal, se recorta en el montaje; si no se arregla así, se regenera solo el tramo malo (§6).

**Histórico (02-12 a 09-12):** se corta y se regenera SOLO el tramo malo (§6); antes, intentar arreglarlo en el montaje.

El 2026-11-21 (HaulVisor vídeo 2, bloque del problema) le propuse regenerar solo el plano final del choque y empalmarlo. Respondió: «No quiero hacerlo por escenas, quiero hacerlo en un único vídeo. Sin inventar nada. Y como te lo he pedido.»

**Why:** prefiere un solo clip coherente, y le molesta que le cambie el método que ha pedido.
**How to apply:** si un plano sale mal, corregir el prompt del vídeo completo y dárselo entero. No proponer empalmes, recortes ni retoques alternativos salvo que los pida. Ver [[retoques-sin-regenerar]].

**SUSTITUIDA el 2026-11-26:** el usuario adoptó el workflow del mentor y ahora quiere arreglar recortando y regenerando SOLO el tramo malo. Ver [[skills-mentor-workflow]].

**VUELVE A VALER el 2026-11-28 (LoopCradle, palé IKEA):** al rehacer gente en gancho + dormitorio lancé el gancho suelto y me dijo: «no vuelvas a inventar, sabes que me gusta vídeo entero». Por defecto: SIEMPRE generar el vídeo entero en una sola generación. Recortar/regenerar un tramo solo si él lo pide o si de verdad es lo único que falla y el resto se queda tal cual; si cambia más de un tramo, vídeo entero sin preguntar. Ojo: sin guía de vídeo Wan cobra ~1,5 cr/s (13 s ≈ 19,5 cr), así que partirlo no ahorra nada.
