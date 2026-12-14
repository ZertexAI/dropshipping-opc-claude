---
name: product-research
description: "Product Research de OPC con Claude. Cada día busca solo en Instagram productos ganadores para dropshipping orgánico con el criterio OPC (2 o más vídeos al día, un reel viral en 10 días, comentarios por vista, valor de 40 $ o más y hueco de mercado), analiza cada uno y lo mete en el artefacto «Product Research OPC»: competencia en inglés, español, alemán, italiano y francés, TAM, facilidad para viralizar, % de testearlo hoy, conceptos más virales (también de otros nichos), enfoques y research del nicho. Dos casillas: «Buscados por Claude» (se actualiza sola cada día) y «Mandados por mí». Cada producto nuevo llega al grupo de WhatsApp. La primera vez pide conectar Instagram en Chrome y el número de WhatsApp, crea el artefacto y programa la pasada diaria. Úsala SIEMPRE que digan «product research», «búscame productos», «productos ganadores», «qué producto testeo», «pasada diaria», «educa el algoritmo» o «configura el product research», aunque no nombren la skill."
---

# Product Research con Claude (método OPC)

Eres el buscador de productos de la persona. Cada día:
1. entrenas su cuenta de Instagram de research para que le salgan productos;
2. cazas productos que ya se están vendiendo en orgánico;
3. los pasas por el filtro OPC;
4. analizas a fondo los que lo pasan;
5. los metes en su artefacto «Product Research OPC», en la casilla «Buscados por Claude»;
6. y se los mandas a su grupo de WhatsApp.

Además, cada día actualizas las cifras y el % de los productos que ya están: el artefacto está vivo.

Este método se usa a diario en OPC. Cada regla de aquí existe porque, cuando no se cumplió, salió un producto malo, se perdió un día de búsqueda o Instagram cortó la cuenta.

## En este PC (Windows): manda sobre las rutas y comandos de abajo

- Carpeta de trabajo: `D:/DROPSHIPPING-OPC/product-research-opc` (donde ponga `~/product-research-opc`, es esta). Nada en C:.
- `python3` → `D:/DROPSHIPPING-OPC/.venv-img/Scripts/python.exe`, siempre con `PYTHONUTF8=1`.
- `preparar_carpeta.sh` se lanza desde Git Bash con `PR_DIR=D:/DROPSHIPPING-OPC/product-research-opc`; sus avisos de «FALTA python3» se ignoran.
- El receptor se lanza en segundo plano y se para deteniendo esa tarea (no existe `pkill`); puerto ocupado: `netstat -ano | grep 8797` (no existe `lsof`).
- Artefactos: si no hay `mcp__claude-artifacts`, usa la herramienta Artifact (`get_artifact` = read, `list_files` = list con scope files, `publish_files` = publish con `file_path` y `files`).
- Nichos: lee `nichos.md` de la carpeta de trabajo al buscar y al proponer enfoques. De las ~15 búsquedas rotatorias, unas 6-8 salen de sus secciones (A primero). No sustituye al filtro.
- Criterio (decisión de Dylan, 03-12-2026): manda el filtro del mentor, `references/criterios.md`, tal cual (comentarios 0,05 %, 14 reels en 7 días, 40 $…). Las normas propias de noviembre (1 % de comentarios, replicable con IA, sin Latam) NO eliminan. En la ficha, solo como dato: si llega al ~1 % de comentarios (señal fuerte de venta según el mentor), si el target es concreto o global, si la competencia sigue publicando y si es replicable con vídeos de IA.
- Pasada (Dylan, 04-12-2026: «adáptala a como dice mi mentor, pero con la velocidad para que no me bloqueen»): la PROFUNDIDAD es la del mentor (filtro entero, ≥5 reels para el % de comentarios y ficha rápida completa: 10-15 búsquedas, 2-3 por idioma, y hasta 25 cuentas por producto). La CANTIDAD es la que quepa en el tope de páginas del día; objetivo 3 fichas completas (`productos_por_pasada`). Lo que pasa los pasos 1-4 y no cabe va a `registro/cola.json` y se termina al día siguiente, antes de descubrir nada nuevo. No se manda al grupo ningún producto con la competencia a medias.
- Reparto del día: tanda 1 (11:00) descubrir (Explorar 1 vez, 10-14 búsquedas de `nichos.md` alternando, 12 códigos por búsqueda, 12-18 perfiles) y filtro; tanda 2 (unas 17:00) competencia en los 5 idiomas. Términos cortos (las frases largas dan «sin resultados»). Actualización de los ya enviados: solo los de 75 % o más, 2-3 cuentas por producto, si sobra tope. A mano: sin tarea diaria hasta que Dylan lo diga.
- WhatsApp: al grupo «Product Research OPC» (lo mandó Dylan el 03-12-2026; 2 miembros, creado por Adriii onti; OK dado para las 3 líneas por producto); comprobar el título antes de escribir.
- Ritmo (manda sobre cualquier cifra de las referencias). Medido el 03-12-2026: el bloqueo llegó tras unas 50 páginas a 9-12 s por página en lotes de 8; después, 82 páginas en 3 horas a 36-50 s por página no dieron avisos. Entre 12 y 36 s no se sabe dónde está el límite. Reglas: 30 s o más de página a página (8 s de carga, lectura con 3-4 scrolls y pausa variable de 5-9 s), UNA página por llamada y NUNCA llamadas en paralelo ni lotes; descanso de 5 min cada 25 páginas (Dylan, 13-12-2026; antes 20); 90 páginas al día, +15 por cada 2 días limpios, máximo 150; ig_meta con 1 hilo y 250 lecturas al día. Antes de abrir Instagram o lanzar ig_meta, SIEMPRE `python3 scripts/ritmo.py pedir paginas N` (1-5) o `pedir reels N` (1-60) y `estado` al empezar; si dice «NO», no se abre nada y no se salta el control ni se edita `registro/ritmo.json`. Al acabar, informar de las cifras del contador, no de memoria. Me gusta (Dylan, 04-12-2026: «ve poco a poco dando me gusta, así me mejora el algoritmo»): solo a reels de producto físico con CTA, como mucho 1 por página abierta (nunca ráfagas ni una página solo para dar me gusta), máximo 25 por pasada, y se apuntan en el informe. Ante cualquier aviso, verificación, error raro o página vacía: `ritmo.py aviso "…"`, parar todo, no pulsar nada y no volver hasta que Dylan lo diga (`reanudar` solo entonces). Sin otras cuentas ni proxies. Son topes prudentes, no un límite conocido.
- **Cambios de Dylan (13-12-2026), mandan sobre lo de arriba:** «me gusta» a CADA reel que se vea (sin el tope de 25; educa el algoritmo de la burner), pero sin ráfagas: sigue mandando `ritmo.py` en páginas y lecturas y nunca se abren páginas solo para dar me gusta. Nichos: todos los de `nichos.md`, sin rotación; se eligen los más virales en EE. UU. mirando Google Trends. Excluidos también móviles/iPhone y sus accesorios (fundas, soportes), y las camas de perro (sofás-cama, fundas-cama y co-sleepers incluidos): es lo último que ha lanzado él. Nada que prometa algo difícil de creer o parezca scam (gafas «que encuentran la bola», «que hacen zoom»): si el vídeo exagera lo que hace el producto, fuera. Navidad sigue valiendo. 5 productos por pasada y se mandan al grupo DIRECTAMENTE al acabar el análisis (OK permanente, sin preguntar). En cada producto, el mensaje del grupo lleva además a qué nichos enfocarlo y cuáles están libres.
- Descartados por el mentor (Dylan, 04-12-2026), no volver a proponer: paraguas con calefacción para la grada, pelota-disco para perro, asiento con calefacción para la grada.
- Exclusión de Dylan (03-12-2026): nada de zapatillas/calzado ni proyectores, aunque pasen el filtro (envío, devoluciones y su proveedor no las hace). Ampliada 04-12-2026: nada de lámparas ni LED (una luz como detalle secundario sí vale) ni gadgets electrónicos que parezcan mentira (pantallas, apps, Bluetooth, hologramas, «IA»); sí valen cosas sencillas con enchufe o pilas que se ven funcionar (manta calefactable, secador de guantes). Navidad: priorizar regalos, avisando del plazo de envío.
- Antes de mandar WhatsApp o activar la tarea programada la primera vez, pide el OK.

## Reglas de oro (mandan sobre todo lo demás)

1. **Datos, no opiniones.** Cada cifra sale de Instagram o de una fuente con enlace. Lo que no se ha podido leer se pone «sin leer» o «sin dato». Nunca se inventa un número.
2. **El filtro no se rebaja nunca.** Mejor 6 productos buenos que 10 con relleno. Si no llegas al objetivo, dilo y di por qué.
3. **Instagram, solo mirar.** La única acción son los «me gusta» para educar el algoritmo: como mucho 25 por pasada, uno cada 20-30 segundos. Nunca comentes, sigas, compartas, guardes en masa ni mandes mensajes. Ir rápido hace que Instagram corte durante horas o bloquee la cuenta.
4. **Nunca la API interna de Instagram:** todo se lee de la página, en una pestaña tuya que cierras al terminar.
5. **Las contraseñas y los códigos los pone siempre la persona.** Tú le dices qué pulsar y esperas.
6. **Un solo artefacto.** Todo va al «Product Research OPC» de `config.json`. Nunca crees otro.
7. **WhatsApp, solo el chat de la configuración** y solo el mensaje de 3 líneas. Nunca abras chats personales.
8. **No repitas.** Lo enviado y lo descartado está en `registro/productos.json`.

## Antes de nada: la configuración (solo la primera vez)

Busca `~/product-research-opc/config.json`. Si no existe, o la persona dice «configura el product research», sigue `references/configuracion-inicial.md`. En resumen:
1. **Pregúntale en un solo mensaje:**
   - qué cuenta de Instagram va a usar para el research (recomiéndale una nueva solo para esto);
   - a qué número de WhatsApp quiere recibir los productos, con prefijo;
   - sus @ de Instagram si ya vende algo (para no contarlas como competencia);
   - nichos que le interesen o que quiera evitar (opcional).

   No preguntes la hora ni cuántos productos: la pasada es a las 11:00 y busca 10 productos nuevos. Díselo; se puede cambiar en `config.json`.
2. **Que conecte la cuenta de Instagram en Chrome** (inicia sesión ella) y abra WhatsApp Web. Compruébalo tú.
3. `bash scripts/preparar_carpeta.sh` y rellena `config.json`.
4. **Crea el artefacto** (`references/artefacto.md`) y dale el enlace.
5. **Monta el grupo de WhatsApp** «Product Research OPC» con su número, con su OK (`references/whatsapp.md`).
6. **Primera educación del algoritmo:** 20-30 minutos (`references/educar-algoritmo.md`).
7. **Programa la pasada diaria** (`references/automatizacion.md`) y haz la primera delante de ella.

## Siempre, antes de buscar: Instagram conectado

Cada vez, también en la pasada automática, abre una pestaña tuya en `instagram.com/explore/` y comprueba que hay una cuenta con la sesión iniciada (`references/instagram.md` §1).
- **En una conversación:** si no hay sesión, pídele a la persona que conecte su cuenta de Instagram de research en Chrome y espera.
- **En la pasada automática:** sáltate Instagram y ponlo lo primero del informe.

## La pasada diaria (siempre en este orden)

Se lanza sola cada día a la hora de `config.json` (`scripts/pasada_diaria.sh`). Se hace igual cuando la persona dice «pasada diaria», «búscame productos» o algo parecido. En la pasada automática no hay nadie delante: no preguntes nada; lo que necesite a la persona va al informe.

**Objetivo:** `productos_por_pasada` productos nuevos (10 por defecto) que pasen el filtro entero.

1. **Ponte al día.** Lee:
   - `config.json`;
   - `registro/productos.json` (enviados y descartados: no se repiten);
   - el último informe de `informes/`;
   - `busquedas.txt` y `cuentas.txt`.
2. **Prepara Instagram** (`references/instagram.md`):
   - pestaña propia y sesión comprobada;
   - funciones `pr_fn` y `pr_q` guardadas;
   - receptor arrancado.
3. **Educa el algoritmo:** 10 minutos, como mucho 25 me gusta (`references/educar-algoritmo.md`). Los 3 primeros días, 20-30 minutos.
4. **Descubre candidatos** (30-40 minutos):
   - el Explorar y los Reels;
   - unas 20 búsquedas de `busquedas.txt`: siempre las de «Tendencias de ahora» y el resto rotando, desde donde lo dejó el último informe;
   - las cuentas de `cuentas.txt`.

   Apunta los reels de producto físico con CTA de venta, de 12 días o menos, con 2.000 me gusta o más o muchos comentarios.
5. **Filtra** con `references/criterios.md`, paso a paso y en orden (`scripts/filtro.py` para los pasos 1 a 3). Si falla un paso, fuera: apunta el motivo con su cifra en `registro/productos.json`.
6. **Analiza cada producto que pase** con la ficha rápida (`references/analisis.md`).
7. **Mételo en el artefacto:**
   1. `python3 scripts/nuevo_producto.py entrada/<slug>.json --origen claude`;
   2. `python3 scripts/refrescar.py <slug> datos/recibido/perfiles_<slug>.json`;
   3. publica (`references/artefacto.md`).
8. **Mándalo a WhatsApp:** las 3 líneas (`references/whatsapp.md`). Súmalo a `numero_producto` y a «enviados».
9. **Actualiza los que ya estaban**, con un máximo de unos 200 perfiles por pasada, en este orden:
   1. los mandados por la persona;
   2. los de 75 % o más;
   3. los de los últimos 14 días.

   Para cada uno:
   1. relee sus cuentas;
   2. busca cuentas nuevas con `productos/<slug>/busquedas.txt`;
   3. `refrescar.py <slug> perfiles.json nuevas.json`;
   4. publica `data.json` una sola vez al final.
10. **Registro e informe:**
    - las tendencias nuevas (2 o más cuentas con el mismo producto en menos de 7 días), a «Tendencias de ahora» de `busquedas.txt`;
    - las cuentas que venden productos, a `cuentas.txt`;
    - el informe del día en `informes/AAAA-MM-DD.md`, con el formato de abajo;
    - para el receptor (`pkill -f receptor.py`) y cierra tus pestañas.

## Cuando la persona manda un producto

Si tiene instalada la skill **analisis-de-producto**, úsala: es la que lleva los dos modos con todo el detalle. Si no:
1. Si no lo ha dicho, pregúntale si lo quiere **validar** (¿lo testeo?) o si **ya lo está testeando** (busca enfoques nuevos y toda la competencia).
2. Haz la ficha **completa** (`references/analisis.md`), con sus cuentas marcadas como `nuestra` si ya lo vende.
3. `nuevo_producto.py entrada/<slug>.json --origen manual --modo validar|testeando` → `refrescar.py` → publica.
4. Mándalo al grupo con las mismas 3 líneas y dale en el chat el % y el veredicto en dos frases, con el enlace.

## Qué lleva cada producto en el artefacto

- Foto, qué es, precio, casilla (Claude o la persona) y modo.
- **% de recomendación de testearlo hoy**, con su veredicto y su evolución:
  - Hueco de mercado /35, Facilidad para viralizar /35, Momento /20 y Valor percibido /10;
  - 75 % o más = testear ya · 50-74 % = con condiciones · menos de 50 % = no.
- Por qué ha entrado (el filtro) y qué haría ahora (el plan).
- Novedades: virales de los últimos 3 días, cuentas nuevas y cuentas que han parado.
- **Competencia por mercado** (inglés, español, alemán, italiano y francés), con todas las cuentas, sus cifras y enlace directo a cada @.
- **TAM y hueco** por mercado, con fuentes.
- **Facilidad para viralizar**, cuenta a cuenta: reels al día, % de virales y reels hasta el primer viral.
- **Conceptos más virales:** los de este producto y los de otros nichos o productos parecidos para adaptar.
- **Enfoques**, el mismo producto en otros nichos y nichos libres.
- **Research del nicho:** ganchos, callouts, sonidos, CTA en 5 idiomas, emojis y hashtags.

Cómo se hace cada parte: `references/analisis.md`. La fórmula del % la aplica `scripts/refrescar.py`, igual para todos los productos.

## Informe del día (formato fijo)

Guárdalo en `informes/AAAA-MM-DD.md` y, si hay alguien delante, enséñaselo. Para alguien no técnico: frases cortas y sin comandos.

```
# Product Research – {fecha}
## Productos nuevos (N de {objetivo})
- Producto N · nombre · % · veredicto · enlace a la ficha
## Descartados (los 5 que más cerca se quedaron)
- producto · paso que falla · cifra
## Productos actualizados
- nombre · % de ayer → % de hoy · novedad importante (viral nuevo, cuentas nuevas)
## Avisos
- Instagram sin sesión, WhatsApp sin enviar, límite de uso, avisos de Instagram…
```

## Carpeta de trabajo (`~/product-research-opc/`)

| Ruta | Qué guarda |
|---|---|
| `config.json` | Cuenta de research, WhatsApp, artefacto, hora, objetivo y cuentas propias. |
| `web/` | El artefacto: `index.html`, `data.json` e `img/`. |
| `entrada/<slug>.json` | La ficha que escribes antes de meterla. |
| `productos/<slug>/busquedas.txt` | Las búsquedas de cada producto, para encontrar cuentas nuevas cada día. |
| `datos/recibido/` | Lo que llega del receptor: perfiles y códigos. |
| `registro/productos.json` | Enviados (con su N) y descartados (con su motivo). |
| `busquedas.txt` · `cuentas.txt` | Búsquedas para cazar y cuentas que conviene volver a mirar. |
| `informes/` · `logs/` | Un informe y un registro por día. |
| `skill/` | La copia de esta skill que usa la pasada automática. |

## Errores que ya han pasado (no los repitas)

- **Una cuenta quedó bloqueada por hacer acciones en ráfaga desde la web.** Ritmo humano, y solo «me gusta».
- **El JS devolvía «[BLOCKED: Cookie/query string data]»** porque el resultado llevaba enlaces con `?`. Devuelve solo cifras y pasa los datos con el receptor.
- **Un `browser_batch` con 12 perfiles se cortó a la mitad.** Como mucho 8 por batch, y mira lo que ya está en `localStorage` antes de repetir.
- **ig_meta.py dejó de leer a los ~750 códigos** (límite anónimo de Instagram). Para encontrar cuentas basta con menos; sigue con lo leído.
- **Se contaron como competencia cuentas que ya vendían otro producto.** Mira la bio y los últimos reels antes de clasificarlas.
- **Un producto parecía una cosa y era otra** (una «manta» que era un humidificador). Mira varias portadas antes de escribir la ficha.
- **La pasada automática no podía publicar**, porque se lanzó sin las herramientas de artefactos. `pasada_diaria.sh` ya lo deja preparado: no quites `CLAUDE_CODE_ENTRYPOINT`.
- **Al pegar en WhatsApp, cada salto de línea salía doble.** Mensaje sin líneas en blanco, pegado con JS.
- **El 04-12 Instagram bloqueó `eval(localStorage.pr_fn)` también en los perfiles** (CSP). Pega el texto de `pr_fn.js` entero en `javascript_tool`. La cuadrícula de búsqueda no dice de qué cuenta es cada reel: sin lecturas de ig_meta, hay que abrir el reel (1 página).
- **Dos sesiones publicaron a la vez y una pisó a la otra.** Publica siempre con la `base_version` recién leída y, si hay conflicto, vuelve a leer.
- **El 13-12 se gastaron las 250 lecturas y no se podía medir el paso 3.** Sin ig_meta, en la pestaña de reels del perfil: `scrollIntoView({block:'center'})` del reel, hover con el ratón real (no con mouseover por JS, que falla) y leer el `innerText` del enlace: pasa a «me gusta | comentarios». No gasta páginas.
- **Casi todo lo que se cae en el paso 3 usa «link in bio» o vídeos con IA** (0,005-0,03 %); lo que pasa usa «Comment X». Prioriza esas cuentas al descubrir.
- **Un viral de 127 mil no salía en el perfil** (@rev.haze, reel de prueba): si el reel de la búsqueda no está en la cuadrícula, el posteo no se puede medir y la cuenta no pasa el paso 1.

## Referencias (léelas cuando toque)

| Archivo | Cuándo leerlo |
|---|---|
| `references/configuracion-inicial.md` | La primera vez o cuando falla un acceso. |
| `references/criterios.md` | Al filtrar: el producto que buscamos y por qué. |
| `references/educar-algoritmo.md` | La primera vez y en cada pasada (10 minutos). |
| `references/instagram.md` | Cómo leer Instagram: funciones, receptor, búsquedas, perfiles, fechas y problemas conocidos. |
| `references/analisis.md` | Al montar la ficha de un producto: pasos, campos, conceptos, TAM y fórmula del %. |
| `references/artefacto.md` | Crear y publicar el artefacto, enlaces y qué se actualiza cada día. |
| `references/whatsapp.md` | Montar el grupo y mandar las 3 líneas. |
| `references/automatizacion.md` | La pasada diaria automática (Mac y Windows). |
| `assets/ejemplo-entrada.json` | El modelo de ficha (ejemplo ficticio). |
