# instalar.ps1 - deja un ordenador Windows trabajando con Claude Code igual que el PC principal:
# proyecto en D:\DROPSHIPPING-OPC (clonado de GitHub), memoria y ajustes de Claude, skills,
# ffmpeg, RIFE, entorno de Python .venv-img y variables para que nada vaya a C:.
# Se puede repetir sin miedo. Uso: doble clic en INSTALAR.bat

$ErrorActionPreference = 'Continue'
$ProgressPreference = 'SilentlyContinue'
$aqui = Split-Path $PSScriptRoot -Parent          # raíz del clon desde el que se ejecuta
$destino = 'D:\DROPSHIPPING-OPC'

function Paso($t)  { Write-Host "`n==> $t" -ForegroundColor Cyan }
function Aviso($t) { Write-Host "    ! $t" -ForegroundColor Yellow }
function Bien($t)  { Write-Host "    OK $t" -ForegroundColor Green }
function Parar($t) { Write-Host "`nERROR: $t" -ForegroundColor Red; Read-Host 'Pulsa Enter para cerrar'; exit 1 }
function Get-Disco($letra) { Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='${letra}:'" }

# ---------------------------------------------------------------- 0. Git
Paso 'Git'
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Aviso 'No hay Git: lo instalo con winget'
    winget install -e --id Git.Git --silent --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { Parar 'No se pudo instalar Git. Instálalo desde git-scm.com y repite.' }
}
Bien 'Git listo'

# ---------------------------------------------------------------- 1. Unidad D:
Paso 'Unidad D: (la memoria y las skills usan rutas D:\DROPSHIPPING-OPC)'
$disco = Get-Disco 'D'
if ($disco -and $disco.DriveType -eq 2) {
    $libre = 'P','Q','R','S','T','U','V','W' | Where-Object { -not (Get-Disco $_) } | Select-Object -First 1
    Aviso "Hay un pendrive con la letra D:. Lo paso a ${libre}: (Windows pedirá permiso de administrador: acepta)."
    $cmd = "Get-Partition -DriveLetter D | Set-Partition -NewDriveLetter $libre"
    $enc = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($cmd))
    Start-Process powershell -Verb RunAs -Wait -ArgumentList "-NoProfile -EncodedCommand $enc"
    Start-Sleep 3
    if (Get-Disco 'D') { Parar 'No se pudo cambiar la letra del pendrive. Cámbiala a mano (Win+X > Administración de discos) y repite.' }
    if ($aqui -like 'D:*') { $aqui = $libre + $aqui.Substring(1) }
    $disco = $null
}
if (-not $disco) {
    New-Item -ItemType Directory -Force 'C:\DISCO_D' | Out-Null
    subst D: C:\DISCO_D
    if (-not (Test-Path 'D:\')) { Parar 'No se pudo crear la unidad D: virtual (subst).' }
    New-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -Name 'DiscoD_DROPSHIPPING' `
        -Value 'subst.exe D: C:\DISCO_D' -PropertyType String -Force | Out-Null
    Bien 'Creada D: virtual -> C:\DISCO_D (se monta sola al iniciar sesión)'
} elseif ($disco.DriveType -ne 3 -or $disco.VolumeName -eq 'Google Drive') {
    Parar "D: no sirve ($($disco.VolumeName), tipo $($disco.DriveType): DVD o Google Drive). Cámbiale la letra y repite."
} else { Bien 'Este ordenador ya tiene D:' }
$raizReal = 'D:\'
$map = (subst) | Where-Object { $_ -like 'D:\*' }
if ($map) { $raizReal = ($map -split '=> ')[1].Trim() }

# ---------------------------------------------------------------- 2. Repositorio en D:\DROPSHIPPING-OPC
Paso "Repositorio en $destino"
$origen = (git -C $aqui remote get-url origin 2>$null)
if (Test-Path (Join-Path $destino '.git')) {
    git -C $destino pull --ff-only
    Bien 'Ya estaba clonado: actualizado'
} elseif ($aqui -ieq $destino) {
    Bien 'Ya está en su sitio'
} elseif (Test-Path $destino) {
    # Carpeta con trabajo pero sin git (p. ej. el PC de siempre): se convierte sin borrar nada
    if (-not $origen) { Parar "No sé la dirección del repositorio. Ejecuta este instalador desde un clon de GitHub." }
    git -C $destino init -b main | Out-Null
    git -C $destino remote add origin $origen
    git -C $destino fetch origin
    git -C $destino reset --mixed origin/main | Out-Null
    git -C $destino checkout -- . 2>$null
    Bien 'Carpeta existente enlazada al repositorio (lo tuyo que no estaba en GitHub no se toca)'
} else {
    if (-not $origen) { Parar 'No sé la dirección del repositorio. Clona primero el repositorio de GitHub y ejecuta INSTALAR.bat desde ahí.' }
    git clone $origen $destino
    if ($LASTEXITCODE -ne 0) { Parar 'No se pudo clonar (¿tienes acceso al repositorio privado?).' }
    Bien "Clonado en $destino"
}
foreach ($c in '_tmp','_trabajo','clips','musica','salidas','referencias','avatares','Vídeos listos') {
    New-Item -ItemType Directory -Force (Join-Path $destino $c) | Out-Null
}

# ---------------------------------------------------------------- 3. Variables: Claude y cachés en D:
Paso 'Claude Code y cachés en D: (nada en C:)'
$cfg = Join-Path $destino '_claude'
$vars = @{
    'CLAUDE_CONFIG_DIR' = $cfg
    'HF_HOME'           = Join-Path $destino '_cache\huggingface'
    'PIP_CACHE_DIR'     = Join-Path $destino '_cache\pip'
}
foreach ($k in $vars.Keys) {
    New-Item -ItemType Directory -Force $vars[$k] | Out-Null
    [Environment]::SetEnvironmentVariable($k, $vars[$k], 'User')
    Set-Item "env:$k" $vars[$k]
}
if (Get-Command npm -ErrorAction SilentlyContinue) {
    New-Item -ItemType Directory -Force (Join-Path $destino '_cache\npm') | Out-Null
    npm config set cache (Join-Path $destino '_cache\npm') | Out-Null
}
Bien 'CLAUDE_CONFIG_DIR, HF_HOME y PIP_CACHE_DIR apuntan a D:'
$mem = Join-Path $cfg 'projects\d--DROPSHIPPING-OPC\memory'
Bien ("Memoria: {0} notas" -f (Get-ChildItem $mem -File -ErrorAction SilentlyContinue).Count)
if ($raizReal -ne 'D:\') {
    # D: virtual: la misma memoria sirve también con la ruta real
    $proj = Join-Path $cfg 'projects'
    $claveReal = Join-Path $proj ((Join-Path $raizReal 'DROPSHIPPING-OPC') -replace '[^A-Za-z0-9]', '-')
    if (-not (Test-Path $claveReal)) { New-Item -ItemType Junction -Path $claveReal -Target (Join-Path $proj 'd--DROPSHIPPING-OPC') | Out-Null }
}

# ---------------------------------------------------------------- 4. ffmpeg y RIFE (no van en GitHub: pesan 660 MB)
$herr = Join-Path $destino '.claude\skills\editor-videos-virales\herramientas'
$tmp  = Join-Path $destino '_tmp\instalacion'
New-Item -ItemType Directory -Force $tmp | Out-Null

Paso 'ffmpeg / ffprobe (gyan.dev, versión essentials)'
$ffdir = Join-Path $herr 'ffmpeg'
if ((Test-Path "$ffdir\ffmpeg.exe") -and (Test-Path "$ffdir\ffprobe.exe")) { Bien 'Ya estaba' }
else {
    $zip = Join-Path $tmp 'ffmpeg.zip'
    Invoke-WebRequest 'https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip' -OutFile $zip
    Expand-Archive $zip (Join-Path $tmp 'ffmpeg') -Force
    New-Item -ItemType Directory -Force $ffdir | Out-Null
    Get-ChildItem (Join-Path $tmp 'ffmpeg') -Recurse -Include ffmpeg.exe, ffprobe.exe | Copy-Item -Destination $ffdir -Force
    if (Test-Path "$ffdir\ffmpeg.exe") { Bien 'ffmpeg instalado' } else { Aviso 'No se pudo instalar ffmpeg' }
}

Paso 'RIFE (motor de 60 fps de Flowframes)'
$rifeNombre = 'rife-ncnn-vulkan-20221029-windows'
$rife = Join-Path $herr "rife\$rifeNombre"
if (Test-Path "$rife\rife-ncnn-vulkan.exe") { Bien 'Ya estaba' }
else {
    $zip = Join-Path $tmp 'rife.zip'
    Invoke-WebRequest "https://github.com/nihui/rife-ncnn-vulkan/releases/download/20221029/$rifeNombre.zip" -OutFile $zip
    New-Item -ItemType Directory -Force (Join-Path $herr 'rife') | Out-Null
    Expand-Archive $zip (Join-Path $herr 'rife') -Force
    if (Test-Path "$rife\rife-ncnn-vulkan.exe") { Bien 'RIFE instalado' } else { Aviso 'No se pudo instalar RIFE' }
}
$enlace = Join-Path $destino ".claude\skills\flowframes-integrado\bin\$rifeNombre"
if (-not (Test-Path $enlace) -and (Test-Path $rife)) {
    New-Item -ItemType Directory -Force (Split-Path $enlace) | Out-Null
    New-Item -ItemType Junction -Path $enlace -Target $rife | Out-Null
    Bien 'Enlace de RIFE para la skill de Flowframes'
}
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue

# ---------------------------------------------------------------- 5. Python
Paso 'Python 3.13 y entorno D:\DROPSHIPPING-OPC\.venv-img'
$py = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
if (-not (Test-Path $py)) {
    $alt = & py -3.13 -c "import sys;print(sys.executable)" 2>$null
    if ($LASTEXITCODE -eq 0 -and $alt) { $py = $alt.Trim() }
}
if (-not (Test-Path $py)) {
    Aviso 'No hay Python 3.13: lo instalo con winget'
    winget install -e --id Python.Python.3.13 --scope user --silent --accept-package-agreements --accept-source-agreements
    $py = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
    if (-not (Test-Path $py)) { Parar 'No se pudo instalar Python 3.13. Instálalo desde python.org (3.13) y repite.' }
}
$venv = Join-Path $destino '.venv-img'
if (-not (Test-Path "$venv\Scripts\python.exe")) { & $py -m venv $venv }
& "$venv\Scripts\python.exe" -m pip install --upgrade pip --quiet --disable-pip-version-check
& "$venv\Scripts\python.exe" -m pip install -r (Join-Path $destino '_instalacion\requirements_venv.txt') --quiet --disable-pip-version-check
if ($LASTEXITCODE -ne 0) { Parar 'Fallo instalando las librerías de Python (mira el mensaje de arriba).' }
Bien 'Entorno .venv-img listo (Pillow, numpy, opencv, librosa, faster-whisper...)'

# ---------------------------------------------------------------- 6. Comprobaciones
Paso 'Comprobaciones'
if (Get-Command node -ErrorAction SilentlyContinue) { Bien 'Node.js' } else { Aviso 'Node.js no está (solo para tocar webs de Whop): winget install -e --id OpenJS.NodeJS.LTS' }
if (Get-Command code -ErrorAction SilentlyContinue) { Bien 'VS Code' } else { Aviso 'VS Code no está: winget install -e --id Microsoft.VisualStudioCode (y luego la extensión Claude Code)' }
Write-Host ("    Gráfica: {0}  (RIFE / 60 fps va lento sin gráfica dedicada)" -f ((Get-CimInstance Win32_VideoController).Name -join ', '))

Write-Host "`nLISTO." -ForegroundColor Green
Write-Host '1. Cierra VS Code del todo y vuelve a abrirlo (para que coja las variables nuevas).' -ForegroundColor Green
Write-Host '2. Archivo > Abrir carpeta > D:\DROPSHIPPING-OPC, e inicia sesión en Claude con TU cuenta.' -ForegroundColor Green
Write-Host '3. En claude.ai > Ajustes > Conectores: conecta Higgsfield, Google Drive y Shopify con tus cuentas.' -ForegroundColor Green
Read-Host "`nPulsa Enter para cerrar"
