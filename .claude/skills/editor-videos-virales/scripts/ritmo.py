#!/usr/bin/env python3
"""Beats de la canción para que los cortes caigan al ritmo y el "pago" entre en el drop.

Uso (necesita librosa: python3 -m pip install librosa):
  python3 ritmo.py cancion.m4a --inicio 56.8 --dur 15
      → tempo, beats y golpes fuertes, en segundos DEL VÍDEO (0 = donde empieza la canción en el montaje)
  python3 ritmo.py cancion.m4a --inicio 56.8 --dur 15 --cortes 7.4 9.9 12.1 [--margen 0.35]
      → para cada corte previsto, el beat más cercano (preferiblemente fuerte) dentro del margen

Cómo se usa en el montaje: los cortes entre showcases (y el de entrada al primero) se mueven al beat
sugerido alargando o recortando el clip anterior; nunca se cambia la velocidad del clip para cuadrarlo.
"""
import argparse, json
import numpy as np
import librosa

ap = argparse.ArgumentParser()
ap.add_argument('cancion')
ap.add_argument('--inicio', type=float, default=0.0, help='segundo de la canción que suena en el t=0 del vídeo')
ap.add_argument('--dur', type=float, default=16.0)
ap.add_argument('--cortes', type=float, nargs='*', default=[])
ap.add_argument('--margen', type=float, default=0.35)
ap.add_argument('--json', action='store_true')
a = ap.parse_args()

y, sr = librosa.load(a.cancion, sr=22050, offset=a.inicio, duration=a.dur + 1)
onset = librosa.onset.onset_strength(y=y, sr=sr)
tempo, beats = librosa.beat.beat_track(onset_envelope=onset, sr=sr, units='frames')
bt = librosa.frames_to_time(beats, sr=sr)
fuerza = onset[beats] / (onset.max() or 1)
umbral = np.percentile(fuerza, 70) if len(fuerza) else 1
fuertes = [round(float(t), 3) for t, f in zip(bt, fuerza) if f >= umbral and t <= a.dur]
todos = [round(float(t), 3) for t in bt if t <= a.dur]

res = {'tempo': round(float(np.atleast_1d(tempo)[0]), 1), 'beats': todos, 'fuertes': fuertes, 'cortes': []}
for c in a.cortes:
    cerca = [t for t in todos if abs(t - c) <= a.margen]
    fu = [t for t in fuertes if abs(t - c) <= a.margen]
    elegido = min(fu or cerca, key=lambda t: abs(t - c)) if (fu or cerca) else None
    res['cortes'].append({'previsto': c, 'beat': elegido, 'fuerte': bool(fu), 'mover': None if elegido is None else round(elegido - c, 3)})

if a.json:
    print(json.dumps(res, ensure_ascii=False))
else:
    print(f"tempo ≈ {res['tempo']} bpm")
    print('beats:', ' '.join(f'{t:.2f}' for t in todos))
    print('fuertes:', ' '.join(f'{t:.2f}' for t in fuertes))
    for c in res['cortes']:
        print(f"corte {c['previsto']:.2f} → {c['beat'] if c['beat'] is not None else 'sin beat cerca'}"
              + (f" ({c['mover']:+.2f} s{', fuerte' if c['fuerte'] else ''})" if c['beat'] is not None else ''))
