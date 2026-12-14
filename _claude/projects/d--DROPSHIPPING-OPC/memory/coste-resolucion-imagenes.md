---
name: coste-resolucion-imagenes
description: "En Higgsfield, Nano Banana Pro cuesta lo mismo a 1k que a 2k (2 créditos); bajar la resolución de los frames no ahorra"
metadata:
  node_type: memory
  type: reference
  originSessionId: 401ec8d6-92e2-404d-9882-4f84723cd411
  modified: 2026-11-27T15:53:11.107Z
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** TODAS las imágenes con Nano Banana 3 (`nano_banana_3`), 9:16, 2k (nunca 4K), thinking high: 0,75 cr (comprobado con estimate_image_cost el 09-12). Ya no se itera en GPT Image 2.6 ni se pasa a limpio en NB 2.1: un solo modelo, un solo paso.

**Histórico (02-12 a 09-12):** frames finales = Nano Banana 2.1, 2k, thinking high (~2 cr); iterar sin validar = GPT Image 2.6 low 1k (~0,75). Un modelo por concepto; Nano Banana Pro ya no por defecto.

Comprobado el 2026-11-27 con estimate_image_cost: **nano_banana_pro** cuesta 2 créditos tanto a 1k como a 2k (9:16), y no tiene opción de 720p (las opciones son 1k, 2k y 4k). **gpt_image_2_6** a 1:1 cuesta 0,75 créditos y escribe bien los textos (cajas, logos).

El usuario preguntó si hacer los frames a 720p para gastar menos. La respuesta: no ahorra nada, así que los frames se siguen haciendo a 2k como dice la skill del mentor ([[skills-mentor-workflow]]). Un frame más nítido además ayuda a Wan aunque el vídeo salga a 720p.

**How to apply:** si vuelve a salir el tema, volver a comprobar el precio con estimate_image_cost (puede cambiar) antes de responder.

**Modelos de imagen preferidos (29-11-2026):** el usuario quiere Nano Banana Pro o Nano Banana 2.1 (`nano_banana_2_1`, 2k, thinking high) para frames, y GPT Image 2.6 Sunburst (`gpt_image_2_6`, quality high) para textos de cajas. Decirle siempre qué modelo uso en cada frame.

**02-12-2026 (recordatorio del usuario, LoopCradle gancho 2):** un frame NUEVO sin validar se lanza SIEMPRE primero en GPT Image 2.6 low 1k (0,75 cr), se itera ahí con él y solo cuando aprueba la composición se pasa a Nano Banana 2.1 2k. Lancé dos en Nano Banana (4 cr) y la edición «más cerca» salió idéntica.
**Why:** «me has hecho gastar más créditos de más por no haberlo hecho como él».
**How to apply:** primer intento y cambios de encuadre = GPT low. Para acercar la cámara, primero recorte local (0 cr): editar con Nano Banana no cambió el encuadre.

**08-12-2026 (vídeo 7 DoxieBun), lo reafirma:** «lanza los frames como es la skill con GPT 2.6 para que gaste menos; una vez verificados, lo cambiamos a Nano Banana». Lancé el F1 directamente en NB 2.1 porque una nota de casa-americana-real-no-postal lo decía (ya corregida). Regla: TODO frame nuevo o cambio → gpt_image_2_6 low 1k; NB 2.1 2k solo para pasar a limpio lo que él ya aprobó.
