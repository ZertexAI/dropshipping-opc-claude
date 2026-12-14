# El artefacto «Product Research OPC»

Una página de Claude (artefacto) con la marca OPC: logo, negro #0A0A0A y azul #38BDF8. Es **siempre el mismo**: cada producto se añade a su `data.json`, nunca se crea otro artefacto.

- **Portada:** dos casillas para elegir:
  - **🤖 Buscados por Claude:** los que mete la pasada diaria (`origen: "claude"`). Se actualiza sola cada día y los de la última pasada salen como NUEVO.
  - **✋ Mandados por mí:** los que manda la persona (`origen: "manual"`), con su modo: 🔍 Para validar o 🧪 Ya lo estoy testeando.
- En cada casilla, tarjetas con foto, % de recomendación de testearlo hoy (con ▲/▼ frente al día anterior), cuentas activas, mercados libres y fecha de actualización. Filtros: Todos · Testear ya (≥75 %) · Nuevos de la última pasada.
- **Ficha de cada producto** (al pulsar la tarjeta):
  - cabecera con foto, casilla y modo, veredicto, % grande, evolución del % y las 4 partes del %;
  - «Por qué ha entrado» (el filtro) y «Qué haría ahora» (el plan);
  - botón «👀 Ver las N cuentas de la competencia (@)»;
  - novedades: virales de los últimos 3 días, cuentas nuevas y cuentas que han parado;
  - 01 Competencia por mercado (inglés, español, alemán, italiano y francés), con la tabla de todas las cuentas y sus filtros;
  - @ Todas las cuentas, con enlace directo a cada perfil y «Copiar todos los @»;
  - 02 TAM y hueco;
  - 03 Facilidad para viralizar;
  - 04 Conceptos más virales: los de este producto y los de otros nichos o productos parecidos para adaptar;
  - 05 Enfoques;
  - 06 El mismo producto en otros nichos;
  - 07 Research del nicho;
  - al pie, cómo se ha medido.

## Archivos (carpeta `~/product-research-opc/web/`)
- `index.html`: la plantilla. No se toca a mano; `preparar_carpeta.sh` la pone al día desde la skill.
- `img/opc.png`: el logo.
- `data.json`: `{actualizado, ultima_pasada, productos: [...]}`. Los campos de cada producto están en `references/analisis.md` §3. Los scripts añaden `origen`, `modo`, `score`, `facilidad`, `historial`, `novedades` y `actualizado`.
- `img/<slug>/`: `producto.jpg` y portadas `<código>.jpg`.

## Crear el artefacto (solo la primera vez)
1. Llama a la guía de artefactos (`guide`) si es la primera publicación de la sesión.
2. `publish_files` sin `slug`, con `title: "Product Research OPC"`, `icon: "Search"` y estos archivos:
   - `{"as": "index.html", "path": "<carpeta>/web/index.html"}`
   - `{"as": "img/opc.png", "path": "<carpeta>/web/img/opc.png"}`
   - `{"as": "data.json", "path": "<carpeta>/web/data.json"}`
3. Guarda en `config.json` → `artefacto`: `slug`, `url` y `version` del resultado.
4. Dale el enlace a la persona. El artefacto es privado: solo lo ve ella. Si quiere enseñárselo a un socio, lo comparte ella desde claude.ai (tú no puedes cambiar quién lo ve).

**Si no tienes las herramientas de artefactos** (`mcp__claude-artifacts__…`), Claude no se está ejecutando desde un sitio que las tenga. Dile a la persona que abra Claude Code desde VS Code (extensión de Anthropic) o desde la app de escritorio de Claude e inicie sesión con su cuenta de claude.ai. La pasada automática ya se lanza preparada para tenerlas.

## Publicar un cambio
1. `get_artifact` con el slug → `version`.
2. Si en esta conversación aún no has publicado en este artefacto, `list_files` (lo pide la herramienta).
3. `publish_files` con `slug`, `base_version` = esa versión, modo patch (el normal) y los archivos que han cambiado: `data.json` y las imágenes nuevas (la lista que imprime `nuevo_producto.py`).
4. Guarda la versión nueva en `config.json`.
5. **Si da conflicto** (otra sesión ha publicado antes): vuelve a leer la versión y repite. Nunca pises cambios que no son tuyos.

## Enlaces
- Portada: `<url>` · Casillas: `<url>#claude` y `<url>#manual`
- **Ficha de un producto: `<url>#p-<slug>`** (es el «Brief completo» del mensaje de WhatsApp).

## Qué se actualiza cada día (presupuesto de la pasada)
Releer todas las cuentas de todos los productos cada día no se puede: Instagram corta. Por eso, en cada pasada, **unos 200 perfiles como mucho**, en este orden:
1. los productos nuevos del día;
2. los mandados por la persona (`manual`);
3. los buscados por Claude con 75 % o más;
4. los buscados por Claude de los últimos 14 días.

Los demás se quedan con su fecha de actualización a la vista (🔄 en la tarjeta). Para refrescar uno, relee las cuentas de su ficha con `pr_fn`, busca cuentas nuevas con `productos/<slug>/busquedas.txt` y ejecuta `refrescar.py <slug> perfiles.json [nuevas.json]`.

## Quitar un producto
Solo si la persona lo pide. Haz copia de `data.json` en `datos/`, quítalo de `productos`, publica `data.json` y pasa sus imágenes en `remove` de `publish_files`. Apúntalo en `registro/productos.json` como descartado («quitado por la persona»), para no volver a meterlo.
