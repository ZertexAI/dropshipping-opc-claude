"""Baja las portadas de los reels que ha visto pr_fn y las deja en web/img/<slug>/<código>.jpg (360 px de ancho).
Uso: python3 portadas.py <perfiles.json> <slug> <código> [<código> ...] [--producto <código>]
     python3 portadas.py <perfiles.json> <slug> --top 12            (las 12 más vistas que tengan portada)
- pr_fn solo guarda la portada de los reels de ≥50 mil vistas (o con «M»): son las que interesan para ganchos y conceptos.
- --producto <código>: además guarda esa portada como producto.jpg (la foto de la tarjeta). Si ninguna portada enseña bien
  el producto, haz una captura con zoom en Chrome y guárdala tú como producto.jpg.
- Hay que bajarlas el mismo día que se leen los perfiles: los enlaces de Instagram caducan.
Carpeta de trabajo: $PR_DIR o ~/product-research-opc. Imprime las rutas que hay que poner en «img» de la ficha."""
import json, os, re, shutil, subprocess, sys, urllib.request

B = os.environ.get('PR_DIR') or 'D:/DROPSHIPPING-OPC/product-research-opc'
args = sys.argv[1:]
if len(args) < 3:
    sys.exit(__doc__)
perf, slug, rest = args[0], args[1], args[2:]
if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
    sys.exit('slug no válido')
producto = None
if '--producto' in rest:
    i = rest.index('--producto'); producto = rest[i + 1]; rest = rest[:i] + rest[i + 2:]
P = json.load(open(perf))
img, vis = {}, {}
for acc, v in P.items():
    for r in v.get('reels', []):
        if len(r) > 3 and r[3]:
            img[r[0]] = r[3]; vis[r[0]] = r[1]


def num(t):
    m = re.match(r'([\d.,]+)\s*(M|mil|K|k)?', (t or '').strip())
    if not m:
        return 0
    n, u = m.group(1), m.group(2)
    if u:
        n = float(n.replace('.', '').replace(',', '.')) if ',' in n else float(n)
    else:
        n = float(n.replace('.', '').replace(',', ''))
    return n * {'M': 1e6, 'mil': 1e3, 'K': 1e3, 'k': 1e3}.get(u, 1)


if rest and rest[0] == '--top':
    codes = sorted(img, key=lambda c: -num(vis.get(c)))[:int(rest[1])]
else:
    codes = rest
if producto and producto not in codes:
    codes.append(producto)
D = os.path.join(B, 'web', 'img', slug); os.makedirs(D, exist_ok=True)


def reducir(ruta):
    try:
        from PIL import Image
        im = Image.open(ruta).convert('RGB'); im.thumbnail((360, 640)); im.save(ruta, 'JPEG', quality=82)
    except ImportError:
        if shutil.which('sips'):
            subprocess.run(['sips', '-Z', '640', ruta], capture_output=True)


for c in codes:
    u = img.get(c)
    if not u:
        print(f'{c}: sin portada guardada (reel de menos de 50 mil o no leído)', file=sys.stderr); continue
    ruta = os.path.join(D, f'{c}.jpg')
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r, open(ruta, 'wb') as f:
            f.write(r.read())
        reducir(ruta)
        print(f'img/{slug}/{c}.jpg')
    except Exception as e:
        print(f'{c}: no se pudo bajar ({str(e)[:80]})', file=sys.stderr)
if producto and os.path.exists(os.path.join(D, f'{producto}.jpg')):
    shutil.copyfile(os.path.join(D, f'{producto}.jpg'), os.path.join(D, 'producto.jpg'))
    print(f'img/{slug}/producto.jpg')
