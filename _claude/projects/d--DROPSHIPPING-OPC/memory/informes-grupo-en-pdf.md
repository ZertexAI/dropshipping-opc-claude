---
name: informes-grupo-en-pdf
description: "Los informes que pide mandar al grupo de WhatsApp van en PDF adjunto (que lo abra cualquiera), no como enlace de artefacto"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8d6d595b-4ead-4189-9a05-3e4ac57811f6
  modified: 2026-12-04T17:09:26.479Z
---

04-12-2026: pidió mandar el content research al grupo de WhatsApp «Product Research OPC» «en un formato que pueda abrir tanto yo como cualquiera del grupo».

Se hizo así:
- Markdown → HTML → PDF con Chrome headless (`CamaPerro-CoSleeper/content-research/scripts/md2pdf.py`).
- Adjunto en WhatsApp Web: Adjuntar → Documento, con `HTMLInputElement.prototype.click` interceptado para que no salga la ventana de Windows, `file_upload` al input `accept=*` y una línea de comentario.

**Why:** un artefacto de Claude es privado y el resto del grupo no lo puede abrir.
**How to apply:** informes para el grupo o para terceros, en PDF adjunto. La regla de 3 líneas de [[skill-product-research]] sigue valiendo para los avisos diarios de producto. Comprobar el título del chat antes de enviar.
