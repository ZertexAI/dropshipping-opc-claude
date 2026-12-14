# Dónde se pierde la venta (embudo)

Solo si el usuario da números. Si no los da, no los pidas al empezar: al final del informe, una línea ofreciendo el diagnóstico.

## 1. Los datos (todos del MISMO periodo y la misma tienda)
| Dato | Shopify | Whop (plantilla) |
|---|---|---|
| Visitas | Analytics → Sessions | El píxel del dominio / el panel de la tienda en la web de The Outlier Circle |
| Añadidos al carrito | Analytics → tarjeta «Conversion rate breakdown» o el informe «Online store conversion over time» → Added to cart | Panel de la tienda (carritos) |
| Checkouts | «Reached checkout» | Panel de la tienda (checkouts) |
| Pedidos e ingresos | Orders (sin pruebas ni reembolsos) | Panel del negocio en Whop → Payments |
| Países | «Sessions by location» | Panel de la tienda (países) |
| Post-purchase aceptados | La app | Pagos con pedido padre en la metadata |

Además, del lado de Instagram (no de la tienda): visitas de los vídeos, comentarios con la keyword y clics en el enlace. Sirven para saber si el problema está antes de la tienda.

## 2. El script
```
python -I -X utf8 <SKILL>/scripts/embudo.py --visitas 1200 --carritos 70 --checkouts 30 --pedidos 9 --ingresos 412.5 --precio 39.99 --postcompra 1 --paises "US:55,IN:12,GB:8"
```
- Calcula cada paso y lo compara con una horquilla **orientativa** para tráfico orgánico de vídeos cortos en móvil (no son números de nadie en concreto: sirven para saber dónde mirar):

| Paso | Bajo | Normal | Bueno |
|---|---|---|---|
| Visita → carrito | < 3 % | 3-8 % | > 8 % |
| Carrito → checkout | < 35 % | 35-60 % | > 60 % |
| Checkout → pedido | < 30 % | 30-55 % | > 55 % |
| Visita → pedido | < 0,8 % | 0,8-2 % | > 2 % |

- Solo marca un paso como «BAJO de verdad» si una tienda normal sacaría tan poco menos del 5 % de las veces (prueba binomial). Con pocos datos lo dice y no concluye. No inventes conclusiones donde el script dice «puede ser mala suerte».
- Ejemplo del método: 234 visitas y 0 intentos de pago a 59,99 $ → no es mala suerte; se tocó el precio (49,99 $).

## 3. Qué tocar según dónde se pierde
| Se pierde en… | Mira primero (secciones de `checklist.md`) |
|---|---|
| **Antes de la tienda** (muchas visitas del vídeo, pocos comentarios con keyword o pocos clics) | No es la tienda: CTA del vídeo, una sola keyword, respuesta al 100 % de los comentarios, el enlace del DM y la bio (H). |
| **Tráfico que no compra** (≥ 30 % de visitas de países que ven mucho y compran poco: Irán, Irak, Indonesia, Egipto, Bangladés, India, Arabia Saudí, Afganistán, Brasil, Filipinas, Turquía, Nigeria, Pakistán) | Restringir esos países en Instagram, nicho más concreto y ligado a EE. UU., textos y keyword en inglés. La tienda no lo arregla. |
| **Visita → carrito** | Primera pantalla (A), lo que promete el vídeo se ve en la tienda (A9), precio y oferta (C1, C3), confianza (D1-D4), velocidad (A10), pop-ups (A7). |
| **Carrito → checkout** | Sorpresas en el carrito (E2 protección metida sola, E4 envío), pop-up encima del carrito (A7), un solo botón claro (E1), precios raros al convertir (C2). |
| **Checkout → pedido** | Apple Pay / Google Pay (E5), moneda (E6), precio final igual al visto (E4), checkout sin fricción ni errores (E8). Si hay muchos pagos fallidos en el panel, es el procesador, no la tienda. |
| **Ticket medio ≈ precio de 1 unidad** | Packs (C1), extras proporcionales (C3), regalo (C4), post-purchase (F). |
| **Post-purchase con 0 aceptados en 30+ pedidos** | Que salga de verdad, precio (≈ 62 %), texto claro (`post-purchase.md`). |

## 4. Cómo se cuenta en el informe
- Una tabla corta con los pasos, el % y la horquilla.
- **Una** conclusión: dónde se pierde más y las 2-3 tareas de la lista que lo atacan (que suban a los primeros puestos de «Qué hacer»).
- Si los datos no cuadran (más checkouts que carritos, periodos distintos), dilo y pide los del mismo periodo.
- Nada de causalidad inventada: «con estos datos, lo más probable es…».
