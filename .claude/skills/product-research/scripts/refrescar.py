"""Product Research OPC · calcula (o vuelve a calcular) las cifras y el % de un producto con los perfiles leídos hoy.
Uso: python3 refrescar.py <slug> <perfiles.json> [nuevas.json]
- perfiles.json: lo que guarda pr_fn en localStorage.pr_perf, pasado al terminal con el receptor.
- nuevas.json (opcional): cuentas nuevas ya clasificadas
    {"cuenta": ["directa|otro nicho|indirecta|nuestra", "en|es|de|it|fr", "público (directa) o nicho (otro nicho/indirecta)"]}
Recalcula las métricas de cada cuenta, los mercados, la facilidad para viralizar, el % de recomendación
(fórmula fija), las novedades y el historial, y guarda web/data.json.
Carpeta de trabajo: $PR_DIR o ~/product-research-opc.

Fórmula fija del % (sobre 100):
- Hueco /35 = 28 × disponibilidad del mejor mercado + 7 × disponibilidad en inglés.
  Disponibilidad según las cuentas ACTIVAS del mismo producto: ≤2 → 1 · ≤10 → 0,75 · ≤30 → 0,45 · >30 → 0,2.
- Facilidad /35 = 35 × mín(1, 2,5 × cuentas con un reel ≥1 M / cuentas analizadas).
- Momento /20 = 20 × mín(1, 2,5 × cuentas nuevas (21 días) con un reel ≥1 M / cuentas nuevas).
- Valor percibido /10 = el que pone el research.
≥75 testear ya · 50-74 testear con condiciones · <50 no testear."""
import json, sys, os, time, statistics, subprocess, datetime

S = os.path.dirname(os.path.abspath(__file__))
B = os.environ.get('PR_DIR') or 'D:/DROPSHIPPING-OPC/product-research-opc'
if len(sys.argv) < 3:
    sys.exit(__doc__)
slug, perf = sys.argv[1], sys.argv[2]
nuevas = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and os.path.exists(sys.argv[3]) else {}
os.makedirs(os.path.join(B, 'datos'), exist_ok=True)
tmp = os.path.join(B, 'datos', slug + '_metricas.json')
subprocess.run([sys.executable, os.path.join(S, 'metricas.py'), perf, tmp], check=True)
M = json.load(open(tmp))
W = os.path.join(B, 'web', 'data.json')
D = json.load(open(W))
p = next((x for x in D['productos'] if x.get('slug') == slug), None)
if not p:
    sys.exit(f'No existe el producto «{slug}» en {W}. Mételo antes con nuevo_producto.py.')
ahora = datetime.datetime.now(); hoy = ahora.strftime('%Y-%m-%d'); now = time.time()

MERC = {'en': ('Inglés', '🇺🇸🇬🇧🇨🇦🇦🇺', 'EE. UU., Reino Unido, Canadá, Australia'), 'es': ('Español', '🇪🇸🇲🇽🇦🇷🇨🇴', 'España y Latinoamérica'),
        'de': ('Alemán', '🇩🇪🇦🇹🇨🇭', 'Alemania, Austria, Suiza'), 'it': ('Italiano', '🇮🇹', 'Italia'), 'fr': ('Francés', '🇫🇷🇧🇪🇨🇭🇨🇦', 'Francia, Bélgica, Suiza, Quebec')}
if not p.get('mercados'):
    p['mercados'] = [dict(id=k, nombre=v[0], banderas=v[1], paises=v[2], audiencia='sin dato', ig='sin dato') for k, v in MERC.items()]


def clase(m):
    if (m.get('reels') or 0) < 5:
        return 'pocos datos'
    x = m['p100k']
    return 'viraliza casi todo' if x >= 50 else 'viraliza a ratos' if x >= 15 else 'le cuesta' if x > 0 else 'no viraliza'


viejas = {c['u']: c for c in p.get('cuentas', [])}
for u, v in nuevas.items():
    if u not in viejas:
        viejas[u] = dict(u=u, tipo=v[0], mercado=v[1], publico=v[2] if v[0] in ('directa', 'nuestra') else '',
                         nicho=v[2] if v[0] not in ('directa', 'nuestra') else '', web='', precio='', nueva=hoy)
nov = []
cuentas = []
for u, c in viejas.items():
    m = M.get(u)
    if not m or not m.get('reels'):
        cuentas.append(c); continue
    span = max(1, (now - time.mktime(time.strptime(m['desde'], '%Y-%m-%d'))) / 86400)
    n = dict(c)
    n.update(seguidores=m['seguidores'], reels=m['reels'], desde=min(m['desde'], c.get('desde') or m['desde']), ultimo=m['ultimo'], activa=m['activa'],
             al_dia=round(m['r30'] / min(30, span), 1), vmed=m['vmed'], vmax=m['vmax'], v30=m['v30'], p100k=m['p100k'], p1m=m['p1m'], n100k=m['n100k'], n1m=m['n1m'],
             primer_viral=m['primer_viral'], clase=clase(m), top=[dict(c=t['c'], v=t['v'], f=t['f']) for t in m['top'][:3]])
    if not n.get('web'):
        for l in m.get('links', []):
            l = l.split('?')[0]
            if l and 'instagram' not in l:
                n['web'] = l.rstrip('/'); break
    for t in m['top']:
        if t['v'] >= 100000 and (now - time.mktime(time.strptime(t['f'], '%Y-%m-%d'))) <= 3 * 86400:
            nov.append(dict(tipo='viral', u=u, code=t['c'], v=t['v'], f=t['f'], mercado=n.get('mercado', '')))
    if c.get('activa') and not n['activa']:
        nov.append(dict(tipo='parada', u=u, mercado=n.get('mercado', '')))
    if c.get('nueva') == hoy:
        nov.append(dict(tipo='nueva', u=u, mercado=n.get('mercado', ''), v=n['vmax'], nicho=n.get('nicho', '')))
    cuentas.append(n)
cuentas.sort(key=lambda c: -(c.get('vmax') or 0))
dire = [c for c in cuentas if c.get('tipo') == 'directa']

# mercados: el TAM (audiencia, ig, países) lo pone el research; la competencia se recalcula
lim = time.strftime('%Y-%m-%d', time.localtime(now - 21 * 86400))


def disp(a):
    return 1.0 if a <= 2 else .75 if a <= 10 else .45 if a <= 30 else .2


for mk in p['mercados']:
    cs = [c for c in dire if c.get('mercado') == mk['id']]; act = [c for c in cs if c.get('activa')]
    nue = [c for c in cs if (c.get('desde') or '') >= lim]
    top = max(cs, key=lambda c: c.get('vmax') or 0) if cs else None
    mk.update(cuentas=len(cs), activas=len(act), v30=sum(c.get('v30') or 0 for c in cs), seguidores=sum(c.get('seguidores') or 0 for c in cs), vmax=top['vmax'] if top and top.get('vmax') else 0)
    a = len(act)
    mk['veredicto'], mk['color'] = ('Libre', 'verde') if a <= 1 else ('Hueco justo: entrar ya', 'ambar') if a <= 10 else ('Hueco justo', 'ambar') if a <= 30 else ('Lleno', 'rojo')
    mk['nota'] = (f"{len(cs)} cuentas ({a} activas), {len(nue)} abiertas en los últimos 21 días." if cs else 'Ninguna cuenta del producto.') + \
                 (f" Reel top: @{top['u']} con {top['vmax']:,} vistas.".replace(',', '.') if top and top.get('vmax') else '')

# facilidad para viralizar (las cuentas propias también cuentan como prueba de que viraliza)
con = [c for c in cuentas if c.get('tipo') in ('directa', 'nuestra') and (c.get('reels') or 0) >= 5]
nue = [c for c in con if (c.get('desde') or '') >= lim]; nue1 = [c for c in nue if (c.get('vmax') or 0) >= 1e6]
act = [c for c in con if c.get('activa')]
pv = [c['primer_viral'] for c in con if c.get('primer_viral')]
cl = {k: 0 for k in ['viraliza casi todo', 'viraliza a ratos', 'le cuesta', 'no viraliza']}
for c in con:
    if c.get('clase') in cl:
        cl[c['clase']] += 1


def med(L):
    return round(statistics.median(L), 1) if L else None


F = dict(analizadas=len(con), clases=[[k, v] for k, v in cl.items()],
         con_100k=sum(1 for c in con if (c.get('vmax') or 0) >= 1e5), con_1m=sum(1 for c in con if (c.get('vmax') or 0) >= 1e6),
         al_dia_med=med([c['al_dia'] for c in act if c.get('al_dia') is not None]),
         al_dia_ganan=med([c['al_dia'] for c in act if (c.get('vmax') or 0) >= 1e6 and c.get('al_dia') is not None]),
         al_dia_no=med([c['al_dia'] for c in act if (c.get('vmax') or 0) < 1e5 and c.get('al_dia') is not None]),
         p100k_med=med([c['p100k'] for c in con if c.get('p100k') is not None]), reels_hasta_viral=med(pv), nuevas=len(nue), nuevas_1m=len(nue1),
         nuevas_1m_lista=[f"{c['u']} ({c['desde'][8:]}/{c['desde'][5:7]}, {c['vmax']:,})".replace(',', '.') for c in sorted(nue1, key=lambda c: -c['vmax'])],
         ventana='últimos 21 días')
p['facilidad'] = F

# % de recomendación (fórmula fija)
ms = {m['id']: m for m in p['mercados']}
en = disp(ms['en']['activas']) if 'en' in ms else None
otros = [disp(m['activas']) for m in p['mercados'] if m['id'] != 'en']
best = max(otros + ([en] if en is not None else [])) if (otros or en is not None) else 0
hueco = round(28 * best + 7 * (en if en is not None else best))
fac = round(35 * min(1, 2.5 * F['con_1m'] / max(1, F['analizadas'])))
mom = round(20 * min(1, 2.5 * F['nuevas_1m'] / max(1, F['nuevas']))) if F['nuevas'] else 0
partes_viejas = (p.get('score') or {}).get('partes', [])
pv_valor = next((x for x in partes_viejas if str(x[0]).startswith('Valor')), None)
val = int(pv_valor[1]) if pv_valor else 5
val_por = pv_valor[3] if pv_valor and len(pv_valor) > 3 else 'Sin valorar todavía (5 por defecto).'
libres = [m['nombre'] for m in p['mercados'] if m['veredicto'] == 'Libre']
just = [m['nombre'] for m in p['mercados'] if m['veredicto'].startswith('Hueco justo: entrar')]
tot = hueco + fac + mom + val
ver = ('Testear ya' if tot >= 75 else 'Testear con condiciones' if tot >= 50 else 'No testear')
if libres:
    ver += ' · libre en ' + ', '.join(libres)
if just:
    ver += ' · ' + ', '.join(just) + ' con prisa'
p['score'] = dict(total=tot, veredicto=ver, partes=[
    ['Hueco de mercado', hueco, 35, f"Libres: {', '.join(libres) or 'ninguno'}. Activas: " + ' · '.join(f"{m['nombre']} {m['activas']}" for m in p['mercados'])],
    ['Facilidad para viralizar', fac, 35, f"{F['con_1m']} de {F['analizadas']} cuentas tienen un reel ≥1 M"],
    ['Momento', mom, 20, f"{F['nuevas_1m']} de {F['nuevas']} cuentas abiertas en los últimos 21 días ya tienen un reel ≥1 M"],
    ['Valor percibido', val, 10, val_por]])
h = p.setdefault('historial', [])
h[:] = [x for x in h if x['fecha'] != hoy] + [dict(fecha=hoy, score=tot, activas=sum(m['activas'] for m in p['mercados']), cuentas=len(dire))]
p['novedades'] = dict(fecha=ahora.strftime('%Y-%m-%d %H:%M'), items=nov)
p['cuentas'] = cuentas
p['otros_nichos'] = [c for c in cuentas if c.get('tipo') == 'otro nicho']
p['actualizado'] = ahora.strftime('%Y-%m-%d %H:%M')
D['actualizado'] = ahora.strftime('%Y-%m-%d %H:%M')
json.dump(D, open(W, 'w'), ensure_ascii=False)
print(slug, 'score', tot, ver, '| novedades', len(nov), '| directas', len(dire), 'activas', sum(m['activas'] for m in p['mercados']))
