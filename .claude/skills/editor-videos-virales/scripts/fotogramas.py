#!/usr/bin/env python3
"""Saca fotogramas de un vídeo para MIRARLO de verdad (vídeos de referencia, clips generados, MP4 final):
  - fotogramas sueltos (por defecto 1 cada 0,5 s) en <salida>/f_001.jpg …, con el segundo en el nombre;
  - hoja de contacto con la marca de tiempo en cada fotograma (<salida>/hoja.jpg) para revisar todo de un vistazo;
  - opcional: simulación de la zona segura del móvil (recorte 1320x2868 + franja de interfaz arriba) en los
    segundos que digas, para comprobar que el texto no toca bordes ni la hora.

Uso:
  python3 scripts/fotogramas.py video.mp4 --salida trabajo/hoja_v1 [--fps 2] [--cols 8] [--ancho 180]
          [--zona_segura 0.5,6,13.5] [--desde 2.0 --hasta 4.0]
"""
import argparse, glob, os, subprocess
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "fonts", "inter.ttf")


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def hoja(frames, fps, desde, cols, ancho, dst):
    ims = [Image.open(f).convert("RGB") for f in frames]
    if not ims:
        return
    r = ancho / ims[0].width; alto = int(ims[0].height * r)
    filas = (len(ims) + cols - 1) // cols
    out = Image.new("RGB", (cols * ancho, filas * (alto + 22)), "white")
    d = ImageDraw.Draw(out)
    try:
        f = ImageFont.truetype(FONT, 16)
    except Exception:
        f = ImageFont.load_default()
    for i, im in enumerate(ims):
        x, y = (i % cols) * ancho, (i // cols) * (alto + 22)
        out.paste(im.resize((ancho, alto)), (x, y + 22))
        d.text((x + 4, y + 2), f"{desde + i / fps:.1f}s", fill="black", font=f)
    out.save(dst, quality=85)


def zona_segura(video, t, dst):
    tmp = dst + ".tmp.png"
    run(["ffmpeg", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", tmp])
    im = Image.open(tmp).convert("RGB"); os.remove(tmp)
    w, h = im.size
    vis = int(h * 1320 / 2868)                   # ancho visible en un móvil alto (≈82 % de un 9:16)
    m = max(0, (w - vis) // 2)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, w, int(h * 0.12)], fill=(255, 0, 0, 90))      # hora / iconos / nombre de cuenta
    d.rectangle([0, int(h * 0.80), w, h], fill=(255, 0, 0, 60))      # descripción y botones de abajo
    d.rectangle([0, 0, m, h], fill=(0, 0, 0, 160)); d.rectangle([w - m, 0, w, h], fill=(0, 0, 0, 160))  # recorte lateral
    out = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out.save(dst, quality=88)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("video"); a.add_argument("--salida", required=True)
    a.add_argument("--fps", type=float, default=2.0, help="2 = un fotograma cada 0,5 s; 10 para mirar un tramo corto")
    a.add_argument("--cols", type=int, default=8); a.add_argument("--ancho", type=int, default=180)
    a.add_argument("--desde", type=float, default=0.0); a.add_argument("--hasta", type=float)
    a.add_argument("--zona_segura", default="", help="segundos separados por comas")
    o = a.parse_args()
    os.makedirs(o.salida, exist_ok=True)
    for f in glob.glob(os.path.join(o.salida, "f_*.jpg")):
        os.remove(f)
    cmd = ["ffmpeg", "-y"] + (["-ss", str(o.desde)] if o.desde else []) + ["-i", o.video]
    if o.hasta:
        cmd += ["-t", str(o.hasta - o.desde)]
    cmd += ["-vf", f"fps={o.fps}", "-q:v", "3", os.path.join(o.salida, "f_%03d.jpg")]
    run(cmd)
    frames = sorted(glob.glob(os.path.join(o.salida, "f_*.jpg")))
    hoja(frames, o.fps, o.desde, o.cols, o.ancho, os.path.join(o.salida, "hoja.jpg"))
    for t in [x for x in o.zona_segura.split(",") if x.strip()]:
        zona_segura(o.video, float(t), os.path.join(o.salida, f"zona_segura_{float(t):.1f}s.jpg"))
    print(f"{len(frames)} fotogramas en {o.salida} · hoja: {os.path.join(o.salida, 'hoja.jpg')}")
    if len(frames) > 40:
        print("Muchos fotogramas: mira primero la hoja y luego solo los tramos dudosos (--desde/--hasta).")


if __name__ == "__main__":
    main()
