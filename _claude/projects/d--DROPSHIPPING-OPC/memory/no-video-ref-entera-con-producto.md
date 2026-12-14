---
name: no-video-ref-entera-con-producto
description: "No pasar el vídeo de referencia entero (muchos planos) como video_references a Wan 3.0: copia tamaños, producto y animal de la ref.; animar plano a plano desde frames validados"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 26407172-1cf7-4127-9d77-ebd1cf3a8bce
  modified: 2026-12-08T13:32:15.400Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** SUSTITUYE la regla del 08-12 (vídeo entero en Wan References con todos los frames + guía gris). Ahora: gancho en Wan 3.0 Prime con start_image + resto en UNA generación de Prime sin frames ni vídeo de referencia, solo fotos del producto. La guía (gris) solo si el prompt no basta para copiar un movimiento, y entonces aplican las lecciones de abajo.

05-12, vídeo 2 de DoxieBun: lancé los 12 planos en una sola generación de Wan 3.0 (15 s) con la referencia entera como Video 1 + 10 imágenes. Los cortes salieron exactos, pero el usuario lo llamó «una absoluta basura» (45 cr perdidos):
- Copió las proporciones de la cama del gato: el sofá, la solapa y el brazo salieron larguísimos y el teckel estirado como el gato.
- En un plano metió la cama de la referencia.
- Los dos perros del gancho salieron rojizos.
- «Tapar al perro» acabó doblando la solapa sobre nada.
- La cama flotaba, porque usé el F4, que él ya había marcado como flotante.

**Why:** el vídeo de referencia pesa más que las imágenes. Con 12 planos el modelo no respeta qué imagen va en cada plano.

**How to apply:**
- Para planos con NUESTRO producto: Wan 3.0 con start_image = el frame validado de cada plano, la acción de la referencia descrita segundo a segundo y sin video_references. Clips cortos de uno o dos planos, que se montan con los cortes de la referencia.
- Nunca usar como start_image un frame que él marcó con un fallo: primero se arregla el frame.
- 08-12, vídeo 6 (tienda, job 2fd9e8f3, ≈33 cr): repetí el error. Pasé la ref. a color en References con 8 imágenes y el plano 1 salió calcado de la ref. (su chica, su tienda, su texto en español, su bandera; solo cambió una cama). El F1 se ignoró: con un frame de cámara distinta a la ref., Wan sigue al vídeo. En el plano 2 no respetó el F2: la cama entraba volando, rígida como un bloque, y se le asomaba la cabeza a ella. Él pidió: si se usa la ref., en GRIS (difuminada, con texto y decorado tapados), solo para el movimiento.
- 08-12, vídeo 6 v2 (job 2d29e681): guía gris con gblur 14, texto y decorado tapados por plano y el plano 1 VOLTEADO para que la chica y la pila quedaran donde están en el F1. Resultado: el plano 1 respetó el F1 y los planos 3-5 sus frames. El plano 2 volvió a fallar (cama en el aire y su cabeza), porque la guía hace ESA acción y el F2 muestra otro momento (la cama ya colocada). Regla: el frame de cada plano tiene que coincidir con la guía en posiciones (voltear si hace falta) y en el momento de la acción; si no coincide, ese plano va con start_image.
- Matiza [[wan3-modo-referencias]] y [[skill-ahorro]]; relacionado con [[producto-apoyado]] y [[no-inventar-producto]].

- **08-12, vídeo 7 (manda sobre lo anterior):** le propuse dos clips con start_image y se enfadó: «siempre te lo digo, el vídeo entero, no por partes, subiéndole todas las referencias y el reel en gris para que copie los movimientos». Regla: SIEMPRE una sola generación de Wan References con todos los frames + producto + avatar + animal y la guía gris (texto y decorado tapados, blur fuerte, planos espejados/congelados para que coincidan con cada frame). Nunca proponer clips sueltos.
