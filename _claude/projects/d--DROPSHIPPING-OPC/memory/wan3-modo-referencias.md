---
name: wan3-modo-referencias
description: "Wan 3.0 tiene modo References (imágenes + vídeo de referencia); es el modelo preferido del usuario, no proponer otro"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a3ddb881-da89-465c-a73a-1ac26d843105
  modified: 2026-11-21T15:17:06.848Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** gancho = Wan 3.0 Prime (`wan3_0_prime`) con SOLO start_image (en Prime no se combina con image_references); resto/B-roll = Wan 3.0 Prime de una (~15 s) SIN frame y solo fotos del producto como image_references. El modo References con el reel como video_references queda para Wan 3.0 One y solo cuando el prompt no basta para copiar movimientos.

**Histórico (02-12 a 09-12):** gancho = start_image del frame validado; modo References (vídeo tal cual + producto/caja, sin frame inicial) solo para B-roll que copia movimientos. Wan sigue por defecto, salvo los casos de Kling 4.0 de la skill.

Wan 3.0 en Higgsfield tiene un apartado de References: hasta 10 imágenes y 5 vídeos de referencia. Lo único que no permite es mezclarlas con start_image. Para replicar un vídeo de referencia: el vídeo de referencia (cortado por bloques) + el frame/avatar aprobado como IMAGEN DE REFERENCIA, no como primer frame.

**Why:** el usuario me lo ha dicho varias veces y se molestó (2026-11-21) cuando dije que Wan no servía y propuse Seedance.

**How to apply:** usar siempre Wan 3.0 por defecto, también para replicar un vídeo. No cambiar de modelo sin que lo pida. Ver [[generaciones-las-lanza-el-usuario]] y [[replicar-accion-exacta-video]].

Con un vídeo de referencia de MANOS/producto, Wan actúa como una edición: conserva casi todos los píxeles y solo cambia lo que el prompt pide como sustitución explícita (2026-11-23, TwilightDrive bloque medio v1: solo cambió las mangas). Escribir el prompt como «Replace the man's hands with... / Replace the truck dashboard with...» plano a plano; para manos de mujer decir female, slender, sin reloj, y NO decir 'wrinkles'.

28-11-2026 (LoopCradle palé IKEA): me corrigió por proponer start_image y describir a las chicas solo con texto: «no quiero que lo hagas por frame inicial; pon en la configuración todas las referencias posibles, el vídeo y los avatares». Y quiere el vídeo ENTERO de una vez, no por escenas: si hace falta un frame del B-roll, se crea con Nano Banana y entra como imagen de referencia más. Receta: modo References, imágenes 1..N = un frame por plano en orden + avatares (en una hoja) + producto, vídeo de referencia en gris desenfocado, prompt por SHOT con tiempos del original. Con vídeo de referencia, el precio se duplica (13 s a 720p: 39 cr frente a ~19,5).

29-11 (LoopCradle, regalo): en el modo References las imágenes NO son el primer fotograma. Con la guía gris, el plano 1 recuperó la decoración del reel y se perdieron la bandera, la lámpara y el árbol del frame aprobado. Si el usuario aprueba un frame inicial concreto, el plano que empieza con él va con start_image (sin guía), o hay que avisarle antes de que References puede no respetarlo.
