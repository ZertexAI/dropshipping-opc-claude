"""Saca la lista de códigos de reels que ha guardado pr_q (búsquedas) para pasársela a ig_meta.py.
Uso: python3 codigos.py <codigos_recibidos.json> <salida.txt> [--sin meta.jsonl ...]
- codigos_recibidos.json: localStorage.pr_codes pasado con el receptor ({búsqueda: [códigos]}).
- --sin: quita los códigos que ya estén leídos en esos meta.jsonl (para no volver a leerlos).
Escribe un código por línea, sin repetir, y dice cuántos hay por búsqueda."""
import json, sys

args = sys.argv[1:]
sin = []
if '--sin' in args:
    i = args.index('--sin'); sin = args[i + 1:]; args = args[:i]
if len(args) < 2:
    sys.exit(__doc__)
Q = json.load(open(args[0]))
hechos = set()
for f in sin:
    try:
        for l in open(f):
            try:
                hechos.add(json.loads(l)['code'])
            except Exception:
                pass
    except FileNotFoundError:
        pass
vistos, salida = set(), []
for q, cs in Q.items():
    nuevos = [c for c in cs if c not in vistos and c not in hechos]
    vistos.update(cs); salida += nuevos
    print(f'{q}: {len(cs)} códigos, {len(nuevos)} nuevos')
open(args[1], 'w').write('\n'.join(salida) + ('\n' if salida else ''))
print('TOTAL', len(salida), '→', args[1])
