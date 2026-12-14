---
name: no-usar-disco-c
description: "El usuario no quiere que se guarden ni se trabajen archivos en el disco C:, todo va en D:\\DROPSHIPPING-OPC"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c50fecbc-8c2c-4fa1-867f-9cb54920a400
  modified: 2026-11-17T17:48:41.158Z
---

No guardar descargas, imágenes generadas ni archivos de trabajo en el disco C: (ni siquiera en el scratchpad temporal). Todo va dentro de D:\DROPSHIPPING-OPC, por ejemplo D:\DROPSHIPPING-OPC\GlintRun\fotos-producto\ para las fotos de la tienda GlintRun.

**Why:** el usuario lo pidió expresamente el 2026-11-17 al ver que había descargado una foto generada en el scratchpad de C:.
**How to apply:** usar siempre rutas de D: para archivos de salida o temporales. La memoria de Claude y las imágenes adjuntas que el sistema guarda solas en C: son la única excepción.
