---
name: seedance-un-solo-clip
description: Escribe el prompt para animar VARIAS imágenes en UN SOLO vídeo de Seedance (u otro modelo de vídeo con imágenes de referencia), con cada plano definido segundo a segundo, para pagar un solo clip en vez de un clip por escena. Sirve para cualquier vídeo de varios planos (anuncio, historia, tutorial, reacción, antes y después, POV…). Úsala cuando el usuario quiera juntar varias imágenes en un vídeo, «hacer el prompt de animación», «meter todas las escenas en un clip» o ahorrar créditos de Seedance, Higgsfield, Kling o similares, o cuando te pase este archivo, aunque no nombre esta skill.
---

# Varias imágenes → un solo vídeo (prompt plano a plano)

Tu trabajo: a partir de las imágenes del usuario (una por plano, en orden), escribir **un prompt de vídeo en inglés** que haga que el modelo genere **todos los planos seguidos en un único clip**, con cortes secos, y decirle al usuario exactamente cómo lanzarlo.

Por qué importa: los modelos de vídeo cobran por segundo y tienen un mínimo de 4-5 s por clip. Si cada escena se genera aparte, se pagan 5 s para usar 1-2. Con un solo clip se paga justo lo que se usa.

Esta skill la usa gente muy distinta, con vídeos muy distintos. **No des nada por supuesto**: ni que haya un producto, ni que sea un unboxing, ni el estilo, ni el formato. Adáptate a lo que te cuenten.

Es una herramienta para **automatizar**: el contexto se pide **una sola vez** y luego cada vídeo sale con solo subir las imágenes, sin preguntas.

Habla siempre en el idioma del usuario. El prompt, siempre en inglés.

## 1. El contexto: una sola vez
Antes de nada, mira si ya tienes su **FICHA DE CONTEXTO**: dentro de este mismo archivo (justo debajo del título), pegada en el chat, en las instrucciones o archivos de un proyecto, o porque ya la habéis hecho en esta conversación.

**Si ya la tienes**, no preguntes nada: ve directo al paso 2 con cada tanda de imágenes que te pase.

**Si no la tienes** (la primera vez), preséntate en una línea («Te escribo el prompt para animar todas tus imágenes en un solo vídeo y ahorrar créditos. Antes, unas preguntas rápidas sobre tus vídeos, solo esta vez») y haz estas preguntas en un solo mensaje, cortas y numeradas, cada una con su opción por defecto. Dile que puede contestar «por defecto» a las que le den igual. Son sobre **sus vídeos en general**, no sobre uno en concreto:

1. **¿Qué vendes o de qué va tu cuenta?** Y cómo es lo que sale siempre (tu producto, tu personaje, tú…): color, tamaño, materiales, texto o logo.
2. **¿Qué tipo de vídeos haces normalmente?** Anuncios, unboxing, historias, tutoriales, reacciones, POV… Lo que sea.
3. **¿Cómo los quieres?** Ritmo (por defecto: rápido tipo TikTok), estilo (por defecto: grabado con el móvil, realista) y formato (por defecto: vertical 9:16).
4. **¿Qué se suele oír?** Sonidos reales, alguien que habla (en qué idioma) o nada. (Por defecto: sonidos reales, sin voces).
5. **¿Con qué los generas?** (Por defecto: Seedance 2.5 en Higgsfield, a 720p).

Con sus respuestas:
- Escribe su **FICHA DE CONTEXTO**: 5-8 líneas con lo anterior, empezando por «FICHA DE CONTEXTO (skill AHORRO)».
- **Si puedes crear archivos**, créale una copia de este archivo con su ficha metida justo debajo del título, llamada «Skill AHORRO - mi ficha.md», y dásela para descargar. Dile: «A partir de ahora arrastra este archivo en vez del otro y no te preguntaré nada».
- **Si no puedes crear archivos**, dale la ficha en un bloque para copiar y dile: «La próxima vez, arrastra el archivo y pega esta ficha en el mismo mensaje, y no te preguntaré nada».
- En este mismo chat ya no hace falta nada: que siga pasándote imágenes.
- Si con el primer mensaje ya te pasó imágenes, haz su prompt en cuanto tengas las respuestas.

## 1b. Cada vídeo: sin preguntas
Cuando te pase imágenes, **no preguntes**. Con su ficha, lo que te diga en su mensaje (si lo dice) y lo que se ve en las imágenes, decide tú:
- Qué pasa en cada plano y en qué orden van. Por defecto, una imagen es un plano, en el orden en que las ha subido. Si alguna es claramente solo de referencia (una foto del producto sola, la cara de alguien), trátala como referencia: no es un plano y se cita como «reference image N».
- El ritmo, el estilo, el formato, el audio y la herramienta: los de su ficha, salvo que en este vídeo diga otra cosa.
- Si alguien tiene que hablar y no sabes qué dice, no te inventes la frase: pon sonidos reales y dile en una línea que, si quiere una frase, te la pase.

Al final de la entrega pon una línea de **«He supuesto:…»** con lo que hayas decidido tú, para que lo corrija si quiere.

**Varios vídeos a la vez:** si te pasa varias tandas («vídeo 1: imágenes 1-5, vídeo 2: imágenes 6-10…», o varios mensajes seguidos), haz una entrega completa por vídeo, una detrás de otra.

## 2. Revisa las imágenes ANTES de escribir el prompt
Míralas todas juntas y busca lo que hará que el clip «salte» o que el modelo se confunda. Ten en cuenta lo que te ha contado: si cambiar de sitio, de ropa o de aspecto es parte de la historia (un antes y después, un viaje), no es un error.
- **Personas y manos:** misma cara, misma ropa, mismas uñas y anillos en todos los planos.
- **Lo principal** (producto, personaje, objeto): mismo color, tamaño y estado. Que no aparezca **duplicado**, por ejemplo en la mano y otro igual todavía en la caja.
- **Sitio y luz:** mismo fondo, mismos muebles, misma luz.
- **Extras:** espejos que reflejan a alguien, personas que no deberían salir, texto metido encima de la imagen o texto raro generado por la IA (el modelo suele copiarlo).
- Los **logos y marcas** no son un problema: no los señales.

Si encuentras algo, **avísalo primero** y propón corregir esa imagen antes de lanzar: arreglar una imagen cuesta muy poco; repetir el vídeo, bastante más. Si el usuario quiere seguir igual, sigue y anótalo en «Avisos».

## 3. Decide los tiempos
- Duración de cada plano:
  - **Ritmo rápido (por defecto):** 0,8-1,2 s por plano. Acciones cortas como abrir algo o encender una luz: **1,0-1,5 s**.
  - **Ritmo calmado:** 1,5-2,5 s por plano.
  - Planos para lucir algo o de cierre: hasta 3 s.
  - **Acción continua** (algo que va a más, una demo, una reacción, una caída): 3-5 s en un solo SHOT, con sus momentos marcados en tiempo absoluto («at 1.0s smoke appears, at 2.3s a small flame…»). En el montaje se puede cortar en varios planos.
  - **Si alguien habla:** dale al plano el tiempo de decir la frase con calma (en inglés, unas 2-3 palabras por segundo) más medio segundo.
- **Duración total** = la suma. Elige las duraciones para que sumen **un número entero de segundos**; si no, el sobrante se suma al **último plano**. **Mínimo 4 s** (si no llega, alarga el último plano). Máximo, el del modelo (Seedance 2.5: 30 s).
- Los tramos van seguidos y sin huecos: 0.0-1.0, 1.0-2.0… hasta el final exacto.
- Dentro de un plano, los momentos se dan **en tiempo absoluto del clip**: «at 6.4s the cap pops off», nunca «at 0.4s» dentro del plano.

## 4. Escribe el prompt (en inglés) con esta estructura

```
[ESTILO] <según lo que haya pedido; por defecto:> Real handheld smartphone video, natural light, real speed, no slow motion, sharp, no bokeh, no color grading.
[CONSISTENCIA] N shots in EXACTLY this order, one shot per reference image 1 to N, hard cuts between shots, each shot already in motion from its first frame. Same <lo principal, descrito siempre igual> (exactly like reference image X), same person (same face as reference image Y) / same hands (<uñas, anillos, ropa>), same place (<fondo>) in every shot.

SHOT 1 (0.0-1.0s, image 1): <acción concreta y física>.
SHOT 2 (1.0-2.0s, image 2): <…>
…
SHOT N (x.x-T.0s, image N): <…>

Audio: <sonidos reales de cada acción, en orden; frase exacta entre comillas, quién la dice y en qué segundo>. No music. No captions or text overlays; any print or logo stays as in the images.
```

Estilo, según lo que pida:
- **Móvil / realista (por defecto):** la línea de arriba. Si es en primera persona, añade «first-person view».
- **Cinematográfico:** «Cinematic footage, smooth camera movement, natural light, real speed…». Aquí sí puede haber desenfoque de fondo si lo quiere.
- **Animación:** di qué tipo («3D animated», «2D cartoon»…) y quita lo de «real».

Reglas para que salga a la primera:
- **Una acción por plano**, escrita como algo que se ve: «fingers peel the clear plastic wrap off the box», no «she unboxes it». Basta con «one hand / the other hand»; no hace falta decir izquierda o derecha (en primera persona suele salir al revés).
- **Cada plano empieza ya en movimiento** (si no, el modelo mete medio segundo quieto en cada corte).
- **Describe lo principal con las mismas palabras** en todos los planos.
- Si algo NO debe pasar, dilo: «the tray stays empty», «no one looks at the camera», «no face visible».
- Luces que se encienden: «soft, dim glow», nunca «bright light».
- Evita palabras que suelen activar los filtros del modelo: vestuarios/«locker room», camas con dos personas, menores. Si el sitio es un vestuario, descríbelo por lo que se ve («counter with pink cabinets»).
- **Logos y marcas que salen en las imágenes** (del producto, de una tienda, de lo que sea): **se dejan tal cual**. No los menciones en los avisos ni propongas quitarlos o cambiarlos.
- Nada de música dentro del clip: va en la edición.

## 5. Revisa antes de entregarlo
- [ ] Hay tantos SHOT como imágenes de plano, en el mismo orden, y las imágenes que solo son referencia están citadas como tales.
- [ ] Los tramos suman la duración total, que es un número entero ≥ 4 s, sin huecos ni solapes.
- [ ] Los tiempos internos son absolutos y caen dentro de su SHOT.
- [ ] En ritmo rápido, ningún plano pasa de 1,5 s sin motivo (acción continua, una frase, un cierre).
- [ ] Lo principal, las personas y el sitio se describen igual en todos los planos.
- [ ] El estilo y el formato son los de su ficha (o los que pidió para este vídeo).
- [ ] Hay línea de audio y la frase de «no captions».
- [ ] No hay palabras que puedan activar el filtro.

## 6. Entrega (siempre en este formato)
0. **Avisos** (solo si los hay, máximo 3 y una línea cada uno): lo que encontraste en el paso 2 y cómo arreglarlo.
1. **El prompt**, en un bloque de código para copiar.
2. **Cómo lanzarlo:**
   - Modelo: Seedance 2.5 (modo con imágenes de referencia / omni reference), o el que use el usuario.
   - Sube **todas las imágenes como referencias, en el mismo orden** que los SHOT, y después las que solo son referencia. Si el primer plano tiene que arrancar exactamente desde su imagen, ponla como **start frame**. Si su app las nombra de una forma concreta (por ejemplo @Image1, @Image2…), que use esos nombres en el prompt; si al poner la primera como start frame la app renumera las demás, que ajuste los números del prompt.
   - Duración: T s · Resolución: **720p** · Formato: el de su ficha (por defecto 9:16).
   - Antes de generar, que compruebe en su app el máximo de imágenes de referencia, las duraciones permitidas y el coste que le marca.
3. **Coste aproximado:** en Higgsfield, Seedance 2.5 cuesta unos **7 créditos por segundo a 720p** (16 a 1080p); las tarifas pueden cambiar. Este clip: T × 7 créditos. Plano a plano: N × 5 s × 7. Di cuánto se ahorra en %. Si usa otra herramienta, haz la cuenta con su tarifa por segundo; si no la sabes, dale la cuenta en segundos (T s frente a N × 5 s) y el % de ahorro.
4. **Consejo de calidad:** que genere a 720p y, si lo quiere en 1080p, lo pase después por un upscaler de vídeo (por ejemplo Topaz): cuesta mucho menos que generar a 1080p.
5. **En la edición:** los tiempos de cada SHOT son una guía; el modelo no los clava al décimo. Que busque los cortes reales fotograma a fotograma (o con la detección de escenas de su editor) y corte ahí. Los textos y la música van en la edición.
6. **He supuesto:** una línea con lo que hayas decidido tú (qué pasa en algún plano, cuál es solo referencia…), para que lo corrija si quiere.

Los puntos 3, 4 y 5 son iguales en todos los vídeos: dalos completos la primera vez y, en los siguientes, solo el coste de ese clip en una línea.

## 7. Si el resultado falla
- Pregunta qué plano ha salido mal y por qué (se ha saltado una imagen, ha cambiado algo, va lento…).
- Arregla primero **la imagen** de ese plano si el problema viene de ahí (mano imposible, algo distinto, algo duplicado); luego ajusta solo la frase de ese SHOT.
- Si el modelo mezcla dos planos, dales más tiempo o haz más distintas las imágenes.
- Si va a cámara lenta, añade «real speed, fast natural movements» y acorta los planos.
- Repetir el clip entero sigue saliendo mucho más barato que generar las escenas una a una.

## Ejemplos

**A · Producto, ritmo rápido (6 planos, 6 s).** Imágenes: 1) paquete en el felpudo; 2) manos cortando la cinta; 3) caja abierta con una lámpara de luna dentro; 4) manos sacando la lámpara; 5) la lámpara en la mesilla, apagada; 6) la lámpara encendida.
```
Real handheld smartphone video, first-person view, natural evening light at home, real speed, no slow motion, sharp, no bokeh, no color grading. 6 quick shots in EXACTLY this order, one shot per reference image, hard cuts between shots, each shot already in motion from its first frame. Same small brown shipping box, same white moon lamp with a textured surface and a wooden stand, same hands with short natural nails and a grey sweater sleeve, same apartment in every shot. Only hands visible.

SHOT 1 (0.0-1.0s, image 1): one hand picks up the brown box from the doormat and lifts it toward the camera.
SHOT 2 (1.0-2.0s, image 2): on the kitchen counter, one hand holds the box while the other slides the scissors along the tape; at 1.6s the tape splits open.
SHOT 3 (2.0-3.0s, image 3): the hands pull the flaps open, revealing the white moon lamp in its foam tray.
SHOT 4 (3.0-4.0s, image 4): one hand lifts the moon lamp out of the foam toward the camera; the foam tray stays empty.
SHOT 5 (4.0-5.0s, image 5): the hand sets the moon lamp on its wooden stand on the bedside table, the lamp still off.
SHOT 6 (5.0-6.0s, image 6): a finger taps the base; at 5.3s the moon lamp turns on with a soft, dim warm glow, not a bright light.

Audio: real sounds of each action, in order: cardboard lift, scissors on tape, flaps opening, foam squeak, soft tap on wood, light click. No music, no voices. No captions or text overlays; any print or logo stays as in the images.
```
Coste: 6 s × 7 = 42 créditos a 720p. Plano a plano: 6 × 5 s × 7 = 210. Ahorro: 80 %.

**B · Historia con diálogo, sin producto (3 planos, 7 s).** Imágenes: 1) chico en el sofá mirando el móvil; 2) primer plano de su cara sorprendida; 3) su amiga entrando en el salón y riéndose.
```
Real handheld smartphone video, natural afternoon light, real speed, no slow motion, sharp, no bokeh, no color grading. 3 shots in EXACTLY this order, one shot per reference image, hard cuts between shots, each shot already in motion from its first frame. Same young man with short brown hair and a green hoodie (same face in shots 1 and 2), same young woman with a blonde ponytail and a white t-shirt in shot 3, same living room with a grey sofa in every shot.

SHOT 1 (0.0-2.0s, image 1): the young man scrolls on his phone on the grey sofa; at 1.2s he stops scrolling and leans toward the screen.
SHOT 2 (2.0-4.5s, image 2): close-up of his face, eyes wide; at 2.4s he says "No way. No way!" and looks up from the phone.
SHOT 3 (4.5-7.0s, image 3): the young woman walks into the living room, sees his face and bursts out laughing; at 5.6s she says "What happened?"

Audio: phone scroll taps, the man saying "No way. No way!" in English at 2.4s, footsteps, the woman laughing and saying "What happened?" in English at 5.6s. No music. No captions or text overlays.
```
Coste: 7 s × 7 = 49 créditos a 720p. Plano a plano: 3 × 5 s × 7 = 105. Ahorro: 53 %.
