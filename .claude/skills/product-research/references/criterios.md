# El producto que buscamos (criterio OPC)

Buscamos productos físicos que **ya están vendiendo en orgánico** (reels de Instagram con CTA de venta) y donde todavía hay sitio para entrar. Mandan los números, no las opiniones. Si un producto falla un paso, se descarta y no se sigue mirando.

## Índice
1. El filtro, en orden
2. Cómo medir cada paso
3. Rasgos del producto ganador
4. Los 3 pilares OPC (comprobación final)
5. Dónde vive la audiencia
6. Qué se descarta y qué se avisa
7. Ejemplos para calibrar

---

## 1. El filtro (en este orden; si falla uno, fuera)

| Paso | Qué tiene que cumplir | «Casi» |
|---|---|---|
| 1. Volumen de posteo | Una cuenta sube **2 o más vídeos al día del MISMO producto** (14 o más reels en los últimos 7 días). | 10-13 reels en 7 días |
| 2. Viralidad reciente | Tiene un reel de **100.000 vistas o más** (mejor 200.000) publicado en los **últimos 10 días**. | — |
| 3. Comentarios por vista | **0,05 % o más** (0,5 comentarios por cada 1.000 vistas): mediana de sus reels de 20.000 vistas o más de los últimos 10 días. | 0,04 % |
| 4. Valor percibido | Precio de **40 $ o más** en su web (el precio tachado también cuenta) y aspecto de valer más de lo que cuesta. | — |
| 5. Hueco de mercado | Competidores contados en **inglés, español, alemán, italiano y francés**, y si varias cuentas son **del mismo dueño**. Tiene que quedar al menos un mercado libre o con hueco. | — |

- Vale la mejor cuenta que venda el producto: basta con que **una** cumpla los pasos 1 a 3.
- Un «casi» no descarta, pero se dice en la ficha (`filtro`).
- **El filtro no se rebaja nunca** para llegar al objetivo de productos del día. Si no llegas, se dice cuántos faltan y por qué.
- Cada descartado se apunta en `registro/productos.json` con su motivo y la cifra: «posteo 0,6 al día», «ratio 0,01 %», «28 $», «más de 100 cuentas activas en inglés».

## 2. Cómo medir cada paso

- **Pasos 1-3:** `python3 scripts/filtro.py perfiles.json meta.jsonl`. Las fechas salen del código del reel (no hace falta abrir cada reel) y los comentarios, de `ig_meta.py`. Si ig_meta está bloqueado, abre `/p/<código>/` de los 6-8 reels más recientes y lee me gusta y comentarios en la página.
  - Las cuentas con «Comment X» suelen dar 0,05-0,3 %; las de «link in bio», 0,01-0,03 %.
  - Los reels fijados salen los primeros en la cuadrícula: la fecha por código los coloca en su sitio.
- **Paso 4:** abre la web del enlace de la bio en Chrome y lee el precio (`get_page_text`). Muchas tiendas son Shopify o Whop. Si no hay web, el precio de los comentarios o «sin leer».
- **Paso 5:** 2-3 búsquedas por idioma con el nombre del producto y su función (`references/analisis.md`). Mismo dueño = misma web, misma bio, nombres gemelos en dos idiomas (`@marca` y `@marca.fr`) o una tienda con textos de otro producto.

## 3. Rasgos del producto ganador

- Se entiende en **1-3 segundos** sin explicar nada.
- Resuelve un problema visible o es un **regalo emocional**.
- Tiene un **comprador clarísimo que se etiqueta** en los comentarios: «sports moms», «dog mom», «nurse», «golf dad», «abuela».
- **Precio de regalo** (40-120 $) con aspecto de valer el doble.
- Admite un **formato de vídeo que se puede repetir a diario** con pequeños cambios (mismo concepto, distinto gancho).
- Producto físico con **CTA de venta** («Comment X», «link in bio»).

## 4. Los 3 pilares OPC (comprobación final)

Antes de dar un producto por bueno, pásalo por los tres pilares. El enfoque se declara antes de puntuar, porque el mismo producto puntúa distinto según el ángulo.

| Pilar | Peso | Mínimo |
|---|---|---|
| Efecto WOW: ¿para el scroll en 3 segundos? | 50 | 35 |
| Nicho pasional o emocional (producto + enfoque) | 30 | 18 |
| Valor percibido | 20 | 12 |

- 75 o más = testear · 60-74 = solo con diferenciación fuerte y poca saturación · menos de 60 = no.
- WOW por debajo de 35 = rechazo, aunque el total pase.

Esto no sustituye al % del artefacto (que sale de los datos de Instagram): sirve para no meter productos sin WOW que han tenido un viral de suerte.

## 5. Dónde vive la audiencia (modula el veredicto)

- **Nicho geográfico** (liga nacional, cultura local, vehículo típico): el mejor caso en orgánico; el algoritmo te sirve casi solo a ese país.
- **Nicho global concentrado** (anime, gaming, sagas, música): bueno, pero parte de las vistas se van a mercados que no compran. El contenido tiene que hablar el idioma y el contexto del mercado objetivo.
- **Problema universal** (dolor de espalda, ronquidos, postura): el más traicionero. Viraliza en países con mucha población y poco poder adquisitivo: millones de vistas y pocas ventas. Hay que anclar la audiencia (casa, tienda y acento del país, precio en su moneda). Si no hay ancla, se avisa en la ficha aunque puntúe alto.

## 6. Qué se descarta y qué se avisa

**Se descarta:**
- Productos digitales, servicios, cursos o cosas que no se pueden enviar.
- Cuentas de marca grande sin CTA de venta: se ve el producto, pero no es dropshipping orgánico.
- Productos ya enviados o descartados (`registro/productos.json`): no se repiten.
- Las cuentas de la persona (`tus_cuentas` de config.json) nunca cuentan como competencia: se marcan como `nuestra`.

**Se avisa en la ficha, pero no se descarta:**
- Si usa marcas, personajes o diseños con licencia (riesgo de que tumben vídeos o la cuenta).
- Si el producto es frágil o caro de enviar, o necesita certificación (eléctricos, cosmética, juguetes para bebés).
- Si es de temporada (Navidad, verano, Halloween): cuánto le queda.

## 7. Ejemplos para calibrar (no para mandar)

Mochila que se sella al vacío, mantas calefactables, bastón con asiento y secador de guantes para hockey o boxeo.

Rasgos comunes: se entienden al momento, tienen un comprador que se reconoce y un formato de vídeo que se repite cada día.
