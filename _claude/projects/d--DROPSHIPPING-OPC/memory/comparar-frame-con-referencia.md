---
name: comparar-frame-con-referencia
description: "Antes de enseñar un frame, ponerlo al lado del fotograma de la referencia y comparar encuadre, distancia y tamaño del producto; no darlo por bueno si no se parece"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0318219a-2fbd-4d66-9106-c354b25df512
  modified: 2026-12-05T13:25:16.839Z
---

05-12-2026, DoxieBun F3 v2: di el frame por bueno («ella detrás del sofá, como en la referencia») cuando en realidad salía el sofá entero en plano abierto y la cama pequeña, ya apoyada en el asiento. En la referencia la cámara está pegada a un extremo del sofá y ella sostiene la cama en el aire, tan ancha como el asiento. Me dijo: «deja de inventar… el producto no puede ser tan pequeño… créame el frame de referencia bien como en el vídeo».

**Why:** si el frame no copia el encuadre y la escala de la referencia, el vídeo no se va a parecer y se pierden créditos animándolo.

**How to apply:**
- Antes de enseñar cualquier frame, hacer una comparación lado a lado con el fotograma de la referencia (PIL) y mirar: distancia de cámara, qué parte del sofá o del sitio se ve, tamaño del producto respecto al mueble y a la persona, y la acción (en el aire o apoyado).
- No escribir «como en la referencia» si no lo he comprobado así. Si algo no coincide, decirlo como fallo, no como pega menor.
- SIEMPRE (pedido el 05-12: «teniendo en cuenta siempre la referencia, súbela a Higgsfield para que no invente»): cada frame lleva como Image 1 el primer fotograma de su plano en la referencia, sacado con ffmpeg y sin el texto (cv2.inpaint), subido a Higgsfield. Nunca un frame sin su fotograma de referencia.
- Para recrear un fotograma de la referencia, NO pasar un frame nuestro con otro encuadre (arrastra su plano abierto); pasar el fotograma de la referencia como Image 1 y pedir la misma escala del producto. Ver [[fondo-segun-angulo-camara]] y [[frame-por-escena-de-la-ref]].
- El pelo de la manta en F4 v2 tampoco le convence (no se parece al del mockup); lo deja pasar de momento. En los finales con Nano Banana, pedir el pelo igual que el mockup ([[doxiebun-sofaroll-teckel]]).
- 05-12, F7: el producto salió estrecho y le dije «igual que el mockup» sin medirlo. Antes de enseñar, comparar también el producto con FINAL_v6 (ancho respecto al largo, tamaño respecto al perro). La vista enrollada (`6_enrollada_de_v5.png`) es de la v5 y empuja a un producto estrecho: no usarla sola como referencia.

**Añadido 08-12 (vídeo 8, piernas):** la anatomía (piernas cruzadas, pies, manos) se compara pieza a pieza con un RECORTE de la ref.: qué pie es cuál, por dónde pasa cada espinilla, cuántas piernas hay. Si no cuadra, se sube ese recorte como referencia «solo para las piernas» en vez de describirlo de memoria. Él: «deja de inventar».

**09-12, vídeo 9 (split test):** para rehacer un plano que ya se aprobó en un vídeo anterior, usar ESE frame aprobado como referencia (con su decorado tapado en gris) en vez de volver a partir del fotograma del vídeo: el F3 sacado de cero salió con sofá sin respaldo y solapa inventada detrás de la cama.

**09-12, vídeo 9 F3:** le enseñé un frame con las piernas de ella metidas DENTRO del sofá (entre respaldo y brazo) sin verlo: «se ve horrible… deja de inventar». Antes de enseñar un frame con persona y mueble, revisar a tamaño completo dónde acaba cada parte del cuerpo (piernas, caderas, brazos) y si atraviesa el mueble. Lo que funcionó: EDITAR el frame aprobado antiguo (sin tapar) cambiando solo color del sofá, persona y fondo; se conserva la geometría.
