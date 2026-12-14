---
name: revisar-objetos-fotograma
description: "Antes de dar ✅ a un plano, seguir cada objeto fotograma a fotograma (entra, sigue, color); y no pasar refs de producto con objetos extra"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 51be9622-b6b8-4512-aee0-96369ad381d0
  modified: 2026-11-29T15:57:40.392Z
---

El 29-11-2026 (LoopCradle, torre de almohadas v2) di por bueno el plano de los bolsillos y el usuario se enfadó: «no tiene sentido que hayas dado ok cuando literalmente se lo ha inventado». A 12 fps el vaso entraba en el bolsillo de delante, se hundía, desaparecía y reaparecía detrás, y el ovillo verde se volvía blanco con un ganchillo de madera.

**Why:** miré la hoja a 4 fps y el estado final, no el recorrido de cada objeto. El usuario mira el vídeo entero y detecta cualquier teletransporte o cambio.

**How to apply:** en cada plano con objetos, hoja a 12 fps del plano entero y comprobar, objeto a objeto: dónde entra, que sigue ahí en todos los fotogramas siguientes, que no cambia de color ni de forma y que no aparece nada nuevo. Escribir el veredicto por objeto. No pasar como referencia fotos de producto que lleven objetos de atrezo (p. ej. `mockups/verde_angulos/6_bolsillo.png` lleva ovillo crema, ganchillo y gafas: Wan los copia). Ver [[no-inventar-producto]], [[replicar-accion-exacta-video]].

Repetido el mismo día con un GESTO (torre v8): di por hecho que «se toca la espalda» mirando recortes pequeños, y solo se llevaba la mano a la cadera. Se quejó: «deja de inventar y hacerme perder créditos». Regla: un gesto o una acción solo se da por cumplido si se ve sin ninguna duda a tamaño completo; si hay duda, decir «no está claro» y enseñarle el fotograma. Tras varios intentos fallidos de la misma escena, parar y preguntar antes de gastar más.
