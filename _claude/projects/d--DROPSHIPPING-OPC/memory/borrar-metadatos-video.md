---
name: borrar-metadatos-video
description: "SIEMPRE, en todo el workflow - borrar metadatos de cada vídeo final (tras Flowframes y su OK) con el script local; lo hace Claude sin que se lo pidan"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d5e419ef-9c24-4364-b733-78f741b314d1
  modified: 2026-12-05T15:41:42.035Z
---

Regla fija desde el 2026-12-05: TODO vídeo terminado (pasado por Flowframes y con su OK) se limpia de metadatos ANTES de entregarlo en «Vídeos listos», Drive o WhatsApp. Me encargo yo, sin que lo pida. Él lo hacía a mano en adarsus.com; se usa en su lugar el script local `bash D:/DROPSHIPPING-OPC/.claude/skills/editor-videos-virales/herramientas/limpiar_metadatos.sh "<vídeo>"` (etiquetas del contenedor + cabecera x264 SEI + firma Lavc del audio; comprueba por md5 que la imagen no cambia). Añadido como paso 9b en la skill workflow-videos-ia.

**Why:** quiere que los vídeos no lleven rastro de las herramientas usadas; local es más completo que la web y no sube el vídeo a un tercero.
**How to apply:** orden final = montaje → Flowframes → OK → limpiar_metadatos.sh → «Vídeos listos» + Drive ([[entrega-google-drive]], [[skills-mentor-workflow]]). Si da «Device or resource busy», el vídeo está abierto: pedir que lo cierre. Un «LAVc» suelto dentro de los datos de imagen es casualidad de bytes, no metadato.
