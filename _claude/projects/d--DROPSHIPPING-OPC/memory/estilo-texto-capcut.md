---
name: estilo-texto-capcut
description: "Letra = capas _txth de outlier_v3 (PESO_TEXTO=600, 72 px, sin BORDE_CAPA; comparar píxel a píxel antes de montar); textos/emojis exactos de la ref."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 346708a2-732b-4e2d-8a12-503692413ed5
  modified: 2026-11-18T22:06:51.882Z
---

Textos en vídeo: estilo "Sistema" de CapCut por defecto — blanca, peso medio (Inter opsz 14, w600), ~64 px, borde negro fino, emoji del tamaño de la letra. La skill traía Inter 700 a 90 px con borde gordo y al usuario no le gustó ("muy gorda y muy grande; es para teléfono"). Ya cambiado en montar_video.py y anotado en errores.md y edicion_config.md.

En réplicas, copiar texto y emoji EXACTOS de la referencia mirando el fotograma a resolución completa (me inventé 🟢 en vez de 🤢 y 🫡 en vez de 🤝), y medir tamaño/altura de cada texto.

**Why:** corrección directa del usuario el 2026-11-18 sobre la réplica de GlintRun.
**How to apply:** al poner textos en cualquier vídeo; ver [[skill-editor-videos]] y [[glintrun-concepto1-estado]].

**08-12 (DoxieBun vídeo 8):** pidió el borde negro «un poco más gordito», con una captura de un reel («Dog moms RUN don't walk to Target…😍❄️») de ejemplo → `BORDE_CAPA=0.085` en textos_capa.py (por defecto 0.045). Letra igual de fina; solo el borde más grueso. Usar 0.085 desde ahora salvo que diga otra cosa.

**13-12 (DoxieBun v8) — LA LETRA BUENA = capas `_txth` de outlier_v3 (las de v3-v7).** Hice los textos con BORDE_CAPA=0.085 y salió el contorno gordo: «no me gusta el tipo de fuente». El 12-12 ya había dicho «la letra que utilizamos nosotros, no inventes otras». Receta que reproduce `_txth` píxel a píxel: `PESO_TEXTO=600 textos_capa.py <png> '<texto>|0.5|0.15|72|c'` SIN BORDE_CAPA. Antes de montar, comparar con `SofaRoll-Teckel\Para validar\outlier_v3_duro_nyc (2026-12-11)\_txth\t4.png` (CTA): getbbox de la diferencia = None.
