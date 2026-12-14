#!/usr/bin/env python3
"""Comprueba que un clip/vídeo arranca YA en movimiento (un arranque quieto mata la retención).

Uso: python3 check_arranque.py video.mp4 [--desde 0] [--seg 2]
Mide la diferencia media entre fotogramas (10 fps, gris) y dice en qué segundo empieza el movimiento real
(primer instante en que supera el 60 % del movimiento típico del tramo). Si es > 0,15 s, hay que recortar
ese arranque (usar ese valor como inicio del tramo). Salida con código 1 si el arranque está quieto.
"""
import argparse, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('video')
ap.add_argument('--desde', type=float, default=0.0)
ap.add_argument('--seg', type=float, default=2.0)
a = ap.parse_args()
w = 160
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a.desde), '-t', str(a.seg), '-i', a.video,
                      '-vf', f'fps=10,scale={w}:-2,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
d = np.frombuffer(raw, np.uint8)
h = None
for hh in range(2, 1000, 2):
    if len(d) % (w * hh) == 0 and len(d) // (w * hh) in range(int(a.seg * 10) - 1, int(a.seg * 10) + 2):
        h = hh; break
f = d.reshape(-1, h, w).astype(np.int16)
diff = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
ref = np.percentile(diff, 75)
# Umbral exigente (con 0,35 pasaban clips que a ojo se ven parados): 0,6 del movimiento típico
inicio = next((i / 10 for i, v in enumerate(diff) if v >= 0.6 * ref), 0.0)
print(f'movimiento típico {ref:.1f} · empieza a moverse en {inicio:.1f} s')
if inicio > 0.15:
    print(f'ARRANQUE QUIETO: recortar {inicio:.1f} s del principio')
    sys.exit(1)
print('OK: arranca en movimiento')
