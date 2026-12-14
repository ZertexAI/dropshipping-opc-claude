# Tiendas hechas con la plantilla de The Outlier Circle

La mayoría de los miembros montan su tienda con la skill `tienda-whop-outlier` (Whop) o `tienda-shopify-outlier` (Shopify), o con el botón de tienda de la web de The Outlier Circle, que usa la misma plantilla. Esas tiendas ya traen casi todo lo de `checklist.md`: **no se lo recomiendes otra vez**. Audita lo que suele quedar pendiente, comprueba que lo que trae sigue bien (textos verdaderos, precios, fotos) y propón lo de «nivel tienda perfecta».

## 1. Cómo se reconoce
- **Whop:** cabecera `x-whop-app` o dominio `.whop.site`, y las señales del resumen: barra «SALE ENDS IN» con el timer en cajas (HRS · MINS · SECS), «SAVE UP TO X%», ticker, «🔥 HOT PRODUCT | LIMITED PRODUCTION 🔥», «BUNDLE & SAVE», «Hurry! Offer expires in», «Buy 1, Get 1 Free Gift» / «Buy 2, Get 15% Off + Free Gift» / «Buy 3, Get 25% Off + Free Gift», MOST POPULAR / BEST VALUE, Mystery Box, 60 Day Extended Warranty, FREE Surprise Gift, Shipping Protection en el carrito, sello «MONEY-BACK GUARANTEE · RISK-FREE GIFT · 30 DAYS», «TRACK YOUR ORDER», fotos `/img/product-front…` e infografías `/img/info-box|how|why…`, checkout propio en `/checkout`.
- **Shopify (kit de Outlier):** el elemento `<os-bundle>`, clases `os-…`, los mismos textos (BUNDLE & SAVE, Hurry! Offer expires in…), packs como 3 variantes «1 Unit / 2 Units / 3 Units».
- Con 7 señales o más, es la plantilla. Con 4-6, puede ser una plantilla antigua o una copia cambiada: audita con `checklist.md` completo, pero sabiendo de dónde viene.

## 2. Lo que la plantilla de Whop ya trae (no lo recomiendes)
- Primera pantalla: barra de oferta con timer en cajas (el plazo se guarda por visitante), «SAVE UP TO X%» calculado, ticker con emoji del nicho, cabecera con menú, logo y carrito; galería de 5 pegada a la cabecera con flechas y miniaturas; botón naranja y **barra fija** de «Add to cart» en el móvil.
- Ficha: título completo, estrellas con la nota real (solo con reseñas), selector de diseño con foto y tallas sin preseleccionar (si las hay), packs 1/2/3 con la fórmula, «You save» y «SAVE X%» calculados, extras dentro del pack (Mystery Box, garantía de 60 días) con precios proporcionales, regalo sorpresa, botón con el total, mini reseñas reales, 4 insignias, desplegables cerrados, bloque destacado con pasos 1-2-3, bloque de garantía de 30 días con sello, FAQ, contacto, «Track your order», reseñas al final (primero las de foto).
- Carrito: «Your cart is saved for 04:59», pack + regalo + extras, **Shipping Protection desmarcada**, «N FREE Surprise Gifts», «Discount (X% OFF)», total y Checkout.
- Checkout propio dentro de la web (nunca manda a whop.com): resumen con la nota real, teléfono obligatorio con prefijo, impuesto **incluido** en el precio (el cliente paga lo que ve), tarjeta, Apple Pay, Google Pay…
- **Cada visitante paga en su moneda** (USD / EUR / GBP según el país, redondeado a ,99) en la ficha, el carrito, el checkout y la oferta de después de pagar.
- Idiomas: inglés por defecto, español y alemán en el selector.
- **Post-purchase de un clic** (desde la versión del 1 dic 2026): otra unidad a ≈ 62 % del precio y, si dice que no, la Mystery Box; 20 minutos; misma tarjeta sin pedir datos.
- Políticas (envíos, reembolsos, privacidad, términos, contacto, aviso legal) en `/pages/…`, `sampleReviews: false`, redirección de `http`/`www` a `https`, imágenes WebP optimizadas (~350 KB la página).

## 3. Lo que suele quedar pendiente (míralo siempre, en este orden)
Cada punto: cómo se ve en el resumen → qué pedirle a su Claude con la skill `tienda-whop-outlier` (o, si la montó desde la web de The Outlier Circle, en el chat de cambios de su tienda).

1. **Dominio propio con Apple Pay y píxel.** Resumen: «propio: no (subdominio de whop.site)», archivo de Apple Pay ≠ 200, sin `t.whop.tw` en «Dominios de terceros».
   → «Conecta mi dominio <dominio> a la tienda con Apple Pay y píxel» (si no lo tiene: «búscame un dominio para <marca> y dime el precio»; comprarlo cuesta dinero y lo decide él).
2. **Post-purchase.** Resumen: `post-purchase=null`, `{unit:0,…}` o «ruta post-purchase en el código: no» (tienda montada con una versión anterior de la plantilla).
   → Actualizar la skill a la última versión del canal del VIP y pedir: «Actualiza mi tienda a la plantilla nueva con el post-purchase de un clic». Los precios: `post-purchase.md`.
3. **Reseñas reales.** Resumen: sin nota ni número de reseñas (normal si es nueva). Si tenía una tienda en Shopify con reseñas reales, se importan. Si no, se consiguen de sus compradores (`checklist.md` D1).
   → «Importa mis reseñas de este CSV» (export de Judge.me, Loox, Okendo, Stamped o Yotpo; o un CSV de sus clientes de Whop con número de pedido). Nunca otra cosa.
4. **Fotos.** Mira las 5 en grande: franjas, una segunda foto que es el mismo encuadre ampliado (se nota repetida), infografías con el producto cortado o con texto que no se lee, un modelo sin foto propia.
   → «Cambia la segunda foto de la galería por esta» · «Rehaz la infografía How it works con estas fotos de los pasos» · «Quita las franjas de las fotos». Si tiene un generador de imágenes conectado, su Claude puede generar la segunda foto con su tope de créditos.
5. **Precios de los extras.** `precios.py` con su precio: tiendas antiguas tenían la Mystery Box fija (p. ej. 14,99 en un producto de 24,99).
   → «Recalcula los extras de mi tienda con la fórmula» (o «cambia el precio a X»: los extras se recalculan solos).
6. **Textos verdaderos.**
   - Plazos (resumen «plazos» de la configuración): ¿son los de su proveedor? Si no: «cambia los plazos a X + Y días».
   - ¿Su producto se fabrica por encargo? Si no, las políticas y la página de gracias no pueden decir «made to order» ni «production» («mi producto no se fabrica por encargo: corrige las políticas»).
   - Barra de oferta: si dice una campaña (Black Friday, Cyber Monday, Holiday Sale), que sea la de ahora; si no hay campaña, el texto neutro «SALE ENDS IN».
   - FAQ «Is this official merchandise?»: la respuesta tiene que ser la verdad.
7. **Pagos que se activan en el panel de Whop** (no se ven desde fuera): PayPal (lo activa él en el panel de cada negocio), Klarna/Afterpay (Settings → Payments → Offer financing), identidad y cuenta bancaria verificadas (sin eso no cobra). Van en «Lo que no puedo ver desde fuera».
8. **Vista previa del enlace.** El resumen suele decir `og:image=no`: la tarjeta del enlace en el DM sale pobre.
   → «Ponle a la tienda la imagen y el título de vista previa para cuando se comparte el enlace» (es un cambio de código: su Claude avisará de que toca la plantilla).
9. **Coherencia con la cuenta** (`checklist.md` §H): mismo nombre que el Instagram, enlace de la bio al dominio, una keyword.

## 4. Nivel «tienda perfecta» (lo que tienen las mejores tiendas del método además de la plantilla)
Son mejoras sobre la plantilla (cambian su código: su Claude avisará de que esa parte estaba probada). Recomiéndalas como prioridad MEDIA o BAJA, después de lo pendiente:
- **Vídeo en bucle en la galería** (2.º hueco) y en «How it works»: el producto funcionando de verdad.
- **3 viñetas con emoji bajo el título** (qué hace · qué incluye · listo para regalar).
- **Fecha estimada de entrega bajo el botón** («📦 Order today — estimated delivery between … and …»), calculada con sus plazos.
- **Logos de pago** bajo el botón (Apple Pay, G Pay, Visa, Mastercard, Amex).
- **Un extra propio del producto** dentro del pack si tiene consumible o accesorio (recambios, filtros, funda…), a su precio.
- **Banner de temporada verdadero** con emoji (🎄 HOLIDAY SALE ENDS IN…) que vuelve solo al texto normal cuando acaba la campaña.
- **Pop-up de bienvenida** con un código real del 5 % para la primera compra, que salga a los ~8 s y **nunca encima del carrito ni del checkout** (si el script lo ve encima del carrito, es una tarea).
- **Post-purchase con el extra propio** (p. ej. el recambio en vez de la Mystery Box) si encaja mejor.

## 5. Tiendas del kit de Shopify: lo que el kit no hace y suele faltar
El kit monta el mismo diseño sin aplicaciones, pero Shopify deja cosas al usuario. Mira:
1. **Tienda abierta:** guardada en su cuenta, con plan, **sin contraseña** (si `/password`: CRÍTICO).
2. **Pagos:** Shopify Payments activo (Apple Pay, Google Pay y Shop Pay salen de ahí). ❔ si no se ve.
3. **Moneda:** base en USD (si nació en EUR porque el país era España, se cambia en Settings → General antes de la primera venta); Markets con EUR y GBP y redondeo a ,99.
4. **Mercados con envío gratis** en EE. UU. e Internacional (si no, «Free worldwide shipping» no es verdad).
5. **Políticas en Settings → Policies** (el kit las crea como páginas; el checkout solo enlaza las de Settings): resumen «Políticas de Shopify: FALTA/VACÍA».
6. **Post-purchase:** el kit no lo trae (en Shopify la página de después de pagar solo la abren apps). Recomendarlo con una app (`post-purchase.md`); cuesta una cuota: decide él.
7. **Reseñas:** sin app no hay estrellas. Con una app de reseñas y solo reales.
8. **Fotos de los extras** en el checkout (salen con un hueco gris si no se les sube foto).
9. **Dominio** (Settings → Domains) y **píxel** (apps «Facebook & Instagram» y «TikTok»).
10. **Idiomas** (Translate & Adapt) y «Track your order» (no vienen en el kit; opcional).
