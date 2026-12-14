"""Resume por cuenta lo que ha leído ig_meta.py, para clasificar la competencia de un producto.
Uso: python3 cuentas.py <meta.jsonl> [más meta.jsonl ...] [--min 1]
Imprime una línea JSON por cuenta, de más a menos me gusta: reels leídos, me gusta y comentarios (suma y máximo),
fecha del más reciente y 2 captions de muestra (cortados). Con eso decides si es directa, otro nicho, indirecta o fuera."""
import collections, json, sys, time

args = sys.argv[1:]
minimo = 1
if '--min' in args:
    i = args.index('--min'); minimo = int(args[i + 1]); args = args[:i] + args[i + 2:]
if not args:
    sys.exit(__doc__)
C = collections.defaultdict(list)
for f in args:
    for l in open(f):
        try:
            r = json.loads(l)
        except Exception:
            continue
        if r.get('error') or not r.get('cuenta'):
            continue
        C[r['cuenta']].append(r)
out = []
for u, rs in C.items():
    if len(rs) < minimo:
        continue
    lk = [r.get('likes') or 0 for r in rs]; cm = [r.get('comentarios') or 0 for r in rs]
    ts = max((r.get('ts') or 0) for r in rs)
    caps = [(r.get('caption') or '').replace('\n', ' ')[:140] for r in sorted(rs, key=lambda r: -(r.get('likes') or 0))[:2]]
    out.append(dict(cuenta=u, reels=len(rs), likes=sum(lk), likes_max=max(lk), comentarios=sum(cm),
                    ultimo=time.strftime('%Y-%m-%d', time.localtime(ts)) if ts else '', captions=caps))
for r in sorted(out, key=lambda r: -r['likes']):
    print(json.dumps(r, ensure_ascii=False))
