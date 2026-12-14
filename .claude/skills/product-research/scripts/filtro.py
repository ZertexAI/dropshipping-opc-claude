"""Filtro OPC, pasos 1 a 3, cuenta por cuenta: vídeos al día, viral reciente y comentarios por vista.
Uso: python3 filtro.py <perfiles.json> [meta.jsonl ...]
- perfiles.json: lo que guarda pr_fn en localStorage.pr_perf (pasado con el receptor).
- meta.jsonl (opcional): salida de ig_meta.py con los códigos de esos reels (comentarios y caption).
Las fechas salen del código de cada reel (igfecha.py), así que los pasos 1 y 2 funcionan aunque ig_meta no haya podido leer.
Umbrales:
  1) ≥2 vídeos al día del mismo producto (≥14 reels en 7 días; 10-13 = casi).
  2) un reel de ≥100 mil vistas en los últimos 10 días.
  3) comentarios/vistas ≥0,05 % (mediana de sus reels de ≥20 mil vistas de los últimos 10 días; 0,04 % = casi).
Imprime una línea JSON por cuenta, ordenadas de mejor a peor, con «pasa»: sí / casi / no."""
import json, os, re, statistics, sys, time

S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
from igfecha import ts


def vistas(t):
    """«1,2 M», «45,3 mil», «856», «12.5K» → número entero (igual que metricas.py)."""
    t = (t or '').strip()
    m = re.match(r'([\d.,]+)\s*(M|mil|K|k)?', t)
    if not m:
        return None
    n, u = m.group(1), m.group(2)
    if u:
        v = float(n.replace('.', '').replace(',', '.')) if ',' in n else float(n)
    else:
        v = float(n.replace('.', '').replace(',', ''))
    return int(v * {'M': 1e6, 'mil': 1e3, 'K': 1e3, 'k': 1e3}.get(u, 1))

if len(sys.argv) < 2:
    sys.exit(__doc__)
P = json.load(open(sys.argv[1]))
meta = {}
for f in sys.argv[2:]:
    for l in open(f):
        try:
            r = json.loads(l)
        except Exception:
            continue
        if not r.get('error'):
            meta[r['code']] = r
now = time.time(); DIA = 86400
out = []
for acc, v in P.items():
    rows = []
    for r in v.get('reels', []):
        c, t = r[0], r[1]
        try:
            f = ts(c)
        except Exception:
            continue
        m = meta.get(c, {})
        rows.append(dict(c=c, v=vistas(t), f=f, cm=m.get('comentarios'), cap=(m.get('caption') or '')[:100]))
    if not rows:
        out.append(dict(cuenta=acc, pasa='no', nota='sin reels leídos')); continue
    d7 = [r for r in rows if now - r['f'] <= 7 * DIA]
    d10 = [r for r in rows if now - r['f'] <= 10 * DIA]
    best = max(d10, key=lambda r: r['v'] or 0) if d10 else None
    rat = [r['cm'] / r['v'] for r in d10 if r['v'] and r['v'] >= 20000 and r['cm'] is not None]
    ratio = round(statistics.median(rat) * 100, 3) if rat else None
    p1 = 'sí' if len(d7) >= 14 else 'casi' if len(d7) >= 10 else 'no'
    p2 = 'sí' if best and (best['v'] or 0) >= 100000 else 'no'
    p3 = 'sin leer' if ratio is None else 'sí' if ratio >= 0.05 else 'casi' if ratio >= 0.04 else 'no'
    pasos = [p1, p2, p3]
    pasa = 'no' if 'no' in pasos else 'sí' if pasos == ['sí'] * 3 else 'casi'
    out.append(dict(cuenta=acc, pasa=pasa, reels_7d=len(d7), al_dia=round(len(d7) / 7, 1),
                    top_10d=(best['v'] if best else 0), top_10d_code=(best['c'] if best else ''),
                    ratio_pct=ratio, reels_con_ratio=len(rat), pasos=dict(posteo=p1, viral=p2, comentarios=p3),
                    ultimo=time.strftime('%Y-%m-%d', time.localtime(max(r['f'] for r in rows))),
                    web=(v.get('links') or [''])[0].split('?')[0], bio=(v.get('head') or '').replace('\n', ' | ')[:160]))
orden = {'sí': 0, 'casi': 1, 'no': 2}
out.sort(key=lambda r: (orden.get(r['pasa'], 3), -(r.get('al_dia') or 0)))
for r in out:
    print(json.dumps(r, ensure_ascii=False))
