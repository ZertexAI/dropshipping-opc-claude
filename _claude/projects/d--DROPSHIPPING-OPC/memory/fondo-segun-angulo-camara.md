---
name: fondo-segun-angulo-camara
description: "Si cambia el ángulo de cámara entre planos, el fondo tiene que ser la parte de la habitación que vería esa cámara; nunca el mismo fondo en todos los frames"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0318219a-2fbd-4d66-9106-c354b25df512
  modified: 2026-12-05T13:05:51.689Z
---

05-12-2026, vídeo DoxieBun (caja de cartón vs. cama): en el F4 v1 la cámara estaba junto al brazo del sofá, pero detrás salía el mismo árbol, la ventana y la chimenea que en F1 (frontal). Me dijo: «ten cuidado con esos ángulos de cámara y con el fondo… si hay otro ángulo de cámara, tiene que ser el fondo distinto, otra parte del salón».

**Why:** un salón real tiene cuatro paredes; si la cámara gira y detrás sale lo mismo, el vídeo se nota falso.

**How to apply:**
- Antes de los frames de un vídeo, hacer un plano de la habitación: qué hay en cada pared y desde dónde mira la cámara en cada plano. Apuntarlo en el DESGLOSE.
- Plano con la misma dirección de cámara que otro ya aprobado: mismo fondo, y se puede pasar ese frame como referencia.
- Plano con otro ángulo: describir en el prompt la parte del salón que se ve desde ahí. NO pasar el frame aprobado como referencia, porque copia su fondo (ver [[retoques-sin-regenerar]], nota del 29-11). Para mantener el sofá, pasar solo un recorte del tapizado, sin fondo.
- Revisar el fondo de cada frame contra ese plano antes de enseñarlo. Relacionado: [[frame-por-escena-de-la-ref]].

05-12, vídeo 2 DoxieBun (F1 espiar): puse el sofá en medio de una planta abierta con la cámara asomando por un marco: «aparece de una pared inexistente… ahí no va a haber una pared y un sofá en medio». Si el plano asoma desde una pared o puerta, la casa tiene que tener esa pared de verdad: sofá contra la pared y la cámara en una puerta junto al extremo del sofá. Y el producto con la MISMA orientación que en la referencia (allí, de perfil y con el respaldo contra el del sofá; nunca de frente).
