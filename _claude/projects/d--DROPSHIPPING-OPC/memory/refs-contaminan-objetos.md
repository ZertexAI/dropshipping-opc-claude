---
name: refs-contaminan-objetos
description: "Nano Banana y Wan copian objetos de TODAS las imágenes de referencia; para hebras/ovillos partir del frame validado y pasar solo ese"
metadata:
  type: feedback
---

30-11-2026 (LoopCradle unboxing crema): gasté 3 ediciones intentando arreglar la hebra del ovillo. Falló cuando pasé como «referencia de estilo» un frame que tenía la hebra mal: Nano Banana copió de ahí el ovillo, la hebra cruzando el reposabrazos y un segundo vaso. Salió bien editando SOLO el frame ya validado del V02 (`unboxing_bolsa/frames/f3_bolsillos_bandera_ovillo_v3.png`, job 2dc8964b) y describiendo los colores por texto. El usuario se enfadó: «cógelo del vídeo de referencia y deja de inventar».

**Why:** cualquier imagen que pase se usa como fuente de objetos, no solo de estilo.
**How to apply:** para un plano con objetos delicados (hebra, ovillo, vaso), partir del frame validado de ese mismo plano y pasar solo esa imagen (+ vistas del producto sin atrezo). Nunca meter imágenes con esos objetos mal colocados. Hebra buena = ovillo en la cama a la derecha, una sola hebra recta del crochet al ovillo. Ver [[ensenar-frames-antes-de-corregir]], [[revisar-objetos-fotograma]].

**01-12 (caja quemada):** una foto de habitación con sofá en primer plano hizo que Nano Banana pusiera el sofá delante y abriera el plano (v1 rechazado: «tiene que ser cara a cara, de pie, sin sofá»). Arreglo que funcionó (v2): recortar la foto del fondo para dejar solo la pared/árbol, y en el prompt bloquear el encuadre del fotograma real (de pie, cara a cara, corte en el cuello, la acción de la mano tal cual) + «NOTHING between the camera and her».

**08-12 (vídeo 5 DoxieBun):** al lanzar el vídeo añadí como referencia el recorte de 328×171 px que él me mandó para corregir el F1, aunque el F1 v4 aprobado ya mostraba el bloque. Probablemente por eso fallaron dos lanzamientos de Wan. Me dijo: «no entiendo por qué subes ese recorte si ya has creado un frame para ello». Regla: lo que el usuario manda para corregir un frame sirve SOLO para esa edición. En el vídeo van los frames aprobados, el producto, el avatar, el animal y el vídeo de referencia o la guía, nada más. Nunca se sube una imagen pequeña o duplicada.
