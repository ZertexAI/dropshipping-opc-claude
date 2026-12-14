"""Research del nicho a partir de los captions que saca ig_meta.py: palabras del CTA, emojis y hashtags más usados.
Uso: python3 nicho.py <meta.jsonl> [más meta.jsonl ...] [--cuentas cuenta1,cuenta2,...]
Con --cuentas solo cuenta los captions de esas cuentas (las del producto). Imprime un JSON con:
  cta: [{palabra, n, ejemplo}]   («Comment LINK», «Comenta QUIERO», «Kommentiere LINK», «Commente LIEN», «Commenta LINK», «link in bio»)
  emojis: [[emoji, n]]   ·   hashtags: [[#hashtag, n]]   ·   captions: nº de captions leídos
Los callouts, los sonidos y los ejemplos de CTA por idioma los escribe Claude mirando los reels."""
import collections, json, re, sys, unicodedata

args = sys.argv[1:]
cuentas = None
if '--cuentas' in args:
    i = args.index('--cuentas'); cuentas = {c.strip().lstrip('@').lower() for c in args[i + 1].split(',') if c.strip()}
    args = args[:i] + args[i + 2:]
if not args:
    sys.exit(__doc__)
caps = []
for f in args:
    for l in open(f):
        try:
            r = json.loads(l)
        except Exception:
            continue
        if r.get('error') or not r.get('caption'):
            continue
        if cuentas and (r.get('cuenta') or '').lower() not in cuentas:
            continue
        caps.append(r['caption'])
CTA = re.compile(r'\b(comment|comenta|comente|commenta|commente|kommentier\w*|schreib\w*|escribe|écris)\b[\s:,\-–—]*["“”\'‘’«»„]?\s*([A-Za-zÀ-ÿ0-9]{2,20})', re.I)
STOP = {'below', 'down', 'the', 'a', 'and', 'if', 'for', 'to', 'with', 'y', 'el', 'la', 'und', 'et', 'e', 'per', 'para', 'pour', 'um', 'and'}
cta = collections.Counter(); ej = {}
emo = collections.Counter(); tags = collections.Counter()
for c in caps:
    for m in CTA.finditer(c):
        w = m.group(2).upper()
        if w.lower() in STOP:
            continue
        cta[w] += 1; ej.setdefault(w, m.group(0)[:60])
    if re.search(r'link\s+in\s+(my\s+)?bio|enlace\s+en\s+(la\s+)?bio|link\s+in\s+der\s+bio|lien\s+en\s+bio', c, re.I):
        cta['LINK IN BIO'] += 1; ej.setdefault('LINK IN BIO', 'link in bio')
    for ch in c:
        o = ord(ch)
        if (0x1F300 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF) and unicodedata.category(ch) == 'So':
            emo[ch] += 1
    for t in re.findall(r'#(\w{2,40})', c):
        tags['#' + t.lower()] += 1
print(json.dumps(dict(
    cta=[dict(palabra=w, n=n, ejemplo=ej.get(w, '')) for w, n in cta.most_common(15)],
    emojis=[[e, n] for e, n in emo.most_common(20)],
    hashtags=[[h, n] for h, n in tags.most_common(20)],
    captions=len(caps)), ensure_ascii=False, indent=1))
