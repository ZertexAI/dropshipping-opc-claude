#!/bin/bash
# Programa la PASADA DIARIA automática de Product Research (Mac), a la "hora_pasada" de config.json (11:00 por defecto).
# Uso:
#   bash instalar_pasada_diaria.sh             instala o actualiza (vuelve a ejecutarlo si actualizas la skill)
#   bash instalar_pasada_diaria.sh --prueba    prueba corta de conexión (Instagram, artefacto y WhatsApp), sin buscar nada
#   bash instalar_pasada_diaria.sh --probar    lanza ahora mismo la pasada entera
#   bash instalar_pasada_diaria.sh --quitar    la desactiva
# Qué hace:
#   - copia la skill a <carpeta de trabajo>/skill (las tareas del Mac no pueden leer el Escritorio ni Documentos);
#   - guarda dónde están Claude Code y python3 (<carpeta de trabajo>/.entorno);
#   - crea la tarea del Mac (~/Library/LaunchAgents/com.productresearch.pasada.plist) y la activa.
# Si el Mac está dormido a esa hora, la pasada se hace al despertarlo.
set -e
BASE="${PR_DIR:-$HOME/product-research-opc}"
SKILL_SRC="$(cd "$(dirname "$0")/.." && pwd)"
LABEL="${PASADA_LABEL:-com.productresearch.pasada}"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
UIDN=$(id -u)

case "$1" in
  --quitar)
    launchctl bootout "gui/$UIDN/$LABEL" 2>/dev/null || true
    rm -f "$PLIST"
    echo "Pasada diaria desactivada."; exit 0;;
  --probar)
    launchctl kickstart -k "gui/$UIDN/$LABEL"
    echo "Pasada lanzada. Registro: $BASE/logs/$(date +%Y-%m-%d).log (puede tardar varias horas)"; exit 0;;
  --prueba)
    PR_PRUEBA=1 PR_DIR="$BASE" /bin/zsh "$BASE/skill/scripts/pasada_diaria.sh"
    echo "Prueba hecha. Resultado: $BASE/logs/$(date +%Y-%m-%d).log"; tail -8 "$BASE/logs/$(date +%Y-%m-%d).log"; exit 0;;
esac

[[ -f "$BASE/config.json" ]] || { echo "Primero hay que hacer la configuración: falta $BASE/config.json"; exit 1; }

# Claude Code (la persona tiene que haber iniciado sesión al menos una vez)
CLAUDE=""
for c in "$(command -v claude 2>/dev/null || true)" "$HOME/.local/bin/claude" "$HOME/.claude/local/claude" /opt/homebrew/bin/claude /usr/local/bin/claude; do
  if [[ -n "$c" && -x "$c" ]]; then CLAUDE="$c"; break; fi
done
if [[ -z "$CLAUDE" ]]; then
  CLAUDE=$(ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1 || true)
fi
[[ -n "$CLAUDE" && -x "$CLAUDE" ]] || { echo "No encuentro Claude Code en este Mac. Instálalo e inicia sesión una vez escribiendo 'claude' en Terminal."; exit 1; }

HORA=$(python3 -c "import json;print(json.load(open('$BASE/config.json')).get('hora_pasada') or '11:00')" 2>/dev/null || echo "11:00")
H=$((10#${HORA%%:*})); M=$((10#${HORA##*:}))

mkdir -p "$BASE/logs"
if [[ "$SKILL_SRC" != "$BASE/skill" ]]; then
  rsync -a --delete --exclude '__pycache__' "$SKILL_SRC/" "$BASE/skill/"
fi
chmod +x "$BASE/skill/scripts/"*.sh "$BASE/skill/scripts/"*.py 2>/dev/null || true
{ printf 'export PATH=%q\n' "$PATH"; printf 'CLAUDE=%q\n' "$CLAUDE"; } > "$BASE/.entorno"

PLIST_TXT="<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<!DOCTYPE plist PUBLIC \"-//Apple//DTD PLIST 1.0//EN\" \"http://www.apple.com/DTDs/PropertyList-1.0.dtd\">
<plist version=\"1.0\">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>/bin/zsh</string><string>$BASE/skill/scripts/pasada_diaria.sh</string></array>
  <key>EnvironmentVariables</key>
  <dict><key>PR_DIR</key><string>$BASE</string></dict>
  <key>StartCalendarInterval</key>
  <dict><key>Hour</key><integer>$H</integer><key>Minute</key><integer>$M</integer></dict>
  <key>StandardOutPath</key><string>$BASE/logs/launchd.log</string>
  <key>StandardErrorPath</key><string>$BASE/logs/launchd.log</string>
</dict>
</plist>"

if [[ -n "$PASADA_SIN_CARGAR" ]]; then   # para pruebas: enseña la tarea sin activarla
  echo "$PLIST_TXT"; exit 0
fi
mkdir -p "$HOME/Library/LaunchAgents"
echo "$PLIST_TXT" > "$PLIST"
launchctl bootout "gui/$UIDN/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$UIDN" "$PLIST"
printf 'Pasada diaria programada: cada día a las %02d:%02d.\n' "$H" "$M"
echo "Claude Code: $CLAUDE"
echo "Skill copiada en: $BASE/skill (si actualizas la skill, vuelve a ejecutar este script)."
echo "Prueba de conexión: bash \"$0\" --prueba   ·   Pasada entera ahora: bash \"$0\" --probar"
