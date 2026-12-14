#!/usr/bin/env python3
"""Pulido final: 60 fps con RIFE (lo que usa Flowframes por dentro) + un poco más de saturación y enfoque.
Uso: python3 pulir_60fps.py entrada.mp4 salida.mp4 [--sat 1.08] [--enfoque 0.35] [--sin60]
- RIFE v4.6 duplica los fotogramas; en los CORTES entre planos no se inventa nada (se repite el último fotograma del plano,
  si no saldría un fundido fantasma de los dos planos).
- El audio se copia tal cual. Se hace sobre el MP4 FINAL (ya con texto): el texto quieto se interpola sin problema.
- RIFE se busca en: variable de entorno RIFE_DIR → <SKILL>/herramientas/rife* → ~/.rife*. Si no está:
  python3 scripts/instalar_rife.py (o --sin60 para solo color y enfoque). Nunca minterpolate de ffmpeg: deforma.
"""
import argparse, glob, os, shutil, subprocess, sys, tempfile
import numpy as np

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXE = 'rife-ncnn-vulkan.exe' if os.name == 'nt' else 'rife-ncnn-vulkan'


def buscar_rife():
    candidatos = [os.environ.get('RIFE_DIR', '')]
    for base in (os.path.join(SKILL, 'herramientas'), os.path.expanduser('~')):
        candidatos += sorted(glob.glob(os.path.join(base, 'rife*')) + glob.glob(os.path.join(base, '.rife*', '*')) +
                             glob.glob(os.path.join(base, 'rife*', '*')))
    for c in candidatos:
        if c and os.path.isfile(os.path.join(c, EXE)) and os.path.isdir(os.path.join(c, 'rife-v4.6')):
            return c
    return None


ap = argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('salida')
ap.add_argument('--sat', type=float, default=1.08)
ap.add_argument('--enfoque', type=float, default=0.35)
ap.add_argument('--sin60', action='store_true')
ap.add_argument('--cortes', type=int, nargs='*', default=[],
                help='fotogramas (30 fps) donde EMPIEZA cada plano del montaje: se fuerzan como cortes aunque el detector no los vea')
a = ap.parse_args()
color = f"eq=saturation={a.sat},cas=strength={a.enfoque},format=yuv420p"

if a.sin60:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.entrada, '-vf', color, '-c:v', 'libx264', '-crf', '16',
                    '-preset', 'medium', '-c:a', 'copy', a.salida], check=True)
    raise SystemExit(print(a.salida))

RIFE = buscar_rife()
if not RIFE:
    sys.exit('No encuentro RIFE. Instálalo con: python3 scripts/instalar_rife.py  (o usa --sin60)')
tmp = tempfile.mkdtemp(prefix='rife_')
ent, sal = os.path.join(tmp, 'in'), os.path.join(tmp, 'out')
os.makedirs(ent); os.makedirs(sal)
subprocess.run(['ffmpeg', '-v', 'error', '-i', a.entrada, '-fps_mode', 'passthrough', os.path.join(ent, '%08d.png')], check=True)
n = len(os.listdir(ent))

# cortes: salto de imagen mucho mayor que el movimiento normal
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.entrada, '-vf', 'scale=160:-2,format=gray', '-f', 'rawvideo', '-'],
                     capture_output=True).stdout
d = np.frombuffer(raw, np.uint8); h = len(d) // 160 // n
f = d[:n * h * 160].reshape(n, h, 160).astype(np.int16)
dif = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
cortes = [i for i, v in enumerate(dif) if v > max(30, 4 * np.median(dif))]   # corte entre i e i+1
# un corte entre dos planos de la misma habitación puede no superar el umbral: --cortes los fuerza
cortes = sorted(set(cortes) | {c - 1 for c in a.cortes if 0 < c < n})

subprocess.run([os.path.join(RIFE, 'rife-ncnn-vulkan'), '-i', ent, '-o', sal, '-m', os.path.join(RIFE, 'rife-v4.6'),
                '-n', str(2 * n)], check=True, cwd=RIFE, capture_output=True)
outs = sorted(os.listdir(sal))
# salida k (0-based): par = original k/2, impar = intermedio entre k//2 y k//2+1
for i in cortes:
    shutil.copy(os.path.join(sal, outs[2 * i]), os.path.join(sal, outs[2 * i + 1]))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '60', '-i', os.path.join(sal, '%08d.png'), '-i', a.entrada,
                '-map', '0:v', '-map', '1:a', '-vf', color, '-c:v', 'libx264', '-crf', '16', '-preset', 'medium',
                '-c:a', 'copy', '-shortest', a.salida], check=True)
shutil.rmtree(tmp)
print(a.salida, f'{n} -> {2 * n} fotogramas; cortes sin interpolar: {len(cortes)}')
