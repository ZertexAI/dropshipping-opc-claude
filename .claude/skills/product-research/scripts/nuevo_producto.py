"""Mete (o actualiza) un producto en el artefacto «Product Research OPC»: web/data.json + web/img/<slug>/.
Uso: python3 nuevo_producto.py <entrada.json> --origen claude|manual [--modo validar|testeando]
- entrada.json: la ficha que has escrito (modelo en assets/ejemplo-entrada.json). Las imágenes van en
  entrada/<slug>/ (producto.jpg y portadas <código>.jpg) o ya en web/img/<slug>/ (portadas.py las deja ahí).
- --origen claude  → casilla «Buscados por Claude» (la pasada diaria). Apunta hoy como última pasada: sale como NUEVO.
- --origen manual  → casilla «Mandados por mí» (lo que manda la persona), con --modo validar o testeando.
- Si el slug ya existe, lo sustituye en su sitio y conserva historial, novedades, actualizado y fecha de alta.
  Si es nuevo, lo pone el primero.
Imprime la lista de archivos para publish_files (modo patch). Después: refrescar.py <slug> <perfiles.json> calcula cifras y %.
Carpeta de trabajo: $PR_DIR o ~/product-research-opc."""
import argparse, json, os, re, shutil, sys, time

B = os.environ.get('PR_DIR') or 'D:/DROPSHIPPING-OPC/product-research-opc'
ap = argparse.ArgumentParser(description='Mete un producto en web/data.json')
ap.add_argument('entrada'); ap.add_argument('--origen', choices=['claude', 'manual'], required=True)
ap.add_argument('--modo', choices=['validar', 'testeando'])
a = ap.parse_args()
W = os.path.join(B, 'web'); DJ = os.path.join(W, 'data.json')
D = json.load(open(DJ))
p = json.load(open(a.entrada))
s = p.get('slug', '')
if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', s):
    sys.exit(f'slug no válido: «{s}» (solo minúsculas, números y guiones)')
hoy = time.strftime('%Y-%m-%d')
p['origen'] = a.origen
if a.modo:
    p['modo'] = a.modo
elif a.origen == 'manual':
    p.setdefault('modo', 'validar')
else:
    p.pop('modo', None)
p.setdefault('fecha', hoy)
p.setdefault('corto', (p.get('nombre') or s)[:26])
p.setdefault('foto', f'img/{s}/producto.jpg')
# esqueleto del % con el valor percibido que pone el research (refrescar.py calcula el resto)
v = p.pop('valor', None)
sc = p.setdefault('score', {'total': 0, 'veredicto': 'Pendiente de calcular', 'partes': []})
if v:
    sc['partes'] = [x for x in sc.get('partes', []) if not str(x[0]).startswith('Valor')] + [['Valor percibido', int(v[0]), 10, v[1] if len(v) > 1 else '']]
os.makedirs(os.path.join(B, 'datos'), exist_ok=True)
shutil.copyfile(DJ, os.path.join(B, 'datos', f'data.antes-{s}-{time.strftime("%Y%m%d%H%M")}.json'))
old = next((x for x in D['productos'] if x.get('slug') == s), None)
if old:
    for k in ('historial', 'novedades', 'actualizado', 'fecha'):
        if k in old and (k not in p or k == 'fecha'):
            p[k] = old[k]
    D['productos'][D['productos'].index(old)] = p
else:
    D['productos'].insert(0, p)
if a.origen == 'claude':
    D['ultima_pasada'] = hoy
D['actualizado'] = time.strftime('%Y-%m-%d %H:%M')
json.dump(D, open(DJ, 'w'), ensure_ascii=False)
# imágenes: entrada/<slug>/ → web/img/<slug>/
E = os.path.join(B, 'entrada', s); I = os.path.join(W, 'img', s)
os.makedirs(I, exist_ok=True)
if os.path.isdir(E):
    for f in sorted(os.listdir(E)):
        if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
            shutil.copyfile(os.path.join(E, f), os.path.join(I, f))
files = [{'as': 'data.json', 'path': DJ}] + [{'as': f'img/{s}/{f}', 'path': os.path.join(I, f)} for f in sorted(os.listdir(I))]
if not os.path.exists(os.path.join(W, p['foto'])):
    print(f'AVISO: falta la foto del producto ({p["foto"]})', file=sys.stderr)
print(json.dumps(files, ensure_ascii=False))
