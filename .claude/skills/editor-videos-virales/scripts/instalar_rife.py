#!/usr/bin/env python3
"""Descarga RIFE (rife-ncnn-vulkan, el mismo motor que usa Flowframes) para el pulido a 60 fps.
Uso: python3 scripts/instalar_rife.py
Lo deja en <SKILL>/herramientas/rife/ y pulir_60fps.py lo encuentra solo. Funciona en macOS, Windows y Linux.
En Windows también vale Flowframes (interfaz gráfica), pero entonces el 60 fps se hace a mano fuera de la skill.
"""
import os, platform, shutil, stat, subprocess, sys, tempfile, urllib.request, zipfile

VERSION = '20221029'
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESTINO = os.path.join(SKILL, 'herramientas', 'rife')
sistema = {'Darwin': 'macos', 'Windows': 'windows', 'Linux': 'ubuntu'}.get(platform.system())
if not sistema:
    sys.exit(f'Sistema no soportado: {platform.system()}')

carpeta = f'rife-ncnn-vulkan-{VERSION}-{sistema}'
if os.path.isdir(os.path.join(DESTINO, carpeta)):
    sys.exit(print(f'RIFE ya está instalado en {os.path.join(DESTINO, carpeta)}'))

url = f'https://github.com/nihui/rife-ncnn-vulkan/releases/download/{VERSION}/{carpeta}.zip'
print(f'Descargando {url} …')
tmp = tempfile.mkdtemp(prefix='rife_')
zp = os.path.join(tmp, 'rife.zip')
urllib.request.urlretrieve(url, zp)
os.makedirs(DESTINO, exist_ok=True)
with zipfile.ZipFile(zp) as z:
    z.extractall(DESTINO)
shutil.rmtree(tmp)

exe = os.path.join(DESTINO, carpeta, 'rife-ncnn-vulkan' + ('.exe' if sistema == 'windows' else ''))
if sistema != 'windows':
    os.chmod(exe, os.stat(exe).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
if sistema == 'macos':
    # sin esto macOS bloquea el binario descargado ("no se puede abrir porque proviene de un desarrollador no identificado")
    subprocess.run(['xattr', '-dr', 'com.apple.quarantine', os.path.join(DESTINO, carpeta)], capture_output=True)
if not os.path.isdir(os.path.join(DESTINO, carpeta, 'rife-v4.6')):
    sys.exit('Descargado, pero falta el modelo rife-v4.6 dentro del zip.')
print(f'RIFE instalado en {os.path.join(DESTINO, carpeta)}')
