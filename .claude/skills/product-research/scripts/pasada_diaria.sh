#!/bin/zsh
# PASADA DIARIA automática de Product Research (Mac). La lanza launchd cada día a la "hora_pasada" de config.json.
# La instala instalar_pasada_diaria.sh. Claude hace «La pasada diaria» de SKILL.md:
#   educar el algoritmo → cazar → filtrar → analizar → artefacto → WhatsApp → actualizar los que ya están → informe.
# Con PR_PRUEBA=1 solo hace una prueba corta de conexión (Instagram, artefacto y WhatsApp), sin buscar nada.
# Cada paso tiene un tiempo máximo, para que nada deje la pasada colgada.
BASE="${PR_DIR:-$HOME/product-research-opc}"
[[ -f "$BASE/.entorno" ]] && source "$BASE/.entorno"
export PATH="${PATH}:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export PR_DIR="$BASE"
# Sin esto, Claude lanzado desde una tarea del Mac no tiene las herramientas de artefactos y no puede publicar.
export CLAUDE_CODE_ENTRYPOINT=claude-vscode
SK="$(cd "$(dirname "$0")/.." && pwd)"; S="$SK/scripts"
HOY=$(date +%Y-%m-%d); HORA=$(date +%H:%M)
mkdir -p "$BASE/logs" "$BASE/informes" "$BASE/datos/recibido"
LOG="$BASE/logs/$HOY.log"; exec >>"$LOG" 2>&1

LOCK="$BASE/.pasada.lock"
if ! mkdir "$LOCK" 2>/dev/null; then
  if [[ -n "$(find "$LOCK" -maxdepth 0 -mmin +420 2>/dev/null)" ]]; then rmdir "$LOCK"; mkdir "$LOCK"
  else echo "$(date) Ya hay una pasada en marcha"; exit 0; fi
fi
trap 'rmdir "$LOCK" 2>/dev/null; pkill -f "$S/receptor.py" 2>/dev/null' EXIT
echo "== $(date) PASADA DIARIA ${PR_PRUEBA:+(PRUEBA DE CONEXIÓN)}"

# con_limite <segundos> <comando…>: lo ejecuta y, si tarda más, lo para a él y a todo lo que haya lanzado.
con_limite() {
  local seg=$1; shift
  perl -e '
    my $seg = shift; my $pid = fork();
    if ($pid == 0) { setpgrp(0, 0); exec @ARGV or exit 127; }
    $SIG{ALRM} = sub { kill "TERM", -$pid; sleep 5; kill "KILL", -$pid; print STDERR "AVISO: parado tras $seg s: $ARGV[0]\n"; exit 124; };
    alarm $seg; waitpid($pid, 0); alarm 0; exit($? >> 8);
  ' "$seg" "$@"
}

[[ -x "$CLAUDE" ]] || CLAUDE=$(command -v claude)
# Si Claude viene de la extensión de VS Code, su carpeta cambia con cada actualización: se busca la más reciente.
[[ -x "$CLAUDE" ]] || CLAUDE=$(ls -d "$HOME"/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude 2>/dev/null | sort -V | tail -1)
if [[ ! -x "$CLAUDE" ]]; then
  echo "No encuentro Claude Code: vuelve a ejecutar instalar_pasada_diaria.sh"
  { echo "# ⚠️ La pasada de hoy no se ha hecho: no encuentro Claude Code en este Mac."; echo; echo "Registro: $LOG"; } > "$BASE/informes/$HOY.md"
  exit 1
fi

open -g -a "Google Chrome" 2>/dev/null; sleep 15

if [[ "$BASE" == "$HOME"/* ]]; then PAT="~/${BASE#$HOME/}/**"; else PAT="/$BASE/**"; fi
OBJ=$(python3 -c "import json;print(json.load(open('$BASE/config.json')).get('productos_por_pasada') or 10)" 2>/dev/null || echo 10)
if [[ -n "$PR_PRUEBA" ]]; then
  PROMPT="PRUEBA DE CONEXIÓN de Product Research ($HOY $HORA). No hagas la pasada ni busques productos. No hay nadie delante: no preguntes nada.
1) En Chrome, en una pestaña NUEVA tuya, abre https://www.instagram.com/explore/ y di si hay una cuenta con la sesión iniciada y cuántas publicaciones ves.
2) Lee $BASE/config.json, llama a get_artifact con artefacto.slug y di su versión.
3) En otra pestaña nueva tuya abre https://web.whatsapp.com, busca el grupo whatsapp.grupo de config.json SIN escribir nada y di si lo encuentras.
Cierra tus pestañas (en WhatsApp, antes ejecuta window.onbeforeunload=null). Responde en 3 líneas y escríbelas también en $BASE/logs/prueba.txt."
  LIM=1200
else
  PROMPT="Es la pasada diaria automática de Product Research ($HOY, $HORA). No hay nadie delante: no hagas preguntas.
Lee $SK/SKILL.md y sigue «La pasada diaria» entera, con sus referencias cuando toque. Objetivo: $OBJ productos nuevos que pasen el filtro entero, sin rebajarlo nunca.
Carpeta de trabajo: $BASE (config.json, web/, entrada/, datos/, registro/, informes/). Scripts: $S. Llámalos siempre así, sin comillas y sin cd: python3 $S/<script>.py … (PR_DIR ya está puesto). Para leer o cambiar JSON sueltos (config.json, registro/productos.json, entradas) usa Read, Edit y Write, no python -c.
Instagram: en tu pestaña propia; solo ver y, para educar el algoritmo, como mucho 25 me gusta. Nunca comentar, seguir, guardar ni mandar mensajes. Nunca la API interna: todo se lee de la página.
Artefacto: el de config.json; nunca crees otro. WhatsApp: solo el grupo de config.json y solo las 3 líneas por producto.
Si Chrome, Instagram, WhatsApp o el artefacto no responden, sigue con lo demás y dilo arriba del informe. Si llegas al límite de uso, guarda lo hecho y dilo.
Termina SIEMPRE escribiendo el informe en $BASE/informes/$HOY.md."
  LIM=18000
fi
cd "$BASE"
# Permisos mínimos: cada script de la skill por su nombre (un patrón genérico de carpeta no vale), Chrome, artefactos,
# búsqueda web para el TAM y escribir solo dentro de la carpeta de trabajo. Para JSON sueltos, Read/Edit/Write.
PY=()
for f in refrescar nuevo_producto filtro nicho portadas ig_meta igfecha metricas receptor codigos cuentas; do PY+=("Bash(python3 $S/$f.py:*)"); done
con_limite $LIM "$CLAUDE" -p --chrome "$PROMPT" \
  --allowedTools "mcp__claude-in-chrome" "mcp__claude-artifacts" "ToolSearch" "Read" "Glob" "Grep" "Edit($PAT)" "Write($PAT)" "WebSearch" "WebFetch" \
  "${PY[@]}" "Bash(pkill -f receptor.py)" "Bash(lsof -i:*)" "Bash(mkdir -p $BASE/:*)" \
  "Bash(ls:*)" "Bash(cat:*)" "Bash(head:*)" "Bash(tail:*)" "Bash(wc:*)" "Bash(grep:*)" "Bash(date:*)" \
  < /dev/null | tail -40

if [[ -n "$PR_PRUEBA" ]]; then echo "== Fin prueba $(date)"; exit 0; fi

# Avisos arriba del informe y aviso en pantalla
INF="$BASE/informes/$HOY.md"; AVISO=""
if grep -qiE "hit your .*limit|out of usage|usage limit|rate limit" "$LOG"; then
  AVISO="⚠️ PASADA INCOMPLETA: Claude ha llegado a su límite de uso. Di «pasada diaria» cuando se recupere."
fi
if [[ ! -f "$INF" ]]; then
  AVISO="${AVISO:-⚠️ La pasada automática no ha terminado el informe.} Registro: $LOG"
fi
if [[ -n "$AVISO" ]]; then
  { echo "# $AVISO"; echo; [[ -f "$INF" ]] && cat "$INF"; } > "$INF.tmp" && mv "$INF.tmp" "$INF"
fi
[[ -z "$PASADA_SIN_AVISO" ]] && osascript -e "display notification \"Mira el informe de hoy en product-research-opc/informes\" with title \"Product Research listo\"" 2>/dev/null
echo "== Fin $(date)"
