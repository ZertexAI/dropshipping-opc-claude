# sincronizar.ps1 - trae lo último de GitHub y sube lo tuyo (memoria, skills, scripts).
# Uso: ACTUALIZAR.bat (solo traer) o GUARDAR.bat (traer + subir).
param([switch]$Subir)
$ErrorActionPreference = 'Continue'
$repo = 'D:\DROPSHIPPING-OPC'
Set-Location $repo

function Parar($t) { Write-Host "`n$t" -ForegroundColor Red; Read-Host 'Pulsa Enter para cerrar'; exit 1 }

if (-not (git config user.name)) {
    # Cada ordenador firma sus cambios con su nombre (sin email personal)
    git config user.name "$env:USERNAME ($env:COMPUTERNAME)"
    git config user.email "$($env:USERNAME.ToLower())@$($env:COMPUTERNAME.ToLower()).local"
}

if ($Subir) {
    git add -A
    $cambios = git diff --cached --name-only
    if ($cambios) {
        Write-Host "`nCambios que se van a subir:" -ForegroundColor Cyan
        $cambios | ForEach-Object { "    $_" }
        $quien = $env:COMPUTERNAME
        git commit -q -m ("Cambios desde {0} ({1})" -f $quien, (Get-Date -Format 'yyyy-MM-dd HH:mm'))
    } else { Write-Host 'No hay cambios tuyos que subir.' -ForegroundColor Yellow }
}

Write-Host "`nTrayendo lo último de GitHub..." -ForegroundColor Cyan
git pull --rebase --autostash
if ($LASTEXITCODE -ne 0) {
    git rebase --abort 2>$null
    Parar 'Hay un choque entre tus cambios y los de GitHub (los dos tocasteis el mismo archivo). No se ha perdido nada: abre Claude y dile "arregla el conflicto de git y sincroniza".'
}

if ($Subir) {
    git push -q origin HEAD
    if ($LASTEXITCODE -ne 0) { Parar 'No se pudo subir a GitHub (¿sin internet o sin sesión en GitHub?).' }
    Write-Host 'Subido.' -ForegroundColor Green
}
Write-Host 'Todo al día.' -ForegroundColor Green
Start-Sleep 3
