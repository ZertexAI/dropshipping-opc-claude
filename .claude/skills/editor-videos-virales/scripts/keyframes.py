#!/usr/bin/env python3
"""Keyframes automáticos: detecta los planos de un vídeo YA montado y aplica a cada uno un zoom lento, lineal y
CENTRADO (con zoom_suave.py), alternando OUT e IN: 6 % OUT, 5 % IN, 4 % OUT, 3 % IN, 1,5 % OUT y vuelta a empezar.

Uso:
  python3 scripts/keyframes.py montaje_sin_texto.mp4 salida.mp4 [--saltar 7 8 9] [--lista]
  --lista   solo enseña los planos detectados (número, inicio, duración) para decidir cuáles saltar
  --saltar  números de plano (desde 1) que van SIN keyframe: los showcases / el pago
Va ANTES del texto: montar_video.py --sin_texto → keyframes.py → poner_textos.py → pulir_60fps.py.
Los tiempos no cambian, así que el .tramos.json del montaje sigue valiendo. El audio se copia tal cual.
"""
import argparse, os, shutil, subprocess, sys, tempfile
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zoom_suave import render  # noqa: E402

PATRON = [(1.06, 1.0), (1.0, 1.05), (1.04, 1.0), (1.0, 1.03), (1.015, 1.0)]


def fps_de(v):
    num, den = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate',
                               '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip().split('/')
    return float(num) / float(den or 1)


def planos(v):
    # passthrough: mismos fotogramas que lee zoom_suave.py (si no, un vídeo que empieza en 0,033 s mete uno de más y los cortes se desplazan)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-fps_mode', 'passthrough', '-vf', 'scale=96:170,format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 170, 96).astype(np.int16)
    hist = np.array([np.histogram(x, bins=32, range=(0, 256))[0] for x in f], float)
    hist /= hist.sum(1, keepdims=True)
    dh = np.abs(np.diff(hist, axis=0)).sum(1)
    dp = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    cortes = [i + 1 for i in range(len(f) - 1) if dh[i] > 0.25 or dp[i] > 28]
    lim = [0] + cortes + [len(f)]
    return list(zip(lim, lim[1:]))


ap = argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('salida', nargs='?')
ap.add_argument('--saltar', type=int, nargs='*', default=[])
ap.add_argument('--lista', action='store_true')
a = ap.parse_args()

fps = fps_de(a.entrada)
ps = planos(a.entrada)
if a.lista or not a.salida:
    for i, (f0, f1) in enumerate(ps, 1):
        print(f'plano {i:2d}: {f0 / fps:6.2f}s  dura {(f1 - f0) / fps:5.2f}s')
    sys.exit(0)

tmp = tempfile.mkdtemp(prefix='kf_')
lista = os.path.join(tmp, 'lista.txt')
k = 0
with open(lista, 'w') as L:
    for i, (f0, f1) in enumerate(ps, 1):
        if i in a.saltar:
            z0 = z1 = 1.0
        else:
            z0, z1 = PATRON[k % len(PATRON)]; k += 1
        out = os.path.join(tmp, f'{i:03d}.mp4')
        render(a.entrada, f0, f1 - f0, z0, z1, 1.0, 0.5, 0.5, out, fps=round(fps))
        L.write(f"file '{out}'\n")
        print(f'plano {i:2d}: {f0 / fps:6.2f}s  {"sin zoom" if z0 == z1 else f"zoom {z0:.3f}→{z1:.3f}"}')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-i', a.entrada,
                '-map', '0:v', '-map', '1:a?', '-c:v', 'copy', '-c:a', 'copy', '-movflags', '+faststart', a.salida],
               check=True)
shutil.rmtree(tmp)
print(a.salida)
