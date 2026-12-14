#!/usr/bin/env python3
"""Pone el texto DESPUÉS del montaje y los keyframes: superpone capas de texto por tramos de tiempo sobre el vídeo ya escalado
(1080x1920, sin texto) y normaliza el volumen (loudnorm -14 LUFS). Si hay que corregir un texto, se repite solo
este paso (gratis), nunca el escalado.

Cada capa puede ser:
  - texto normal            → texto centrado arriba con las reglas de text_png (2-3 líneas, 66 % del ancho, y=0.15)
  - "texto|x|y|tam|alin"    → texto suelto posicionado (ver textos_capa.py); varios elementos separados por " ;; "
  - "PNG=ruta.png"          → capa ya hecha

Uso:
  python3 scripts/poner_textos.py --video montaje_kf.mp4 --salida final.mp4 \
      --tramo 0 4.2 "DO NOT show this to a [NICHE] fan… 😱🔥" \
      --tramo 4.2 99 "\"Babe stop buying…\"|0.5|0.15|76|c ;; Me: 😎|0.14|0.44|82|l"
  python3 scripts/poner_textos.py --video montaje_kf.mp4 --salida final.mp4 --tramos video_720.mp4.tramos.json
     (el .tramos.json lo deja montar_video.py / montar_escenas.py con --sin_texto)
"""
import argparse, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_video import text_png, run, dur  # noqa: E402
from textos_capa import capa  # noqa: E402


def render(spec, path, y_rel=None, size=None):
    spec = spec.replace("\\n", "\n")
    if spec.startswith("PNG="):
        return spec[4:]
    if "|" in spec:
        capa(path, [e.strip() for e in spec.split(";;")])
    else:
        text_png(spec, path, y_rel=y_rel, size=size)
    return path


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--video", required=True); a.add_argument("--salida", required=True)
    a.add_argument("--tramo", nargs=3, action="append", metavar=("INICIO", "FIN", "CAPA"), default=[])
    a.add_argument("--tramos", help="JSON con {'tramos': [[inicio, fin, capa], ...]}")
    a.add_argument("--sin_loudnorm", action="store_true")
    o = a.parse_args()
    tramos = [(float(x), float(y), t) for x, y, t in o.tramo]
    y_rel = size = None
    if o.tramos:
        j = json.load(open(o.tramos))
        tramos += [(float(x), float(y), t) for x, y, t in j["tramos"]]
        y_rel, size = j.get("texto_y"), j.get("tam_texto")
    if not tramos:
        raise SystemExit("ERROR: no hay tramos de texto.")
    T = dur(o.video)
    with tempfile.TemporaryDirectory() as d:
        cache, cmd, fc, prev = {}, ["ffmpeg", "-y", "-i", o.video], "", "[0:v]"
        for i, (x, y, spec) in enumerate(tramos):
            if spec not in cache:
                cache[spec] = (len(cache) + 1, render(spec, os.path.join(d, f"t{len(cache)}.png"), y_rel, size))
                cmd += ["-i", cache[spec][1]]
            k = cache[spec][0]
            fc += f"{prev}[{k}:v]overlay=0:0:enable='between(t,{x},{min(y, T + 1)})'[v{i}];"
            prev = f"[v{i}]"
        cmd += ["-filter_complex", fc.rstrip(";"), "-map", prev, "-map", "0:a?", "-c:v", "libx264", "-crf", "17",
                "-preset", "medium", "-pix_fmt", "yuv420p"]
        if not o.sin_loudnorm:
            cmd += ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
        cmd += ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", o.salida]
        run(cmd)
    print("OK", o.salida, f"({len(tramos)} tramos)")


if __name__ == "__main__":
    main()
