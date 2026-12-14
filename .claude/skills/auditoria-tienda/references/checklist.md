# La tienda perfecta del método: lista completa

Cada punto: **Bien** (cómo es en una tienda perfecta) · **Por qué** · **Cómo se mira** (dato del `resumen.txt` o captura) · **Gravedad** · **Arreglo** según la plataforma:
- **Outlier-Whop** = tienda hecha con la plantilla de Whop de The Outlier Circle (skill `tienda-whop-outlier`): se cambia pidiéndoselo a su Claude con esa skill (edita `tienda.json` y relanza `montar_tienda.py --actualizar`).
- **Shopify** = cualquier tema de Shopify (con el kit de Outlier, la skill `tienda-shopify-outlier`).
- **Otra** = WooCommerce, Wix, Squarespace, una web hecha a mano…

Gravedad: **CRÍTICO** (impide o arriesga la venta, o es falso) · **ALTO** (pierde muchas ventas) · **MEDIO** · **BAJO** (detalle o nivel «tienda perfecta»). Para la nota, cada punto vale según su gravedad más alta (CRÍTICO 4 · ALTO 3 · MEDIO 2 · BAJO 1) y se marca ✅ / ⚠️ / ❌ / ❔ (`SKILL.md` §5). La gravedad de la TAREA es la del fallo que has visto (p. ej. A2 es ALTO si el botón existe pero no se ve sin bajar).

El estándar está pensado para **móvil y tráfico de Reels/TikTok**: la persona llega con el vídeo en la cabeza, en 2-3 segundos decide si se queda, y compra con el pulgar.

---

## A · Primera pantalla del móvil (peso 15)
Es lo que ve el 100 % de las visitas. Captura `movil-01-primera-pantalla.jpg` (y `-01b-sin-popup.jpg`).

### A1 · El producto, en grande y protagonista · ALTO
- **Bien:** la primera foto de la galería ocupa casi toda la pantalla y enseña el producto entero, nítido, el MISMO que sale en el vídeo (mismo color, mismo modelo), en un sitio real o sobre fondo limpio. La galería va pegada a la cabecera.
- **Por qué:** quien viene del vídeo tiene que reconocer el producto al instante; si ve otra cosa o una foto pequeña, se va.
- **Cómo se mira:** captura 01; `LCP` del resumen (qué elemento es: tiene que ser la foto del producto).
- **Arreglo:** Outlier-Whop: la foto `product-front` es la primera; si no es la mejor, «cambia la foto principal por esta». Shopify: Products → el producto → arrastra la mejor foto a la primera posición; en el tema, galería a ancho completo en móvil. Otra: igual, la primera imagen de la ficha.

### A2 · Botón de compra a la vista y que funciona · CRÍTICO si no hay o no añade; ALTO si no se ve sin bajar
- **Bien:** un botón «Add to cart» grande y de un color que destaca (la plantilla usa naranja `#FFA41C` con texto blanco) visible sin bajar, o una **barra fija abajo** con el botón. Al pulsarlo se añade y se abre el carrito.
- **Por qué:** si hay que buscar dónde comprar, se pierde la compra por impulso.
- **Cómo se mira:** resumen «Botón de compra» (posición y si es FIJO) y «¿Se ve sin bajar?»; `movil-carrito.jpg` (¿se abrió?).
- **Arreglo:** Outlier-Whop: ya viene (botón y barra fija). Shopify: en el tema, activa «Sticky add to cart» si lo tiene (muchos temas lo traen); si no, una app de barra fija o el kit de Outlier. Otra: botón fijo abajo en móvil.
- Si la portada no tiene botón (es una «landing» que manda a la ficha), el script mira también la página del producto. En una tienda de un producto, la portada debería **ser** la ficha: cada clic de más pierde gente.

### A3 · Título completo y claro · MEDIO
- **Bien:** «Marca + qué es + el gancho» («<Marca> Heated Eye Mask – Lavender & Rose»), no solo la marca ni un eslogan. Sin subtítulo genérico debajo.
- **Por qué:** en un vistazo tiene que entender qué compra.
- **Cómo se mira:** resumen «H1»; capturas 01-02.
- **Arreglo:** Outlier-Whop: `productTitle`. Shopify: título del producto. Otra: el H1 de la ficha.

### A4 · Precio exacto, con tachado y ahorro, al primer gesto · ALTO
- **Bien:** el precio sale en la primera pantalla o al primer deslizamiento, con su precio tachado y el ahorro calculado («You save $16.00 · SAVE 29%»). Un solo precio claro por opción; nada de «from $X» ni rangos.
- **Por qué:** sin precio a la vista, la mitad se va a buscarlo y no vuelve; un ahorro calculado de verdad empuja.
- **Cómo se mira:** resumen «Precios en la primera pantalla» y «en toda la página» (posición en px; 844 px = una pantalla).
- **Arreglo:** Outlier-Whop: ya viene en los packs (primer gesto). Shopify: precio de comparación (`Compare-at price`) en cada variante; el tema lo enseña tachado. Otra: igual.
- Nota: en la plantilla del método el precio llega en el primer gesto (la foto grande va antes). Eso está **bien**: no lo marques como fallo.

### A5 · Barra de oferta, ahorro máximo y ticker · MEDIO
- **Bien:** arriba del todo, barra negra con el texto de la oferta y el **temporizador en cajas** (HRS · MINS · SECS); debajo «SAVE UP TO X%» con el ahorro máximo real calculado; y un **ticker** que se mueve con 3 ganchos propios del producto, cada uno con el emoji del nicho, más «FREE WORLDWIDE SHIPPING».
- **Por qué:** crea urgencia y deja claros los motivos de compra sin ocupar sitio.
- **Cómo se mira:** captura 01; resumen «Temporizador».
- **Arreglo:** Outlier-Whop: viene; los ganchos son `texts.ticker`. Shopify: kit de Outlier, o una barra de anuncios con el ticker del tema + una app de cuenta atrás que guarde el plazo por visitante (ver C6). Otra: igual.

### A6 · Estrellas con la nota real encima del título · MEDIO (solo si tiene reseñas reales)
- **Bien:** «★★★★★ 4.8 out of 5 · Based on 132 reviews» encima del título, con la nota y el número que salen de sus reseñas reales; al tocarlo baja a las reseñas.
- **Sin reseñas reales:** no se enseñan estrellas. Es lo correcto en una tienda nueva (no es un fallo).
- **Arreglo:** ver D1.

### A7 · Nada tapa la primera pantalla · ALTO si un pop-up tapa el producto al entrar
- **Bien:** al entrar se ve la tienda. Si hay pop-up de email, sale tarde (8 s o más), se cierra fácil y nunca sale encima del carrito ni del checkout. El aviso de cookies (obligatorio en Europa) es una tarjeta pequeña que no tapa el botón.
- **Por qué:** quien viene de un vídeo tiene la paciencia de un vídeo. Un pop-up al segundo 1 o encima del botón de pagar cuesta ventas.
- **Cómo se mira:** resumen «POP-UP/CAPA al entrar», «POP-UP que sale a los ~N s», «POP-UP ENCIMA DEL CARRITO»; capturas `-01`, `-carrito-con-popup`.
- **Arreglo:** Outlier-Whop: el pop-up de bienvenida (si lo tiene) con retraso y que no salga con el carrito abierto. Shopify: en la app del pop-up (Klaviyo, Privy, Omnisend…), retraso de 8-10 s o al 50 % de la página, solo en móvil una vez, y excluir carrito y checkout; cookies: Settings → Customer privacy → Cookie banner (posición abajo, compacto). Otra: igual.

### A8 · Viñetas de beneficio bajo el título · BAJO (nivel tienda perfecta)
- **Bien:** 2-3 líneas cortas con emoji: lo que hace, lo que incluye, el ángulo de regalo («🎁 Arrives packed safely, ready to gift»). Verdaderas.
- **Arreglo:** Outlier-Whop: es una mejora sobre la plantilla («añade 3 viñetas con emoji bajo el título»). Shopify: bloque de texto bajo el título en el editor del tema. Otra: igual.

### A9 · Lo que promete el vídeo se ve en la tienda · ALTO
- **Bien:** el efecto que vende el vídeo (la luz que se enciende, el vapor, el movimiento, el antes/después) está en la primera o segunda imagen, mejor en **vídeo** dentro de la galería.
- **Por qué:** si en la tienda solo hay una foto quieta de algo que en el vídeo se movía, la gente duda de que sea lo mismo.
- **Cómo se mira:** capturas 01-02 y galería; resumen «vídeos: N».
- **Arreglo:** Outlier-Whop: vídeo en bucle en la galería (mejora sobre la plantilla: «añade este vídeo a la galería, el segundo»). Shopify: Products → Media → subir el MP4 (corto, sin sonido, 5-10 s). Otra: igual.

### A10 · Que cargue rápido en el móvil · MEDIO (ALTO si la foto principal tarda más de 4 s)
- **Bien:** la foto principal sale en menos de 2,5 s en 4G; la página pesa menos de 2-3 MB al cargar; nada salta al cargar (CLS < 0,1).
- **Por qué:** desde Instagram se abre en su navegador interno, con cobertura móvil: cada segundo de más es gente que se va.
- **Cómo se mira:** resumen «Velocidad» (medida con conexión rápida: en 4G real, multiplica por 2-4) y «Peso». Más de 4 MB o más de 150 peticiones = pesada. Apps de terceros que cargan scripts: «Dominios de terceros».
- **Arreglo:** Outlier-Whop: ya viene optimizada (~350 KB). Shopify: quita apps que no uses (cada una carga código), imágenes a 2048 px como mucho, vídeos cortos y comprimidos, el tema actualizado. Otra: imágenes WebP con su tamaño, carga diferida (`loading="lazy"`) salvo la primera foto.

---

## B · Galería y fotos (peso 10)
Mira cada imagen de `imagenes/` en grande.

### B1 · Galería de 5 imágenes · ALTO si hay 3 o menos; MEDIO si 4
- **Bien:** 1) **héroe** (el producto), 2) **segunda foto del producto** (otro ángulo, en uso, en la mano o con su caja), 3) **infografía «What's in the box»**, 4) **infografía «How it works»** en 3 pasos, 5) **infografía «Why [nicho] love it»** (ventajas o comparativa). Con modelos, una foto más por modelo (7 como mucho). Fotos de espalda, caja o detalle, mejor DENTRO de las infografías que sueltas.
- **Por qué:** con 1-2 fotos parece una tienda hecha deprisa; las infografías responden las dudas sin leer.
- **Cómo se mira:** Shopify: resumen «N imágenes» del producto principal; otras: miniaturas en la captura 01 y las descargadas.
- **Arreglo:** Outlier-Whop: viene con 5 (el programa no publica con menos); si tiene menos, es una tienda antigua: «completa la galería de 5 con las infografías». Shopify: kit de Outlier (`infografias.py`) o hazlas con una plantilla con el texto exacto; súbelas en ese orden. Otra: igual.

### B2 · Sin franjas de captura, marcas de agua ni interfaz · ALTO
- **Bien:** ninguna foto con franjas lisas negras o blancas a los lados (capturas de pantalla del móvil), ni marcas de agua del proveedor, ni iconos de TikTok/AliExpress, ni precios en chino.
- **Por qué:** delata una tienda de dropshipping hecha con capturas; resta confianza al instante.
- **Cómo se mira:** resumen «⚠ FRANJAS» (si hay Pillow) y, siempre, a ojo cada imagen en grande, bordes incluidos.
- **Arreglo:** Outlier-Whop: las fotos se limpian solas al montar; si quedan, «quita las franjas de las fotos de la galería». Shopify: kit de Outlier (`sin_bandas.py`) o recórtalas y vuelve a subirlas. Otra: recortar. Nunca se recorta una infografía (su margen liso es diseño).

### B3 · Mismo tamaño, misma luz, nítidas · MEDIO
- **Bien:** todas con la misma proporción (todas 4:5 o todas 1:1), luz natural parecida, sin filtros raros, nítidas en un móvil (el archivo tiene al menos el doble de píxeles que el tamaño al que se ve).
- **Por qué:** una galería que salta de tamaño o con fotos borrosas parece improvisada.
- **Cómo se mira:** resumen «Tamaños de las imágenes» (Shopify), «BORROSA», tamaños en `imagenes/`.
- **Arreglo:** recortar todas a la misma proporción (900 × 1125 en la plantilla; 2048 × 2048 vale en Shopify) y subir versiones de más resolución.

### B4 · Infografías legibles y verdaderas · MEDIO
- **Bien:** se leen en el móvil sin ampliar; el texto está escrito con una plantilla (texto exacto), **nunca generado por una IA dentro de la imagen** (sale con letras raras); no prometen medidas, materiales ni funciones que no se sepan del producto.
- **Arreglo:** Outlier-Whop / kit Shopify: `infografias.py` con el texto en un JSON. Otra: Canva o similar con texto escrito a mano.

### B5 · Nada inventado en las imágenes · ALTO (CRÍTICO si son sellos o certificaciones falsas)
- **Bien:** ni logos de otras marcas metidos por la IA, ni carteles, ni sellos «certified», «FDA», «#1 best seller», «As seen on TV/Forbes». Los logos **reales** que ya lleva el producto o su caja se dejan.
- **Por qué:** lo inventado se nota, resta confianza y puede ser publicidad engañosa.

### B6 · Vídeo del producto · BAJO-MEDIO (nivel tienda perfecta)
- **Bien:** un vídeo corto en bucle en la galería (y, si se puede, en «How it works») enseñando el producto funcionando de verdad.
- **Arreglo:** ver A9.

### B7 · El producto de las fotos es el que llega · ALTO
- **Bien:** mismo color, tamaño y acabado que lo que manda el proveedor; la escala se entiende (en la mano, junto a algo conocido).
- **Por qué:** si llega «más pequeño de lo que parecía», llegan las disputas y los reembolsos.
- **Cómo se mira:** compara las fotos con el vídeo y con lo que el usuario dice del producto; si no lo sabes, pregúntalo en «Lo que no puedo ver».

### B8 · Texto alternativo de las imágenes · BAJO
- **Bien:** cada imagen con un `alt` que diga qué es («<Marca> night light, front view»).
- **Cómo se mira:** resumen «Alt de las imágenes» (Shopify).
- **Arreglo:** Shopify: en cada foto, «Add alt text». Outlier-Whop: ya viene.

---

## C · Oferta (peso 15)
Usa `scripts/precios.py` con el precio de 1 unidad y lo visto.

### C1 · Packs 1/2/3 con ahorro de verdad · ALTO
- **Bien** (fórmula del método, todo acaba en ,99):
  - Pack 1 = el precio, tachado = precio + 40 %.
  - Pack 2 = 2 × precio − 15 %, tachado = 2 × tachado del 1. Etiqueta **🔥 MOST POPULAR 🔥**.
  - Pack 3 = 3 × precio − 25 %, tachado = 3 × tachado del 1. Etiqueta **🏆 BEST VALUE 🏆**.
  - Cada pack con «Buy 2, Get 15% Off + Free Gift», «You save $X» y «SAVE X%» calculados. El pack 1 viene elegido.
  - Ejemplo con 44,99: 44,99 (62,99) · 75,99 (125,99) · 100,99 (188,99).
- **Por qué:** sube el ticket medio sin más tráfico; en un producto de regalo, «uno para mí y otro para regalar» es natural.
- **Cómo se mira:** capturas de los packs, resumen «Oferta» y `precios.py`. Si el pack 2 o 3 no ahorra por unidad, nadie lo coge.
- **Arreglo:** Outlier-Whop: viene (`price` calcula todo). Shopify: el kit de Outlier lo hace con 3 variantes del producto («1 Unit», «2 Units», «3 Units») con su precio y su tachado, sin apps; o una app de packs (Kaching Bundles y similares). Otra: variantes o descuento por cantidad.
- Si el usuario ha decidido otros precios, se respetan: solo se señala lo incoherente (packs que no ahorran, tachados que no cuadran, ahorro mal calculado).

### C2 · Precios limpios y coherentes en todas partes · MEDIO
- **Bien:** acaban en ,99; el mismo importe en la ficha, el carrito y el checkout; al convertir de moneda, también redondeados (no «€68,32»).
- **Cómo se mira:** resumen «Precios en toda la página», carrito y checkout; `precios.py`.
- **Arreglo:** Outlier-Whop: viene (convierte y redondea a ,99). Shopify: Settings → Markets → cada mercado → precios: activa el **redondeo de precios** (price rounding) a ,99 (o pon precios fijos por mercado). Otra: igual.

### C3 · Extras dentro del pack, proporcionales al precio · ALTO si un extra cuesta más de la mitad del producto; MEDIO si no hay extras o se salen del rango
- **Bien:** dentro del pack elegido, casillas **desmarcadas**: **Mystery Box** ≈ precio × 0,215 (entre 2,99 y 39,99), **60 Day Extended Warranty** ≈ precio × 0,11 (mín. 1,99) y, si el producto tiene un consumible o accesorio natural (recambios, filtros, pilas, funda, cargador), ese extra a su precio. Todo en ,99. Con 44,99: 9,99 / 4,99; con 24,99: 4,99 / 2,99.
- **Por qué:** un extra barato y lógico lo coge mucha gente; uno caro (14,99 en un producto de 24,99) queda absurdo y frena la compra entera.
- **Arreglo:** Outlier-Whop: «recalcula los extras de mi tienda con el precio X» (se recalculan solos con la fórmula). Shopify: kit de Outlier (los extras son productos aparte) o la app de packs/upsell. Otra: productos añadidos.

### C4 · Regalo sorpresa gratis · MEDIO
- **Bien:** «+ FREE Surprise Gift» en cada pack (y «N FREE Surprise Gifts» en el carrito según unidades). El texto del regalo se queda genérico (sorpresa) y no promete nada concreto.
- **Shopify:** el regalo no debe ser un producto a 0 publicado (se puede «comprar» suelto, con envío gratis). Va como propiedad de la línea del pedido (así lo hace el kit) o con una app de regalo.
- **Cómo se mira:** capturas de los packs y del carrito; en Shopify, «Otros productos publicados» con precio 0,00.

### C5 · Botón con el total · BAJO
- **Bien:** «Add to cart · $44.99», que sube al marcar extras o cambiar de pack.

### C6 · Urgencia verdadera · ALTO (CRÍTICO si hay contadores o stock inventados)
- **Bien:**
  - El temporizador guarda el plazo **por visitante**: al recargar sigue contando, no vuelve a empezar (el script lo comprueba: «sigue contando al recargar» ✅ / «VUELVE A EMPEZAR» ❌). Si la oferta se renueva, el texto lo dice con honestidad («Next offer refresh in» o el texto neutro «SALE ENDS IN» de una oferta que existe).
  - El texto de campaña es el de **ahora** (nada de «Black Friday» en enero ni «Cyber Monday» una semana después).
  - Nada de «23 people are viewing this», «Only 3 left», «Sold 47 in the last 24 h» que se inventa o cambia al recargar (el script lo compara: «cambian al recargar: sí» = inventado).
- **Por qué:** la gente lo nota (recarga y ve el mismo reloj), resta confianza; los contadores y el stock inventados son publicidad engañosa (en EE. UU., la FTC persigue las tácticas de urgencia falsa y las reseñas falsas).
- **Arreglo:** Outlier-Whop: viene bien (plazo guardado por visitante; banner de temporada solo si es verdad). Shopify: una app de cuenta atrás con «evergreen» por visitante (que guarde el plazo) y quitar las apps de «X personas viendo» o de stock falso. Otra: igual.

### C7 · Modelos y tallas bien resueltos · MEDIO (si el producto los tiene)
- **Bien:** «Choose your design» con miniatura de cada modelo; al elegir, cambia la foto; en los packs de 2 y 3 se pueden mezclar diseños; las tallas no vienen preseleccionadas y, si falta elegir, el botón avisa («Select a size»).
- **Cómo se mira:** capturas de los packs; Shopify: «Opciones» y variantes en el resumen (¿alguna AGOTADA?).

### C8 · Entrega estimada y logos de pago bajo el botón · BAJO (nivel tienda perfecta)
- **Bien:** «📦 Order today — estimated delivery between Dec 15 and Dec 21» con fechas que salen de los plazos reales, y una fila de logos de pago (Apple Pay, G Pay, Visa, Mastercard, Amex). En campañas con fecha (Navidad), que la fecha estimada sea verdad; si ya no llega a tiempo, se dice.
- **Arreglo:** Outlier-Whop: mejora sobre la plantilla («añade la fecha estimada de entrega y los logos de pago bajo el botón»). Shopify: bloque de texto/app de fecha estimada y el bloque de iconos de pago del tema. Otra: igual.

### C9 · Pop-up de bienvenida con un código real · BAJO (opcional)
- **Bien:** «Get 5% off your first order» con un código que existe y funciona en el checkout, que sale tarde y no tapa el carrito; los emails van a una lista para mandar el recordatorio de carrito.
- **Nunca:** un código que no existe o una ruleta con premios que no se dan.

---

## D · Confianza (peso 15)

### D1 · Reseñas: solo reales · CRÍTICO si hay señales de que no lo son; BAJO si no hay ninguna (tienda nueva)
- **Bien:** reseñas de **sus clientes de verdad**, importadas del export de su app de reseñas (Judge.me, Loox, Okendo, Stamped, Yotpo). Primero las que tienen foto; «Verified buyer» solo donde consta la compra; la nota y el número salen de ellas. Sin reseñas reales, **no se enseñan estrellas** (es lo correcto).
- **Señales de que no son reales** (se dicen tal cual, sin acusar: «esto parece…»): el número de reseñas es enorme para una tienda recién abierta; todas de 5 estrellas con textos de la misma plantilla; reseñas de otro producto o en otro idioma; fotos de AliExpress; las «reseñas de ejemplo» que traen algunas apps o plantillas (en la plantilla de Outlier, `sampleReviews` tiene que ser `false`: el resumen lo dice); el mismo texto repetido en varios nombres.
- **Por qué:** las reseñas falsas se notan, generan disputas y son ilegales en EE. UU. (la FTC las multa). Las reales, aunque sean 5, venden más que 500 inventadas.
- **Cómo conseguirlas (lo que sí se recomienda):** escribir a cada comprador unos días después de la entrega pidiendo una foto y dos líneas (las apps de reseñas lo hacen solas por email); responder las malas con educación. Nunca pagar por reseñas positivas ni regalar a cambio de 5 estrellas.
- **Arreglo:** Outlier-Whop: «importa mis reseñas de este CSV» (`import_reviews.py`: descarta las importadas de AliExpress, los duplicados y las que no tienen señal de compra). Si vende solo en Whop, un CSV con autor, nota, texto, fecha, número de pedido y foto de sus clientes reales también vale (`--app generic`). Shopify: app de reseñas (Judge.me tiene plan gratis) con el email de petición automático. Otra: igual.
- **Nunca** propongas escribirlas, traducirlas, generarlas, copiarlas de otra tienda o de AliExpress, ni generar fotos o avatares.

### D2 · Garantía de 30 días visible y verdadera · ALTO
- **Bien:** bloque «30-Day Money-Back Guarantee» con foto del producto, sello redondo «30 DAYS» y 3 checks («Full refund within 30 days of delivery» · «Damaged or incomplete? Free replacement» · «Friendly support at <email>»), y la misma garantía en la política de reembolsos.
- **Por qué:** quita el miedo a comprar a una marca que no conoce.
- **Cómo se mira:** resumen «garantía»; capturas; política de reembolsos.
- **Arreglo:** Outlier-Whop: viene. Shopify: kit de Outlier o una sección de imagen con texto. Otra: igual. Que la política diga lo mismo.

### D3 · Cuatro insignias bajo el botón · MEDIO
- **Bien:** 🚚 Free worldwide shipping · 🔒 Secure checkout (o el plazo de entrega) · 🎁 Free gift with every order · 🛡️ 30-day money-back guarantee. Verdaderas.

### D4 · Plazos realistas y los mismos en todas partes · ALTO
- **Bien:** preparación + envío reales del proveedor (p. ej. «2–4 + 6–10 business days»), iguales en la ficha, la FAQ, las políticas, el checkout y la página de gracias. Si el producto no se fabrica por encargo, no se dice «made to order» ni «production».
- **Por qué:** un plazo que no se cumple = emails de «¿dónde está mi pedido?», disputas y congelación de cobros (Whop y los procesadores miran mucho los primeros pedidos).
- **Cómo se mira:** resumen «plazos» (y los de la plantilla, leídos de su configuración); desplegable «Production & shipping»; políticas.
- **Arreglo:** Outlier-Whop: «cambia los plazos a X + Y días» (actualiza ficha, políticas y gracias a la vez). Shopify: textos del tema + Settings → Policies → Shipping policy. Otra: igual.

### D5 · FAQ con las dudas reales · MEDIO
- **Bien:** 6-7 preguntas: qué incluye · si es seguro (si aplica) · «Is it the same product in every pack?» · métodos de pago · «When will it arrive?» · «Can I cancel my order?» · «Is this official merchandise?» (si es de un personaje o marca, con la respuesta **verdadera**).
- **Cómo se mira:** resumen «FAQ=N»; capturas.

### D6 · Desplegables cerrados al cargar · BAJO-MEDIO
- **Bien:** What's in the box? · How it works · Production & shipping · Free gifts & add-ons · 30-day money-back guarantee · Questions about your order?, todos cerrados (que la página no sea un muro de texto).

### D7 · Bloque destacado con los pasos 1-2-3 · BAJO
- **Bien:** una frase grande del nicho (tagline), un párrafo corto y los 3 pasos de uso con foto.

### D8 · Contacto y seguimiento · MEDIO
- **Bien:** formulario de contacto que funciona + email de soporte visible («we'll reply within 24–72 business hours») + «Track your order». Un email con el dominio de la marca da más confianza que uno personal, pero un gmail vale para empezar.
- **Cómo se mira:** resumen «email», «seguimiento»; capturas del pie.
- **Arreglo:** Outlier-Whop: viene. Shopify: página de contacto del tema + una app o página de seguimiento (Shopify ya manda el enlace por email). Otra: igual.

### D9 · Políticas completas y verdaderas · ALTO
- **Bien:** envíos, reembolsos/devoluciones, privacidad, términos y contacto (y aviso legal si el negocio está en la UE), enlazadas en el pie **y en el checkout**, con los plazos, la garantía y el tipo de producto reales.
- **Por qué:** los procesadores de pago, Meta y los clientes las miran; sin ellas, más disputas y riesgo de que bloqueen cobros.
- **Cómo se mira:** resumen «Enlaces a políticas»; Shopify: «Políticas de Shopify» (FALTA/VACÍA = no salen en el checkout); plantilla: «Páginas legales».
- **Arreglo:** Outlier-Whop: vienen (revisar que digan la verdad: `policies.products`, `madeToOrder`). Shopify: Settings → Policies (rellenar las cinco; Shopify ofrece plantillas, adaptarlas) — si solo están como páginas, el checkout no las enlaza. Otra: páginas + enlaces en el pie.

### D10 · Nada falso en la tienda · CRÍTICO
- Ni «As seen on», ni sellos de seguridad inventados, ni «Official» si no lo es, ni direcciones de oficinas que no existen, ni «#1 best seller» sin base, ni «Free shipping» si luego se cobra.

---

## E · Carrito y checkout (peso 15)
Capturas `movil-carrito.jpg` y `movil-checkout-0N.jpg`.

### E1 · Carrito claro · MEDIO
- **Bien:** carrito lateral con el pack, el regalo («N FREE Surprise Gifts»), los extras marcados, la línea «Discount (X% OFF) −$Y», el total y UN botón «Checkout» grande. Un solo pack (al cambiar de pack se sustituye).
- **Cómo se mira:** resumen «Texto del carrito»; `cart.js` en Shopify.

### E2 · Shipping Protection desmarcada en el carrito · ALTO si entra sola en el carrito
- **Bien:** «Shipping Protection» en el carrito con interruptor **apagado** por defecto, ≈ precio × 0,09 (entre 2,99 y 9,99), con el precio debajo del nombre; al activarla, el total cambia al momento. Es el único extra del carrito (la Mystery Box va en los packs, no aquí).
- **Por qué:** cobrar algo que el cliente no ha marcado es una sorpresa que acaba en abandono o en disputa; desmarcada, la coge una buena parte igualmente.
- **Cómo se mira:** resumen «Shipping Protection marcada de serie» y «⚠ La protección de envío ENTRA SOLA en el carrito».
- **Arreglo:** Outlier-Whop: viene bien. Shopify: en la app de protección (Route, Seel, Navidium…) o del carrito, desactiva «añadir por defecto»; precio proporcional. Otra: igual.

### E3 · Temporizador del carrito · BAJO
- **Bien:** «Your cart is saved for 04:59». «Reserved» solo si de verdad reserva stock.

### E4 · Precio final = precio visto · CRÍTICO si hay sorpresa
- **Bien:** envío gratis de verdad (si la tienda lo dice) e impuesto incluido en el precio: el total del checkout es el mismo que el del carrito.
- **Por qué:** el mayor motivo de abandono en el checkout es un coste que no esperaba.
- **Cómo se mira:** checkout (total, «Shipping», «Taxes»); si el checkout pide la dirección para calcular el envío, el script no la escribe: mira las tarifas en Shopify con el usuario (Settings → Shipping and delivery / Markets) o pregúntale.
- **Arreglo:** Outlier-Whop: el impuesto va incluido en el precio (`tax_type inclusive`); quién lo gestiona es decisión suya. Shopify: tarifa de envío gratis en **cada mercado** (Settings → Shipping and delivery; con Markets, la tarifa va por mercado) y «Include tax in prices» si vende con impuestos incluidos. Otra: igual.

### E5 · Pagos rápidos: Apple Pay, Google Pay y tarjeta · ALTO
- **Bien:** Apple Pay y Google Pay activos y verificados en el dominio de la tienda (en el móvil mucha gente solo compra así), tarjetas, y PayPal si se puede; en Shopify, Shop Pay. Klarna/Afterpay ayudan en precios altos.
- **Cómo se mira:** resumen «Archivo de Apple Pay del dominio» (200 = verificado), «botones exprés vistos» en el checkout (Chrome no enseña Apple Pay: solo sale en Safari; el archivo del dominio es la prueba), logos de pago.
- **Arreglo:** Outlier-Whop: Apple Pay se solicita en el dominio (`--apple_pay` al crear el dominio; «conecta mi dominio con Apple Pay y píxel»); PayPal se activa en el panel de Whop de cada negocio; Klarna/Afterpay: Settings → Payments → Offer financing. Shopify: Settings → Payments → Shopify Payments → Wallets (Apple Pay, Google Pay, Shop Pay) + PayPal. Otra: Stripe con Apple Pay/Google Pay y verificación del dominio.

### E6 · Cada visitante paga en su moneda · MEDIO (ALTO si mucho tráfico de Europa o Reino Unido)
- **Bien:** dólares en EE. UU., euros en Europa, libras en Reino Unido, redondeados a ,99, y la **misma** moneda en la ficha, el carrito, el checkout y la oferta de después de pagar. Los precios base, en USD.
- **Cómo se mira:** el script entra desde el país de quien lo ejecuta: mira en qué moneda salen los precios (y en Shopify, «Moneda que ve este visitante»). Si entras desde Europa y ves dólares, no hay moneda por visitante.
- **Arreglo:** Outlier-Whop: viene (por país). Shopify: moneda base USD; Settings → Markets: mercado de Europa en EUR y de Reino Unido en GBP (necesita Shopify Payments) con redondeo a ,99. Otra: conversor de moneda que cobre en esa moneda (no solo que la enseñe).

### E7 · Idioma · BAJO
- **Bien:** inglés de EE. UU. por defecto (o el idioma del mercado). La plantilla trae además español y alemán en el selector. En Shopify, la app gratuita «Translate & Adapt» si vende en otros idiomas.

### E8 · Checkout de una página y sin fricción · MEDIO
- **Bien:** en el móvil: logo → resumen del pedido visible → contacto → envío → pago; el **teléfono con prefijo** (lo piden proveedores y transportistas); abierto a todos los países a los que vende; sin campos de más; botón final con el total.
- **Por qué:** cada campo de más o cada error es gente que se va; sin teléfono, hay pedidos que el transportista no entrega.
- **Arreglo:** Outlier-Whop: viene (checkout dentro de la web, teléfono obligatorio). Shopify: Settings → Checkout → «Shipping address phone number: Required»; mercados abiertos. Otra: igual.

### E9 · Nada raro en el carrito · BAJO-MEDIO
- **Bien:** los extras no se pueden comprar solos; no hay productos sueltos que no tocan («Free shipping» a 0, regalos a 0) visibles en la tienda.

---

## F · Post-purchase (peso 10)
Detalle completo: `references/post-purchase.md`.

### F1 · Oferta de un clic después de pagar · ALTO (es regla base del método)
- **Bien:** nada más pagar, en la página de confirmación, una oferta que se cobra **con un clic con la misma tarjeta, Apple Pay o Google Pay, sin volver a pedir datos**: 1) otra unidad a ≈ 62 % del precio (preseleccionando el otro diseño si hay modelos), y si dice que no, 2) la Mystery Box a su precio; durante ~20 minutos; va en la misma caja.
- **Por qué:** sube el ticket medio sin tráfico extra; en las tiendas del método ha dado ventas de más desde el primer día.
- **Cómo se mira:** desde fuera no se ve sin comprar. Plantilla de Whop: el resumen dice `post-purchase=…` (la configuración, leída del código) y «ruta post-purchase en el código: sí/no»; `unit: 0` o `null` = apagada. Shopify: busca apps de post-purchase en «Apps detectadas» (AfterSell, ReConvert, Zipify OCU…); si no aparece, pregúntaselo (❔).
- **Arreglo:** ver `references/post-purchase.md`.

### F2 · Adaptada a su tráfico · MEDIO
- Ver `references/post-purchase.md` §3.

### F3 · Página de gracias útil · BAJO
- **Bien:** número de pedido, plazos reales, que llegará un email con el seguimiento, y el email de soporte.

---

## G · Técnico (peso 10)

### G1 · Dominio propio · ALTO si vive en `.whop.site` o `.myshopify.com`
- **Bien:** un dominio con el nombre de la marca (`.com`, `.store`, `.shop`), `http://` → `https://`, y `www` que redirige al principal.
- **Por qué:** un subdominio de la plataforma parece provisional; además, Apple Pay y el píxel van ligados al dominio.
- **Cómo se mira:** resumen «Dominio».
- **Arreglo:** Outlier-Whop: «conecta mi dominio <dominio> con Apple Pay y píxel» (compra en Whop o en un registrador; Claude pone los DNS). Shopify: Settings → Domains → Buy new domain / Connect existing. Otra: el panel de su hosting.
- Ojo con la renovación automática del dominio: que el usuario sepa cuándo caduca.

### G2 · Apple Pay y píxel en el dominio · MEDIO
- **Bien:** archivo de Apple Pay del dominio servido (resumen: HTTP 200); píxel activo: en Whop, el píxel del dominio (`t.whop.tw` en «Dominios de terceros»); en Shopify, la app de Facebook & Instagram (Meta) y la de TikTok si usa TikTok.
- **Por qué:** sin píxel no sabe cuántas visitas le llegan ni puede crear públicos; sin Apple Pay, pierde compras en iPhone.
- **Cómo se mira:** resumen «Píxeles en el HTML / que se dispararon» (si había aviso de cookies, puede que no se disparen hasta aceptar: no lo des por ausente sin mirar el HTML).
- **Arreglo:** Outlier-Whop: `whop domains update <dom_…> --apple_pay '{}' --pixel '{}'` (lo hace la skill). Shopify: apps «Facebook & Instagram» y «TikTok» (canales de venta) y Shopify Payments para Apple Pay. Otra: el código del píxel en la cabecera.

### G3 · Móvil sin fallos · CRÍTICO si algo impide comprar; MEDIO si es visual
- **Bien:** sin desborde lateral (la página no se mueve de lado), sin imágenes rotas, sin errores de JavaScript que rompan el botón o el carrito, sin texto cortado, botones grandes.
- **Cómo se mira:** resumen «Desborde horizontal», «ROTA», «Errores de JavaScript», «Peticiones que FALLAN». Un 401 a `/sf_private_access_tokens` en Shopify es normal (no es un fallo).

### G4 · Una tienda de UN producto · MEDIO
- **Bien:** la portada es la ficha (o lleva directa a ella); no hay colecciones vacías, productos de otros nichos ni extras visibles como productos sueltos en `/collections/all` o en la búsqueda.
- **Cómo se mira:** Shopify: «Otros productos publicados»; menú de la tienda.
- **Arreglo:** Shopify: ocultar los extras del canal Online Store si no hacen falta publicados, o redirigir sus fichas a la portada (lo hace el kit). Otra: igual.

### G5 · Título, descripción y vista previa del enlace · ALTO si son de otra tienda u otro producto; MEDIO si faltan
- **Bien:** `<title>` «Marca — qué es» (30-60 caracteres), meta description de una frase, **og:image y og:title** (es la tarjeta que sale cuando la respuesta automática manda el enlace por DM en Instagram, o cuando alguien lo comparte), favicon con el logo.
- **Cómo se mira:** resumen «SEO» y «Textos de la vista previa del enlace»: léelos enteros. Pasa mucho que, al copiar un tema de otra tienda, el título, la descripción o la imagen de vista previa siguen siendo de la tienda anterior (otra marca, otro producto): es lo que ve quien recibe el enlace por DM y lo que sale en Google.
- **Arreglo:** Outlier-Whop: `meta.title` y `meta.description` («ponle título, descripción y la imagen de vista previa del enlace»). Shopify: Online Store → Preferences (título, descripción, imagen para redes sociales) + Settings → Brand (favicon). Otra: etiquetas `og:` en la cabecera.

### G6 · Tienda abierta y vendiendo donde llega su tráfico · CRÍTICO si está cerrada
- **Bien:** sin contraseña; envía a EE. UU. y a los países de donde le llegan las visitas (Shopify: `envía a N países`; mercados abiertos con envío gratis).
- **Arreglo:** Shopify: Online Store → Preferences → quitar la contraseña (necesita plan); Settings → Markets (abrir EE. UU. e Internacional con envío gratis). Whop: la plantilla vende a todo el mundo.

---

## H · Marca y redes (peso 10; consejo)
Solo se puntúa si te da su cuenta (y puedes verla o te la describe). Si no, la sección sale «— sin comprobar» y das H1-H4 como lista corta de comprobación; H5 (logo y color) se comenta igual.

### H1 · El mismo nombre en la cuenta y en la tienda · MEDIO
- **Bien:** el nombre de la tienda, el logo y el dominio son los de la cuenta de Instagram/TikTok (si la cuenta se llama «Nova Lamps», la tienda no puede llamarse «Bright Home Co.»). El enlace de la bio abre **la tienda directamente** en su dominio (no un árbol de enlaces con cinco opciones).
- **Por qué:** si al llegar ve otra marca, desconfía.

### H2 · Una sola keyword por cuenta · MEDIO
- **Bien:** la misma palabra en el CTA del vídeo, el caption y la bio («Comment "<KEYWORD>"»), aunque haya varios modelos o personajes; la respuesta automática del DM manda el enlace de la tienda (con buena vista previa: G5).

### H3 · Bio corta · BAJO
- **Bien:** 3-4 líneas de ~33 caracteres como mucho cada una (si no, se parten en el móvil), un emoji al principio de cada línea: qué es · beneficio · ángulo de regalo · CTA con la keyword. Sin precios ni promesas de salud.

### H4 · Foto de perfil = emblema · BAJO
- **Bien:** un emblema de marca sin texto, con los colores y símbolos del nicho, que se lea en un círculo pequeño. Nunca la foto del producto.

### H5 · Logo y color de la tienda coherentes · BAJO
- **Bien:** logo nítido y proporcionado (sin recuadro blanco que simule transparencia), un solo color de acento que encaje con el nicho, una sola familia tipográfica.
- **Cómo se mira:** captura 01 (cabecera), resumen «fuentes».

---

## Riesgos que se dicen en una línea (no restan nota)
- **Marca registrada en el nombre de la tienda o del producto:** algunos procesadores congelan cobros por productos de marca. Cómo reducirlo: nombre y logo de la tienda propios, y la marca fuera del nombre de la tienda. Decide él.
- **Whop, primeros negocios:** piden trackings, facturas y pruebas de entrega; subir los trackings desde el primer pedido evita congelaciones.
- **Alertas de contracargo con reembolso automático** (Whop): un pedido reembolsado así ya no se puede disputar. Que sepa que existe y dónde se cambia.
- **Tráfico de países que no compran:** si gran parte de las visitas viene de países que ven mucho y compran poco, se arregla en Instagram (restringir países, nicho más concreto de EE. UU.), no en la tienda (`references/embudo.md`).

## Lo que no se ve desde fuera (lista para el usuario; solo lo que aplique)
- Whop: identidad y cuenta bancaria verificadas en el panel del negocio (sin eso no puede retirar el dinero); Apple Pay del dominio en «active» (puede estar «pending»); PayPal activado; trackings subidos.
- Shopify: Shopify Payments activo (o el proveedor de pago); post-purchase instalado y funcionando; mercados con envío gratis; plan y contraseña.
- Las dos: que el email de soporte reciba y se conteste; que los plazos sean los del proveedor; que el producto que llega es el de las fotos.
