# Análisis de un producto: la ficha del artefacto

Cada producto es una página del artefacto «Product Research OPC». Tú escribes la **entrada** (lo que necesita criterio: qué es, qué cuentas son competencia, TAM, conceptos, enfoques, nicho…) y los scripts calculan las cifras y el % con una fórmula fija. Así todos los productos se miden igual y el % se puede actualizar cada día.

## Índice
1. Dos profundidades: rápida y completa
2. Los pasos, en orden
3. Qué va en cada campo de la entrada
4. Conceptos más virales (este producto y para adaptar)
5. TAM y hueco
6. El % de recomendación (lo calcula refrescar.py)
7. Comprobaciones antes de publicar

---

## 1. Dos profundidades

| | Rápida (pasada diaria, origen `claude`) | Completa (la manda la persona, origen `manual`) |
|---|---|---|
| Búsquedas en Instagram | 10-15 (2-3 por idioma) | 30-45 (producto y función en los 5 idiomas, variantes por comprador y otros nichos) |
| Perfiles leídos | hasta 25 cuentas | todas las que salgan (hasta unas 80) |
| TAM | usuarios de Instagram por mercado + una cifra del nicho si sale en 1-2 búsquedas | fuente oficial por mercado |
| Conceptos | de los 8-10 reels más vistos | de los 15-20 más vistos + conceptos para adaptar de otros nichos y productos parecidos |
| Nicho | CTA, emojis y hashtags con `nicho.py` | todo: callouts, sonidos, CTA en 5 idiomas, emojis y hashtags |

Las dos llevan **todas las secciones** de la ficha. La rápida tiene menos cuentas y fuentes, y lo dice en `limites`.

## 2. Los pasos, en orden

1. **Identifica el producto:** qué es, en una frase; la cuenta o reel de referencia; su web y su precio. Mira varias portadas para estar seguro de qué es.
2. **Slug:** minúsculas y guiones, por ejemplo `cojin-lectura-luz`. Si ya existe en `web/data.json`, es una actualización: no crees otro.
3. **Búsquedas** (`references/instagram.md` §4): nombre del producto y su función en inglés, español, alemán, italiano y francés; variantes por comprador («for dog moms», «für Golfer»); el mismo producto en otros nichos. Guárdalas en `productos/<slug>/busquedas.txt` para la actualización diaria.
4. **Códigos → cuentas:** `codigos.py` → `ig_meta.py` → `cuentas.py` (resumen por cuenta). Clasifica cada cuenta leyendo captions, bio y web:
   - `directa`: vende ESE producto;
   - `otro nicho`: el mismo producto con otro diseño o para otro público (en `nicho`: «Moto», «Gótico», «Gatos»…);
   - `indirecta`: un producto parecido o de la misma función;
   - `nuestra`: cuentas de la persona (`tus_cuentas` de config.json);
   - fuera (`excluidas`, con nota): ya no venden ese producto, son marcas sin venta o no son del producto.
   - `mercado`: el idioma en el que vende (`en`, `es`, `de`, `it`, `fr`) por captions, bio y dominio de la web (.de, .fr…).
5. **Perfiles** de todas las cuentas clasificadas con `pr_fn` (8 por batch) → receptor → `datos/recibido/perfiles_<slug>.json`.
6. **Portadas y foto:** `portadas.py perfiles.json <slug> --top 12 --producto <código>` (o captura con zoom).
7. **Captions para el nicho:** `nicho.py meta.jsonl --cuentas a,b,c` (las directas y las de otro nicho).
8. **TAM** (§5), **conceptos** (§4), **enfoques**, **plan** y **límites**: los escribes tú.
9. **Valor percibido /10:** precio frente a lo que aparenta (packaging, acabado, fotos). 8-10 = parece mucho más caro; 5-7 = acorde; menos de 5 = parece barato.
10. **Escribe la entrada** en `entrada/<slug>.json` (modelo: `assets/ejemplo-entrada.json`, sin el campo `_nota`).
11. **Mete y calcula:**
    ```bash
    python3 scripts/nuevo_producto.py entrada/<slug>.json --origen claude          # pasada diaria
    python3 scripts/nuevo_producto.py entrada/<slug>.json --origen manual --modo validar     # o --modo testeando
    python3 scripts/refrescar.py <slug> datos/recibido/perfiles_<slug>.json
    ```
    `nuevo_producto.py` imprime la lista de archivos para publicar; `refrescar.py` imprime el % y el veredicto.
12. **Publica** (`references/artefacto.md`) y manda las 3 líneas a WhatsApp (`references/whatsapp.md`).

## 3. Qué va en cada campo de la entrada

| Campo | Qué es |
|---|---|
| `slug`, `nombre`, `corto` | Identificador, nombre en español y texto corto del botón de arriba (2-3 palabras). |
| `sub` | Qué es, en una frase. |
| `ref` | Enlace de la cuenta o del reel de referencia (un reel, con la cuenta delante: `instagram.com/<cuenta>/reel/<código>/`). |
| `video` | El reel más visto del producto, en formato `https://www.instagram.com/<cuenta>/reel/<código>/` (va en el mensaje de WhatsApp). |
| `foto` | `img/<slug>/producto.jpg`. |
| `precio` | Precio de mercado con el tachado si lo hay: «59,99 $ (tachado 99,99 $)». |
| `filtro` | Una línea con los números que lo han hecho entrar: «@cuenta: 3,1 vídeos/día · 820 mil en 10 días · comentarios/vistas 0,11 % · 59,99 $». Los «casi», dichos. |
| `valor` | `[puntos de 0 a 10, "por qué"]`. |
| `mercados` | Uno por idioma: `id`, `nombre`, `banderas`, `paises`, `audiencia` (TAM del nicho con su cifra) e `ig` (usuarios de Instagram). Para productos de mascotas puedes usar `perros` y `gatos` en lugar de `audiencia`. |
| `fuentes_tam` | `[["texto con la cifra", "url"]]`. Sin fuente no hay cifra. |
| `cuentas` | `[{u, tipo, mercado, publico, nicho, web, precio, nota}]`. Las métricas las pone `refrescar.py`. |
| `otros_extra` | Cuentas vistas en una búsqueda pero sin perfil leído: `{u, nicho, mercado, vmax, seguidores, nota}`. |
| `libres` | Nichos donde nadie vende todavía el producto. |
| `conceptos`, `conceptos_adaptar` | Ver §4. |
| `enfoques` | Ángulos de venta: `{t, d, ej, estado}`. `estado`: «Funciona (≥1 M)», «Funciona (100 mil-1 M)» o «Poco probado». |
| `ganchos` | Textos de gancho reales con su reel: `{texto, u, v, fecha, code, img, concepto}`. |
| `nicho` | `callouts` [[texto, prueba]], `sonidos` [{n, a, d, p, uso}], `cta` [{palabra, n}], `cta_ejemplos` {en, es, de, it, fr: [..]}, `emojis` [[e, n]], `hashtags` [[h, n]], `captions` (nº leídos). |
| `plan` | 3-5 frases: qué haría ahora la persona (ver «Plan según el caso», justo debajo). |
| `excluidas` | Cuentas que no cuentan, con su motivo. |
| `limites` | Cómo se ha medido y qué no se ha podido leer. |

**Plan según el caso:**
- Pasada diaria y modo `validar`: mercado por el que entrar, enfoque, los 3 primeros conceptos a grabar y el riesgo principal.
- Modo `testeando`: lo que la competencia hace y la persona no (conceptos y enfoques), mercados libres para abrir otra cuenta, otros nichos para clonar la cuenta y lo nuevo de los últimos días.

**Textos de cara al público** (ganchos, CTA de ejemplo en cada idioma): como los escribiría una persona nativa de ese país, no traducidos palabra por palabra.

## 4. Conceptos más virales

Un **concepto** es el formato del vídeo, lo que pasa en él: «cola de gente con la caja en la tienda», «antes cutre de cartón → después el producto», «el perro conduce su coche de ensueño», «caja que se quema con una cerilla y dentro está el producto». El enfoque es a quién y por qué se vende; el concepto es cómo se graba.

**En este producto (`conceptos`):**
1. Junta los reels más vistos de las cuentas directas (las portadas que has bajado y sus captions).
2. Agrúpalos por concepto: qué pasa en el vídeo, no qué texto lleva.
3. Por cada concepto: `t` (nombre corto), `d` (qué pasa, en una frase), `v` (vistas del mejor reel), `n` (cuántos reels de la muestra lo usan), `ej` (2-3 reels: `{u, code, v}`), `img` (portada del mejor) y `como` (cómo grabarlo con el producto de la persona).
4. Ordénalos de más a menos vistas. Entre 4 y 8 conceptos.

**Para adaptar (`conceptos_adaptar`):** los conceptos que funcionan en el mismo producto con otro nicho y en productos parecidos, para llevarlos al nicho de la persona. Mismos campos, más `origen`: «Otro nicho: moto», «Producto parecido: humidificador de coche». En `como`, cómo se traduce a este producto. Entre 3 y 8.

Si no te da tiempo a escribirlos (pasada rápida con muchos productos), la ficha enseña sola los ganchos con su concepto y las cuentas de otro nicho o indirectas con su reel top. Pero en la ficha completa van siempre escritos.

## 5. TAM y hueco

- **Audiencia del nicho por mercado:** quién compra y cuántos son, con fuente oficial o seria (asociaciones del sector, institutos de estadística, federaciones, estudios de mercado). Ejemplos: dueños de perros por país, golfistas federados, enfermeras colegiadas, lectores habituales.
- **Usuarios de Instagram por mercado:** DataReportal (informe «Digital» del año) sumando los países de cada idioma.
- Busca con WebSearch; si en la ficha completa son muchos datos, lánzalo en paralelo con un agente que busque solo fuentes. **Si no hay fuente, pon «sin dato»: nunca una cifra inventada.**
- El hueco de cada mercado lo calcula `refrescar.py` con las cuentas activas del mismo producto: 0-1 activas = **Libre** · 2-10 = **Hueco justo: entrar ya** · 11-30 = **Hueco justo** · más de 30 = **Lleno**.

## 6. El % de recomendación (lo calcula refrescar.py)

| Parte | Puntos | Cómo |
|---|---|---|
| Hueco de mercado | /35 | 28 × disponibilidad del mejor mercado + 7 × disponibilidad en inglés (activas ≤2 → 1; ≤10 → 0,75; ≤30 → 0,45; más de 30 → 0,2) |
| Facilidad para viralizar | /35 | 35 × mín(1; 2,5 × cuentas con un reel ≥1 M / cuentas analizadas) |
| Momento | /20 | 20 × mín(1; 2,5 × cuentas nuevas de 21 días con un reel ≥1 M / cuentas nuevas) |
| Valor percibido | /10 | el que pones tú |

**75 % o más = testear ya · 50-74 % = testear con condiciones · menos de 50 % = no testear.** Cada día, con las cuentas releídas, el % sube o baja y queda en el historial.

Facilidad para viralizar, por cuenta (5 reels o más): viraliza casi todo = 50 % o más de sus reels pasan de 100 mil · a ratos = 15-49 % · le cuesta = 1-14 % · no viraliza = ninguno.

## 7. Comprobaciones antes de publicar
- Abre `web/` en local (`python3 -m http.server 8790 --bind 127.0.0.1` dentro de `web/`) y mira la tarjeta y la ficha en una pestaña tuya: foto, %, casilla correcta y que no falte ninguna sección.
- Ninguna cifra sin origen. Lo que no se ha leído pone «sin leer» o «sin dato».
- La foto enseña el producto (no solo la caja).
- Las cuentas de la persona están como `nuestra` y no cuentan como competencia.
