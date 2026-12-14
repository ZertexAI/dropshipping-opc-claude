---
name: modelos-video-permitidos
description: "Modelos de vídeo que se pueden usar: Wan 3.0 One (normal), Wan 3.0 Prime y MAGI-2; Wan 3.0 normal NO está descartado"
metadata:
  node_type: memory
  type: feedback
---

**11-12-2026, por Raúl:** los tres modelos de vídeo que se pueden usar son **Wan 3.0 «One» (`wan3_0`, el normal)**, **Wan 3.0 Prime (`wan3_0_prime`)** y **MAGI-2**. Wan 3.0 normal **no está descartado**: se puede usar perfectamente, y es el que hay que proponer cuando el plano no necesita la calidad de Prime o cuando hace falta `video_references` (guía de movimiento), que Prime no admite junto a `start_image`.

Costes de referencia (720p, 9:16):
- **Wan 3.0 One** — 7,5 cr / 5 s (el doble con `video_references`). Único que admite el modo References con vídeo.
- **Wan 3.0 Prime** — 13,75 cr / 5 s · 27,50 cr / 10 s · 41,25 cr / 15 s. En Prime `start_image` NO se combina con `image_references`.
- **MAGI-2** — 1080p directo, hasta 30 s, 12,5 cr / 5 s. Para cuando Wan no clava un movimiento.

**Motivo que da él (11-12):** Wan 3.0 One es **más barato** y así no despilfarra créditos. Por defecto, para pruebas y para cualquier plano que no exija la calidad de Prime, se tira de **One**; Prime solo cuando el plano lo justifique y diciéndolo antes.

**Why:** Raúl quiere que no me cierre a Prime. Wan 3.0 One cuesta casi la mitad y es el único que copia movimientos de un vídeo guía; MAGI-2 saca 1080p y clips largos.

**How to apply:** antes de lanzar, decir cuál de los tres uso y por qué, con el coste (ver [[generaciones-las-lanza-el-usuario]]). Prime para el gancho desde frame y para B-roll largo sin guía; One cuando haya vídeo guía o para pruebas baratas; MAGI-2 si Wan falla el movimiento o hace falta un clip largo a 1080p. Ver [[wan3-modo-referencias]], [[sin-frame-final]] y [[skills-mentor-workflow]].
