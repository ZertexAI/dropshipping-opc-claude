#!/usr/bin/env python3
"""Evita planos colados: para cada tramo [archivo, f0, n, ...] de un config, detecta los cortes del archivo fuente
alrededor del rango y mueve f0 (manteniendo n) para que el tramo quede ENTERO dentro de un solo plano.
Si el plano es más corto que n, recorta n. Uso: ajustar_tramos.py config.json [--aplicar]"""
import json, subprocess, sys
import numpy as np

def cortes(src, a, b):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf',
                          f"select='between(n,{a},{b - 1})',scale=96:170,format=gray", '-fps_mode', 'passthrough',
                          '-f', 'rawvideo', '-'], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 170, 96).astype(np.int16)
    hist = np.array([np.histogram(x, bins=32, range=(0, 256))[0] for x in f], float); hist /= hist.sum(1, keepdims=True)
    dh = np.abs(np.diff(hist, axis=0)).sum(1); dp = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    return [a + i + 1 for i in range(len(f) - 1) if dh[i] > 0.25 or dp[i] > 28], a + len(f)

cfgp = sys.argv[1]; cfg = json.load(open(cfgp)); cambios = 0
for i, s in enumerate(cfg["segs"]):
    src, f0, n = s[0], int(s[1]), int(s[2])
    a = max(0, f0 - 20); cs, fin = cortes(src, a, f0 + n + 20)
    lim = [a] + cs + [fin]
    planos = [(x, y) for x, y in zip(lim, lim[1:])]
    # plano que contiene más fotogramas del tramo
    ini, fn = max(planos, key=lambda p: min(p[1], f0 + n) - max(p[0], f0))
    nf0, nn = f0, n
    if nf0 < ini: nf0 = ini
    if nf0 + nn > fn: nf0 = max(ini, fn - nn)
    if nf0 + nn > fn: nn = fn - nf0
    if (nf0, nn) != (f0, n):
        cambios += 1
        print(f"tramo {i}: {f0}+{n} → {nf0}+{nn}  (plano fuente {ini}-{fn}, cortes {cs})")
        s[1], s[2] = nf0, nn
print('tramos corregidos:', cambios)
if '--aplicar' in sys.argv and cambios:
    json.dump(cfg, open(cfgp, 'w'), indent=1)
