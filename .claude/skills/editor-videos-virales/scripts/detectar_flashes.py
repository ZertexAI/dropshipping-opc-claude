#!/usr/bin/env python3
"""Detecta planos colados (flashes): cortes y duración de cada plano. Un plano de menos de --min s es un fallo.
Uso: detectar_flashes.py video.mp4 [--min 0.25]"""
import subprocess, sys, numpy as np
v = sys.argv[1]; mn = float(sys.argv[sys.argv.index('--min') + 1]) if '--min' in sys.argv else 0.25
fps = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip())
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'scale=96:170,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
d = np.frombuffer(raw, np.uint8)
h = 170
f = d.reshape(-1, h, 96).astype(np.int16); n = len(f)
# histograma de cada fotograma: un corte cambia el contenido de golpe (texto y zoom no)
hist = np.array([np.histogram(x, bins=32, range=(0, 256))[0] for x in f], float); hist /= hist.sum(1, keepdims=True)
dh = np.abs(np.diff(hist, axis=0)).sum(1)
dp = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
cortes = [i + 1 for i in range(n - 1) if dh[i] > 0.25 or dp[i] > 28]
lim = [0] + cortes + [n]
malos = 0
for a, b in zip(lim, lim[1:]):
    dur = (b - a) / fps
    marca = '  <-- COLADO' if dur < mn else ''
    malos += bool(marca)
    print(f"{a / fps:6.2f}-{b / fps:6.2f}s  {dur:5.2f}s{marca}")
print('PLANOS COLADOS:', malos)
