---
name: frames-solo-donde-hacen-falta
description: "No hace falta un frame por plano: si salón, sofá, avatar, perro y producto ya están en frames validados, un cambio de cámara se describe en el prompt del vídeo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 26407172-1cf7-4127-9d77-ebd1cf3a8bce
  modified: 2026-12-05T16:13:29.707Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** llevado al extremo por la skill: solo hay UN frame por vídeo, el del gancho. Nada de frames de escena, de plano intermedio ni de B-roll (imponen su ángulo). La regla del 09-12 de abajo sigue valiendo para ese frame: escenario con lo que hay al empezar, lo que entra durante la acción va en el prompt.

Una vez validados los frames que fijan el salón, el sofá, el avatar, el animal y el producto, los planos intermedios (un cambio de cámara o una acción nueva con lo mismo, como arropar al perro con la solapa) NO necesitan su propio frame. Se describen en el prompt del vídeo, que ya lleva esos frames como referencias. (Dicho por el usuario el 05-12, en el plano 6 del vídeo 2 de DoxieBun.)

**Why:** cada frame cuesta créditos y tiempo, y el vídeo ya tiene suficiente contexto con los frames validados.

**How to apply:** antes de hacer el frame de un plano, preguntarse qué aporta de nuevo: un animal nuevo, un sitio nuevo, un detalle del producto que el modelo no conoce. Si no aporta nada, proponer al usuario saltarlo y meterlo en el prompt del vídeo. Si de verdad hace falta frame de un plano dentro del mismo salón, se EDITA un frame ya validado de ese salón («Same photo as Image 1… ONLY change…»). No se genera desde cero con el fotograma de la referencia + el mockup: el 05-12 eso dio el F6 con otro sofá, la cama de lado y el producto rígido de juguete. Matiza [[frame-por-escena-de-la-ref]]; ver también [[ensenar-frames-antes-de-corregir]].

05-12, vídeo 3 DoxieBun (unboxing POV): propuse un frame final de la caja abierta con el producto dentro y me dijo que no hace falta. El prompt del vídeo explica el gesto de abrir la caja como en la referencia, y que dentro aparece NUESTRO producto, que va subido como referencia. Unboxing = Wan 3.0 References con el frame de la caja cerrada + mockup + tramo de la ref. como guía, sin frame de la caja abierta.

**09-12, vídeo 9 (F4):** hice el frame con el teckel ya subido a la cama y se enfadó: «si ya sabes que aparece saltando… con que se vea el producto colocado en el sofá, en el prompt le dices que el perro aparece saltando». Regla: si el animal o la persona ENTRA en el plano durante la acción, el frame es el escenario vacío (producto colocado) y la entrada va en el prompt; no meter en el frame lo que pasa después.
