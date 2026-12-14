---
name: skill-ahorro
description: Skill AHORRO. Escribe el prompt para animar VARIAS imágenes en UN SOLO vídeo de Wan 3.0 o Seedance 2.5 en Higgsfield (u otro modelo con imágenes de referencia), con cada plano definido segundo a segundo, para pagar un solo clip en vez de un clip por escena. Sirve para cualquier vídeo de varios planos (anuncio, réplica de vídeo viral, unboxing, historia, tutorial, antes y después, POV…). Úsala cuando el usuario quiera juntar varias imágenes o escenas en un vídeo, «hacer el prompt de animación», «meter todas las escenas en un clip», «un solo vídeo», «skill ahorro» o ahorrar créditos de Higgsfield, Wan, Seedance, Kling o similares, aunque no nombre esta skill.
---

# Skill AHORRO · varias imágenes → un solo vídeo (prompt plano a plano)

> Origen: skill «Skill AHORRO» (recomendada en la formación). Original sin tocar en `references/original_Skill_AHORRO.md`.
> Esta versión está adaptada al proyecto DROPSHIPPING-OPC: lleva la ficha ya rellenada, Wan 3.0 como modelo por defecto y los precios comprobados en Higgsfield el 2026-11-25.

FICHA DE CONTEXTO (skill AHORRO)
- Cuenta: dropshipping con vídeos hechos con IA para Meta/TikTok, mercado EE. UU. Marcas propias: **TwilightDrive** (parasol de doble lente con clip, amarilla de noche y ahumada de día, 32×12 cm; nicho camioneros: cabina, carretera, faros, sol bajo) y **GlintRun** (clips LED de talón, clip negro en herradura con botón rojo y tira de luz SOLO en el clip del talón; caja negra con lateral rojo y «GlintRun» en blanco; 24,99 $). Habrá más productos: si el vídeo es de otro, sale de las imágenes y de su mensaje.
- Tipo de vídeos: réplicas transformadas de vídeos virales («Comment X for the link»), formato de producto de 5 bloques (gancho → producto/VS → pago en el drop → showcase → CTA) y conceptos que rotan (contraste, regalo, urgencia, instalación…).
- Estilo: grabado con el móvil, realista (UGC), ritmo rápido tipo TikTok, vertical 9:16. Los planos de mano van con la cámara en movimiento, nunca estáticos.
- Audio: por defecto **sin audio** (`generate_audio` desactivado): la música y los cortes en beat van en la edición. Sonidos reales solo si los pide para un plano concreto. Si alguien habla, en inglés.
- Herramienta: **Wan 3.0 en Higgsfield, modo References** (por defecto). Seedance 2.5 (omni reference) solo si el usuario lo pide. Prueba a 480p y, con su OK, 1080p.

Tu trabajo: a partir de las imágenes del usuario (una por plano, en orden), escribir **un prompt de vídeo en inglés** que haga que el modelo genere **todos los planos seguidos en un único clip**, con cortes secos, y decirle al usuario exactamente cómo lanzarlo.

Por qué importa: los modelos cobran por segundo y tienen una duración mínima por clip (Seedance 2.5: 4 s; Wan 3.0: 2 s). Si cada escena se genera aparte, se paga el mínimo para usar 1 s. Con un solo clip se paga justo lo que se usa, y además el clip sale coherente (misma luz, misma persona, mismo producto).

Habla siempre en español con el usuario. El prompt, siempre en inglés.

## 0. Reglas de este proyecto (mandan sobre el resto de la skill)
- **Esta skill solo escribe el prompt.** Nunca lanzar el vídeo sin un «sí / dale / lánzalo» explícito del usuario. Por defecto lo lanza él en la web de Higgsfield (le suele salir más barato que por el MCP). Genjutsu, jamás sin orden.
- **Modelo por defecto: Wan 3.0.** No proponer Seedance ni otro modelo salvo que el usuario lo pida.
- **Si las imágenes vienen de un vídeo de referencia** (réplica): la acción de cada SHOT es la del plano original, analizada a 12 fps, sin inventar ni suavizar. Los tiempos de corte, los del original (para que case la música). En ese caso no se «decide» la acción: se copia.
- **Un solo vídeo por bloque:** si un plano sale mal, se corrige el prompt del clip completo y se relanza entero; no proponer regenerar planos sueltos para empalmar.
- **Si una imagen tiene un fallo** (paso 2): el arreglo es un prompt de edición para Nano Banana Pro en Higgsfield («edita esta imagen exacta, todo idéntico, quita solo X y pon Y»), no retoques locales.
- **Personas de referencia:** si se sube la foto de un avatar como referencia, describir SIEMPRE la ropa en el prompt; si no, el modelo copia la ropa de la foto.
- **Producto:** describirlo siempre con las mismas palabras y decir lo que NO debe pasar (p. ej. GlintRun: «light only on the heel clip, the shoe itself is never lit»; todas las cajas ponen «GlintRun», ningún otro nombre).
- **Edición:** cortar siempre por número de fotograma, nunca por segundos. El montaje lo hace la skill `editor-videos-virales`.
- Archivos de trabajo, siempre en `D:\DROPSHIPPING-OPC` (nunca en C:).

## 1. El contexto
La ficha ya está arriba: **no hagas las preguntas de la primera vez**. Si el usuario cambia algo de forma permanente (nuevo producto, nuevo estilo por defecto), actualiza la ficha en este archivo.

## 1b. Cada vídeo: sin preguntas
Cuando te pase imágenes, **no preguntes**. Con la ficha, lo que diga en su mensaje y lo que se ve en las imágenes, decide tú (salvo lo que manda la sección 0):
- Qué pasa en cada plano y en qué orden van. Por defecto, una imagen es un plano, en el orden en que las ha subido. Si alguna es claramente solo de referencia (una foto del producto sola, la cara de alguien), trátala como referencia: no es un plano y se cita como «reference image N».
- El ritmo, el estilo, el formato, el audio y la herramienta: los de la ficha, salvo que en este vídeo diga otra cosa.
- Si alguien tiene que hablar y no sabes qué dice, no te inventes la frase: pon sonidos reales y dile en una línea que, si quiere una frase, te la pase.

Al final de la entrega pon una línea de **«He supuesto:…»** con lo que hayas decidido tú, para que lo corrija si quiere.

**Varios vídeos a la vez:** si te pasa varias tandas («vídeo 1: imágenes 1-5, vídeo 2: imágenes 6-10…», o varios mensajes seguidos), haz una entrega completa por vídeo, una detrás de otra.

## 2. Revisa las imágenes ANTES de escribir el prompt
Míralas todas juntas (a resolución completa) y busca lo que hará que el clip «salte» o que el modelo se confunda. Ten en cuenta lo que te ha contado: si cambiar de sitio, de ropa o de aspecto es parte de la historia (un antes y después, un viaje), no es un error.
- **Personas y manos:** misma cara, misma ropa, mismas uñas y anillos en todos los planos.
- **Lo principal** (producto, personaje, objeto): mismo color, tamaño y estado. Que no aparezca **duplicado**, por ejemplo en la mano y otro igual todavía en la caja.
- **Sitio y luz:** mismo fondo, mismos muebles, misma luz. Tomas seguidas de una misma escena deben salir del mismo sitio.
- **Extras:** espejos que reflejan a alguien, personas que no deberían salir, texto metido encima de la imagen o texto raro generado por la IA (el modelo suele copiarlo; p. ej. logos deformados tipo «GiintRun»).
- Los **logos y marcas** reales no son un problema: no los señales.

Si encuentras algo, **avísalo primero** y dale el prompt de Nano Banana Pro para corregir esa imagen antes de lanzar: arreglar una imagen cuesta muy poco; repetir el vídeo, bastante más. Si el usuario quiere seguir igual, sigue y anótalo en «Avisos».

## 3. Decide los tiempos
- Duración de cada plano:
  - **Ritmo rápido (por defecto):** 0,8-1,2 s por plano. Acciones cortas como abrir algo o encender una luz: **1,0-1,5 s**.
  - **Ritmo calmado:** 1,5-2,5 s por plano.
  - Planos para lucir algo o de cierre (CTA): hasta 3 s.
  - **Acción continua** (algo que va a más, una demo, una reacción, una caída): 3-5 s en un solo SHOT, con sus momentos marcados en tiempo absoluto («at 1.0s smoke appears, at 2.3s a small flame…»). En el montaje se puede cortar en varios planos.
  - **Si alguien habla:** dale al plano el tiempo de decir la frase con calma (en inglés, unas 2-3 palabras por segundo) más medio segundo.
  - **Réplica de un vídeo:** los tiempos de corte del original, no estos rangos.
- **Duración total** = la suma. Elige las duraciones para que sumen **un número entero de segundos**; si no, el sobrante se suma al **último plano**. Mínimo y máximo del modelo:
  - **Wan 3.0:** 2-30 s · máx. **10 imágenes de referencia** en total (planos + avatar + producto) y 5 vídeos de referencia.
  - **Seedance 2.5:** 4-30 s · máx. 30 imágenes de referencia.
  - Si hay más planos que imágenes permitidas, parte el vídeo en bloques (uno por bloque del formato de 5 bloques), cada bloque en un solo clip.
- Los tramos van seguidos y sin huecos: 0.0-1.0, 1.0-2.0… hasta el final exacto.
- Dentro de un plano, los momentos se dan **en tiempo absoluto del clip**: «at 6.4s the cap pops off», nunca «at 0.4s» dentro del plano.

## 4. Escribe el prompt (en inglés) con esta estructura

```
[ESTILO] <según lo que haya pedido; por defecto:> Real handheld smartphone video, natural light, real speed, no slow motion, sharp, no bokeh, no color grading.
[CONSISTENCIA] N shots in EXACTLY this order, one shot per reference image 1 to N, hard cuts between shots, each shot already in motion from its first frame. Same <lo principal, descrito siempre igual> (exactly like reference image X), same person (same face as reference image Y, wearing <ropa>) / same hands (<uñas, anillos, ropa>), same place (<fondo>) in every shot.

SHOT 1 (0.0-1.0s, image 1): <acción concreta y física>.
SHOT 2 (1.0-2.0s, image 2): <…>
…
SHOT N (x.x-T.0s, image N): <…>

Audio: <por defecto: "No audio." / si lo pide: sonidos reales de cada acción, en orden; frase exacta entre comillas, quién la dice y en qué segundo>. No music. No captions or text overlays; any print or logo stays as in the images.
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
- Manos de mujer: «female, slender hands, no watch»; no decir «wrinkles».
- Evita palabras que suelen activar los filtros del modelo: vestuarios/«locker room», camas con dos personas, menores. Si el sitio es un vestuario, descríbelo por lo que se ve («counter with pink cabinets»).
- **Logos y marcas que salen en las imágenes** (del producto, de una tienda, de lo que sea): **se dejan tal cual**. No los menciones en los avisos ni propongas quitarlos o cambiarlos.
- Nada de música dentro del clip: va en la edición.

## 5. Revisa antes de entregarlo
- [ ] Hay tantos SHOT como imágenes de plano, en el mismo orden, y las imágenes que solo son referencia están citadas como tales.
- [ ] El total de imágenes no pasa del máximo del modelo (Wan 3.0: 10).
- [ ] Los tramos suman la duración total, que es un número entero dentro del rango del modelo, sin huecos ni solapes.
- [ ] Los tiempos internos son absolutos y caen dentro de su SHOT.
- [ ] En ritmo rápido, ningún plano pasa de 1,5 s sin motivo (acción continua, una frase, un cierre, réplica).
- [ ] Lo principal, las personas (con su ropa) y el sitio se describen igual en todos los planos.
- [ ] Si es réplica: cada acción coincide con el análisis a 12 fps del original.
- [ ] El estilo y el formato son los de la ficha (o los que pidió para este vídeo).
- [ ] Hay línea de audio y la frase de «no captions».
- [ ] No hay palabras que puedan activar el filtro.

## 6. Entrega (siempre en este formato)
0. **Avisos** (solo si los hay, máximo 3 y una línea cada uno): lo que encontraste en el paso 2 y el prompt de Nano Banana Pro para arreglarlo.
1. **El prompt**, en un bloque de código para copiar.
2. **Cómo lanzarlo:**
   - **Wan 3.0 (por defecto):** modo **References**, que admite **imágenes y vídeos de referencia a la vez** (hasta 10 imágenes y 5 vídeos). Sube **todas las imágenes como imágenes de referencia, en el mismo orden** que los SHOT, y después las que solo son referencia (avatar, producto). En una réplica, añade además el **vídeo de referencia** (cortado por bloques) y cítalo en el prompt como «reference video 1» para el ritmo, los cortes y la acción. Ojo: con un vídeo de referencia, Wan copia también su audio y gran parte de su imagen; lo que se quiera cambiar hay que pedirlo como sustitución explícita («Replace X with Y»). Lo único que no se puede combinar con las referencias es el **start frame** (primer fotograma): con referencias, no lo uses. Audio desactivado salvo que lo pida.
   - **Seedance 2.5 (si lo pide):** modo **omni reference**, imágenes en el mismo orden. Aquí sí se puede poner la primera como **start frame** si el primer plano tiene que arrancar exactamente desde ella; si la app renumera las demás, ajustar los números del prompt. Tiene modo **draft** (borrador a 480p que se puede finalizar a más resolución en 7 días).
   - Si la app nombra las imágenes de una forma concreta (p. ej. @Image1, @Image2…), usar esos nombres en el prompt.
   - Duración: T s · Resolución: **480p para la prueba**, 1080p cuando la apruebe · Formato: 9:16.
3. **Coste aproximado** (presupuesto de Higgsfield por MCP el 2026-11-25, sin vídeo de referencia; la web puede salir más barata con promociones y un vídeo de referencia lo encarece):

   | Modelo | 480p | 720p | 1080p | Mínimo |
   |---|---|---|---|---|
   | Wan 3.0 | 0,75 cr/s | 1,5 cr/s | 3 cr/s | 2 s |
   | Seedance 2.5 | 3 cr/s | 7 cr/s | 16 cr/s | 4 s |

   Este clip: T × tarifa. Plano a plano: N × duración mínima × tarifa. Di cuánto se ahorra en %.
4. **Consejo de calidad:** prueba a 480p; si gusta, 1080p con su OK. Alternativa: generar a 720p y pasarlo por un upscaler de vídeo (Topaz o el upscale de Higgsfield), comparando antes el precio.
5. **En la edición:** los tiempos de cada SHOT son una guía; el modelo no los clava al décimo. Buscar los cortes reales fotograma a fotograma (detección de escenas con ffmpeg) y cortar por número de fotograma. Los textos y la música van en la edición (skill `editor-videos-virales`).
6. **He supuesto:** una línea con lo que hayas decidido tú (qué pasa en algún plano, cuál es solo referencia…), para que lo corrija si quiere.

Los puntos 3, 4 y 5 son iguales en todos los vídeos: dalos completos la primera vez en cada conversación y, en los siguientes, solo el coste de ese clip en una línea.

## 7. Si el resultado falla
- Pregunta qué plano ha salido mal y por qué (se ha saltado una imagen, ha cambiado algo, va lento…).
- Arregla primero **la imagen** de ese plano si el problema viene de ahí (mano imposible, algo distinto, algo duplicado) con un prompt de Nano Banana Pro; luego ajusta solo la frase de ese SHOT y **relanza el clip entero**.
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
Coste Wan 3.0 a 480p: 6 s × 0,75 = 4,5 cr (1080p: 18 cr). Plano a plano: 6 × 2 s × 3 = 36 cr a 1080p → ahorro 50 %.
Coste Seedance 2.5 a 720p: 6 × 7 = 42 cr. Plano a plano: 6 × 4 s × 7 = 168 cr → ahorro 75 %.

**B · Historia con diálogo, sin producto (3 planos, 7 s).** Imágenes: 1) chico en el sofá mirando el móvil; 2) primer plano de su cara sorprendida; 3) su amiga entrando en el salón y riéndose.
```
Real handheld smartphone video, natural afternoon light, real speed, no slow motion, sharp, no bokeh, no color grading. 3 shots in EXACTLY this order, one shot per reference image, hard cuts between shots, each shot already in motion from its first frame. Same young man with short brown hair and a green hoodie (same face in shots 1 and 2), same young woman with a blonde ponytail and a white t-shirt in shot 3, same living room with a grey sofa in every shot.

SHOT 1 (0.0-2.0s, image 1): the young man scrolls on his phone on the grey sofa; at 1.2s he stops scrolling and leans toward the screen.
SHOT 2 (2.0-4.5s, image 2): close-up of his face, eyes wide; at 2.4s he says "No way. No way!" and looks up from the phone.
SHOT 3 (4.5-7.0s, image 3): the young woman walks into the living room, sees his face and bursts out laughing; at 5.6s she says "What happened?"

Audio: phone scroll taps, the man saying "No way. No way!" in English at 2.4s, footsteps, the woman laughing and saying "What happened?" in English at 5.6s. No music. No captions or text overlays.
```
Coste Wan 3.0 a 1080p: 7 × 3 = 21 cr. Plano a plano (2 + 3 + 3 s): 8 × 3 = 24 cr → ahorro pequeño (12 %): con planos largos y pocos, Wan apenas ahorra; el ahorro grande está en vídeos de muchos planos cortos.
