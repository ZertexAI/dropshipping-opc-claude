#!/usr/bin/env python3
"""Comprueba que la máquina tiene lo necesario para la skill: ffmpeg/ffprobe, librerías de Python, fuente y emojis,
RIFE para los 60 fps, librosa para los beats, yt-dlp (opcional) y si hay canción por defecto.
Uso: python3 scripts/comprobar.py
Instalar todas las librerías de golpe: python3 -m pip install -r requirements.txt"""
import importlib, os, shutil, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SKILL, "scripts"))
ok = True


def check(nombre, cond, ayuda, obligatorio=True):
    global ok
    print(("OK   " if cond else ("FALTA" if obligatorio else "aviso")) + f"  {nombre}" + ("" if cond else f"  → {ayuda}"))
    if obligatorio and not cond:
        ok = False


def lib(modulo, pip, uso, obligatorio=True):
    try:
        m = importlib.import_module(modulo)
        check(f"{pip} {getattr(m, '__version__', '')} ({uso})", True, "")
    except ImportError:
        check(f"{pip} ({uso})", False, f"python3 -m pip install {pip}", obligatorio)


check("python3 >= 3.8", sys.version_info >= (3, 8), "instala Python 3")
lib("PIL", "Pillow", "textos")
lib("numpy", "numpy", "cortes y comprobaciones")
lib("cv2", "opencv-python", "keyframes de zoom")
lib("librosa", "librosa", "cortes al beat y drop", obligatorio=False)
check("ffmpeg", bool(shutil.which("ffmpeg")), "macOS: brew install ffmpeg · Windows: winget install ffmpeg · Linux: apt install ffmpeg")
check("ffprobe", bool(shutil.which("ffprobe")), "viene con ffmpeg")
check("fuente Inter", os.path.exists(os.path.join(SKILL, "assets", "fonts", "inter.ttf")), "falta assets/fonts/inter.ttf")
check("emojis de Apple", os.path.exists(os.path.join(SKILL, "assets", "emoji_atlas.png")) and
      os.path.exists(os.path.join(SKILL, "assets", "emoji_index.json")), "faltan assets/emoji_atlas.png y emoji_index.json")
rife = None
try:
    # solo la parte de arriba de pulir_60fps.py (buscar_rife), sin ejecutar el script
    src = open(os.path.join(SKILL, "scripts", "pulir_60fps.py"), encoding="utf-8").read()
    ns = {"__file__": os.path.join(SKILL, "scripts", "pulir_60fps.py")}
    exec(src.split("ap = argparse.ArgumentParser()")[0], ns)
    rife = ns["buscar_rife"]()
except Exception:
    pass
check(f"RIFE para 60 fps{f' ({rife})' if rife else ''}", bool(rife),
      "python3 scripts/instalar_rife.py (o en la configuración: 60 fps = no)", obligatorio=False)
mus = os.path.join(SKILL, "assets", "musica")
check("canción por defecto", os.path.isdir(mus) and any(f.startswith("cancion_por_defecto") for f in os.listdir(mus)),
      "opcional: pon tu canción en assets/musica/cancion_por_defecto.m4a (o pasa --musica siempre)", obligatorio=False)
print("\nTodo listo." if ok else "\nFalta algo obligatorio (arriba).")
sys.exit(0 if ok else 1)
