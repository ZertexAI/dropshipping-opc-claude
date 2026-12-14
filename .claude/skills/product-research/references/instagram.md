# Leer Instagram con Chrome (método probado)

Todo se lee de la página, en una pestaña tuya, con la sesión de la cuenta de research. Nunca la API interna de Instagram (las llamadas por fetch a sus endpoints, además, las bloquea el clasificador de seguridad de Claude). Ritmo humano siempre.

## Índice
1. Abrir Instagram y comprobar la sesión
2. Guardar las funciones (pr_fn y pr_q)
3. El receptor: pasar datos de Chrome al terminal
4. Búsquedas: códigos de reels
5. De código a cuenta y caption: ig_meta.py
6. Perfiles: vistas de cada reel
7. Fechas sin abrir los reels
8. Explorar y Reels: candidatos nuevos
9. Fotos y portadas
10. Problemas conocidos

---

## 1. Abrir Instagram y comprobar la sesión
- `tabs_context_mcp` y después `tabs_create_mcp`: trabaja siempre en una pestaña nueva tuya. No toques las pestañas de la persona. Ciérrala al terminar.
- Navega a `https://www.instagram.com/explore/` y comprueba que hay sesión, por ejemplo con:
  ```js
  !!document.querySelector('a[href="/direct/inbox/"], a[href*="/accounts/activity"], svg[aria-label="Inicio"], svg[aria-label="Home"]') && !location.pathname.startsWith('/accounts/login')
  ```
- **Si no hay sesión:** en una conversación, pídele a la persona que conecte su cuenta de Instagram de research en Chrome (que inicie sesión ella) y espera. En la pasada automática, no sigas con Instagram y ponlo arriba del informe.

## 2. Guardar las funciones (una vez por pestaña)
Lee `scripts/pr_fn.js` y `scripts/pr_q.js` con Read y guárdalas en el `localStorage` de instagram.com con `javascript_tool`:
```js
localStorage.pr_fn = <texto de pr_fn.js como cadena JSON>;
localStorage.pr_q  = <texto de pr_q.js como cadena JSON>;
localStorage.pr_perf = '{}'; localStorage.pr_codes = '{}'; 'ok'
```
(Mete el texto con `JSON.stringify` para que no se rompa con las comillas.)

## 3. El receptor: pasar datos de Chrome al terminal
Instagram no deja hacer fetch a localhost, así que se navega a una página local que guarda los datos:
```bash
python3 scripts/receptor.py ~/product-research-opc/datos/recibido 8797 &
```
En la pestaña de Instagram:
```js
setTimeout(()=>{location.href='http://127.0.0.1:8797/recv/perfiles_<slug>#'+encodeURIComponent(localStorage.pr_perf)},100); 'ok'
```
Queda en `datos/recibido/perfiles_<slug>.json`. Después vuelve a `instagram.com` (el `localStorage` sigue ahí).
- Si el puerto está ocupado (`lsof -i :8797`), usa 8798 o 8799 en los dos sitios.
- Al acabar: `pkill -f receptor.py`.

## 4. Búsquedas: códigos de reels
- URL: `https://www.instagram.com/explore/search/keyword/?q=<búsqueda codificada>`
- Después: `await eval(localStorage.pr_q)` → guarda en `localStorage.pr_codes[búsqueda]` unos 60-70 códigos (6 scrolls) y devuelve `búsqueda:número`.
- Hasta 8 búsquedas por `browser_batch` (navigate + javascript_tool por cada una). Si un batch se corta, mira qué búsquedas ya están en `pr_codes` y sigue desde ahí.
- Pasa `pr_codes` con el receptor (`codigos_<slug>`) y saca la lista de códigos nuevos: `python3 scripts/codigos.py datos/recibido/codigos_<slug>.json datos/codigos_<slug>.txt --sin datos/meta_<slug>.jsonl`.

## 5. De código a cuenta y caption: ig_meta.py
```bash
python3 scripts/ig_meta.py codigos.txt meta.jsonl 3
```
- Saca, sin sesión (yt-dlp): cuenta, me gusta, comentarios, caption, fecha y miniatura. Reanuda solo si lo vuelves a lanzar.
- **Límite:** Instagram corta las lecturas anónimas a partir de unas 300-750 seguidas («rate-limit», «empty media response»). Para, sigue con lo leído y reintenta más tarde. 2-4 hilos como mucho.
- Resumen por cuenta para clasificarlas (reels, me gusta, captions de muestra): `python3 scripts/cuentas.py meta.jsonl`.
- Para encontrar cuentas no hace falta leerlo todo: con 200-300 códigos bien elegidos salen casi todas las cuentas de un producto.
- Plan B si ig_meta está bloqueado: en `/p/<código>/` el autor es el primer enlace con forma `/usuario/` dentro de `main`, y la portada está en `meta[property="og:image"]` (no la devuelvas con JS, ver §10).

## 6. Perfiles: vistas de cada reel
- URL: `https://www.instagram.com/<cuenta>/reels/`
- `await eval(localStorage.pr_fn)` → hasta 14 scrolls; guarda en `localStorage.pr_perf[cuenta]`: cabecera (bio, publicaciones, seguidores), enlaces de la bio y cada reel como `[código, vistas, fijado, portada]` (la portada solo en los de 50 mil o más). Devuelve `cuenta:reels:seguidores`.
- **Como mucho 8 perfiles por `browser_batch`**; con más, se corta. Si se corta, mira qué cuentas ya están en `pr_perf` y sigue.
- Pasa `pr_perf` con el receptor y calcula con `metricas.py`, `filtro.py` o `refrescar.py`.

## 7. Fechas sin abrir los reels
La fecha de publicación sale del código del reel (`scripts/igfecha.py`, error de ±1 hora, comprobado con más de 1.000 reels). Así se cuentan los reels de los últimos 7, 10 o 30 días sin abrir ninguno. Los scripts ya lo hacen solos.

## 8. Explorar y Reels: candidatos nuevos
- `instagram.com/explore/`: haz 3-5 scrolls y lee con JS los `a[href*="/p/"], a[href*="/reel/"]` con su posición en la cuadrícula; haz capturas a escala 0,5 y mira cuáles son productos. Abre `/p/<código>/` de los que lo parezcan: cuenta, me gusta, comentarios, caption y CTA.
- `instagram.com/reels/`: pasa 15-20 reels (flecha abajo), haz una captura de cada uno y apunta los de producto (cuenta y código de la URL).
- **Confirma QUÉ es el producto** mirando varias portadas de la cuenta: muchas veces lo que parece una cosa es otra (una «manta» que era un humidificador, una «taza» que era una maqueta que levita).

## 9. Fotos y portadas
- `python3 scripts/portadas.py perfiles.json <slug> --top 12 --producto <código>`: baja las portadas guardadas por pr_fn a `web/img/<slug>/` (360 px) y una como `producto.jpg`. Hazlo el mismo día: los enlaces caducan.
- Si ninguna portada enseña bien el producto: en el perfil, haz `computer zoom` de la casilla con `save_to_disk`, recórtala con Pillow y guárdala como `web/img/<slug>/producto.jpg`. Si la portada solo enseña la caja, abre el reel y captura a los 10-12 segundos, cuando ya se ve el producto.

## 10. Problemas conocidos
- **«[BLOCKED: Cookie/query string data]»:** la extensión bloquea los resultados de JS que llevan enlaces con `?`. Devuelve solo cifras y pasa los datos completos con el receptor. Para enseñar un texto con enlaces: `texto.replace(/\S*[?=&]\S*/g,'[url]')`.
- **En `/p/` no funciona `eval`** (la política de seguridad de la página lo bloquea): ahí escribe el JS directamente en `javascript_tool`.
- **El Explorar puede salir con 4 o 5 columnas:** saca la columna por la posición `left` de cada enlace, no con un ancho fijo.
- **Cuentas que cambian de producto:** una cuenta que vendía el producto puede haberse convertido en otra tienda. Si su bio o sus últimos reels ya no son del producto, fuera de la competencia (a `excluidas` con la nota).
- **Enlaces de vídeo que no abren:** con mucha lectura desde el mismo navegador, Instagram bloquea la carga directa de `instagram.com/reel/<código>/` y `/p/<código>/` (sale una página de error), aunque el reel exista. Con la cuenta delante, `instagram.com/<cuenta>/reel/<código>/`, abre siempre, y si la cuenta no coincide Instagram redirige a la buena. Por eso todos los enlaces de vídeo (artefacto, WhatsApp, informes) van con la cuenta. La plantilla del artefacto ya los monta así.
- **Varias sesiones a la vez** (otra ventana o persona usando la cuenta): Instagram corta antes. Ve más despacio.
