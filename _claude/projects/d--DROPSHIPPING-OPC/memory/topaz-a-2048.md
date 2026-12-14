---
name: topaz-a-2048
description: "Desde 04-12-2026, todo vídeo que el usuario pida pasar por Topaz va a 2048 px (o 2000 px), no a 1080p; manda sobre la skill"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e4779730-6d80-490c-aedd-beb4c9aeea63
  modified: 2026-12-03T23:14:03.045Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** la skill coincide: Topaz SOLO desde la web (Upscale → Topaz Video → 2k → Advanced settings → preset Proteus → interpolación apagada), 5 cr por clip ≤7 s, 8 cr por 15 s. El upscale_video del conector queda prohibido. Clips >10 MB: media_upload + PUT + media_confirm y abrir https://higgsfield.ai/upscale/desktop?media=video--<media_id>.

Petición del usuario (04-12-2026): «los vídeos que te pida pasar a TOPAZ me los hagas upscale a 2048 px o 2000 px». Sustituye al `1080p` que usábamos por el conector. Es posterior al 02-12, así que manda sobre workflow-videos-ia (ver [[skills-mentor-workflow]]).

**Why:** preguntó a qué resolución iba el upscale, supo que era 1080p y no 2K, y pidió cambiarlo. No dio más motivo.

**How to apply:**
- Solo los vídeos que él pida pasar por Topaz. No rehacer los ya entregados a 1080p.
- **PROHIBIDO (08-12): nunca lanzar Topaz a 2160p/4K por el conector.** Lo hice en el vídeo 5 de DoxieBun (19 cr) y me dijo «joder, no vuelvas a lanzar eso así a 4K». Como el conector no tiene 2K, Topaz lo lanza ÉL en la web (Topaz Video → Proteus → 2k): le dejo el clip crudo listo y se lo digo. No lanzar Topaz por el conector salvo que pida expresamente 1080p.
- (histórico) `upscale_video` con provider `topaz` solo admite `1080p` o `2160p`, no hay 2K ni preset (comprobado 04-12-2026; volver a mirar el esquema). Vía prevista, aún sin probar: lanzar `2160p`, `9:16` y reducir en local a 2048 con ffmpeg lanczos. Alternativa: que él lo lance en la web (Topaz Video → Proteus → 2k). ByteDance tiene 2k, pero la skill lo prohíbe.
- Sin confirmar qué lado son los 2048: interpretación mía, el lado largo, 1152x2048 (solo un 7 % más que 1080x1920). Confirmarlo con él antes del primer Topaz.
- Coste del 2160p desconocido y el conector no da presupuesto: decírselo antes ([[generaciones-las-lanza-el-usuario]]) y apuntar el real mirando el saldo antes y después. Referencia a 1080p: 6 cr por 10,4 s.
- El montaje lo bajaría a 1080: `montar_video.py` y `zoom_suave.py` de editor-videos-virales tienen `W, H = 1080, 1920`, y `textos_capa.py` / `poner_textos.py` trabajan a 1080x1920. Adaptarlos en el primer vídeo a 2048 y comprobar con ffprobe el archivo final.
