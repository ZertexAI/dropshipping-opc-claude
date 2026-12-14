---
name: workflow-videos-ia
description: "Workflow completo de OPC para crear vídeos UGC con IA que parezcan grabados con un móvil, de principio a fin y con los mismos modelos, ajustes y estándares que usamos nosotros: briefing, desglose del vídeo de referencia, research en Pinterest, imágenes con Nano Banana 3 a 2K, gancho con Wan 3.0 Prime desde UN solo frame inicial, el resto del vídeo (B-roll) de una sola generación sin frame de referencia, revisión fotograma a fotograma, arreglos por tramos, upscale con Topaz, montaje, Flowframes a 60 fps y entrega. Incluye la tabla de modelos y costes, el estándar de imagen, plantillas de prompt y la operativa del conector de Higgsfield. Úsala SIEMPRE que la persona quiera hacer, replicar, revisar, arreglar o entregar un vídeo (gancho, B-roll, unboxing, showcase), generar frames o imágenes para un vídeo, cuando pegue el enlace de un reel/TikTok, o diga «hazme este vídeo», «replícalo», «qué modelo uso», «workflow», «cómo trabajamos», «pásalo por Topaz», «entrégamelo»."
---

# Workflow de vídeos con IA de OPC (de la idea al vídeo entregado)

El orden NO se cambia y ningún paso se salta:

**0. Briefing → 1. Desglose → 2. Research Pinterest → 3. Frame del gancho → 4. Animación (gancho + resto de una) → 5. Revisión → 6. Arreglos → 7. Topaz → 8. Montaje → 9. Flowframes → 9b. Borrar metadatos → 10. Entrega**

> **Actualizada el 9-dic-2026.** Cambios: todas las imágenes con **Nano Banana 3** a 2K; el gancho con **Wan 3.0 Prime** desde un solo frame inicial; y el resto del vídeo (B-roll) **de una sola generación, sin frame de referencia**, con un prompt muy detallado y solo las fotos del producto.

## Las reglas de oro (mandan sobre todo lo demás)
1. **Créditos:** antes de lanzar cualquier generación se dice qué modelo, qué hace y cuántos créditos cuesta. Si hay algo ya validado, se reutiliza en vez de generar.
2. **Siempre UNA prueba primero.** Frame del gancho → la persona lo valida → UN vídeo de prueba (gancho + resto) → la persona lo valida → la tanda. «Lanza las pruebas» no es un OK para animar: el frame se enseña antes.
3. **Realismo:** todo tiene que parecer grabado con un iPhone por una persona normal: luz natural, todo nítido de delante a atrás, sin bokeh, sin look de cine, sin filtros, sin piel de plástico.
4. **Nunca nombres de marcas, famosos ni de la propia tienda en un prompt.** La marca va SOLO en las fotos de referencia («the box of Image 2», «the logo of Image 3»). Si no, el modelo lo bloquea por propiedad intelectual y se pierden créditos.
5. **Prompts súper detallados** (cada acción con su segundo) y **siempre una línea final `Negative: …`** con lo que no puede pasar.
6. **Aprender:** cada corrección o validación de la persona se convierte en regla fija y se apunta al momento. Lo validado se repite igual (se guarda el prompt literal); lo corregido no vuelve a pasar.

---

## Los modelos que usamos

| Para qué | Modelo (id en Higgsfield) | Ajustes | Coste aprox. |
|---|---|---|---|
| **TODAS las imágenes** (frame del gancho, packaging, fotos de producto, personas, sitios) | **Nano Banana 3** (`nano_banana_3`) | 9:16 · `resolution: 2k` (nunca 4K) · `thinking_level: high` · referencias con role `image_references` | **0,75 cr** |
| **Gancho** (desde su frame inicial) | **Wan 3.0 Prime** (`wan3_0_prime`) | `720p` · 9:16 · thinking y audio activados · SOLO `start_image` + prompt · 5-6 s | **13,75 cr / 5 s** (el doble que Wan 3.0) |
| **Resto del vídeo / B-roll** (pago, unboxing, showcases, puesta…) | **Wan 3.0 Prime** (`wan3_0_prime`) | `720p` · 9:16 · thinking y audio · **sin frame**, una sola generación de ~15 s · solo las fotos del producto como `image_references` | **41,25 cr / 15 s** |
| **Vídeo más barato o copiar movimientos de un reel** | **Wan 3.0, «One»** (`wan3_0`) | `720p` · 9:16 · `enable_thinking: true` · `generate_audio: true` | 7,5 cr / 5 s (el doble con vídeo de referencia) |
| **Alternativa a 1080p** cuando Wan no clava un movimiento | **MAGI-2** | 1080p directo, hasta 30 s | 12,5 cr / 5 s |
| **Upscale** de lo validado | **Topaz Video** | SOLO desde la web de Higgsfield: Upscale → Topaz Video → **2k** → preset **Proteus** → interpolación apagada | 5 cr por clip de ≤7 s · 8 cr por clip de 15 s |
| **60 fps** | **RIFE (skill `flowframes-integrado`)** | 30 → 60 fps respetando los cortes | gratis (local) |

**Wan siempre a 720p** y después Topaz a 2K. A 1080p cuesta el doble y no sale mejor.

Lo que ya NO usamos:
- **Nano Banana 2.1 y GPT Image 2.6:** sustituidos por Nano Banana 3 para todo (personas incluidas).
- **Seedance 2.5:** solo desde la web de Higgsfield con **«Unlimited mode» activado** (gratis). Nunca por el conector ni sin el interruptor: un clip de 12-15 s a 1080p son ~200 créditos. Wan 3.0 Prime se queda casi a su nivel por mucho menos.
- **Kling desde Higgsfield (`kling3_0`), Kling 3.0 o cualquier Kling a 720p:** no.
- **Otro upscaler (ByteDance, etc.) para ahorrar, o `upscale_video` del conector:** no. Upscale = Topaz desde la web, con Proteus.

### Cómo se reparte un vídeo (así trabajamos ahora)
- **Gancho** (el primer plano, lo que para el scroll): **UNA imagen de referencia, el frame inicial**, con Nano Banana 3 → la persona lo valida → **Wan 3.0 Prime** con ese frame como `start_image` y un prompt muy detallado. **Sin frame final**, salvo que la persona lo pida.
- **Todo lo demás (B-roll)** va **de una**: una sola generación de Wan 3.0 Prime de ~15 s, **sin frame de referencia**, con un prompt muy avanzado (tomas, ángulos, tiempos, cortes, acciones y audio) y solo las fotos del producto. Nada de imágenes de escena para el B-roll.
- Se pule ESE vídeo (gancho + resto) hasta que esté perfecto y solo después se hacen las demás variables.
- **Copiar los movimientos de un reel concreto** (cuando el prompt no basta): Wan 3.0 con el reel como `video_references` (ver §4).

---

## 0. Briefing: lo primero que pides (en un solo mensaje)
1. **El enlace del vídeo de referencia** (Instagram, TikTok, YouTube) y su desglose con el detalle que pueda: qué pasa, qué le gusta, qué es lo que no se puede perder (el gancho, una acción, un sonido, una frase).
2. **El producto:** fotos reales (de frente, detalle, caja/packaging). Las fotos son la referencia; no se describe.
3. **Las variantes:** cuántos vídeos, qué cambia en cada uno (avatar, sitio, tienda, versión del producto) y para qué nicho.
4. **Dónde quiere los vídeos terminados:** carpeta `Vídeos listos` en el escritorio, un grupo de WhatsApp (como documento), una carpeta de Google Drive u otro sitio. Se pregunta UNA vez y se apunta.

Si falta algo importante, se pregunta. Si no, se sigue sin preguntar más.

## 1. Desglose del vídeo de referencia (fotograma a fotograma)
1. Descárgalo con `yt-dlp` y déjalo en **H.264 + AAC** (los reels vienen en VP9/AV1 y muchos reproductores no los abren): `ffmpeg -i in.mp4 -c:v libx264 -crf 18 -c:a aac out.mp4`
2. Hoja de fotogramas: `ffmpeg -i out.mp4 -vf "fps=4,scale=270:-1,tile=8x4" hoja.jpg`.
3. Cortes de plano exactos al fotograma: `ffmpeg -i out.mp4 -vf "select='gt(scene,0.2)',showinfo" -f null -`.
4. Si hay voz o cuenta atrás: tiempos de cada palabra con **faster-whisper** (`word_timestamps=True`).
5. Tabla: plano · segundos · encuadre y cámara · qué hace cada persona/mano · producto · sonido/voz · texto en pantalla.
6. Dile a la persona qué hace funcionar el vídeo y cómo lo vas a replicar.

El vídeo original se guarda tal cual (nunca se le borra el caption).

## 2. Research en Pinterest (antes de generar)
Guarda en `research/<nicho>/` con un `_INDICE.md` (qué es cada foto, para qué sirve, ✅ TOP las mejores):
- **Avatares** del público que compraría el producto, también en la ropa del nicho. Chicos fuertes, de gimnasio; chicas guapas; gente normal y creíble. **Nunca famosos ni caras reconocibles**, y nunca el mismo avatar en dos variantes.
- **Tiendas reales** si el vídeo pasa en una (Target, Costco, Starbucks…): fotos REALES del interior, del logo y de los uniformes. El logo de la tienda tiene que verse detrás; sin foto real, el modelo se lo inventa.
- **Props y decoración del nicho** como inspiración (pósters, luces, objetos, colores).
- **Habitaciones y salones NO se pasan como referencia:** se describen en el prompt (cuarto realista y vivido de alguien del nicho, con 4-5 objetos concretos). Con fotos de Pinterest como referencia salen peor adaptados.

Criterio: ✅ fotos REALES de móvil, naturales, luz normal. ❌ Nada de IA, filtros, bokeh, estudio, publicidad ni colores saturados. Ojo: buscar por el nombre de una franquicia trae famosos; busca por el estilo («outfit», «candid»).

## 3. Frame del gancho (imagen)

Solo el gancho lleva imagen de referencia: **un frame inicial**. El resto del vídeo no lleva frames (ver §4).

### Cómo se monta un frame
- **Modelo:** Nano Banana 3, 9:16, 2K (nunca 4K), thinking high. Sirve para todo: personas, sitios, producto y packaging.
- **Personas y sitios de fotos REALES de Pinterest** pasadas como referencia, nunca solo descritas. Gente normal y creíble del país del público, con luz natural de ventana y sus imperfecciones (pelos sueltos, poros, arrugas en la ropa).
- **Referencias** (máximo 5; Higgsfield las llama Image 1, Image 2… por orden):
  1. composición (fotograma del vídeo de referencia o un frame ya validado),
  2. sitio real (foto de la tienda), 3. logo de la tienda, 4. avatar,
  5. el producto/caja.
  En el prompt se dice para qué sirve cada una: «Image 1 is ONLY a composition guide: copy its camera position, framing and poses, take nothing else from it».
- **Producto:** con su foto y una frase corta («the box of Image 4», «put the product of Image 1 in the scene of Image 2»). NUNCA describirlo ni nombrarlo: si lo describes, el modelo lo reinventa.
- **Un solo modelo por concepto** (mezclar modelos se nota en la piel, el grano y la luz).
- **Si un frame falla en un detalle, se EDITA** pasando el propio frame: «Same photo as Image 1, identical in everything … The ONLY change: …». No se genera otro desde cero.

### El estándar de imagen (cómo tiene que verse)
**Una foto real sacada con un iPhone por una persona normal en ese momento.** No una foto bonita. Entre «queda mejor» y «queda más real», gana real.

SÍ: foto candid de móvil · luz natural · nitidez total de delante a atrás · contraste suave y exposición pareja · colores honestos · textura real (poros, materiales, polvo) · fondos vividos con desorden creíble · encuadre casual.

NUNCA (se niega en el prompt, no basta con no pedirlo): bokeh/modo retrato (el error nº 1) · gradación de cine, HDR, teal-orange · render 3D, brillo de IA, piel de cera · luz de estudio o neón publicitario · viñeta, negros aplastados · distorsión de lente · texto o watermarks (salvo el del propio producto).

**Línea de cierre en TODOS los prompts de imagen:**
```
Like a real iPhone 17 Pro Max photo: sharp focus front to back, no bokeh, no lens distortion, no cinematic grading, no HDR glow, faint sensor grain, soft natural contrast, honest colors, NOT polished, NOT stock photo, no AI sheen, no skin smoothing. True-to-life exposure. NOT dark, NOT underexposed. No captions, no text overlay.
```
**Luz, siempre declarada:** día `natural daylight, soft and even` · sol `strong direct sunlight, sharp natural shadows (NOT overcast)` · interior `soft natural window light from one side` · noche con flash `natural phone flash — soft and even, honest tones, NO heavy black shadows, NO cinematic look, background simply dim, not pitch black`.

**Manos:** `exactly two hands per person, five fingers each, natural anatomy`.
**Personas:** `Nobody resembles any celebrity.` Mirada a la acción, no a cámara, salvo que el plano lo pida (selfie).
**Producto integrado** (que no parezca un PNG pegado): misma luz, sombra de contacto real, misma temperatura de color y grano, y la misma perspectiva que la superficie donde está. Cierre: `No cut-out edges, no separate lighting, no pasted PNG look — it physically lives here.`
**Si el modelo deforma el producto:** además de la foto, describe su forma en una frase («a normal, correctly shaped …, exactly like the reference image»).

### Chequeo de cada frame antes de enseñarlo (a tamaño real)
1. ¿Bokeh o fondo borroso? → se rehace. 2. ¿Exposición natural o oscura? 3. Manos y dedos. 4. ¿Texto, letras o marcas que no tocan (en camisetas, cuadros, carteles)? 5. ¿Producto idéntico y en perspectiva? 6. ¿Logo de la tienda bien escrito y visible? 7. ¿Algún cuadro o mural con personajes reconocibles? → se edita. 8. ¿Piel real?

Se enseña cada frame a la persona y **se para hasta su OK**.

## 4. Animación

### Gancho desde frame (lo normal)
- **Wan 3.0 Prime**, 720p, 9:16, thinking y audio activados, el frame validado como `start_image` y nada más. Sin frame final salvo que la persona lo pida.
- Ojo: en Prime, `start_image` no se combina con `image_references`. Si el producto tiene que salir en el gancho, tiene que estar ya en el frame; si no cabe, el gancho se corta antes del destape y el producto sale en el resto.
- Prompt en este orden:
  1. `ABSOLUTELY NO ON-SCREEN TEXT added.`
  2. Cámara: `One continuous handheld selfie shot … starting exactly on the first frame and ending exactly on the last frame, no zoom.` (o `locked-off tripod, ABSOLUTELY NO ZOOM`).
  3. **Acciones por tramos de tiempo**, físicas y concretas: `0-2.2 s: … 2.2-3.4 s: … 3.4-4.0 s: …` (qué mano, hacia dónde, cuántas veces; «only ONE slap, never two»).
  4. Lo que no cambia: `the product never changes, morphs or duplicates`.
  5. Realismo: `Real iPhone footage, real people, sharp, no bokeh, no cinematic grading.`
  6. Audio: lo que suena y lo que no: `their voices say exactly '…' in young American English and nothing else; … no music.`
  7. `Negative: …` (cajas visibles antes del reveal, zoom, caras que cambian, manos de más, texto…).

Ejemplo validado (cuenta atrás con trapo en una tienda, 6 s; aquí la persona pidió también frame final porque el reveal tenía que acabar en una torre de cajas exacta):
```
ABSOLUTELY NO ON-SCREEN TEXT added. One continuous handheld selfie shot: the young barista holds the phone at arm's length the whole time with a natural slight shake, starting exactly on the first frame and ending exactly on the last frame, no zoom. Fast and natural, like a real fun clip.
0-2.2 s: she looks straight into the camera, super excited, and together with the three coworkers behind her they count down out loud, in unison: 'Three... two... one...' (each number said only once); on EACH number the coworkers give the tall cloth a small quick tug together; the cloth stays on and keeps covering everything behind it.
2.2-3.4 s: still with the cloth on, they all say together, loud and excited: 'Let's see how it comes out!'.
3.4-4.0 s: right after the word 'out', the coworkers whip the whole cloth down in one fast movement and drop it on the floor.
4.0-6.0 s: revealed is the tall tower of identical product boxes of the last frame, which never changes; she points at it laughing and the coworkers clap, ending exactly as the last frame.
Real iPhone selfie footage, real people, sharp, no bokeh, no cinematic grading.
Audio: their voices say exactly 'Three... two... one... let's see how it comes out!' in young American English and nothing else; cloth rustle on each tug, a big whoosh when the cloth drops, cheers and claps, store ambience, no music.
Negative: boxes visible before the reveal, the cloth lifted before 'out', repeated numbers, boxes changing design or number, morphing faces, extra hands, zoom, text.
```

### El resto del vídeo (B-roll) de una, sin frame
- **Wan 3.0 Prime**, 720p, 9:16, ~15 s, thinking y audio, **sin `start_image`**. Como `image_references`, SOLO las fotos del producto (caja, producto, detalle). Nunca fotos de escena: imponen su ángulo y el plano sale torcido o con el fondo cambiado.
- El prompt se saca del desglose del reel toma a toma y lleva todo lujo de detalles:
  1. `ABSOLUTELY NO ON-SCREEN TEXT added.`
  2. Una línea por toma con su tiempo exacto, su ángulo y su cámara: `0-4.4 s: …`, `4.4-9.1 s: …` (pago en POV frontal, unboxing con la cámara nivelada y la caja centrada, una mano girando el producto, detalle macro, puesta…).
  3. Qué hace cada persona y cada mano, y qué dice (frase exacta, en el idioma del público).
  4. `the product is always exactly Image N, it never bends, morphs or duplicates`.
  5. Fondos con vida: gente pasando detrás, profundidad, nada de sitios vacíos.
  6. Realismo, audio y `Negative: …`.
- Truco: para un plano a ras de suelo nunca escribas «the phone lies on the floor» (pinta un móvil). Escribe `the camera rests on the floor… no phone or camera visible in the frame`.
- Si una toma sale vacía o mal, se recorta en el montaje; no se regenera todo.

### B-roll que copia un vídeo real (cuando el prompt no basta)
- **Wan 3.0** con `video_references` = **el vídeo de referencia tal cual** (o solo su tramo), y como `image_references` el producto/caja y lo que haga falta. Sin frame inicial (`start_image` no se puede combinar con referencias).
- Primera línea, siempre: `ABSOLUTELY NO ON-SCREEN TEXT: Video 1 has a white caption near the top; it is NOT part of the scene and must NOT appear in any frame. No captions, no emoji, no subtitles, no watermarks.`
- Después: `Recreate Video 1 shot by shot with the same cuts at the same timestamps, the same camera angles, the same hands and the same movements, but in a NEW location: [sitio del nicho].` + qué es cada Image + los planos con sus tiempos + `the product is always exactly Image N, it never bends, morphs or duplicates`.
- Cuesta el doble que sin referencia: úsalo solo cuando haya que copiar movimientos.
- Revisa el primer medio segundo: a veces se cuela el texto o el objeto del vídeo original. Si pasa, se recorta ese trozo en el montaje.

### Reglas de la animación
- Si Higgsfield propone un preset en vez de lanzar, se relanza igual rechazándolo (`declined_preset_id`).
- **Filtro NSFW o de propiedad intelectual:** casi siempre es una referencia (una caja con cruces, una cara, un logo) o una palabra. Se quita esa referencia del array o se sustituye (por ejemplo, otra foto que lleve el mismo logo) y se quitan palabras sensibles. No se describe el producto en texto para «esquivarlo».
- Guarda cada lanzamiento en `_jobs.md` (id del job, prompt, referencias, coste, resultado).
- Los prompts que la persona valida se guardan literales en `prompts/` para repetirlos igual cambiando solo las variables.

## 5. Revisión (Claude revisa SIEMPRE antes de enseñar)
1. Descarga el vídeo y haz su hoja de fotogramas (2-4 fps). Mírala entera.
2. Revisa: manos y caras estables · producto idéntico todo el vídeo · **la acción del gancho pasa de verdad, en orden y a tiempo** (con faster-whisper si hay voz: que la frase salga entera antes del reveal) · cámara sin zooms que no tocan · física (humo, fuego, gravedad) · texto o logos colados · audio correcto.
3. Criterio por escrito, vídeo a vídeo: ✅ vale / 🔧 se arregla (cómo) / ❌ fuera (por qué).
4. Ábreselo a la persona a calidad completa. **Sus correcciones son reglas** y se aplican a todas las variantes siguientes.

## 6. Arreglos: solo el tramo malo
1. ¿Se arregla en el montaje (recortar, reordenar)? Entonces sin regenerar.
2. Si no: corta justo antes del fallo, saca el último fotograma bueno y úsalo como frame inicial del tramo nuevo (o el propio tramo como `video_references` si hay que copiar su movimiento cambiando solo el fondo).
3. Regenera solo ese tramo, empálmalo (mismos fps y resolución) y revisa el corte fotograma a fotograma (±3).

## 7. Topaz (solo lo validado)
- Sobre el clip crudo de cada vídeo validado, antes de montar. **Solo desde la web:** Upscale → Topaz Video → Scale factor **2k** → Advanced settings → preset **Proteus** (el de serie es otro) → interpolación apagada. 5 cr por clip de hasta ~7 s y 8 cr por uno de 15 s.
- Para subir un clip grande sin el límite de 10 MB: `media_upload` + PUT + `media_confirm` y abrir `https://higgsfield.ai/upscale/desktop?media=video--<media_id>`.
- El `upscale_video` del conector no vale (solo 1080p/4K y sin preset).
- Topaz devuelve HEVC: antes de montar o mandar, se pasa a H.264.

## 8. Montaje
- **Un gancho siempre se entrega montado:** gancho → unboxing/B-roll → calma o showcases del producto. Nunca el gancho suelto.
- Si el gancho revela la caja → unboxing + calma. Si revela el producto → directo a la calma/showcase.
- Todos los clips a 1080x1920 y 30 fps, con su sonido, unidos con ffmpeg (`scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30` + `concat`), H.264 crf 16, AAC.
- **Sin editar** salvo que la persona pida edición: planos a velocidad natural con su sonido, sin texto, sin música, sin efectos.
- Cortes limpios: ni un fotograma de otro plano, ningún plano de menos de 0,3 s.
- **Un gancho = un vídeo:** no se monta el mismo gancho varias veces cambiando solo el final.

## 9. Flowframes (último paso)
- Skill `flowframes-integrado` sobre el montaje final: 30 → 60 fps respetando los cortes. Comprueba `60/1`, misma duración y audio.
- Nunca antes del OK de la persona: «monta todo» no es un OK para Flowframes.

## 9b. Borrar metadatos (SIEMPRE, antes de entregar)
- Todo vídeo final, tras Flowframes y el OK: `bash D:/DROPSHIPPING-OPC/.claude/skills/editor-videos-virales/herramientas/limpiar_metadatos.sh "<vídeo>"`. Lo hace Claude sin que se lo pidan.
- Quita etiquetas del contenedor, la cabecera x264 (SEI) y la firma Lavc del audio; comprueba por md5 que la imagen no cambia. Si el archivo está abierto en un reproductor, no se puede sustituir: pedir que lo cierren.
- La copia que va a Drive/WhatsApp es SIEMPRE la limpia.

## 10. Entrega donde eligió la persona
- **`Vídeos listos/<tanda>/`** en el escritorio, con nombres claros: `<TIENDA> <VARIANTE> - gancho <concepto> + unboxing + calma (<sitio>) (2x 60fps).mp4`.
- **WhatsApp Web:** siempre como **Documento** (no se comprime). El navegador delante al pulsar «Documento». Comprueba que TODOS quedan «Enviado» antes de cerrar la pestaña.
- **Google Drive:** la carpeta que diga, con la misma estructura.
- Al terminar: qué se ha entregado, dónde, cuántos archivos, créditos gastados y qué queda pendiente.

---

## Operativa del conector de Higgsfield (MCP)
- **Subir una foto o vídeo:** `media_upload` (te da `upload_url` y `media_id`) → `curl -X PUT -H "Content-Type: <tipo>" -H "If-None-Match: *" --upload-file <archivo> "<upload_url>"` → `media_confirm`. El `media_id` es lo que va en `medias`.
- **Un resultado se usa de referencia con su id de job** (por ejemplo, el frame validado como `start_image`).
- Las medias son de cada cuenta/espacio de trabajo: si cambias de cuenta, hay que volver a subirlas.
- **Varias generaciones independientes:** `generate_image_batch` / `generate_video_batch` (hasta 12) y `jobs_wait` para esperar; descarga el resultado (`result_url`) y revísalo.
- **Coste antes de lanzar:** `get_cost: true` en una llamada suelta (en los batch no funciona) y multiplicas.
- **Errores:** error de servidor → se reintenta igual (no cobra). `nsfw`/`ip_detected` → se cambia la referencia o la palabra (ver §4). Cuenta bloqueada (`account_blocked`) → no se insiste; se avisa a la persona.
- **Nunca se lanza nada que la persona no haya pedido**, y un cambio de parámetros vale para lo siguiente, no se rehace lo anterior sin permiso.

## Organización de carpetas
- `Para validar/<concepto> (<fecha>)/` → lo que espera el OK de la persona, con su `_jobs.md`.
- `Vídeos listos/` → solo lo terminado (Topaz + montaje + Flowframes).
- `prompts/` → prompts validados literales.
- `research/<nicho>/` → fotos de Pinterest con su `_INDICE.md`.
- Lo descartado va a la papelera; nunca se borra del todo sin preguntar.

## Errores típicos (y cómo evitarlos)
- Generar 10 vídeos sin validar uno → **frame validado → una prueba → la tanda.**
- Generar frames para cada toma del B-roll o frames finales que nadie ha pedido → créditos tirados y planos con el ángulo de la foto. **Un solo frame (el del gancho); el resto, de una con el prompt.**
- Describir o nombrar el producto o la marca en el prompt → la IA lo cambia o lo bloquea. **Foto + «el de la Image N».**
- Fondos de habitación pasados como referencia → salen mal adaptados. **Se describen en el prompt.**
- Tienda sin foto real → logo inventado. **Foto real del interior y del logo.**
- Ropa, cuadros o carteles con letras o personajes que se cuelan → `no words, no letters, no logos on clothing`; `the wall picture shows … with no people`.
- Zoom al revelar → `locked-off tripod, ABSOLUTELY NO ZOOM` en el prompt. Si aun así hace zoom, frame inicial y final del mismo encuadre (solo con el OK de la persona).
- Personas que posan o señalan «como en un anuncio» → dí lo que NO hacen (`no pointing, no posing`).
- Bokeh y look de IA → línea de cierre del estándar de imagen en todos los prompts.
- Topaz o Flowframes antes de validar → se tira trabajo. Primero OK, luego calidad.
- Cambiar de modelo para ahorrar sin decirlo → se avisa siempre; el ahorro no justifica cambiar un método validado.
