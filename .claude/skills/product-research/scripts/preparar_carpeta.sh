#!/bin/bash
# Crea la carpeta de trabajo de Product Research OPC (~/product-research-opc, o $PR_DIR).
# No borra ni pisa nada tuyo: añade lo que falte y pone al día la plantilla del artefacto (index.html y el logo).
set -e
BASE="${PR_DIR:-$HOME/product-research-opc}"
SK="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$BASE/web/img" "$BASE/entrada" "$BASE/productos" "$BASE/datos/recibido" "$BASE/registro" "$BASE/informes" "$BASE/logs"
cp "$SK/assets/web/index.html" "$BASE/web/index.html"
cp "$SK/assets/web/img/opc.png" "$BASE/web/img/opc.png"
[ -f "$BASE/web/data.json" ] || cp "$SK/assets/web/data.json" "$BASE/web/data.json"
[ -f "$BASE/config.json" ] || cp "$SK/assets/config.ejemplo.json" "$BASE/config.json"
[ -f "$BASE/busquedas.txt" ] || cp "$SK/assets/busquedas.txt" "$BASE/busquedas.txt"
[ -f "$BASE/cuentas.txt" ] || printf '# Cuentas que venden productos y conviene volver a mirar (una por línea, sin @)\n' > "$BASE/cuentas.txt"
[ -f "$BASE/registro/productos.json" ] || printf '{"enviados": [], "descartados": []}\n' > "$BASE/registro/productos.json"
chmod +x "$SK/scripts/"*.sh "$SK/scripts/"*.py 2>/dev/null || true
echo "Carpeta lista: $BASE"
command -v python3 >/dev/null || echo "FALTA python3: instálalo (en Mac: xcode-select --install)."
python3 -c "import yt_dlp" 2>/dev/null || echo "FALTA yt-dlp (lee la ficha de los reels): pip3 install --user yt-dlp"
python3 -c "import PIL" 2>/dev/null || echo "Opcional: pip3 install --user pillow (reduce las portadas; en Mac también vale sips)."
echo "Siguiente paso: rellena $BASE/config.json con las respuestas de la persona."
