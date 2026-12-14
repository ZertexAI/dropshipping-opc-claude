---
name: no-esperar-generaciones-largas
description: "Si una generación (sobre todo vídeo) tarda, no quedarse esperando con jobs_wait en bucle; avisar del job id y parar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 26407172-1cf7-4127-9d77-ebd1cf3a8bce
  modified: 2026-12-05T16:22:00.231Z
---

Cuando lance una generación que tarda (vídeos de Wan, Topaz…), NO encadenar jobs_wait esperando a que termine. Se lanza, se apunta el job id en _jobs.md, se le dice que está en marcha y se para el turno. Cuando el usuario avise (o pregunte), se descarga y se revisa. (Lo repitió el 05-12 con el vídeo completo de DoxieBun.)

**Why:** le bloquea la conversación y ya lo había pedido antes.

**How to apply:** con imágenes basta 1-2 esperas cortas; con vídeo, ninguna espera en bucle. Ver [[generaciones-las-lanza-el-usuario]].
