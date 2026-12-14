# Programa la PASADA DIARIA automática de Product Research en WINDOWS (Programador de tareas),
# a la "hora_pasada" de config.json (11:00 por defecto). Preparado para Windows, pero todavía sin probar en un PC:
# si algo falla, Claude lo arregla mirando el registro de logs\.
# Uso (PowerShell):
#   powershell -ExecutionPolicy Bypass -File instalar_pasada_diaria.ps1            instala o actualiza
#   powershell -ExecutionPolicy Bypass -File instalar_pasada_diaria.ps1 -Prueba    prueba corta de conexión
#   powershell -ExecutionPolicy Bypass -File instalar_pasada_diaria.ps1 -Probar    lanza ahora la pasada entera
#   powershell -ExecutionPolicy Bypass -File instalar_pasada_diaria.ps1 -Quitar    la desactiva
param([switch]$Prueba, [switch]$Probar, [switch]$Quitar)
$ErrorActionPreference = 'Stop'
$Base = if ($env:PR_DIR) { $env:PR_DIR } else { 'D:\DROPSHIPPING-OPC\product-research-opc' }
$SkillSrc = Split-Path -Parent $PSScriptRoot
$Tarea = 'ProductResearchOPC'

if ($Quitar) { Unregister-ScheduledTask -TaskName $Tarea -Confirm:$false -ErrorAction SilentlyContinue; 'Pasada diaria desactivada.'; exit 0 }
if ($Probar) { Start-ScheduledTask -TaskName $Tarea; "Pasada lanzada. Registro en $Base\logs (puede tardar varias horas)."; exit 0 }
if ($Prueba) { $env:PR_PRUEBA = '1'; & powershell -NoProfile -ExecutionPolicy Bypass -File "$Base\skill\scripts\pasada_diaria.ps1"; Get-Content "$Base\logs\prueba.txt" -ErrorAction SilentlyContinue; exit 0 }

if (-not (Test-Path "$Base\config.json")) { throw "Primero hay que hacer la configuración: falta $Base\config.json" }

$claude = (Get-Command claude -ErrorAction SilentlyContinue).Source
if (-not $claude) {
  $c = Get-ChildItem "$HOME\.vscode\extensions\anthropic.claude-code-*\resources\native-binary\claude.exe" -ErrorAction SilentlyContinue | Sort-Object FullName | Select-Object -Last 1
  if ($c) { $claude = $c.FullName }
}
if (-not $claude) { throw "No encuentro Claude Code. Instálalo e inicia sesión una vez escribiendo 'claude' en una terminal." }

$cfg = Get-Content "$Base\config.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$hora = if ($cfg.hora_pasada) { $cfg.hora_pasada } else { '11:00' }

New-Item -ItemType Directory -Force -Path "$Base\skill", "$Base\logs" | Out-Null
if ((Resolve-Path $SkillSrc).Path -ne (Resolve-Path "$Base\skill").Path) {
  Copy-Item -Recurse -Force "$SkillSrc\*" "$Base\skill\"
}
Set-Content -Path "$Base\.claude_path" -Value $claude -Encoding UTF8

$accion = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Base\skill\scripts\pasada_diaria.ps1`""
$disparo = New-ScheduledTaskTrigger -Daily -At $hora
$ajustes = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 6)
Register-ScheduledTask -TaskName $Tarea -Action $accion -Trigger $disparo -Settings $ajustes -Force | Out-Null
"Pasada diaria programada: cada día a las $hora."
"Claude Code: $claude"
"Prueba de conexión: powershell -ExecutionPolicy Bypass -File `"$PSCommandPath`" -Prueba"
