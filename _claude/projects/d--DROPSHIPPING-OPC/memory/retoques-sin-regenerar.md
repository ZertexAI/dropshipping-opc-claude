---
name: retoques-sin-regenerar
description: "Para quitar algo de una imagen aprobada, darle al usuario un prompt de edición para Nano Banana Pro en Higgsfield; no recortar ni rellenar yo en local"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 18dd2fc9-4e19-48b8-a763-84e80d59ed5c
  modified: 2026-11-21T16:04:07.484Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** la edición de una imagen aprobada se hace con Nano Banana 3 («Same photo as Image 1, identical in everything… The ONLY change: …»).

**Histórico (02-12 a 09-12):** la edición se hace con Nano Banana 2.1 («Same photo as Image 1… The ONLY change: …»).

El 2026-11-21, en HaulVisor E1 (vídeo 2), el usuario aprobó la imagen pero quería quitar la emisora del techo.
- Edición con gpt_image_2_5: generó otra persona.
- Recorte local con ffmpeg: rechazado porque se cierra el plano.
- Relleno local con OpenCV: rechazado («queda horrible»). El usuario se enfadó: «deja de inventar, haz lo que te pido».
- Funcionó: Nano Banana Pro en Higgsfield, subiendo solo la imagen aprobada, con un prompt de «edita esta imagen exacta, todo idéntico, quita solo X y reemplázalo por Y».

**Why:** quiere el resultado de calidad de la IA, sin perder el avatar, y que yo haga exactamente lo que pide.
**How to apply:** cuando pida un retoque, darle directamente ese prompt para Nano Banana Pro. No hacer retoques locales por mi cuenta ni probar alternativas que no ha pedido. Ver [[generaciones-las-lanza-el-usuario]].

**29-11 (vídeo regalo):** para sacar un ángulo distinto con Nano Banana NO pases como referencia un frame nuestro ya hecho: copia su encuadre aunque digas «camera only from Image 1». Pasa solo el fotograma real + avatar + vistas del producto y describe la habitación con texto.
