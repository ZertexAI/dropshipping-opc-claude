---
name: cache-drive-llena-c
description: "Todo lo que copio a G:\\Mi unidad se cachea en C: (DriveFS content_cache, 8,6 GB el 13-12); el paquete portátil fue el grueso"
metadata:
  node_type: memory
  type: project
  originSessionId: 2913a45a-9c9e-4e7a-925b-c169ad68aba0
  modified: 2026-12-12T23:37:37.301Z
---

13-12-2026: el PC iba lento por C:. Lo gordo NO eran archivos de Claude sueltos (solo ~1 GB: versiones viejas de Claude, C:\Users\dylan\.claude obsoleta, scratchpads), sino la caché de Google Drive en C:\Users\dylan\AppData\Local\Google\DriveFS\<id>\content_cache (8,6 GB): cada archivo copiado a G:\Mi unidad se queda también ahí. El paquete [[paquete-portatil-drive]] ocupaba 8,2 GB porque llevaba vídeos de SofaRoll-Teckel (5,3 GB), referencias, salidas y una carpeta DROPSHIPPING-OPC anidada.

**Why:** el usuario tiene C: pequeño y lento; quiere todo en D: ([[no-usar-disco-c]]).
**How to apply:** no copiar vídeos de trabajo al paquete portátil (solo scripts/memoria/skills); a Drive solo los vídeos finales ([[entrega-google-drive]]). Nunca borrar content_cache a mano con Drive abierto: se cambia la carpeta de caché a D: desde Preferencias de Drive. Chrome OptGuideOnDeviceModel (4 GB, Gemini Nano) y caché de CapCut (1,4 GB) también están en C:, no son de Claude.
