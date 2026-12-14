# Post-purchase de un clic

## 1. La regla del método
**Toda tienda lleva una oferta de un clic justo después de pagar.** Es regla base: en las tiendas del método ha dado ventas de más desde el día en que se puso, sin un euro más de tráfico.

Cómo es:
- Sale en la página de confirmación, nada más pagar, mientras el cliente aún tiene la tarjeta «en la mano».
- **Un clic** («Yes, add it · $27.99»): se cobra con **el mismo método de pago** (tarjeta, Apple Pay, Google Pay) **sin volver a pedir ningún dato**. Si el banco pide 3-D Secure, se confirma y vuelve.
- Va **en la misma caja** que el pedido («ships in the same box»): para el proveedor es parte del mismo pedido.
- Dos ofertas como mucho, en cadena: **1) otra unidad con descuento** y, si dice que no, **2) la Mystery Box** a su precio. Después, se acabó.
- Ventana corta y verdadera (~20 minutos): después ya no se ofrece.
- Una vez por oferta y pedido. Nunca marcada de antemano, nunca un cobro sin su clic.

## 2. Los precios por defecto
Con `python -I -X utf8 <SKILL>/scripts/precios.py <precio>`:
- **Otra unidad a ≈ 62 % del precio** (≈ 38 % de descuento), acabado en ,99. Con 44,99 → 27,99; con 39,99 → 24,99; con 24,99 → 15,99.
- **Mystery Box** a su precio de extra (≈ precio × 0,215): con 44,99 → 9,99.
- Si hay modelos o diseños, la unidad nueva viene con **el diseño que no compró** ya elegido («complete the set»).
- Moneda: la misma con la que acaba de pagar.

## 3. Adaptarla a su tráfico y a su producto
Elige UNA propuesta y di por qué, con sus datos. Si no hay datos, la de por defecto (caso del método: Reels/TikTok, móvil, EE. UU., compra por impulso, muchas veces para regalar).

| Lo que ves | Primera oferta | Si dice que no |
|---|---|---|
| **Caso del método** (la mayoría compra el pack de 1) | Otra unidad a ≈ 62 %: «Add a second one for a friend — ships in the same box» | Mystery Box |
| **La mayoría ya compra packs de 2 o 3** (ticket medio ≥ 1,6 × el precio) | El consumible o accesorio del producto, o la Mystery Box (ya tiene unidades de sobra) | Garantía ampliada |
| **El producto tiene consumible o recambio** (filtros, recargas, pilas, accesorio) | El recambio a su precio de extra (barato, lo coge mucha gente) | Otra unidad a ≈ 62 % |
| **Tiene varios modelos o diseños** | El otro diseño a ≈ 62 % («Complete the set») | Mystery Box |
| **Precio alto** (más de ~80 $) | Accesorio, garantía o Mystery Box (otra unidad es mucho dinero de impulso) | — |
| **Precio bajo** (menos de ~20 $) | «Add 2 more for $X» (2 unidades a ≈ 55-60 % cada una) | Mystery Box |
| **Temporada de regalos** (Navidad, San Valentín, Día de la Madre) | Otra unidad «as a gift», diciendo si llega a tiempo (verdad) | Mystery Box |
| **Mucho tráfico de Europa o Reino Unido** | La misma oferta, **en su moneda** (si la tienda no cobra en su moneda, arregla eso antes: `checklist.md` E6) | — |

Textos (inglés de EE. UU., cortos y verdaderos):
- Título: «Wait! Add a second one for 38% off» · «Complete the set: add <otro diseño>» · «Add a refill pack — ships in the same box».
- Debajo: «One click — no need to enter your details again. Ships in the same box. Offer ends in 19:42.» (con el tiempo real que queda).
- Botones: «Yes, add it · $27.99» y «No thanks».

## 4. Cómo se pone, según la plataforma
### Plantilla de Whop de Outlier
- Viene puesta desde la versión del 1 dic 2026: clave `upsell` de `tienda.json` = `{ unit, mystery, minutes }`. El resumen del script la lee del código (`post-purchase={unit:27.99,mystery:9.99,minutes:20}`).
- Si sale `null`, `unit:0` o «ruta post-purchase en el código: no» → actualizar la skill `tienda-whop-outlier` a la última versión y pedir: «Actualiza mi tienda a la plantilla nueva con el post-purchase de un clic» (si quiere otros precios: «pon el post-purchase a X y la Mystery Box a Y»).
- Una oferta con un extra propio (recambio) en vez de la Mystery Box es un cambio de código: pedírselo igual a su Claude con la skill.
- El extra se cobra como un pago aparte ligado al pedido (`metadata.parent`): al pasar pedidos al proveedor, el script de pedidos de la skill ya lo junta con su pedido.

### Shopify
- La página de después de pagar **solo la abre una app** (el kit de Outlier no lleva apps, así que no la trae). Apps conocidas de post-purchase de un clic: AfterSell, ReConvert, Zipify OneClickUpsell (todas tienen plan de pago o de prueba: el coste lo decide él).
- Pasos: instalar la app → crear una oferta «post-purchase» para los pedidos del producto principal → oferta 1: el mismo producto (1 unidad) con descuento (≈ 38 %, que dé el precio acabado en ,99) → oferta 2 si rechaza: Mystery Box → activarla → probarla con la **vista previa de la app** (nunca con una compra real).
- Ojo: el cobro de un clic solo funciona con métodos de pago que lo permiten (con Shopify Payments sí); la app dice con cuáles. Con el kit de Outlier, packs y modelos van en variantes y propiedades: comprueba que la oferta añade la variante «1 Unit» y, si hay modelos, que se elige el diseño.
- Alternativa sin app de un clic: oferta en la página de gracias con un código de descuento (más fricción: vuelve a pagar; vende menos).

### Otras plataformas
- WooCommerce: plugins de «one-click upsell» con Stripe/PayPal que cobran el método guardado.
- Web propia con Stripe: guardar el método del primer pago (`setup_future_usage`) y cobrar la oferta con el mismo, con el consentimiento del clic.
- Si no se puede cobrar en un clic, una oferta en la página de gracias con código es mejor que nada.

## 5. Cómo se mide
- **Aceptación** = ofertas aceptadas / pedidos. Orientativo: 5-15 %. Con 0 en más de 30 pedidos: la oferta no sale, no se entiende o no compensa.
- **Ticket medio** antes y después (`embudo.py --ingresos … --pedidos … --postcompra …`).
- En Whop: los pagos de post-purchase llevan el pedido padre en la metadata; en Shopify, la app da sus números.
