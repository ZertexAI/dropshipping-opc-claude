---
name: replicar-accion-exacta-video
description: "Al animar frames de un vídeo de referencia, replicar la acción exacta del original (analizada fotograma a fotograma) y usar la duración mínima"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 816ebccc-9e43-4b58-8a52-781b5c5b4612
  modified: 2026-11-17T22:32:54.465Z
---

**VIGENTE desde 02-12-2026 (manda la skill workflow-videos-ia de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** la prueba va a 720p, con audio y duración del plano 4-16 s (no 480p → 1080p, no sin audio). Sigue valiendo analizar la acción real.

Al pasar frames a vídeo (WAN 3.0 en Higgsfield), la acción de cada clip debe ser EXACTAMENTE la del plano original, verificada a 12 fps antes de escribir el prompt. No inventar ni suavizar la acción (p. ej. en GlintRun plano 1 el chico SE LEVANTA del banco; yo puse "se inclina" y el usuario se quejó de 3 s malgastados).

**Why:** el usuario replica conceptos virales al detalle y cada clip cuesta créditos; un movimiento inventado es un clip tirado.

**How to apply:** antes de cada clip, extraer el plano original a 12 fps y describir la acción real; duración mínima del modelo (2 s en WAN 3.0) si el plano dura <1 s; prueba a 480p antes de 1080p; sin audio. Ver también [[no-usar-disco-c]].
