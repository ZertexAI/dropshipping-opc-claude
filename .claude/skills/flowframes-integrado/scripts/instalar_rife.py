"""Instala RIFE (rife-ncnn-vulkan 20221029, el mismo motor que usa Flowframes) en ~/tools.

Uso: python instalar_rife.py
Descarga la versión oficial de GitHub (nihui/rife-ncnn-vulkan) para tu sistema, la descomprime,
la desbloquea en Mac y comprueba que trae el modelo rife-v4.6. Solo hace falta una vez por ordenador.
"""
import os
import platform
import stat
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

VERSION = "20221029"
BASE = f"https://github.com/nihui/rife-ncnn-vulkan/releases/download/{VERSION}/"
SISTEMA = {"Darwin": "macos", "Windows": "windows", "Linux": "ubuntu"}[platform.system()]
NOMBRE = f"rife-ncnn-vulkan-{VERSION}-{SISTEMA}"
DESTINO = Path.home() / "tools"


def main():
    carpeta = DESTINO / NOMBRE
    exe = carpeta / ("rife-ncnn-vulkan.exe" if os.name == "nt" else "rife-ncnn-vulkan")
    if exe.exists():
        print(f"RIFE ya está instalado en {carpeta}")
        return
    DESTINO.mkdir(parents=True, exist_ok=True)
    zip_path = DESTINO / f"{NOMBRE}.zip"
    print(f"Descargando {BASE}{NOMBRE}.zip ...")
    urllib.request.urlretrieve(BASE + NOMBRE + ".zip", zip_path)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(DESTINO)
    zip_path.unlink()
    if os.name != "nt":
        exe.chmod(exe.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    if platform.system() == "Darwin":
        subprocess.run(["xattr", "-dr", "com.apple.quarantine", str(carpeta)], check=False)
    if not (carpeta / "rife-v4.6").exists():
        sys.exit("Instalado, pero falta el modelo rife-v4.6 dentro de la carpeta.")
    print(f"Listo: RIFE en {carpeta}")


if __name__ == "__main__":
    main()
