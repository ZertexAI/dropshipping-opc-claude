# Configuración inicial (solo la primera vez)

Objetivo: dejarlo todo conectado y comprobado, con la configuración en `~/product-research-opc/config.json`. Con eso, la pasada diaria funciona sola y no vuelve a preguntar.

Todo lo que pide contraseña o código lo hace la persona. Tú le dices exactamente qué pulsar y esperas.

## Índice
1. Lo que hace falta
2. Preguntas iniciales (un solo mensaje)
3. Instagram en Chrome
4. WhatsApp Web y el grupo
5. Carpeta de trabajo y config.json
6. El artefacto
7. Primera educación del algoritmo
8. La pasada diaria automática (solo con la skill product-research)
9. Prueba final

---

## 1. Lo que hace falta
- **Claude Code** con sesión de claude.ai, abierto desde VS Code (extensión de Anthropic) o la app de escritorio: hacen falta las herramientas de artefactos.
- **Google Chrome** con la extensión **Claude in Chrome** instalada y conectada.
- **Una cuenta de Instagram** con la sesión iniciada en ese Chrome (recomendado: una cuenta nueva solo para el research).
- **WhatsApp Web** abierto en ese Chrome con la sesión de la persona.
- **python3** con `yt-dlp` (`pip3 install --user yt-dlp`). Pillow es opcional (`pip3 install --user pillow`).
- Para la pasada automática: un **Mac** o un Windows (en Windows está preparada, pero sin probar todavía) encendido a la hora de la pasada, con Chrome abierto.

## 2. Preguntas iniciales (un solo mensaje)
Si tienes la herramienta de preguntas con opciones, úsala para las cerradas.
1. **¿Qué cuenta de Instagram vas a usar para el research?** Recomienda una cuenta nueva solo para esto: el algoritmo aprende a enseñarle productos y la cuenta de la tienda no corre riesgos. Tiene que dejarla con la sesión iniciada en Chrome.
2. **¿A qué número de WhatsApp te mando los productos?** Con prefijo de país. Ahí se crea el grupo «Product Research OPC».
3. **¿Ya vendes algún producto en Instagram?** Sus @, para marcarlas como suyas y no contarlas como competencia.
4. **¿Algún nicho que te interese o que quieras evitar?** (opcional)

No preguntes la hora ni cuántos productos: la pasada diaria es a las **11:00** y busca **10 productos nuevos** que pasen el filtro entero. Díselo y dile que se puede cambiar.

## 3. Instagram en Chrome
1. Comprueba que la extensión responde (`tabs_context_mcp`).
2. La persona inicia sesión en `instagram.com` con la cuenta de research en ese Chrome. Si es nueva, que la cree ella desde el móvil o la web (nombre, correo y contraseña los pone ella).
3. Comprobación, en una pestaña tuya: abre `https://www.instagram.com/explore/`, mira que hay sesión (`references/instagram.md` §1) y cuenta las publicaciones del Explorar. Ciérrala.

## 4. WhatsApp Web y el grupo
Sigue `references/whatsapp.md` → «Montar el grupo». Siempre con su OK antes de crear el grupo. **En la prueba no escribas nada.**

## 5. Carpeta de trabajo y config.json
```bash
bash scripts/preparar_carpeta.sh
```
Crea `~/product-research-opc/` (o la de `$PR_DIR`) y te dice si falta algo por instalar. Rellena `config.json`:

| Campo | Qué es |
|---|---|
| `persona` | Nombre de la persona, para el informe. |
| `instagram_research` | La @ de la cuenta de research. |
| `tus_cuentas` | Sus @ de venta (sin @), para marcarlas como `nuestra`. |
| `whatsapp.numero`, `whatsapp.grupo` | El número y el título EXACTO del chat donde se mandan los productos. |
| `artefacto.slug`, `.url`, `.version` | Se rellenan al crear el artefacto. |
| `hora_pasada` | `"11:00"` por defecto. |
| `productos_por_pasada` | `10` por defecto (el estándar OPC). |
| `mercados` | `["en","es","de","it","fr"]`. |
| `nichos_preferidos`, `nichos_evitar` | Lo que haya dicho. Los preferidos se añaden a `busquedas.txt`. |
| `numero_producto` | Último «Producto N» enviado (empieza en 0). |

Comprueba el JSON: `python3 -m json.tool ~/product-research-opc/config.json`.

## 6. El artefacto
Créalo como dice `references/artefacto.md` → «Crear el artefacto» y dale el enlace a la persona. Explícale las dos casillas en una frase.

## 7. Primera educación del algoritmo
20-30 minutos, delante de la persona si quiere verlo (`references/educar-algoritmo.md`). Dile que los 3 primeros días la pasada educa un poco más y que a partir del cuarto el Explorar ya debería estar lleno de productos.

## 8. La pasada diaria automática (solo con la skill product-research)
Es el último paso y no se salta cuando la persona tiene la skill **product-research**: los productos tienen que llegar cada día aunque no se acuerde. Sigue `references/automatizacion.md` de esa skill. Con solo la skill **analisis-de-producto** no hay pasada diaria: los productos se analizan cuando ella los manda y se actualizan cuando lo pide («actualiza mis productos»).

## 9. Prueba final (antes de decir «listo»)
1. Instagram con sesión y el Explorar con publicaciones.
2. `get_artifact` devuelve la versión del artefacto.
3. El grupo de WhatsApp se encuentra con el buscador (sin escribir nada).
4. La prueba de conexión de la pasada automática responde las 3 líneas.

Díselo en dos líneas: qué funciona y qué falta. Después, haz la primera pasada delante de ella (o lánzala con `--probar`) para que vea llegar los primeros productos al artefacto y al grupo.
