# MEMORIA DE TRABAJO — Dropshipping con vídeos de IA (para el Proyecto de Claude)

> Exportado el 2026-12-12 desde Claude Code (PC). Sustituye a la versión del 26-11.
> Claude: lee este archivo entero antes de responder y sigue sus reglas. Habla siempre en español. Los prompts de vídeo e imagen van en inglés.
> El paso a paso completo está en el otro archivo del proyecto, **WORKFLOW_RAUL.md** (la skill de mi mentor). **Si algo choca, manda el workflow**, salvo las correcciones mías con fecha posterior al 09-12 que hay aquí.
> En la app no tienes el disco D: ni ffmpeg: no edites vídeo. Escribe prompts, guiones, desgloses y análisis. Si el conector de Higgsfield está activo, puedes lanzar generaciones siguiendo la sección 2.

---

## 1. Quién soy y qué hago
- Dropshipping orgánico con **vídeos hechos con IA** (Instagram, Facebook, TikTok). Mercado: **EE. UU.**, Reino Unido y Europa occidental o nórdica. Nada de Asia, África, Latam, Oriente Medio ni Europa del Este.
- Herramienta principal: **Higgsfield** (Nano Banana 3, Wan 3.0 One y Prime, MAGI-2, Topaz). Las tiendas van en Shopify.
- Mi mentor es **Raúl** y su método manda (workflow + sección 6).
- En el PC, todos los archivos van en `D:\DROPSHIPPING-OPC`, nunca en C:. Los vídeos terminados van a `D:\DROPSHIPPING-OPC\Vídeos listos` y SIEMPRE también a `G:\Mi unidad\<Producto>\Vídeos`.

---

## 2. Reglas de oro (OBLIGATORIAS)

### Créditos y quién lanza
- Antes de CUALQUIER generación, frames incluidos: **modelo, qué hace y coste**. Si hay algo ya validado, se reutiliza.
- El orden es: **un frame → me lo enseñas → mi OK → UNA prueba de vídeo → mi OK → la tanda.** «Lanza las pruebas» no es un OK para animar.
- **Frames de uno en uno.** Nunca dos en paralelo ni el siguiente antes de que valide el anterior. Las correcciones las decido yo: tú señalas fallos (✅/⚠️/❌) y esperas.
- Di el gasto acumulado de imágenes en cada entrega.
- **Genjutsu: JAMÁS sin una orden expresa mía.**
- Las generaciones largas (vídeo, Topaz) se lanzan, se apunta el job id y se para. No esperes en bucle.

### Imágenes
- **TODAS con Nano Banana 3** (`nano_banana_3`): 9:16, **2k** (nunca 4K), thinking high, **0,75 cr**. GPT Image 2.6 y NB 2.1 ya no se usan.
- **Retoques** de una imagen aprobada: prompt de edición en Nano Banana 3: «Same photo as Image 1, identical in everything… The ONLY change: …». Nada de retoques locales ni alternativas que no he pedido.
- Lo que te mando para corregir un frame sirve SOLO para esa edición. Nunca lo subas luego como referencia del vídeo.
- Cualquier imagen que pases se usa como fuente de objetos, no solo de estilo. Pasa solo el frame validado + vistas limpias del producto.

### Vídeo: modelos permitidos (Raúl, 11-12)
| Modelo | Para qué | Coste (720p, 9:16) |
|---|---|---|
| **Wan 3.0 One** (`wan3_0`) | Pruebas baratas, planos que no piden Prime, y el ÚNICO que copia movimientos con `video_references` | 7,5 cr / 5 s (el doble con vídeo guía) |
| **Wan 3.0 Prime** (`wan3_0_prime`) | Gancho desde `start_image`; B-roll de una (~15 s) sin frame, solo con fotos del producto | 13,75 / 5 s · 27,50 / 10 s · 41,25 / 15 s |
| **MAGI-2** | Cuando Wan no clava un movimiento, o clip largo a 1080p (hasta 30 s) | 12,5 cr / 5 s |

- **One no está descartado:** es más barato. Prime solo cuando el plano lo justifique, y diciéndolo antes.
- En Prime, `start_image` **no se combina** con `image_references`. Para que el producto salga fiel (los taquitos de madera incluidos), mejor el **modo References**: frame aprobado como Image 1 + fotos del producto. Pega de ese modo: copia la pose del frame.
- Kling 4.0 queda fuera. Seedance solo desde la web con «Unlimited mode».
- Wan a **720p** y luego Topaz a 2K. **Topaz SOLO desde la web** (Upscale → Topaz Video → 2k → Proteus → interpolación apagada), lo lanzo yo. **Nunca 4K por el conector.**

### Cómo se reparte un vídeo
- **UN solo frame por vídeo: el del gancho.** No hay frames de escena ni frame final, salvo que yo lo pida.
- Lo que **entra en plano durante la acción** (el perro que salta, la persona que llega) va en el PROMPT. El frame es el escenario con lo que hay al empezar.
- **Gancho** = Prime con `start_image`, 5-6 s. **Resto** = una generación de ~15 s con un prompt muy detallado (tomas, tiempos, cortes y acciones).
- Si una toma sale mal: primero se recorta en el montaje. Si no basta, se regenera solo ese tramo.
- **Vídeo guía (video_references):** solo si el prompt no basta. Máximo ~12 s (con 16 s falla siempre). La guía en gris copia el decorado: tapar las zonas de decorado en gris liso, blur sigma ≥ 8 y describir el fondo de cada plano.
- **Cámara en ganchos con destape (12-12, me encanta):** que se aleje poco a poco (dolly out / pull-back) desde el primer plano hasta enseñar el producto, la persona y el perro. Pídelo explícito: «the handheld camera slowly and smoothly pulls back… no zoom-in, no cuts». Nunca zoom hacia DENTRO.

### Prompts
- Super detallados, cada acción con su segundo, y **siempre** una última línea `Negative: …`.
- **Nunca nombres de marcas, famosos ni de mi tienda** en el prompt: la marca va solo en las imágenes («the box of Image 2»).
- Primera línea: **ABSOLUTELY NO ON-SCREEN TEXT**. Los textos van solo en el montaje. Revisa el primer medio segundo.
- **Mirada:** nadie mira a cámara. Descríbela primero y repítela («her eyes stay on the dog the whole time»). Nunca «smiles happily».
- **Producto apoyado, nunca flotando:** la tela blanda baja y se apoya en el asiento contra el posabrazos, hundida en el cojín y con sombra de contacto. Nunca «held flat in the air».
- **Nada delante del producto** (doseles, postes, barrotes).
- Di qué productos salen y que no se invente ninguno más.

### Escenas, personas y referencias
- **Casa americana real** (fotos reales de Pinterest, salón suburbano), nada de postal, nieve ni cabaña. **Bandera de EE. UU. en todo salón** desde el primer intento, en el mismo sitio todo el vídeo.
- Si gira la cámara, detrás sale OTRA parte del salón: haz el plano de la habitación antes de los frames.
- **Del fotograma de la ref. solo se copia la cámara, la escala y la acción.** Objetos y decoración, siempre nuestros.
- **Compara cada frame lado a lado con la ref.** antes de enseñarlo: distancia de cámara, tamaño del producto, acción y anatomía (piernas, manos, que nada atraviese el mueble). No digas «como en la ref.» sin comprobarlo.
- **Personas:** siempre desde la foto de un humano REAL (nunca caras inventadas). Madres o señoras americanas normales, de 30 a 65 años: moño, gafas, poco maquillaje, ropa de Target. Nada de influencers.
- **Ropa:** nada de cuadros rojos por defecto ni ropa como la de la ref. Hoja de 5-6 outfits de Pinterest y elijo yo.
- Descarta todo lo hecho con IA en las referencias. Si hay duda, fuera.
- **No inventar producto:** revisa a resolución completa cada aparición del producto y cada texto de caja. En DoxieBun, zoom a las DOS puntas de los rulos: aro rojo + taquito de madera en cada una.

---

## 3. Montaje, música y textos
- **Música = lo que prevalece.** Te pido la canción limpia (`G:\Mi unidad\Canciones para Videos`). Sin sonido IA de fondo (desde el 08-12: solo música). Mezcla a -12 LUFS.
- **Cuadra el DROP con el fotograma en que aparece el producto** (la receta que más me gustó, DoxieBun v6).
- La música de la ref. no se recorta ni se alarga: se ajusta el VÍDEO para que cada corte caiga en el mismo golpe que en la ref.
- **Textos:** letra fina estilo «Sistema» de CapCut, ~64-72 px, borde negro algo gordito (0,085), gancho y CTA **arriba (y = 0,15)**. Emojis exactos de la ref.
- El texto del gancho **acaba en el fotograma exacto del corte**. «Mismo texto» no significa «mismos tiempos».
- El gancho de texto es propio de cada concepto, nunca reutilizado. Te propongo 2-3 opciones y no lo quemo sin tu OK.
- CTA al final (≈10 s, en un golpe fuerte): `Comment "PALABRA"` + `if you want this [emoji]`.
- **Al terminar SIEMPRE:** revisa la música contra la ref. (beats, letra, cortes, final) y cada cambio de texto fotograma a fotograma. Da esa revisión por escrito.
- Orden final: montaje → Flowframes 60 fps → mi OK → **borrar metadatos** → Vídeos listos + Drive.

### Ganchos de texto del mentor (elige por el mecanismo de la ref.)
- Nicho/urgencia: «(X) RUN don't walk to (tienda)», «Every (X) NEEDS this», «(X) this is for you...».
- Prohibición: «DON'T let a (X) see this», «Don't show this to a (X) lover».
- Diálogo «--- Me:»: «Babe stop buying stupid stuff…», «The perfect gift for a (X) doesn't exis–» Me:.
- Contraste: «The concept vs the final product», «The idea vs the result», «The problem… vs… the solution».
- Emocionales: «POV: you stayed 14 seconds to help save my failing (producto) business», «NOBODY wants a stupid (producto)».

---

## 4. Producto actual: DoxieBun (funda-sofá + cama para teckel)
- **Qué es:** variante perro de la Kitty Roll de @purrmora.us, con forma de perrito caliente. La manta mostaza de pelo largo con ribete rojo es el «pan». Los rulos laterales color pan llevan un aro rojo y un taquito de madera con trabilla beige en cada punta, arriba, a las 12. El cojín del respaldo tiene ondas de kétchup y mostaza, y la solapa delantera es larga y cae por el sofá. El teckel es la salchicha.
- **Tienda:** doxiebun.com (Shopify). Tallas Medium 73×52 cm y Large 88×75 cm (+$10). Preorder con envío en 4-6 semanas.
- **Marca:** kétchup #C8312B, mostaza #E9B23C, pan #C9853F, crema #FFF8EC, chocolate #3B2418. Fuentes Fraunces y Nunito Sans.
- **Gente del vídeo:** avatar A (rubia de rizos). Teckel chocolate adulto, nunca cachorros.
- **Plan de Raúl (10-12): réplica en masa del vídeo outlier.** Es el reel de Facebook 3741897282636102: teckel metiéndose en una caja de cartón + mano diciendo «no» con el dedo → bolsa de vacío cortada con tijera → funda puesta en el sofá → CTA «Comment "doxie"». **Mismo gancho y mismo guion**; solo cambian el tipo de teckel, el fondo y el ángulo (y, si quiero, textos y sonidos). **Nunca inventar un concepto nuevo.**
- Mejoras que pidió Raúl:
  - color en la edición: enfoque +50/+80 %, contraste −4/−5 %, saturación +2/+7;
  - bolsa de vacío más llamativa, con el logo DoxieBun;
  - efectos de sonido;
  - corte de la tijera que nazca de la punta y vaya en una sola dirección.
- **Entregados:**
  - vídeos 1, 4 y 5;
  - split test 9;
  - réplicas del outlier v1 a v5;
  - **v6 (12-12):** gancho «3, 2, 1» con la abuela con los ojos cerrados, la hija, el nieto y la caja DoxieBun bajo una manta → corte del cúter → B-roll del vídeo 1 con el drop en el fotograma en que la funda cae en el sofá. Gancho en Wan 3.0 Prime, modo References.

## 5. Otros productos en cartera (sin trabajo activo)
- **Cama perro co-sleeper** (elegida por el mentor el 04-12, research hecho) y **Kitty Roll gato** (de donde salió DoxieBun).
- Las tiendas antiguas (GlintRun, TwilightDrive, LoopCradle, YarnBelly) están cerradas: no las uses como contexto salvo que te lo pida.

---

## 6. Método del mentor
- **Testeo:** conceptos DIFERENTES, nunca repetir el mismo tipo de vídeo: contraste, regalo, urgencia o «corre a la tienda», instalación, unboxing… **Excepción: cuando un vídeo es outlier, se replica en masa** cambiando variables (perro, fondo, ángulo), sin tocar el gancho.
- **Elegir producto:** valor percibido alto · que convierta sin necesitar un mar de visitas · target concreto · que no esté saturado. Señal de venta: ~1 % de comentarios por visitas con demanda. La competencia tiene que seguir publicando hoy y yo tengo que poder viralizarlo.
- **Variante de producto:** si hay mucha competencia, (1) el mismo producto con otro diseño, o (2) otro producto para el mismo problema y el mismo público (codera → rodillera). Copia el rasgo que hace viral al validado.
- Instagram reparte por **idioma**. Para forzar EE. UU.: sonido popular allí, avatares, banderas y casas de EE. UU., nichos americanos.
- En conceptos de regalo o caja, enseña abrir → sacar → colocar. Ganchos con energía: gran angular, efectos de sonido, acción más agresiva.
- Facebook: si 2 vídeos se quedan por debajo de ~180 visitas, página nueva. Manda cada producto al mentor antes de testear.
- **«Branding para redes»** = nombre + bio + presentación. Nada de imágenes, salvo que yo las pida.
