---
name: sin-frame-final
description: "Al replicar un plano, no generar frame final/end frame; basta el frame de inicio + el vídeo de referencia como guía de movimiento"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b49dee24-b7cf-4e2a-b807-85f1b0b63c0c
  modified: 2026-11-28T11:57:52.826Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** gancho con UN solo frame inicial (start_image) en Wan 3.0 Prime; SIN frame final salvo que él lo pida. Kling 4.0 ya no se usa: si Wan hace zoom al revelar, `locked-off tripod, ABSOLUTELY NO ZOOM` en el prompt y, si sigue, frame inicial + final solo con su OK.

**Histórico (02-12 a 09-12):** gancho con frame validado como start_image; si acaba en reveal, también frame final (start + end, o Kling 4.0 1080p si Wan hace zoom). B-roll que copia movimientos: vídeo de referencia TAL CUAL, sin gris.

El 28-11-2026 (gancho «caja de la estantería» de LoopCradle) el usuario rechazó generar un frame final para Wan: «no me gusta que le pongas un start frame y un end frame porque termina mal». Yo había hecho un end frame (caja en el carro) que no se parecía al final de la referencia y gasté 6 créditos en tres intentos fallidos (caja duplicada, tercera mano, caja detrás del asiento del carro).

Lecciones del mismo gancho (28-11):
- Pasar el vídeo de referencia a Wan, aunque sea gris y desenfocado, contaminó el diseño de la caja («Yarn rory pocket», aros de la caja de la competencia). Con start_image (el frame aprobado como primer fotograma exacto) y sin vídeo, la caja salió perfecta.
- El usuario quiere que la acción final sea IDÉNTICA a la referencia: la caja entra DENTRO del cesto del carro, no apoyada en el borde. Si un plano corto (≈4 s) falla al final, NO regenerar el tramo suelto: el usuario se enfadó («deja de inventarte cosas ni de intentar hacerlo de otra manera»). Se repite la escena ENTERA con la receta que ya funcionaba y solo se cambia la frase del fallo. Me autorizó a regenerar con One (Wan 3.0) las veces que haga falta hasta que salga perfecto, sin inventar nada ni coger nada del otro vídeo.
- Una foto de referencia de manos con otra prenda debajo (ganchillo blanco) hace que Wan añada esa prenda: elegir/recortar refs sin colores que sobren, o describir la manga en el prompt.

**Why:** el end frame inventado se aleja de la acción real de la referencia (coger la caja → girar a la derecha → meterla en el carro) y cuesta créditos.
**How to apply:** para replicar un plano, usar solo el frame de inicio aprobado + el vídeo de referencia (gris y desenfocado hasta que no se lea ninguna marca) + refs de manos/producto, con prompt por tramos que describa la acción real de la referencia. Si el usuario dice «lánzalo de una», lanzar sin volver a preguntar. Ver [[replicar-accion-exacta-video]] y [[wan3-modo-referencias]].
