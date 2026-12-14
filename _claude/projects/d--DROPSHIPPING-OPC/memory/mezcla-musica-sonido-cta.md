---
name: mezcla-musica-sonido-cta
description: "Audio de los vídeos: canción limpia de Drive en el mismo trozo que la ref. + sonido del vídeo muy bajo; CTA al final (≈10 s) en golpe fuerte si no hay corte"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 777001cc-1ca7-4862-9fb5-6a119875a991
  modified: 2026-12-01T17:07:03.465Z
---

01-12-2026 (LoopCradle regalo cúter), decidido por el usuario tras 3 ajustes:
- **No usar el audio del reel** si lleva voces (aquí se oían voces en español). El usuario baja la canción limpia a `G:\Mi unidad\Canciones para Videos` (el archivo más reciente). Buscar con correlación en qué segundo de la canción empieza el trozo del reel (aquí 31,911 s, corr 0,93) y usar ese mismo trozo desde el 0.
- **La música prevalece.** El sonido original del vídeo IA (cúter, plástico) va de fondo, ~13 dB por debajo de la música. Mezcla final a **-12 LUFS** (antes usaba -14 y le pareció baja).
- **CTA al final**, no a mitad del vídeo: hacia los 10 s, como en los unboxing anteriores. Si no hay corte de plano cerca, ponerlo en el golpe más fuerte de la música (librosa onset_strength), al fotograma exacto. Revisar fotograma a fotograma que gancho y CTA no se solapen.

**Why:** «al fin y al cabo la música es lo que prevalece» y «el CTA es para el final del vídeo, no tan pronto».
**How to apply:** en cada montaje de cualquier producto. La regla del mentor (cambio de texto en el corte exacto) se mantiene cuando hay un corte cerca del final. Relacionado: [[musica-entrada-como-referencia]], [[feedback-mentor-loopcradle-30-11]], [[estilo-texto-capcut]].

**08-12-2026 (DoxieBun V05):** quiere SOLO la música, sin ningún sonido del vídeo (ni cúter, ni plástico, ni perro). El audio de la ref. NO vale aunque no lleve voces, porque trae mezclados los ruidos de su propio vídeo. Pedirle SIEMPRE la canción limpia en `G:\Mi unidad\Canciones para Videos` antes de montar. Se cuadra con cromagrama + whisper (palabras) + onsets: aquí, «Let It Snow» desde el 2,712 s; «Oh» a 3,88 s en los dos. El sonido IA va a 0 (sustituye a lo de «~13 dB debajo»).
