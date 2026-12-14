"""Flowframes integrado: interpola vídeos a 60 fps con RIFE, sin abrir la aplicación Flowframes.

Uso:
  python flowframes.py <vídeo o carpeta> <carpeta de salida> [--modelo rife-v4.6] [--fps 60] [--rapido]

- 30 fps -> 2x exacto (60). 24/25 fps -> lo que haga falta para llegar a 60.
- En los cortes de plano NO inventa fotogramas mezclando dos planos: repite el último del plano anterior.
- Conserva el audio original. Sale H.264 crf 14 (máxima calidad para Instagram/TikTok).
- Salta lo que ya está a 60 fps o lo que ya existe en la salida (se puede relanzar sin repetir trabajo).
- Por defecto corre con prioridad BAJA para no frenar el ordenador mientras trabajas (--rapido lo desactiva).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
except ImportError:
    sys.exit("Faltan librerías: ejecuta  python -m pip install numpy pillow")

EXE = "rife-ncnn-vulkan.exe" if os.name == "nt" else "rife-ncnn-vulkan"
SKILL = Path(__file__).resolve().parent.parent
EXT = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}


def buscar_rife():
    """RIFE_DIR, bin/ de la skill o ~/tools/rife-ncnn-vulkan*."""
    cands = []
    if os.environ.get("RIFE_DIR"):
        cands.append(Path(os.environ["RIFE_DIR"]))
    for base in (SKILL / "bin", Path.home() / "tools"):
        if base.exists():
            cands.append(base)
            cands += sorted(base.glob("rife-ncnn-vulkan*"), reverse=True)
    for c in cands:
        if (c / EXE).exists():
            return c
    return None


def herramienta(nombre):
    ruta = shutil.which(nombre)
    if not ruta:
        ayuda = "brew install ffmpeg" if sys.platform == "darwin" else "winget install Gyan.FFmpeg" if os.name == "nt" else "sudo apt install ffmpeg"
        sys.exit(f"No encuentro {nombre}. Instálalo con:  {ayuda}")
    return ruta


def prioridad_baja():
    """Que el ordenador siga yendo fluido mientras interpola."""
    try:
        if os.name == "nt":
            import ctypes
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)  # BELOW_NORMAL
        else:
            os.nice(10)
    except Exception:
        pass


def fps_de(fp, video):
    s = subprocess.run([fp, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "json", str(video)],
                       capture_output=True, text=True).stdout
    a, b = json.loads(s)["streams"][0]["avg_frame_rate"].split("/")
    return float(a) / float(b)


def cortes(frames):
    """Índices donde empieza un plano nuevo. Un corte es un salto grande y AISLADO;
    un movimiento rápido sube también los fotogramas vecinos y no cuenta."""
    ant, dif = None, []
    for f in frames:
        g = np.asarray(Image.open(f).convert("L").resize((180, 320)), dtype=float)
        if ant is not None:
            dif.append(np.abs(g - ant).mean())
        ant = g
    if len(dif) < 3:
        return []
    d = np.array(dif)
    umbral = max(np.median(d) * 4, 16)
    vecinos = np.maximum(np.roll(d, 1), np.roll(d, -1))
    vecinos[0], vecinos[-1] = d[1], d[-2]
    return [int(i) + 1 for i in np.where((d > umbral) & (d > vecinos * 2.5))[0]]


def enlazar(origen, destino):
    try:
        os.link(origen, destino)
    except OSError:
        shutil.copy(origen, destino)


def interpolar(video, salida, rife_dir, modelo, objetivo, ff, fp):
    fps = fps_de(fp, video)
    if fps > objetivo * 0.75:
        print(f"[salto] ya está a {fps:.0f} fps: {video.name}", flush=True)
        return
    factor = 2 if round(fps) * 2 == objetivo else objetivo / fps
    etiqueta = f"2x {objetivo}fps" if factor == 2 else f"{objetivo}fps"
    destino = salida / f"{video.stem} ({etiqueta}).mp4"
    if destino.exists():
        print(f"[salto] ya existe: {destino.name}", flush=True)
        return
    rife = rife_dir / EXE
    tmp = Path(tempfile.mkdtemp(prefix="flow_", dir=str(salida)))
    try:
        ent = tmp / "ent"
        ent.mkdir()
        subprocess.run([ff, "-y", "-v", "error", "-i", str(video), "-fps_mode", "passthrough", str(ent / "%08d.png")], check=True)
        frames = sorted(ent.glob("*.png"))
        inicio = [0] + cortes(frames) + [len(frames)]
        print(f"{video.name}: {fps:.0f} fps, {len(frames)} fotogramas, {len(inicio) - 1} planos -> x{factor:g}", flush=True)
        final = tmp / "final"
        final.mkdir()
        n = 0
        for p, (a, b) in enumerate(zip(inicio, inicio[1:])):
            trozo = frames[a:b]
            # Redondeo sobre el acumulado: la imagen nunca se desfasa del audio.
            salen = round(b * factor) - round(a * factor)
            if len(trozo) < 2:
                for _ in range(salen):
                    n += 1
                    shutil.copy(trozo[0], final / f"{n:08d}.png")
                continue
            pi, po = tmp / f"i{p}", tmp / f"o{p}"
            pi.mkdir()
            po.mkdir()
            for i, f in enumerate(trozo):
                enlazar(f, pi / f"{i + 1:08d}.png")
            subprocess.run([str(rife), "-i", str(pi), "-o", str(po), "-m", str(rife_dir / modelo), "-n", str(salen), "-f", "%08d.png"],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(rife_dir))
            for f in sorted(po.glob("*.png")):
                n += 1
                os.replace(f, final / f"{n:08d}.png")
            shutil.rmtree(pi)
            shutil.rmtree(po)
            print(f"  plano {p + 1}/{len(inicio) - 1} listo", flush=True)
        temporal = tmp / "salida.mp4"
        subprocess.run([ff, "-y", "-v", "error", "-framerate", str(objetivo), "-i", str(final / "%08d.png"), "-i", str(video),
                        "-map", "0:v:0", "-map", "1:a:0?", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(temporal)], check=True)
        shutil.move(str(temporal), str(destino))
        print(f"[ok] {destino}", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description="Interpola vídeos a 60 fps con RIFE (Flowframes sin aplicación).")
    ap.add_argument("entrada", help="vídeo o carpeta con vídeos")
    ap.add_argument("salida", help="carpeta donde se guardan los vídeos a 60 fps")
    ap.add_argument("--modelo", default="rife-v4.6")
    ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--rapido", action="store_true", help="prioridad normal (más rápido, pero usa más el ordenador)")
    a = ap.parse_args()
    ff, fp = herramienta("ffmpeg"), herramienta("ffprobe")
    rife_dir = buscar_rife()
    if not rife_dir:
        sys.exit("No encuentro RIFE. Instálalo una vez con:  python scripts/instalar_rife.py")
    if not a.rapido:
        prioridad_baja()
    ent, sal = Path(a.entrada), Path(a.salida)
    sal.mkdir(parents=True, exist_ok=True)
    videos = [ent] if ent.is_file() else sorted(v for v in ent.iterdir() if v.suffix.lower() in EXT)
    if not videos:
        sys.exit(f"No hay vídeos en {ent}")
    for v in videos:
        interpolar(v, sal, rife_dir, a.modelo, a.fps, ff, fp)


if __name__ == "__main__":
    main()
