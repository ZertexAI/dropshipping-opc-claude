# PASADA DIARIA automática de Product Research en WINDOWS. La lanza el Programador de tareas
# (la instala instalar_pasada_diaria.ps1). Con $env:PR_PRUEBA=1 solo hace la prueba corta de conexión.
$Base = if ($env:PR_DIR) { $env:PR_DIR } else { 'D:\DROPSHIPPING-OPC\product-research-opc' }
$SK = Split-Path -Parent $PSScriptRoot; $S = Join-Path $SK 'scripts'
$hoy = Get-Date -Format 'yyyy-MM-dd'; $hora = Get-Date -Format 'HH:mm'
New-Item -ItemType Directory -Force -Path "$Base\logs", "$Base\informes", "$Base\datos\recibido" | Out-Null
$log = "$Base\logs\$hoy.log"
$lock = "$Base\.pasada.lock"
if (Test-Path $lock) {
  if ((Get-Item $lock).LastWriteTime -gt (Get-Date).AddHours(-7)) { "$(Get-Date) Ya hay una pasada en marcha" | Add-Content $log; exit 0 }
  Remove-Item $lock -Force
}
New-Item -ItemType File -Path $lock | Out-Null
try {
  $claude = Get-Content "$Base\.claude_path" -ErrorAction SilentlyContinue | Select-Object -First 1
  if (-not $claude -or -not (Test-Path $claude)) { $claude = (Get-Command claude -ErrorAction SilentlyContinue).Source }
  if (-not $claude) {
    "# ⚠️ La pasada de hoy no se ha hecho: no encuentro Claude Code. Vuelve a ejecutar instalar_pasada_diaria.ps1." | Set-Content "$Base\informes\$hoy.md" -Encoding UTF8
    exit 1
  }
  $env:PR_DIR = $Base
  $env:PYTHONUTF8 = '1'; $env:PYTHONIOENCODING = 'utf-8'
  $env:PATH = 'D:\DROPSHIPPING-OPC\.venv-img\Scripts;' + $env:PATH
  $env:CLAUDE_CODE_ENTRYPOINT = 'claude-vscode'   # sin esto, la tarea programada no tiene las herramientas de artefactos
  Start-Process 'chrome.exe' -ErrorAction SilentlyContinue; Start-Sleep -Seconds 15
  $cfg = Get-Content "$Base\config.json" -Raw -Encoding UTF8 | ConvertFrom-Json
  $obj = if ($cfg.productos_por_pasada) { $cfg.productos_por_pasada } else { 10 }
  if ($env:PR_PRUEBA) {
    $prompt = "PRUEBA DE CONEXIÓN de Product Research ($hoy $hora). No hagas la pasada ni busques productos. No hay nadie delante: no preguntes nada. 1) En Chrome, en una pestaña NUEVA tuya, abre https://www.instagram.com/explore/ y di si hay una cuenta con la sesión iniciada y cuántas publicaciones ves. 2) Lee $Base\config.json, llama a get_artifact con artefacto.slug y di su versión. 3) En otra pestaña nueva tuya abre https://web.whatsapp.com, busca el grupo whatsapp.grupo de config.json SIN escribir nada y di si lo encuentras. Cierra tus pestañas (en WhatsApp, antes ejecuta window.onbeforeunload=null). Responde en 3 líneas y escríbelas también en $Base\logs\prueba.txt."
  } else {
    $prompt = "Es la pasada diaria automática de Product Research ($hoy, $hora). No hay nadie delante: no hagas preguntas. Lee $SK\SKILL.md y sigue «La pasada diaria» entera, con sus referencias cuando toque. Objetivo: $obj productos nuevos que pasen el filtro entero, sin rebajarlo nunca. Carpeta de trabajo: $Base (config.json, web\, entrada\, datos\, registro\, informes\). Scripts: $S (llámalos con «python» y esa ruta completa con barras /, sin comillas ni cd; PR_DIR ya está puesto). Instagram: en tu pestaña propia; solo ver y, para educar el algoritmo, como mucho 25 me gusta. Nunca comentar, seguir, guardar ni mandar mensajes. Nunca la API interna: todo se lee de la página. Artefacto: el de config.json; nunca crees otro. WhatsApp: solo el grupo de config.json y solo las 3 líneas por producto. Si Chrome, Instagram, WhatsApp o el artefacto no responden, sigue con lo demás y dilo arriba del informe. Si llegas al límite de uso, guarda lo hecho y dilo. Termina SIEMPRE escribiendo el informe en $Base\informes\$hoy.md."
  }
  $Sb = $S -replace '\','/'
  $PY = 'refrescar','nuevo_producto','filtro','nicho','portadas','ig_meta','igfecha','metricas','receptor','codigos','cuentas' | ForEach-Object { "Bash(python $Sb/$_.py:*)" }
  Set-Location $Base
  "== $(Get-Date) PASADA DIARIA" | Add-Content $log
  & $claude -p --chrome $prompt --allowedTools "mcp__claude-in-chrome" "mcp__claude-artifacts" "ToolSearch" "Read" "Glob" "Grep" "Edit(./**)" "Write(./**)" "WebSearch" "WebFetch" @PY "Bash(ls:*)" "Bash(cat:*)" "Bash(head:*)" "Bash(tail:*)" "Bash(mkdir:*)" "Bash(date:*)" *>> $log
  if (-not $env:PR_PRUEBA -and -not (Test-Path "$Base\informes\$hoy.md")) {
    "# ⚠️ La pasada automática no ha terminado el informe. Registro: $log" | Set-Content "$Base\informes\$hoy.md" -Encoding UTF8
  }
  "== Fin $(Get-Date)" | Add-Content $log
} finally {
  Remove-Item $lock -Force -ErrorAction SilentlyContinue
}
