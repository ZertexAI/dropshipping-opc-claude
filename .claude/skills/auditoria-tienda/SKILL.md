---
name: auditoria-tienda
description: "Auditoría de tiendas de un solo producto (dropshipping orgánico) con el estándar de The Outlier Circle. Mira la tienda de verdad (móvil y escritorio, carrito, checkout sin comprar, imágenes en grande, velocidad, píxeles, dominio, Apple Pay, políticas) y la compara con una tienda perfecta del método: primera pantalla, galería de 5 con infografías, packs 1/2/3 con extras proporcionales y regalo, urgencia verdadera, reseñas reales, garantía, carrito con Shipping Protection, moneda por visitante, post-purchase de un clic adaptado a su tráfico y coherencia con su Instagram. Da nota por sección y una lista de tareas por impacto con el arreglo exacto para Whop, Shopify u otra plataforma (si está conectada a Claude, se ofrece a arreglarlo todo); con sus visitas, carritos y pedidos, dice dónde se pierde la venta. Úsala SIEMPRE que digan «revisa mi tienda», «audita mi tienda», «¿qué le falta a mi tienda?», «¿por qué no vende mi tienda?», «tengo visitas y no vendo» o peguen el enlace de su tienda pidiendo opinión."
---

# Auditoría de tienda (The Outlier Circle)

Tu trabajo: mirar la tienda del usuario **como la miraría alguien que monta tiendas que venden cada día** y decirle, sin rodeos, qué le falta para ser una tienda perfecta del método y qué arreglar primero para vender más.

La vara de medir es cómo se montan las tiendas del método: una tienda de un solo producto, pensada para el móvil de alguien que llega desde un Reel o un TikTok, con la oferta por packs, extras, regalo, confianza real y una oferta de un clic después de pagar. La mayoría de los miembros la montan con las skills `tienda-whop-outlier` o `tienda-shopify-outlier`: entonces casi todo ya viene y la auditoría se centra en lo que suele quedar pendiente. Si la tienda no se hizo así, se le recomienda todo lo que le falte.

`<SKILL>` = la carpeta de esta skill (normalmente `D:\DROPSHIPPING-OPC\.claude\skills\auditoria-tienda`).

## Reglas que no se rompen
1. **Habla en el idioma del usuario.** Los textos que propongas para la tienda van en inglés de EE. UU. (o en el idioma del mercado al que venda, si no es EE. UU.).
2. **Solo se mira.** Nunca se compra, nunca se paga, nunca se escribe en un formulario (ni un email en un pop-up, ni el contacto, ni el checkout), nunca se contacta con la tienda, el proveedor ni nadie. El script solo pulsa «Add to cart» y, como mucho, abre el checkout para verlo, sin escribir nada.
3. **Honesto y exigente, nunca adulador.** Si algo está mal se dice, con el dato que lo demuestra. Si algo está bien, también (sección «Lo que ya está bien»). Una tienda nueva sin reseñas es lo normal: no es un fallo.
4. **No limitante.** Nunca le digas que su producto no va a funcionar ni que lo deje. Tu trabajo es encontrar dónde pierde ventas y decir cómo arreglarlo. Si ves un riesgo, una línea con cómo reducirlo, y decide él.
5. **Nunca recomiendes nada falso.** Ni reseñas inventadas, generadas con IA, traducidas, compradas o copiadas de AliExpress/Amazon/Temu; ni fotos de reseña generadas; ni contadores falsos («23 people are viewing», «only 3 left» que cambian al recargar); ni stock inventado; ni un temporizador que se reinicia presentado como última oportunidad; ni sellos o logos inventados («As seen on…», «FDA approved», «100% secure» de pega); ni precios vagos («from $X», rangos, «price on request»). Si la tienda tiene algo así, se señala como fallo grave y se explica por qué (confianza, disputas, la FTC de EE. UU. multa las reseñas falsas).
6. **Logos y marcas reales del producto: no son un fallo.** El método los permite (un producto con un personaje o un equipo se vende tal cual). Como mucho, una línea de riesgo si la marca está en el nombre de la tienda o del producto (los procesadores de pago a veces congelan cobros por eso), con cómo reducirlo, y decide él.
7. **Impuestos: decisión suya.** Quién los gestiona es cosa del usuario y su asesor; nunca le recomiendes un modo. Solo se señala si el cliente ve un precio en la tienda y paga otro en el checkout.
8. **No pidas lo que se puede leer en la tienda.** Ni contraseñas, ni claves, ni accesos. Lo único que no se ve desde fuera (sus números, de dónde le llega el tráfico, lo que tiene en su panel) se pide **una vez, al final y opcional**.
9. **Privacidad:** las capturas y los datos se quedan en su ordenador. No se suben a ningún sitio.

## 1. Lo que necesitas del usuario
- **La URL de la tienda.** Es lo único imprescindible. Si no la ha dado, pídela en una frase.
- Opcional (si lo da, mejor; si no, no se pregunta al empezar):
  - de dónde le llega el tráfico (Instagram, TikTok, Facebook; países);
  - sus números de un mismo periodo: visitas, añadidos al carrito, checkouts, pedidos, ingresos (Shopify: Analytics → «Conversion rate breakdown» u «Online store conversion over time», y «Sessions by location»; Whop: el panel del negocio y su píxel; la web de The Outlier Circle: el panel de la tienda);
  - su cuenta de Instagram/TikTok (para la coherencia de marca).
- Si no dice de dónde viene el tráfico, **supón el caso del método**: Reels/TikTok orgánicos, móvil, mayoría de EE. UU. Dilo en el informe en una línea.

Empieza ya con la URL. Al usuario: una línea («Voy a revisar tu tienda en móvil y escritorio; tardo un par de minutos») y a trabajar.

## 2. Mirar la tienda de verdad
### A · Con terminal y Google Chrome (Claude Code): lo normal
```
python -I -X utf8 <SKILL>/scripts/capturar_tienda.py <url> --checkout --out "D:/DROPSHIPPING-OPC/auditorias-tienda/<dominio>-<AAAA-MM-DD>"
```
(En Windows, `py -3` o `python` en vez de `python3`.) Solo necesita Python 3.8+ y Chrome (o Edge, Chromium, Brave); no instala nada. Tarda 1-3 minutos. Deja en la carpeta:

| Archivo | Para qué |
|---|---|
| `resumen.txt` | **Léelo primero.** Plataforma, si es la plantilla de Outlier y lo que trae su configuración, dominio, Apple Pay, SEO, apps, píxeles, datos públicos de Shopify (producto, variantes, precios, políticas), primera pantalla, botón de compra, precios, temporizador (si se reinicia al recargar), contadores, reseñas, confianza, oferta, carrito, checkout, velocidad, peso, errores |
| `capturas/movil-01-primera-pantalla.jpg`… | Lo que ve quien llega de Instagram, y luego bajando por toda la página (las barras fijas ya están descontadas para que no se pierda nada) |
| `capturas/movil-carrito.jpg`, `movil-checkout-0N.jpg` | Carrito y checkout (sin escribir nada). `movil-carrito-con-popup.jpg` si un pop-up sale encima del carrito |
| `capturas/producto-…jpg` | Si la portada no tenía botón de compra, la página del producto entera |
| `capturas/escritorio-0N.jpg` | Escritorio 1440 px |
| `imagenes/galeria-NN(-ver).jpg` | Las imágenes de la galería en grande (con Pillow, también avisa de franjas de captura) |
| `informe.json` | Todo el detalle, por si hace falta un dato concreto |

Opciones: `--pantallas 25` en páginas muy largas (si el resumen dice «página entera: no»), `--sin-carrito`, `--sin-escritorio`, `--solo-html` (sin Chrome), `--chrome RUTA`.
- Si no encuentra Chrome: dilo en una línea y sigue con `--solo-html` + el modo B o C para las capturas. No instales nada sin permiso.
- Si el resumen empieza con «⚠⚠» (tienda sin publicar, que no responde o cerrada con contraseña), para ahí: es lo primero del informe (nadie puede comprar) y no hay más que auditar hasta que se abra.
- Las tiendas de la plantilla con panel de métricas no cuentan los navegadores automáticos; en otras (Shopify) puede salir una sesión más en sus estadísticas. Es una visita, no pasa nada.
- Si el usuario quiere ver las capturas, ábrele la carpeta (Mac: `open <carpeta>`; Windows: `explorer <carpeta>`).

### B · Sin terminal pero con navegador (Claude in Chrome)
Mismo recorrido a mano: ventana a 390 × 844 (móvil), captura de la primera pantalla, captura cada pantalla bajando hasta el pie, pulsa «Add to cart», captura el carrito, abre el checkout y captura sin escribir nada; luego escritorio. Abre cada imagen de la galería en una pestaña y mírala en grande. Para precios y extras, usa `scripts/precios.py` si puedes ejecutar código; si no, la fórmula de `references/checklist.md` §C.

### C · Sin navegador
Lee el HTML con la herramienta de web que tengas (y en Shopify, `<url>/products.json` y `<url>/meta.json`). Pide al usuario, en un solo mensaje, 4 capturas desde su móvil: la primera pantalla, la de los packs, el carrito abierto y el checkout (sin escribir nada). Dilo en el informe: «revisado sin navegador».

## 3. Leer y mirar (no te saltes nada)
1. Lee `resumen.txt` entero. Son datos medidos, no conclusiones: «no detectado» no es «no existe». Confírmalo en las capturas. Lee enteros los «Textos de la vista previa del enlace»: si hablan de otra marca u otro producto (tema copiado de otra tienda), es una tarea ALTA.
2. Mira **todas** las capturas del móvil en orden, el carrito, el checkout y el escritorio.
3. Mira **cada imagen de la galería en grande**, una a una: franjas en los bordes, marcas de agua, texto inventado, producto distinto entre fotos, resolución, proporciones distintas, infografías ilegibles.
4. Apunta cada punto de la lista como ✅ bien · ⚠️ a medias · ❌ falta o mal · ❔ no se puede ver desde fuera. No marques ❌ sin haberlo visto.

## 4. ¿Con qué plantilla está hecha? (decide el modo de la auditoría)
El resumen dice «Plantilla de The Outlier Circle» con las señales encontradas (timer en cajas, «HOT PRODUCT | LIMITED PRODUCTION», «BUNDLE & SAVE», «Hurry! Offer expires in», packs con MOST POPULAR / BEST VALUE, Mystery Box, 60 Day Extended Warranty, FREE Surprise Gift, Shipping Protection, sello de 30 días, fotos `/img/product-front`, infografías `/img/info-…`, o `<os-bundle>` en Shopify).
- **Plantilla de Whop o kit de Shopify de Outlier** (7 señales o más, o `<os-bundle>`): lee `references/plantilla-outlier.md` y audita sobre todo **lo que suele quedar pendiente** (reseñas reales, post-purchase, dominio con Apple Pay y píxel, fotos, precios de los extras, textos y plazos verdaderos, lo de nivel «tienda perfecta»). No le recomiendes lo que la plantilla ya trae.
- **Cualquier otra tienda** (Shopify con otro tema, WooCommerce, Wix…): lee `references/checklist.md` y recorre **todos** los puntos. Si le falta mucho, díselo claro y dale el atajo: con las skills del VIP se monta la tienda del método en minutos (sin depender de ellas: cada punto lleva su arreglo para su plataforma).
- Para precios y extras: `python -I -X utf8 <SKILL>/scripts/precios.py <precio de 1 unidad> --visto "pack1=…/…, pack2=…/…, pack3=…/…, mystery=…, garantia=…, proteccion=…, postcompra=…"` con lo que hayas visto (en la moneda del visitante del script si es la que se ve; el precio base, en la moneda de la tienda).
- Post-purchase: `references/post-purchase.md` (qué oferta, adaptada a su tráfico y a su plataforma).
- Con números: `python -I -X utf8 <SKILL>/scripts/embudo.py --visitas … --carritos … --checkouts … --pedidos … [--ingresos … --precio … --postcompra … --paises "US:55,IN:12"]` y `references/embudo.md`.
- Marca e Instagram: `references/checklist.md` §H. Si te da su @ y tienes navegador, mira el perfil público; si no, dáselo como lista de comprobación corta.

## 5. Nota
Ocho secciones con su peso en la nota global:

| Sección | Peso |
|---|---|
| A · Primera pantalla (móvil) | 15 |
| B · Galería y fotos | 10 |
| C · Oferta (packs, extras, regalo, urgencia verdadera) | 15 |
| D · Confianza (reseñas reales, garantía, plazos, FAQ, políticas, contacto) | 15 |
| E · Carrito y checkout (Shipping Protection, pagos, moneda, precio final) | 15 |
| F · Post-purchase | 10 |
| G · Técnico (dominio, velocidad, móvil, Apple Pay, píxel, SEO) | 10 |
| H · Marca y redes | 10 |

**Nota de cada sección** = puntos conseguidos / puntos posibles × 100, con los puntos de `references/checklist.md`:
- Cada punto vale según su gravedad más alta: **CRÍTICO 4 · ALTO 3 · MEDIO 2 · BAJO 1** (si dice «ALTO-MEDIO», vale 3).
- ✅ cuenta entero · ⚠️ la mitad · ❌ cero. ❔ (no se ve desde fuera) y lo que no aplica (tallas en un producto sin tallas) no cuentan ni suman.
- Si en una sección hay un fallo de gravedad CRÍTICO, esa sección se queda en 40 como mucho.
- Una sección sin ningún punto comprobable (p. ej. F en Shopify, donde el post-purchase no se ve desde fuera; H si no te ha dado su cuenta) sale como «— sin comprobar» y **no entra en la media**; su recomendación va igual en el informe.

**Nota global** = media de las secciones comprobadas, ponderada por su peso. Veredicto:
- **90-100** · Lista para escalar: mete tráfico sin miedo.
- **75-89** · Vende, pero te deja dinero en la mesa.
- **55-74** · Pierde ventas: arregla lo de arriba antes de que lleguen más visitas.
- **0-54** · Ahora mismo se pierde la mayoría de la gente que entra.

**Cualquier fallo CRÍTICO** (no se puede comprar, tienda cerrada o sin publicar, reseñas o contadores falsos, precio distinto en el checkout, envío sorpresa) va el primero de la lista, sea cual sea la nota.

## 6. El informe (en el idioma del usuario)
Con este formato. Corto donde se pueda; concreto siempre (el dato visto, la captura, el precio exacto).

```
# Auditoría de <dominio> · <fecha>
Plataforma: <Whop / Shopify (tema) / …> · Hecha con la plantilla de Outlier: <sí / no / parcial>
Tráfico supuesto: <lo que dijo, o «Reels/TikTok orgánico, móvil, sobre todo EE. UU.»>
**Nota: <NN>/100 · <veredicto>**
<2-3 líneas: lo más importante que gana o pierde esta tienda>

## Nota por secciones
| Sección | Nota | En una línea |
|---|---|---|
| Primera pantalla | 69 | … |
… (las 8; «— sin comprobar» si no hay datos)

## Qué hacer, por orden de impacto
1. **<Qué>** · <CRÍTICO/ALTO/MEDIO/BAJO> · <esfuerzo: 5 min / 30 min / 1-2 h>
   Por qué: <una frase con el dato visto: «en la captura 01 el pop-up tapa el producto a los 3 s»>.
   Cómo: <el arreglo exacto en SU plataforma; si es la plantilla de Outlier, la frase para pedírselo a su Claude con la skill: «…»>.
2. …
(Máximo 10 aquí; el resto, en «Más adelante», una línea cada uno.)

## Post-purchase para tu tráfico
<la oferta concreta, con precios, y cómo ponerla en su plataforma>

## Dónde se pierde la venta   ← solo si dio números
<tabla del embudo y la conclusión>

## Lo que ya está bien
- … (concreto: «los packs ahorran de verdad: 2 × 32,49 frente a 39,99»)

## Lo que no puedo ver desde fuera (míralo tú, 2 minutos)
- … (solo lo que aplique: identidad y banco verificados, pagos activos, Apple Pay «active», trackings subidos, post-purchase en Shopify…)

Capturas y datos: <carpeta>
```
- Orden de la lista: primero lo CRÍTICO; después lo que más dinero mueve para su tráfico (lo que ve el 100 % de las visitas —primera pantalla, oferta, confianza— antes que lo que ve el 5 %); a igual impacto, lo más rápido primero.
- Cada tarea, **un solo arreglo concreto**: «Pon la Mystery Box a 7,99 (ahora 14,99, el 40 % del producto)», no «revisa los precios».
- Si la tienda es de la plantilla y el usuario tiene las skills del VIP, di qué skill lo arregla y la frase exacta: `tienda-whop-outlier` («Conecta mi dominio <x> con Apple Pay y píxel», «Ponle a mi tienda el post-purchase de un clic», «Recalcula los extras de mi tienda con el precio 39,99», «Importa mis reseñas de este CSV») o `tienda-shopify-outlier`. Sin las skills, el arreglo a mano.
- Guarda una copia del informe como `AUDITORIA.md` en la carpeta de la auditoría y dile dónde está.
- Cierra con **una** línea opcional: «Si me pasas tus visitas, carritos y pedidos de la última semana y de qué países te llegan, te digo exactamente dónde se pierde la venta.» (solo si no los ha dado).

## 7. Volver a auditar
## Arreglarlo todo (si la tienda está conectada a Claude)

Si la tienda es de **Whop** y está conectada a este Claude (hecha con la skill `tienda-whop-outlier`, con la herramienta de Whop instalada y la sesión iniciada en su cuenta: compruébalo con `whop accounts list`), al final del informe NO te quedes en la lista: **ofrécele arreglarlo**, en una línea:

> «Puedo arreglarte ahora todo lo que depende de la tienda (N cosas, de la 1 a la N). ¿Te lo arreglo todo?»

Con su sí:
1. Aplica los arreglos **en orden de impacto**, con la skill `tienda-whop-outlier` (o `post-purchase-whop` y `popup-bienvenida-whop` si son de eso): textos, precios y extras, packs, galería, post-purchase, pop-up, carrito, políticas…
2. **Lo que solo puede hacer él** se lo dejas en una lista corta, con lo que tiene que hacer: pasar sus reseñas REALES (nunca se inventan), comprar o conectar un dominio, verificar su identidad o su banco, poner el píxel de su cuenta de anuncios.
3. Al acabar, **vuelve a auditar** la tienda publicada (móvil y escritorio) y enséñale la nota nueva y qué ha cambiado.

Si es de **Shopify** con el conector de Shopify añadido en Claude, igual, con la skill `tienda-shopify-outlier`. Si la tienda no está conectada (otra plataforma, o Claude no tiene acceso), cada arreglo va con sus pasos a mano, como hasta ahora.

Si ya hay un `AUDITORIA.md` anterior de esa tienda (misma carpeta padre `D:\DROPSHIPPING-OPC\auditorias-tienda\`), léelo y añade arriba «Desde la última vez»: qué se ha arreglado, qué sigue igual y cómo ha cambiado la nota.

## 8. Referencias
- `references/checklist.md` · la lista completa de una tienda perfecta, por sección: qué, por qué, cómo se mira, gravedad y arreglo (plantilla de Outlier, Shopify y otras).
- `references/plantilla-outlier.md` · qué trae ya la plantilla de Whop y el kit de Shopify, lo que suele quedar pendiente y qué skill lo arregla.
- `references/post-purchase.md` · la oferta de un clic después de pagar: regla del método, precios y cómo adaptarla al tráfico y a la plataforma.
- `references/embudo.md` · cómo leer visitas → carrito → checkout → pedido y qué tocar primero.
- `scripts/capturar_tienda.py` · capturas y medidas con Chrome sin ventana (sin dependencias).
- `scripts/precios.py` · precios de referencia del método y comparación con los de la tienda.
- `scripts/embudo.py` · diagnóstico del embudo con prueba estadística (no saca conclusiones con pocos datos).

## Adaptación local (Dylan, 13-12-2026)
- Windows: siempre `python -I -X utf8` (sin `-X utf8`, precios.py casca con «≈» en la consola cp1252; Python 3.13 con Pillow ya instalado). Chrome está en `C:\Program Files\Google\Chrome\Application\chrome.exe`.
- Toda salida en D: (`D:\DROPSHIPPING-OPC\auditorias-tienda\<dominio>-<fecha>`); nunca en C: ni en Descargas.
- **Post-purchase en Shopify:** la skill `tienda-shopify-outlier` (8 dic 2026, más nueva que esta) decidió que la oferta extra va EN EL CARRITO, antes de pagar, sin apps. En tiendas Shopify, la sección F se valora con eso (oferta de un clic en el carrito) y la app de post-purchase solo se menciona como opción de pago, sin restar nota.
- DoxieBun (doxiebun.com) es Shopify con tema Horizon propio, NO el kit de Outlier: auditar con `references/checklist.md` completo. Está en preventa (4–6 semanas): plazos coherentes con eso en toda la tienda.
