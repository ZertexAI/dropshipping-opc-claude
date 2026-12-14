#!/usr/bin/env python3
"""Captura y mide una tienda online para auditarla (skill auditoria-tienda).

Uso:
  python3 capturar_tienda.py <url> [--out CARPETA] [--checkout] [--sin-carrito] [--sin-escritorio]
                             [--pantallas N] [--chrome RUTA] [--solo-html]

Qué hace (solo MIRA la tienda; nunca escribe en formularios, nunca paga, nunca contacta con nadie):
  1. Baja el HTML como un iPhone normal y lee plataforma, apps, píxeles, SEO, dominio, políticas,
     Apple Pay del dominio y, en Shopify, los datos públicos del producto (/products.json, /meta.json).
  2. Con Google Chrome sin ventana (headless), por el protocolo DevTools y sin instalar nada:
     - móvil 390x844: primera pantalla, capturas bajando por la página, pop-ups, botón de compra,
       precios, temporizador (si se reinicia al recargar), contadores, imágenes rotas o borrosas,
       velocidad (LCP, peso, peticiones), errores de JavaScript y píxeles que se disparan;
     - pulsa «Add to cart» y fotografía el carrito (y, con --checkout, abre el checkout SIN escribir nada);
     - escritorio 1440x900: primera pantalla y unas capturas más.
  3. Descarga las imágenes de la galería para mirarlas en grande (y, si hay Pillow, busca franjas de captura).

Deja en la carpeta de salida: resumen.txt (lo primero que hay que leer), informe.json (todo el detalle),
capturas/*.jpg, imagenes/* y pagina.html.

Solo necesita Python 3.8+ y Google Chrome (o Chromium / Edge / Brave). Funciona en Mac, Windows y Linux.
"""
import argparse
import base64
import datetime as _dt
import html as _html
import json
import os
import re
import shutil
import socket
import ssl
import struct
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

UA_MOVIL = ('Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 '
            '(KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1')
UA_ESCRITORIO = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 '
                 '(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36')

ERRORES = []


def aviso(msg):
    print('· ' + msg, file=sys.stderr, flush=True)


def error(donde, e):
    ERRORES.append('%s: %s' % (donde, str(e)[:300]))
    aviso('(no se pudo: %s → %s)' % (donde, str(e)[:160]))


# ----------------------------------------------------------------------------------------------
# HTTP sin dependencias (con salida por curl si el Python no tiene certificados)
# ----------------------------------------------------------------------------------------------
class _SinRedireccion(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _contexto_ssl():
    try:
        import certifi  # noqa
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


_CTX = _contexto_ssl()
_USAR_CURL = False


def http(url, ua=UA_MOVIL, seguir=True, maximo=8_000_000, timeout=25, metodo='GET'):
    """Devuelve dict(status, url, headers{minúsculas}, body(bytes), t). Nunca lanza: status 0 si falla."""
    global _USAR_CURL
    if not _USAR_CURL:
        t0 = time.time()
        try:
            req = urllib.request.Request(url, method=metodo, headers={
                'User-Agent': ua, 'Accept': 'text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9'})
            handlers = [urllib.request.HTTPSHandler(context=_CTX)]
            if not seguir:
                handlers.append(_SinRedireccion())
            opener = urllib.request.build_opener(*handlers)
            try:
                r = opener.open(req, timeout=timeout)
            except urllib.error.HTTPError as e:
                r = e
            body = r.read(maximo) if metodo != 'HEAD' else b''
            hdrs = {k.lower(): v for k, v in r.headers.items()}
            return {'status': r.status if hasattr(r, 'status') else r.code, 'url': r.geturl() if hasattr(r, 'geturl') else url,
                    'headers': hdrs, 'body': body, 't': round(time.time() - t0, 2)}
        except Exception as e:  # noqa
            txt = str(e)
            if 'CERTIFICATE_VERIFY_FAILED' in txt and shutil.which('curl'):
                _USAR_CURL = True
                aviso('Python sin certificados: uso curl para las descargas')
            else:
                return {'status': 0, 'url': url, 'headers': {}, 'body': b'', 't': round(time.time() - t0, 2), 'error': txt[:200]}
    # curl
    t0 = time.time()
    tmp = tempfile.mkdtemp(prefix='aud_')
    try:
        cab, cuerpo = os.path.join(tmp, 'h'), os.path.join(tmp, 'b')
        cmd = ['curl', '-s', '-A', ua, '-H', 'Accept-Language: en-US,en;q=0.9', '-D', cab, '-o', cuerpo,
               '--max-time', str(timeout), '-w', '%{http_code} %{url_effective}']
        if seguir:
            cmd.append('-L')
        if metodo == 'HEAD':
            cmd.append('-I')
        out = subprocess.run(cmd + [url], capture_output=True, text=True, timeout=timeout + 5).stdout.strip().split(' ', 1)
        status = int(out[0]) if out and out[0].isdigit() else 0
        hdrs = {}
        if os.path.exists(cab):
            bloques = open(cab, encoding='latin-1').read().strip().split('\r\n\r\n')
            for linea in bloques[-1].split('\r\n')[1:]:
                if ':' in linea:
                    k, v = linea.split(':', 1)
                    hdrs[k.strip().lower()] = v.strip()
        body = open(cuerpo, 'rb').read(maximo) if os.path.exists(cuerpo) else b''
        return {'status': status, 'url': out[1] if len(out) > 1 else url, 'headers': hdrs, 'body': body,
                't': round(time.time() - t0, 2)}
    except Exception as e:
        return {'status': 0, 'url': url, 'headers': {}, 'body': b'', 't': 0, 'error': str(e)[:200]}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def texto_visible(html_txt):
    t = re.sub(r'(?is)<(script|style|noscript|template|svg)\b.*?</\1>', ' ', html_txt)
    t = re.sub(r'(?s)<[^>]+>', '\n', t)
    t = _html.unescape(t)
    return '\n'.join(l.strip() for l in t.split('\n') if l.strip())


# ----------------------------------------------------------------------------------------------
# Detección de plataforma, plantilla, apps y píxeles
# ----------------------------------------------------------------------------------------------
APPS = {
    # reseñas
    'Judge.me (reseñas)': [r'judge\.me', r'jdgm'], 'Loox (reseñas)': [r'loox\.io'], 'Okendo (reseñas)': [r'okendo'],
    'Stamped (reseñas)': [r'stamped\.io'], 'Yotpo (reseñas)': [r'yotpo'], 'Ali Reviews (reseñas)': [r'alireviews'],
    'Ryviu (reseñas)': [r'ryviu'], 'Trustoo (reseñas)': [r'trustoo'], 'Opinew (reseñas)': [r'opinew'],
    'Reviews.io (reseñas)': [r'reviews\.io'], 'Trustpilot (widget)': [r'trustpilot'], 'Air Reviews (reseñas)': [r'air-reviews|airreviews'],
    # packs, carrito y upsells
    'Kaching Bundles (packs)': [r'kaching'], 'Bundler (packs)': [r'bundler\.app'], 'Fast Bundle (packs)': [r'fastbundle'],
    'Rebuy (upsells)': [r'rebuyengine'], 'UpCart (carrito)': [r'upcart'], 'AfterSell (post-purchase)': [r'aftersell'],
    'ReConvert (post-purchase / gracias)': [r'reconvert|stilyoapps'], 'Zipify OneClickUpsell (post-purchase)': [r'zipify'],
    'Selleasy (upsells)': [r'selleasy'], 'Vitals (todo en uno)': [r'vitals\.(co|app)|appsolve'],
    'Monster Cart (carrito)': [r'monster-?cart'], 'Slide Cart (carrito)': [r'slidecart'], 'iCart (carrito)': [r'icart'],
    'Frequently Bought Together': [r'frequently-bought|fbt-'],
    # protección de envío / garantía
    'Route (protección de envío)': [r'route\.com|routeapp|routeins'], 'Navidium (protección de envío)': [r'navidium'],
    'Seel (protección)': [r'seel\.com|seel-'], 'Extend (garantía)': [r'helloextend|extend\.com'],
    # email y SMS
    'Klaviyo (email)': [r'klaviyo'], 'Omnisend (email)': [r'omnisend'], 'Privy (pop-up)': [r'privy\.com|privy-'],
    'Postscript (SMS)': [r'postscript\.io'], 'Attentive (SMS)': [r'attn\.tv|attentive'], 'Mailchimp': [r'mailchimp|chimpstatic'],
    # constructores de páginas
    'GemPages': [r'gempages'], 'PageFly': [r'pagefly'], 'Shogun': [r'getshogun|shogun'], 'Replo': [r'replo'],
    'EComposer': [r'ecomposer'],
    # urgencia y prueba social
    'Hurrify / contador (app)': [r'hurrify'], 'Essential Countdown (app)': [r'essential-?countdown'],
    'Sales Pop / FOMO (app)': [r'salespop|sales-pop|fomo\.com|nudgify|fera\.ai'],
    # idioma y moneda
    'Weglot (idiomas)': [r'weglot'], 'Langify (idiomas)': [r'langify'], 'Conversor de moneda (app)': [r'currency-?converter|bucks-cc|bestcurrency'],
    # atención y seguimiento
    'Tidio (chat)': [r'tidio'], 'Gorgias (chat)': [r'gorgias'], 'Shopify Inbox (chat)': [r'shopify-chat|inbox\.shopify'],
    'AfterShip (seguimiento)': [r'aftership'], 'ParcelPanel (seguimiento)': [r'parcelpanel'], '17TRACK (seguimiento)': [r'17track'],
    'TrackingMore (seguimiento)': [r'trackingmore'],
    'Avada (sellos de confianza)': [r'avada'],
}

PIXELES_RED = {
    'Meta (Facebook/Instagram) píxel': [r'facebook\.com/tr', r'connect\.facebook\.net'],
    'TikTok píxel': [r'analytics\.tiktok\.com'],
    'Google Analytics 4': [r'google-analytics\.com/g/collect', r'googletagmanager\.com/gtag/js\?id=G-'],
    'Google Ads': [r'googleadservices\.com', r'gtag/js\?id=AW-', r'googleads\.g\.doubleclick'],
    'Google Tag Manager': [r'googletagmanager\.com/gtm\.js'],
    'Pinterest tag': [r'ct\.pinterest\.com', r's\.pinimg\.com/ct'],
    'Snapchat píxel': [r'sc-static\.net', r'tr\.snapchat\.com'],
    'Microsoft Clarity': [r'clarity\.ms'], 'Hotjar': [r'hotjar\.com'],
    'Shopify Analytics (de serie)': [r'monorail-edge\.shopifysvc\.com', r'/wpm@'],
    'Whop (píxel del dominio)': [r'//t\.whop\.tw/', r'whop\.com/.{0,40}(pixel|track|analytics)'],
}

PIXELES_HTML = {
    'Meta (Facebook/Instagram) píxel': [r"fbq\(\s*['\"]init", r'facebook_pixel', r'connect\.facebook\.net'],
    'TikTok píxel': [r'ttq\.load', r'analytics\.tiktok\.com', r'pixelCode'],
    'Google Analytics 4': [r'\bG-[A-Z0-9]{6,12}\b'],
    'Google Ads': [r'\bAW-\d{6,}'],
    'Pinterest tag': [r'pintrk\('], 'Snapchat píxel': [r'snaptr\('],
}

# Señales de la plantilla de tienda de The Outlier Circle (Whop) y del kit de Shopify
SENALES_PLANTILLA = [
    ('HOT PRODUCT | LIMITED PRODUCTION', r'HOT PRODUCT\s*\|\s*LIMITED PRODUCTION'),
    ('BUNDLE & SAVE', r'BUNDLE\s*&(?:amp;)?\s*SAVE'),
    ('Hurry! Offer expires in', r'Hurry!\s*Offer expires in'),
    ('SALE ENDS IN', r'SALE ENDS IN'),
    ('SAVE UP TO', r'SAVE UP TO'),
    ('MOST POPULAR / BEST VALUE', r'MOST POPULAR.{0,400}BEST VALUE'),
    ('FREE Surprise Gift', r'FREE Surprise Gift'),
    ('60 Day Extended Warranty', r'60 Day Extended Warranty'),
    ('Mystery Box', r'Mystery Box'),
    ('Shipping Protection', r'Shipping Protection'),
    ('Is it the same product in every pack?', r'same (product|calendar) in every pack'),
    ('Sello 30 DAYS', r'MONEY-BACK GUARANTEE\s*·\s*RISK-FREE GIFT'),
    ('TRACK YOUR ORDER', r'TRACK YOUR ORDER'),
    ('Fotos /img/product-front', r'/img/product-front'),
    ('Infografías /img/info-', r'/img/info-(box|how|why)'),
    ('Kit Shopify <os-bundle>', r'<os-bundle|os-countdown|os-pack-badge'),
]

DOMINIOS_PLATAFORMA = {
    'whop.site': 'Whop', 'myshopify.com': 'Shopify', 'wixsite.com': 'Wix', 'square.site': 'Square',
    'mybigcommerce.com': 'BigCommerce', 'webflow.io': 'Webflow', 'framer.website': 'Framer',
    'squarespace.com': 'Squarespace', 'ecwid.com': 'Ecwid', 'company.site': 'Ecwid', 'shopify.com': 'Shopify',
    'vercel.app': 'Vercel', 'netlify.app': 'Netlify', 'carrd.co': 'Carrd', 'gumroad.com': 'Gumroad',
    'stan.store': 'Stan', 'beacons.ai': 'Beacons', 'linktr.ee': 'Linktree',
}


def detectar_plataforma(html_txt, hdrs, host):
    s, h = html_txt, {k: v for k, v in hdrs.items()}
    nombre, senales, extra = 'desconocida', [], {}
    if 'x-whop-app' in h or host.endswith('.whop.site'):
        nombre = 'Whop'
        senales.append('cabecera x-whop-app' if 'x-whop-app' in h else 'dominio .whop.site')
    elif any(k in h for k in ('x-shopid', 'x-shopify-stage', 'x-sorting-hat-shopid')) or 'cdn.shopify.com' in s or 'Shopify.theme' in s:
        nombre = 'Shopify'
        senales.append('cabeceras/recursos de Shopify')
        m = re.search(r'Shopify\.theme\s*=\s*(\{.*?\});', s)
        if m:
            try:
                th = json.loads(m.group(1))
                extra['tema'] = th.get('name')
                extra['tema_store_id'] = th.get('theme_store_id') or th.get('schema_name')
                extra['tema_rol'] = th.get('role')
            except Exception:
                extra['tema'] = re.findall(r'"name":"([^"]+)"', m.group(1))[:1]
        m = re.search(r'Shopify\.currency\s*=\s*(\{.*?\});', s)
        if m:
            try:
                extra['moneda_visitante'] = json.loads(m.group(1))
            except Exception:
                pass
        m = re.search(r'Shopify\.country\s*=\s*"([A-Z]{2})"', s)
        if m:
            extra['pais_visitante'] = m.group(1)
        m = re.search(r'Shopify\.locale\s*=\s*"([^"]+)"', s)
        if m:
            extra['idioma_visitante'] = m.group(1)
        if re.search(r'shopify-payment-button|dynamic-checkout', s):
            extra['botones_pago_dinamicos'] = True
    elif re.search(r'wp-content|woocommerce', s, re.I):
        nombre = 'WooCommerce' if re.search(r'woocommerce', s, re.I) else 'WordPress'
        senales.append('wp-content / woocommerce')
    elif 'x-wix-request-id' in h or re.search(r'static\.wixstatic\.com|wix\.com', s):
        nombre = 'Wix'
        senales.append('recursos de Wix')
    elif re.search(r'squarespace', s, re.I):
        nombre = 'Squarespace'
    elif re.search(r'bigcommerce', s, re.I):
        nombre = 'BigCommerce'
    elif re.search(r'ecwid', s, re.I):
        nombre = 'Ecwid'
    elif re.search(r'webflow', s, re.I):
        nombre = 'Webflow'
    elif re.search(r'framerusercontent|framer\.com', s, re.I):
        nombre = 'Framer'
    for dom, plat in DOMINIOS_PLATAFORMA.items():
        if host.endswith(dom):
            extra['subdominio_de'] = dom
            if nombre == 'desconocida':
                nombre = plat
    return {'nombre': nombre, 'senales': senales, **extra}


def detectar_lista(texto, tabla):
    out = []
    for nombre, pats in tabla.items():
        for p in pats:
            if re.search(p, texto, re.I):
                out.append(nombre)
                break
    return out


def leer_config_plantilla_whop(base, html_txt):
    """En tiendas hechas con la plantilla de Whop, la configuración va compilada en el JavaScript: la leemos."""
    info = {}
    scripts = sorted(set(re.findall(r'(/assets/[A-Za-z0-9_.-]+\.js)', html_txt)))
    total = b''
    for s in scripts[:8]:
        r = http(urllib.parse.urljoin(base, s), maximo=4_000_000)
        if r['status'] == 200:
            total += r['body']
    js = total.decode('utf-8', 'ignore')
    if not js:
        return info
    m = (re.search(r'upsell:(\{[^{}]{0,200}\}|null)', js) or
         re.search(r'(\{(?:unit|figure):[\d.]+,[^{}]{0,120}?minutes:\d+\})', js) or
         re.search(r'(\{unit:[\d.]+[^{}]{0,80}\})', js))
    if m:
        info['post_purchase_config'] = m.group(1)
    m = re.search(r'popup:(\{[^{}]{0,200}\}|null)', js)
    if m:
        info['popup_config'] = m.group(1)
    m = re.search(r'sampleReviews:(!0|!1|true|false)', js)
    if m:
        info['sampleReviews'] = m.group(1) in ('!0', 'true')
    m = re.search(r'extras:(\{[^{}]{0,200}\})', js) or re.search(r'(\{mystery:[\d.]+,warranty:[\d.]+,protection:[\d.]+[^{}]{0,60}\})', js)
    if m:
        info['extras_config'] = m.group(1)
    m = re.search(r'price:([\d.]+),packs:', js) or re.search(r'=([\d.]+),[\w$]{1,3}=\{mystery:', js)
    if m:
        info['precio_config'] = m.group(1)
    m = re.search(r'processingDays:`([^`]{1,20})`,shippingDays:`([^`]{1,20})`', js)
    if m:
        info['plazos'] = {'preparacion': m.group(1), 'envio': m.group(2)}
    m = re.search(r'panel:(\{[^{}]{0,200}\}|null)', js)
    if m:
        info['panel_metricas'] = 'sí' if m.group(1) != 'null' else 'no'
    monedas = re.search(r'\[`USD`,`EUR`,`GBP`\]|\["USD","EUR","GBP"\]', js)
    info['moneda_por_visitante'] = bool(monedas)
    info['api_location'] = '/api/location' in js
    rutas = re.findall(r'(payment-result-[A-Za-z0-9_-]+\.js)', js)
    pp = False
    for rr in sorted(set(rutas))[:1]:
        r = http(urllib.parse.urljoin(base, '/assets/' + rr))
        if r['status'] == 200 and b'api/upsell' in r['body']:
            pp = True
    info['ruta_post_purchase_en_codigo'] = pp
    info['idiomas_en_codigo'] = [l for l, p in (('es', r'PACKS Y AHORRO|Regalo sorpresa'), ('de', r'In den Warenkorb|BUNDLE & SPAREN')) if re.search(p, js)]
    return info


# ----------------------------------------------------------------------------------------------
# WebSocket mínimo + Chrome DevTools Protocol
# ----------------------------------------------------------------------------------------------
class WS:
    def __init__(self, url):
        u = urllib.parse.urlparse(url)
        self.sock = socket.create_connection((u.hostname, u.port or 80), timeout=10)
        key = base64.b64encode(os.urandom(16)).decode()
        req = ('GET %s HTTP/1.1\r\nHost: %s:%s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
               'Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n') % (u.path, u.hostname, u.port, key)
        self.sock.sendall(req.encode())
        resp = b''
        while b'\r\n\r\n' not in resp:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise ConnectionError('Chrome cerró la conexión')
            resp += chunk
        cabecera, resto = resp.split(b'\r\n\r\n', 1)
        if b' 101' not in cabecera.split(b'\r\n')[0]:
            raise ConnectionError('Chrome no aceptó el WebSocket: %r' % cabecera[:120])
        self.buf = bytearray(resto)
        self.sock.settimeout(0.3)
        self.frag = b''

    def send(self, texto):
        data = texto.encode('utf-8')
        n = len(data)
        cab = bytearray([0x81])
        if n < 126:
            cab.append(0x80 | n)
        elif n < 65536:
            cab.append(0x80 | 126)
            cab += struct.pack('>H', n)
        else:
            cab.append(0x80 | 127)
            cab += struct.pack('>Q', n)
        mask = os.urandom(4)
        cab += mask
        m = (mask * (n // 4 + 1))[:n]
        enm = (int.from_bytes(data, 'big') ^ int.from_bytes(m, 'big')).to_bytes(n, 'big') if n else b''
        self.sock.settimeout(10)
        self.sock.sendall(bytes(cab) + enm)
        self.sock.settimeout(0.3)

    def _frame(self):
        b = self.buf
        if len(b) < 2:
            return None
        n, i = b[1] & 0x7F, 2
        if n == 126:
            if len(b) < 4:
                return None
            n, i = struct.unpack('>H', bytes(b[2:4]))[0], 4
        elif n == 127:
            if len(b) < 10:
                return None
            n, i = struct.unpack('>Q', bytes(b[2:10]))[0], 10
        mask = None
        if b[1] & 0x80:
            if len(b) < i + 4:
                return None
            mask, i = bytes(b[i:i + 4]), i + 4
        if len(b) < i + n:
            return None
        fin, op = b[0] & 0x80, b[0] & 0x0F
        payload = bytes(b[i:i + n])
        del b[:i + n]
        if mask:
            m = (mask * (n // 4 + 1))[:n]
            payload = (int.from_bytes(payload, 'big') ^ int.from_bytes(m, 'big')).to_bytes(n, 'big')
        return fin, op, payload

    def recv(self, timeout):
        fin_t = time.time() + timeout
        while True:
            f = self._frame()
            if f:
                fin, op, payload = f
                if op == 8:
                    raise ConnectionError('Chrome cerró la conexión')
                if op in (9, 10):
                    continue
                self.frag += payload
                if fin:
                    out, self.frag = self.frag, b''
                    return out.decode('utf-8', 'ignore')
                continue
            if time.time() > fin_t:
                return None
            try:
                chunk = self.sock.recv(1 << 20)
                if not chunk:
                    raise ConnectionError('Chrome cerró la conexión')
                self.buf += chunk
            except socket.timeout:
                pass


def buscar_chrome(ruta=None):
    if ruta and os.path.exists(ruta):
        return ruta
    env = os.environ.get('CHROME_PATH')
    if env and os.path.exists(env):
        return env
    cands = [
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '/Applications/Chromium.app/Contents/MacOS/Chromium',
        '/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary',
        '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
        '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
        os.path.expandvars(r'%ProgramFiles%\Google\Chrome\Application\chrome.exe'),
        os.path.expandvars(r'%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe'),
        os.path.expandvars(r'%LocalAppData%\Google\Chrome\Application\chrome.exe'),
        os.path.expandvars(r'%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe'),
        os.path.expandvars(r'%ProgramFiles%\Microsoft\Edge\Application\msedge.exe'),
    ]
    for c in cands:
        if c and os.path.exists(c):
            return c
    for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'chrome', 'msedge'):
        p = shutil.which(n)
        if p:
            return p
    return None


class Chrome:
    def __init__(self, ruta):
        self.perfil = tempfile.mkdtemp(prefix='aud_chrome_')
        args = [ruta, '--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + self.perfil,
                '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--mute-audio',
                '--hide-scrollbars', '--disable-blink-features=AutomationControlled', '--disable-popup-blocking',
                '--disable-features=Translate,MediaRouter,OptimizationHints', '--window-size=1440,900', 'about:blank']
        self.proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        puerto = None
        fichero = os.path.join(self.perfil, 'DevToolsActivePort')
        for _ in range(150):
            if os.path.exists(fichero):
                try:
                    puerto = int(open(fichero).read().split()[0])
                    break
                except Exception:
                    pass
            time.sleep(0.1)
        if not puerto:
            self.cerrar()
            raise RuntimeError('Chrome no arrancó en modo sin ventana')
        self.base = 'http://127.0.0.1:%d' % puerto
        paginas = []
        for _ in range(30):
            try:
                paginas = json.loads(urllib.request.urlopen(self.base + '/json/list', timeout=5).read())
                paginas = [p for p in paginas if p.get('type') == 'page']
                if paginas:
                    break
            except Exception:
                pass
            time.sleep(0.2)
        if not paginas:
            req = urllib.request.Request(self.base + '/json/new?about:blank', method='PUT')
            paginas = [json.loads(urllib.request.urlopen(req, timeout=5).read())]
        self.ws = WS(paginas[0]['webSocketDebuggerUrl'])
        self.n = 0
        self.eventos = []
        self.pendientes = {}
        self.red = {}
        self.consola = []

    def cerrar(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=5)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
        shutil.rmtree(getattr(self, 'perfil', ''), ignore_errors=True)

    def _evento(self, m):
        met, p = m.get('method'), m.get('params', {})
        if met == 'Network.requestWillBeSent':
            rid = p.get('requestId')
            self.red[rid] = {'url': p.get('request', {}).get('url', '')[:400], 'tipo': p.get('type'), 'status': None, 'bytes': 0, 'fin': False}
            self.pendientes[rid] = time.time()
        elif met == 'Network.responseReceived':
            rid = p.get('requestId')
            if rid in self.red:
                self.red[rid]['status'] = p.get('response', {}).get('status')
                self.red[rid]['mime'] = p.get('response', {}).get('mimeType')
        elif met == 'Network.loadingFinished':
            rid = p.get('requestId')
            if rid in self.red:
                self.red[rid]['bytes'] = p.get('encodedDataLength', 0)
                self.red[rid]['fin'] = True
            self.pendientes.pop(rid, None)
        elif met == 'Network.loadingFailed':
            rid = p.get('requestId')
            if rid in self.red:
                self.red[rid]['fallo'] = p.get('errorText')
                self.red[rid]['fin'] = True
            self.pendientes.pop(rid, None)
        elif met == 'Runtime.exceptionThrown':
            d = p.get('exceptionDetails', {})
            self.consola.append('JS: ' + (d.get('exception', {}).get('description') or d.get('text') or '')[:200])
        elif met == 'Log.entryAdded':
            e = p.get('entry', {})
            if e.get('level') == 'error':
                self.consola.append('%s: %s' % (e.get('source'), (e.get('text') or '')[:200]))
        elif met == 'Page.javascriptDialogOpening':
            self.ws.send(json.dumps({'id': 999999, 'method': 'Page.handleJavaScriptDialog', 'params': {'accept': False}}))
        else:
            self.eventos.append(met)

    def bombear(self, segundos):
        fin = time.time() + segundos
        while time.time() < fin:
            msg = self.ws.recv(min(0.3, max(0.01, fin - time.time())))
            if msg:
                m = json.loads(msg)
                if 'method' in m:
                    self._evento(m)

    def cmd(self, metodo, params=None, timeout=40):
        self.n += 1
        mid = self.n
        self.ws.send(json.dumps({'id': mid, 'method': metodo, 'params': params or {}}))
        fin = time.time() + timeout
        while time.time() < fin:
            msg = self.ws.recv(min(1.0, max(0.05, fin - time.time())))
            if not msg:
                continue
            m = json.loads(msg)
            if m.get('id') == mid:
                if 'error' in m:
                    raise RuntimeError('%s: %s' % (metodo, m['error'].get('message')))
                return m.get('result', {})
            if 'method' in m:
                self._evento(m)
        raise TimeoutError(metodo)

    def js(self, expr, timeout=30):
        r = self.cmd('Runtime.evaluate', {'expression': expr, 'returnByValue': True, 'awaitPromise': True}, timeout=timeout)
        if 'exceptionDetails' in r:
            raise RuntimeError(r['exceptionDetails'].get('exception', {}).get('description', 'error JS')[:200])
        return r.get('result', {}).get('value')

    def esperar_carga(self, maximo=25):
        fin = time.time() + maximo
        cargada = False
        while time.time() < fin:
            self.bombear(0.3)
            if 'Page.loadEventFired' in self.eventos:
                cargada = True
                break
        quieto = None
        while time.time() < fin:
            self.bombear(0.3)
            vivos = [r for r, t in self.pendientes.items() if time.time() - t < 10]
            if len(vivos) <= 1:
                quieto = quieto or time.time()
                if time.time() - quieto > 1.2:
                    break
            else:
                quieto = None
        return cargada

    def ir(self, url, maximo=25):
        self.eventos = []
        self.pendientes = {}
        self.cmd('Page.navigate', {'url': url})
        return self.esperar_carga(maximo)

    def captura(self, ruta, calidad=72):
        r = self.cmd('Page.captureScreenshot', {'format': 'jpeg', 'quality': calidad}, timeout=60)
        with open(ruta, 'wb') as f:
            f.write(base64.b64decode(r['data']))
        return ruta

    def modo(self, movil):
        if movil:
            self.cmd('Emulation.setDeviceMetricsOverride', {'width': 390, 'height': 844, 'deviceScaleFactor': 2, 'mobile': True})
            self.cmd('Emulation.setTouchEmulationEnabled', {'enabled': True, 'maxTouchPoints': 5})
            self.cmd('Network.setUserAgentOverride', {'userAgent': UA_MOVIL, 'platform': 'iPhone', 'acceptLanguage': 'en-US,en'})
        else:
            self.cmd('Emulation.setDeviceMetricsOverride', {'width': 1440, 'height': 900, 'deviceScaleFactor': 1, 'mobile': False})
            self.cmd('Emulation.setTouchEmulationEnabled', {'enabled': False})
            self.cmd('Network.setUserAgentOverride', {'userAgent': UA_ESCRITORIO, 'acceptLanguage': 'en-US,en'})


# Observadores de rendimiento que se cargan antes que la página
JS_OBSERVADORES = r"""
window.__aud = {lcp: 0, lcpEl: '', cls: 0};
try { new PerformanceObserver(l => { for (const e of l.getEntries()) { window.__aud.lcp = e.startTime;
  window.__aud.lcpEl = e.element ? (e.element.tagName + ' ' + (e.element.currentSrc || e.element.src || (e.element.innerText||'').slice(0,60))) : (e.url||''); } })
  .observe({type: 'largest-contentful-paint', buffered: true}); } catch (e) {}
try { new PerformanceObserver(l => { for (const e of l.getEntries()) { if (!e.hadRecentInput) window.__aud.cls += e.value; } })
  .observe({type: 'layout-shift', buffered: true}); } catch (e) {}
"""

# Análisis de la página dentro del navegador
JS_ANALISIS = r"""
(async () => {
  const vw = innerWidth, vh = innerHeight, sy = scrollY;
  const vis = el => { if (!el || !el.getBoundingClientRect) return false; const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity || '1') > 0.05; };
  const txt = el => ((el.innerText || el.value || el.getAttribute('aria-label') || '') + '').trim().replace(/\s+/g, ' ');
  const fijo = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') return p; } return ''; };
  const ATC = /(add to (cart|bag|basket)|buy (it )?now|comprar( ahora)?|añadir al carrito|agregar al carrito|in den warenkorb|ajouter au panier|order now|get (yours|it now|mine)|claim (yours|offer|my)|shop now|pre-?order)/i;
  const botones = [...document.querySelectorAll('button, input[type=submit], input[type=button], a, [role=button]')].filter(vis);
  const atc = botones.map(el => ({el, t: txt(el).slice(0, 90)})).filter(o => ATC.test(o.t) && o.t.length < 90).map(o => {
    const r = o.el.getBoundingClientRect(); const cs = getComputedStyle(o.el);
    return {texto: o.t, top: Math.round(r.top + sy), alto: Math.round(r.height), ancho: Math.round(r.width), fijo: fijo(o.el), fondo: cs.backgroundColor, color: cs.color, deshabilitado: !!o.el.disabled};
  }).slice(0, 12);
  // precios
  const PRECIO = /(?:US\s?)?[$€£]\s?\d{1,5}(?:[.,]\d{3})*(?:[.,]\d{1,2})?|\d{1,5}(?:[.,]\d{1,2})\s?(?:€|EUR|USD|GBP|£|\$)/g;
  const precios = []; const vistos = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode() && precios.length < 80) {
    const n = w.currentNode; const t = n.nodeValue; if (!t || !PRECIO.test(t)) { PRECIO.lastIndex = 0; continue; } PRECIO.lastIndex = 0;
    const el = n.parentElement; if (!vis(el)) continue;
    const r = el.getBoundingClientRect(); const top = Math.round(r.top + sy);
    let tach = false; for (let e = el, i = 0; e && i < 4; e = e.parentElement, i++) { if (/^(S|DEL|STRIKE)$/.test(e.tagName) || getComputedStyle(e).textDecorationLine.includes('line-through')) { tach = true; break; } }
    for (const m of t.match(PRECIO) || []) { const k = m + '@' + top; if (vistos.has(k)) continue; vistos.add(k);
      precios.push({precio: m.trim(), top, x: Math.round(r.left), tam: parseFloat(getComputedStyle(el).fontSize), tachado: tach, fijo: fijo(el)}); }
  }
  const h1s = [...document.querySelectorAll('h1')].filter(h => vis(h) && txt(h)).map(h => ({texto: txt(h).slice(0, 140), top: Math.round(h.getBoundingClientRect().top + sy)}));
  // imágenes
  const imgs = [...document.images].map(im => { const r = im.getBoundingClientRect(); return {
    src: (im.currentSrc || im.src || '').slice(0, 300), nw: im.naturalWidth, nh: im.naturalHeight, w: Math.round(r.width), h: Math.round(r.height),
    top: Math.round(r.top + sy), alt: (im.alt || '').slice(0, 100), lazy: im.loading || '', roto: !!(im.src && im.complete && im.naturalWidth === 0), visible: vis(im)}; });
  // naturalWidth viene corregido por srcset: se miran los píxeles reales del archivo elegido
  const grandesVis = imgs.filter(i => i.visible && i.w >= 150 && i.src && !i.src.startsWith('data:')).slice(0, 30);
  const reales = await Promise.all(grandesVis.map(i => new Promise(res => { const im = new Image(); let hecho = false;
    const fin = v => { if (!hecho) { hecho = true; res(v); } }; im.onload = () => fin(im.naturalWidth); im.onerror = () => fin(0); setTimeout(() => fin(-1), 2500); im.src = i.src; })));
  grandesVis.forEach((i, k) => { i.px_reales = reales[k]; });
  const borrosas = grandesVis.filter(i => i.px_reales > 0 && i.px_reales < i.w * Math.min(devicePixelRatio, 2) * 0.6).slice(0, 15);
  // capas que tapan (pop-ups, cookies)
  const capas = [...document.querySelectorAll('body *')].filter(el => { const p = getComputedStyle(el).position; if (p !== 'fixed' && p !== 'absolute') return false;
      if (!vis(el)) return false; const r = el.getBoundingClientRect(); return (Math.min(r.right, vw) - Math.max(r.left, 0)) * (Math.min(r.bottom, vh) - Math.max(r.top, 0)) > vw * vh * 0.25 && p === 'fixed'; })
    .map(el => ({etiqueta: el.tagName + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.split(/\s+/).slice(0, 2).join('.') : ''), texto: txt(el).slice(0, 220), z: getComputedStyle(el).zIndex}))
    .filter(c => c.texto.length > 0).slice(0, 5);
  const cuerpo = (document.body.innerText || '') + '\n' + [...document.querySelectorAll('details, [hidden], [aria-hidden="true"]')].map(d => d.textContent || '').join('\n').slice(0, 60000);
  const re = (r) => { const m = cuerpo.match(r); return m ? m[0].slice(0, 160) : null; };
  const timer = cuerpo.match(/(\d{1,2})\s*(?:h|hrs?|hours?)?\s*:\s*(\d{2})\s*(?:m|mins?|minutes?)?\s*:\s*(\d{2})/i);
  const contadores = (cuerpo.match(/(\d[\d,]*)\s+(people|customers|others|persons|personas)[^.\n]{0,40}(viewing|watching|looking|bought|purchased|in (their )?cart)|only\s+\d+\s+(left|in stock|remaining)|\d+\s+(sold|bought)\s+(in|today|this)|(low|limited) stock[^.\n]{0,30}/gi) || []).slice(0, 6);
  const enlaces = [...document.querySelectorAll('a[href]')].map(a => ({t: txt(a).slice(0, 60), h: a.getAttribute('href')}));
  const pol = (r) => enlaces.filter(a => r.test(a.t + ' ' + a.h)).slice(0, 3).map(a => a.h);
  const pago = {}; const tPagos = (cuerpo + ' ' + [...document.querySelectorAll('img[alt], svg[aria-label], [aria-label], title')].map(e => (e.getAttribute && (e.getAttribute('alt') || e.getAttribute('aria-label'))) || e.textContent || '').join(' ') + ' ' + [...document.images].map(i => i.src).join(' ')).toLowerCase();
  for (const [k, r] of Object.entries({apple_pay: /apple ?pay|applepay/, google_pay: /google ?pay|g ?pay|gpay/, shop_pay: /shop ?pay|shopify[_-]?pay/, paypal: /paypal/, visa: /\bvisa\b/, mastercard: /master ?card/, amex: /amex|american express/, klarna: /klarna/, afterpay: /afterpay|clearpay/})) pago[k] = r.test(tPagos);
  const selectores = {
    moneda: !!document.querySelector('form[action*="localization"], select[name*="currency" i], [class*="currency" i], [id*="currency" i]') || /\b(USD|EUR|GBP)\s*[$€£]?\s*(▾|▼|⌄)/.test(cuerpo),
    idioma: !!document.querySelector('select[name*="locale" i], select[name*="language" i], [class*="language" i], [id*="language" i], [hreflang]') || /\b(English|Español|Deutsch)\b.{0,40}\b(English|Español|Deutsch)\b/.test(cuerpo)
  };
  const fuentes = [...new Set([...document.querySelectorAll('h1, h2, button, p')].slice(0, 80).map(e => getComputedStyle(e).fontFamily.split(',')[0].replace(/["']/g, '').trim()))].slice(0, 6);
  const videos = document.querySelectorAll('video').length + [...document.querySelectorAll('iframe')].filter(f => /youtube|vimeo|tiktok|instagram/.test(f.src)).length;
  return {
    url: location.href, titulo: document.title, alto_pagina: document.documentElement.scrollHeight, ancho_doc: document.documentElement.scrollWidth, ancho_vista: vw,
    desborde_horizontal: document.documentElement.scrollWidth > vw + 2, h1: h1s.slice(0, 3), atc, precios,
    imagenes_total: imgs.length, imagenes_rotas: imgs.filter(i => i.roto).slice(0, 15), imagenes_borrosas: borrosas,
    imagenes_grandes: imgs.filter(i => i.visible && i.w >= vw * 0.5).slice(0, 25),
    capas_que_tapan: capas, timer: timer ? timer[0].replace(/\s+/g, ' ') : null,
    entrega_estimada: re(/(estimated delivery|arrives? (by|between)|get it by|delivered (by|between)|order (today|now)[^\n]{0,20}deliver)[^\n]{0,70}/i),
    popup_email: re(/(\d{1,2}\s?% off your (first|next)|unlock (my|your) \d|join (our|the) (list|club|newsletter|vip)|sign up (for|and get)|subscribe (for|and get)|(enter|drop) your e-?mail)[^\n]{0,60}/i),
    texto_timer: re(/(sale ends|offer ends|ends in|expires in|termina en|acaba en|hurry)[^\n]{0,60}/i),
    contadores,
    resenas: {nota: re(/\b[0-5](?:[.,]\d)?\s*(?:out of 5|\/\s*5|stars?\b|★)/i), numero: re(/\b\d[\d,.]*\+?\s*(?:verified\s+)?(?:reviews|ratings|reseñas|valoraciones|bewertungen|customer reviews)/i), verificado: /verified (buyer|purchase)|compra verificada/i.test(cuerpo)},
    confianza: {garantia: re(/(\d{2,3})[- ]?day[s]?\s*(money[- ]back|guarantee|returns?|refund)|money[- ]back guarantee|satisfaction guarante/i),
      envio_gratis: re(/free (worldwide |us |u\.s\. |)shipping|envío gratis/i), plazos: re(/\b\d{1,2}\s*[-–]\s*\d{1,2}\s*(business |working )?days\b/i),
      faq: document.querySelectorAll('details').length + (/(FAQ|frequently asked|preguntas frecuentes)/i.test(cuerpo) ? 1 : 0),
      contacto_email: [...document.querySelectorAll('a[href^="mailto:"]')].map(a => a.getAttribute('href').slice(7)).slice(0, 2),
      seguimiento: /track (your )?order|track package|order tracking|rastrear/i.test(cuerpo),
      pagos_seguros: /secure (checkout|payment)|pago seguro/i.test(cuerpo)},
    oferta: {packs: re(/(buy|get)\s*2[^\n]{0,40}|2[- ]?(pack|units|pcs|pieces)[^\n]{0,30}/i), mas_popular: /most popular|best ?seller|best value/i.test(cuerpo),
      regalo: re(/free (surprise )?gift[^\n]{0,30}/i), mystery: /mystery (box|gift)/i.test(cuerpo), garantia_extra: re(/(extended )?warranty[^\n]{0,30}/i),
      proteccion_envio: re(/shipping protection|package protection|shipping insurance/i), ahorro: re(/save (up to )?\d{1,2}\s?%|\d{1,2}\s?% off/i)},
    politicas: {reembolso: pol(/refund|return|devoluci/i), envios: pol(/shipping polic|shipping info|delivery|envío/i), privacidad: pol(/privacy|privacidad/i),
      terminos: pol(/terms|términos|condiciones/i), contacto: pol(/contact|contacto/i), aviso_legal: pol(/legal notice|impressum|aviso legal/i)},
    pagos_visibles: pago, selectores, fuentes, videos,
    logo: !!document.querySelector('header img, [class*="logo" i] img, img[alt*="logo" i], img[src*="logo" i]'),
    sticky_atc: atc.some(a => a.fijo === 'fixed'),
  };
})()
"""

JS_METRICAS = r"""
(() => { const n = performance.getEntriesByType('navigation')[0] || {}; const pint = {}; for (const p of performance.getEntriesByType('paint')) pint[p.name] = Math.round(p.startTime);
  const res = performance.getEntriesByType('resource');
  return {ttfb: Math.round(n.responseStart || 0), dom_listo: Math.round(n.domContentLoadedEventEnd || 0), carga: Math.round(n.loadEventEnd || 0),
    fcp: pint['first-contentful-paint'] || null, lcp: Math.round((window.__aud||{}).lcp || 0), lcp_elemento: ((window.__aud||{}).lcpEl || '').slice(0, 160),
    cls: Math.round(((window.__aud||{}).cls || 0) * 1000) / 1000, recursos: res.length}; })()
"""

JS_POPUPS = r"""
(() => { const vw = innerWidth, vh = innerHeight;
  const P = /(e-?mail|subscribe|sign ?up|newsletter|unlock|% off|discount|join|spin|wheel|cookie|consent|privacy choices|accept all|sms|text me)/i;
  const out = [];
  for (const el of document.querySelectorAll('body *')) { const s = getComputedStyle(el); if (s.position !== 'fixed' || s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity || '1') < 0.1) continue;
    const r = el.getBoundingClientRect(); const a = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
    if (a < vw * vh * 0.10) continue; const t = (el.innerText || '').trim(); if (!t || t.length > 1800 || !P.test(t)) continue;
    if (/(subtotal|check ?out|your cart)/i.test(t) && !/(e-?mail|subscribe|% off your|cookie)/i.test(t)) continue;
    out.push({texto: t.replace(/\s+/g, ' ').slice(0, 220), area: Math.round(100 * a / (vw * vh)), cookies: /cookie|consent|privacy choices/i.test(t)}); }
  return out.filter((o, i) => !out.slice(0, i).some(p => p.texto.includes(o.texto) || o.texto.includes(p.texto))).slice(0, 3); })()
"""

JS_CERRAR_POPUPS = r"""
(() => { const vw = innerWidth, vh = innerHeight; let n = 0;
  const P = /(e-?mail|subscribe|sign ?up|newsletter|unlock|% off|discount|join|spin|wheel|cookie|consent|privacy choices|accept all|sms|text me)/i;
  const capas = [...document.querySelectorAll('body *')].filter(el => { const s = getComputedStyle(el); if (s.position !== 'fixed' || s.display === 'none' || s.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect(); const a = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
    const t = (el.innerText || ''); return a > vw * vh * 0.10 && t.length < 1800 && P.test(t) && !(/(subtotal|check ?out|your cart)/i.test(t) && !/(e-?mail|subscribe|% off your|cookie)/i.test(t)); });
  const ORDEN = [/^(no,? thanks|no thank you|maybe later|not now|close|dismiss|×|✕|x|decline|reject all|continue without)/i, /(close|dismiss|cerrar)/i, /^(accept|accept all|got it|ok|agree|allow all)/i];
  const COOKIES = [/^(accept|accept all|allow all|agree|got it|ok)\b/i, /(accept|agree|allow)/i];
  for (const capa of capas) { const bots = [...capa.querySelectorAll('button, a, [role=button], [aria-label]')];
    let hecho = false;
    for (const re of (/cookie|consent|privacy choices/i.test(capa.innerText || '') ? COOKIES.concat(ORDEN) : ORDEN)) { const b = bots.find(e => re.test(((e.getAttribute('aria-label') || '') + ' ' + (e.innerText || '')).trim())); if (b) { try { b.click(); n++; hecho = true; } catch (e) {} break; } }
    if (!hecho) { try { capa.style.display = 'none'; n++; } catch (e) {} } }
  return n; })()
"""

JS_FIJOS = r"""
(() => { const vh = innerHeight, vw = innerWidth; let arriba = 0, abajo = 0;
  for (const el of document.querySelectorAll('body *')) { const s = getComputedStyle(el); if (s.position !== 'fixed' && s.position !== 'sticky') continue;
    if (s.display === 'none' || s.visibility === 'hidden') continue; const r = el.getBoundingClientRect();
    if (r.width < vw * 0.5 || r.height < 16 || r.height > vh * 0.45) continue;
    if (r.top <= 2 && r.bottom > 0) arriba = Math.max(arriba, r.bottom); else if (r.bottom >= vh - 2 && r.top < vh) abajo = Math.max(abajo, vh - r.top); }
  return {arriba: Math.round(arriba), abajo: Math.round(abajo)}; })()
"""

JS_PULSAR_ATC = r"""
(() => { const vis = el => { const r = el.getBoundingClientRect(); return r.width > 1 && r.height > 1 && getComputedStyle(el).visibility !== 'hidden' && getComputedStyle(el).display !== 'none'; };
  const ATC = /(add to (cart|bag|basket)|añadir al carrito|agregar al carrito|in den warenkorb|ajouter au panier|buy (it )?now|order now|get yours|shop now)/i;
  const els = [...document.querySelectorAll('button, input[type=submit], [role=button], a')].filter(el => vis(el) && ATC.test((el.innerText || el.value || '').trim()) && (el.innerText || el.value || '').length < 90 && !el.disabled);
  const fijo = el => { for (let e = el; e; e = e.parentElement) { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') return true; } return false; };
  const el = els.find(e => !fijo(e) && /add to|añadir|agregar|warenkorb|ajouter/i.test(e.innerText || e.value || '')) || els.find(e => !fijo(e)) || els[0];
  if (!el) return {ok: false, motivo: 'no encuentro el botón de compra'};
  el.scrollIntoView({block: 'center'}); const t = (el.innerText || el.value || '').trim().slice(0, 80); el.click();
  return {ok: true, texto: t}; })()
"""

JS_LEER_CARRITO = r"""
(() => { const vis = el => { const r = el.getBoundingClientRect(); return r.width > 40 && r.height > 40 && getComputedStyle(el).visibility !== 'hidden' && getComputedStyle(el).display !== 'none'; };
  const cajas = [...document.querySelectorAll('dialog[open], [role=dialog], aside, [id*="cart" i], [class*="cart" i], [class*="drawer" i]')]
    .filter(el => vis(el) && /(checkout|subtotal|total|your cart|tu carrito|cart)/i.test(el.innerText || ''))
    .map(el => ({el, t: (el.innerText || '').trim()})).sort((a, b) => b.t.length - a.t.length);
  const caja = cajas.find(c => c.t.length < 6000) || cajas[0];
  const t = caja ? caja.t : '';
  let marcada = null;
  if (caja) { const nodo = [...caja.el.querySelectorAll('*')].find(e => e.children.length === 0 && /shipping protection|package protection|shipping insurance/i.test(e.textContent || ''));
    for (let e = nodo, i = 0; e && i < 5 && marcada === null; e = e.parentElement, i++) { const c = e.querySelector && e.querySelector('input[type=checkbox], [role=switch], [aria-checked], [aria-pressed]');
      if (c) marcada = c.matches('input') ? !!c.checked : (c.getAttribute('aria-checked') || c.getAttribute('aria-pressed')) === 'true'; } }
  return {url: location.href, abierto: !!caja, texto: t.replace(/\n{2,}/g, '\n').slice(0, 2500), proteccion_marcada_de_serie: marcada,
    proteccion: /shipping protection|package protection|route|navidium|shipping insurance/i.test(t), temporizador: /(saved|reserved)[^\n]{0,30}\d{1,2}:\d{2}/i.test(t),
    regalo: /free (surprise )?gift/i.test(t), descuento: /discount|you save|savings|ahorr/i.test(t), boton_checkout: /check ?out|pagar|finalizar/i.test(t)}; })()
"""

JS_PULSAR_CHECKOUT = r"""
(() => { const vis = el => { const r = el.getBoundingClientRect(); return r.width > 1 && r.height > 1 && getComputedStyle(el).visibility !== 'hidden'; };
  const el = [...document.querySelectorAll('button, input[type=submit], a, [role=button]')].filter(e => vis(e) && /^\s*(check ?out|checkout|proceed to checkout|pagar|finalizar compra|go to checkout|secure checkout)/i.test((e.innerText || e.value || '').trim()) && (e.innerText || e.value || '').length < 60)[0];
  if (!el) return {ok: false}; el.click(); return {ok: true, texto: (el.innerText || el.value || '').trim().slice(0, 50)}; })()
"""


def segundos_timer(t):
    if not t:
        return None
    nums = re.findall(r'\d+', t)
    if len(nums) < 3:
        return None
    h, m, s = [int(x) for x in nums[:3]]
    return h * 3600 + m * 60 + s


def pasada_movil(ch, url, carpeta, pantallas, hacer_carrito, hacer_checkout, es_shopify, prefijo='movil'):
    out = {'capturas': []}
    cap = lambda nombre: out['capturas'].append(os.path.relpath(ch.captura(os.path.join(carpeta, 'capturas', nombre)), carpeta))
    ch.modo(True)
    t0 = time.time()
    ch.ir(url)
    ch.bombear(2.5)
    a1 = ch.js(JS_ANALISIS)
    out['primera_pantalla'] = a1
    t_timer1, timer1 = time.time(), a1.get('timer')
    cap(prefijo + '-01-primera-pantalla.jpg')
    pops = ch.js(JS_POPUPS) or []
    if pops or a1.get('capas_que_tapan'):
        out['popup_al_entrar'] = pops or a1['capas_que_tapan']
        try:
            ch.cmd('Input.dispatchKeyEvent', {'type': 'keyDown', 'key': 'Escape', 'code': 'Escape', 'windowsVirtualKeyCode': 27})
            ch.cmd('Input.dispatchKeyEvent', {'type': 'keyUp', 'key': 'Escape', 'code': 'Escape', 'windowsVirtualKeyCode': 27})
            ch.bombear(0.6)
            if ch.js(JS_POPUPS):
                ch.js(JS_CERRAR_POPUPS)
                ch.bombear(1.0)
            out['popup_cerrado'] = not ch.js(JS_POPUPS)
            if out['popup_cerrado']:
                out['primera_pantalla_sin_popup'] = ch.js(JS_ANALISIS)
                cap(prefijo + '-01b-sin-popup.jpg')
        except Exception as e:
            error('cerrar pop-up', e)
    # bajar por la página
    alto = ch.js('document.documentElement.scrollHeight') or 844
    ch.js('window.scrollTo({top: 600, behavior: "instant"})')
    ch.bombear(0.5)
    fijos = ch.js(JS_FIJOS) or {'arriba': 0, 'abajo': 0}
    out['barras_fijas_px'] = fijos
    paso = max(360, 844 - fijos['arriba'] - fijos['abajo'] - 40)
    ch.js('window.scrollTo({top: 0, behavior: "instant"})')
    ch.bombear(0.3)
    y, i = 0, 2
    while i <= pantallas + 1:
        y += paso
        ch.js('window.scrollTo({top: %d, behavior: "instant"})' % y)
        ch.bombear(0.9)
        alto = ch.js('document.documentElement.scrollHeight') or alto
        cap(prefijo + '-%02d.jpg' % i)
        if 'popup_tarde' not in out:
            pt = ch.js(JS_POPUPS) or []
            if pt:
                out['popup_tarde'] = {'tras_segundos': round(time.time() - t0), 'en_captura': prefijo + '-%02d.jpg' % i, 'popup': pt}
                ch.js(JS_CERRAR_POPUPS)
                ch.bombear(0.8)
        i += 1
        if y + 844 >= alto - 5:
            break
    out['pantallas_bajando'] = i - 2
    out['pagina_completa_capturada'] = (y + 844 >= alto - 5)
    ch.js('window.scrollTo({top: 1300, behavior: "instant"})')
    ch.bombear(0.6)
    out['analisis_completo'] = ch.js(JS_ANALISIS)
    out['metricas'] = ch.js(JS_METRICAS)
    reqs = list(ch.red.values())
    out['metricas']['peticiones'] = len(reqs)
    out['metricas']['kb_transferidos'] = int(sum(r.get('bytes', 0) for r in reqs) / 1024)
    porti = {}
    for r in reqs:
        t = (r.get('tipo') or 'Other')
        porti[t] = porti.get(t, 0) + r.get('bytes', 0)
    out['metricas']['kb_por_tipo'] = {k: int(v / 1024) for k, v in sorted(porti.items(), key=lambda x: -x[1])}
    out['metricas']['dominios_terceros'] = sorted(set(urllib.parse.urlparse(r['url']).hostname or '' for r in reqs
                                                       if urllib.parse.urlparse(r['url']).hostname and urllib.parse.urlparse(url).hostname.split('.')[-2] not in (urllib.parse.urlparse(r['url']).hostname or '')))[:60]
    out['peticiones_fallidas'] = [{'url': r['url'][:200], 'status': r.get('status'), 'fallo': r.get('fallo')} for r in reqs
                                  if (r.get('status') or 0) >= 400 or (r.get('fallo') and 'ERR_ABORTED' not in (r.get('fallo') or ''))][:20]
    out['errores_consola'] = ch.consola[:20]
    # recargar: ¿el temporizador vuelve a empezar? ¿los contadores cambian?
    try:
        ch.ir(url)
        ch.bombear(2.0)
        a2 = ch.js(JS_ANALISIS)
        timer2 = a2.get('timer')
        s1, s2 = segundos_timer(timer1), segundos_timer(timer2)
        transcurrido = time.time() - t_timer1
        diag = None
        if s1 is not None and s2 is not None:
            esperado = s1 - transcurrido
            if abs(s2 - esperado) <= max(8, transcurrido * 0.25):
                diag = 'sigue contando al recargar (guarda el plazo por visitante)'
            elif s2 >= s1 - 3:
                diag = 'VUELVE A EMPEZAR al recargar (cuenta atrás falsa: cada visita ve el mismo plazo)'
            else:
                diag = 'cambia de forma rara al recargar'
        out['temporizador'] = {'antes': timer1, 'despues_de_recargar': timer2, 'segundos_entre_medias': round(transcurrido), 'diagnostico': diag}
        c1, c2 = a1.get('contadores') or [], a2.get('contadores') or []
        if c1 or c2:
            out['contadores'] = {'antes': c1, 'despues_de_recargar': c2, 'cambian_al_recargar': c1 != c2}
    except Exception as e:
        error('recargar (temporizador)', e)
    # carrito
    if hacer_carrito:
        try:
            ch.js('window.scrollTo({top: 0, behavior: "instant"})')
            ch.bombear(0.5)
            antes = ch.js('location.href')
            r = ch.js(JS_PULSAR_ATC)
            out['carrito'] = {'pulsado': r}
            if r and r.get('ok'):
                ch.bombear(3.5)
                try:
                    ch.esperar_carga(6)
                except Exception:
                    pass
                pc = ch.js(JS_POPUPS) or []
                if pc:
                    out.setdefault('popup_sobre_carrito', pc)
                    cap(prefijo + '-carrito-con-popup.jpg')
                    ch.js(JS_CERRAR_POPUPS)
                    ch.bombear(1.0)
                info = ch.js(JS_LEER_CARRITO)
                info['url_antes'] = antes
                if es_shopify:
                    try:
                        cj = ch.js("fetch('/cart.js').then(r => r.json()).then(c => ({items: c.items.map(i => ({t: i.title, q: i.quantity, p: i.final_line_price, props: i.properties})), total: c.total_price, moneda: c.currency, n: c.item_count})).catch(e => null)")
                        info['cart_js'] = cj
                    except Exception as e:
                        error('cart.js', e)
                out['carrito'].update(info)
                cap(prefijo + '-carrito.jpg')
                if not info.get('abierto') and es_shopify and '/cart' not in (info.get('url') or ''):
                    ch.ir(urllib.parse.urljoin(url, '/cart'))
                    ch.bombear(1.5)
                    out['carrito']['pagina_cart'] = ch.js(JS_LEER_CARRITO)
                    cap(prefijo + '-carrito-pagina.jpg')
                if hacer_checkout:
                    rc = ch.js(JS_PULSAR_CHECKOUT)
                    out['checkout'] = {'pulsado': rc}
                    if rc and rc.get('ok'):
                        ch.bombear(1.0)
                        ch.esperar_carga(20)
                        ch.bombear(3.0)
                        txt = ch.js('(() => { const ss = [...document.querySelectorAll("select")]; ss.forEach(x => x.style.display = "none"); const t = (document.body.innerText || "").replace(/\\n{2,}/g, "\\n").slice(0, 3500); ss.forEach(x => x.style.display = ""); return t; })()') or ''
                        attrs = ch.js('[...document.querySelectorAll("[aria-label], iframe[title], [data-testid], img[alt]")].map(e => (e.getAttribute("aria-label") || e.getAttribute("title") || e.getAttribute("data-testid") || e.getAttribute("alt") || "")).join(" ").slice(0, 20000)') or ''
                        txt_exp = txt + ' ' + attrs
                        out['checkout'].update({'url': ch.js('location.href'), 'texto': txt,
                                                'exprés': [k for k, p in (('Shop Pay', r'shop ?pay'), ('PayPal', r'paypal'), ('Google Pay', r'g(oogle)? ?pay'),
                                                                          ('Apple Pay', r'apple ?pay'), ('Amazon Pay', r'amazon ?pay'), ('Klarna', r'klarna'), ('Afterpay', r'afterpay|clearpay'))
                                                           if re.search(p, txt_exp, re.I)]})
                        cap(prefijo + '-checkout-01.jpg')
                        ch.js('window.scrollTo({top: 760, behavior: "instant"})')
                        ch.bombear(0.8)
                        cap(prefijo + '-checkout-02.jpg')
        except Exception as e:
            error('carrito', e)
    out['urls_red'] = [r['url'] for r in ch.red.values()]
    out['segundos'] = round(time.time() - t0)
    return out


def pasada_escritorio(ch, url, carpeta):
    out = {'capturas': []}
    ch.consola = []
    ch.modo(False)
    ch.ir(url)
    ch.bombear(2.0)
    out['analisis'] = ch.js(JS_ANALISIS)
    for i, y in enumerate((0, 830, 1660)):
        ch.js('window.scrollTo({top: %d, behavior: "instant"})' % y)
        ch.bombear(0.8)
        p = os.path.join(carpeta, 'capturas', 'escritorio-%02d.jpg' % (i + 1))
        ch.captura(p, calidad=70)
        out['capturas'].append(os.path.relpath(p, carpeta))
    return out


# ----------------------------------------------------------------------------------------------
# Imágenes: descargar las de la galería y buscar franjas de captura (si hay Pillow)
# ----------------------------------------------------------------------------------------------
def franjas(ruta):
    try:
        from PIL import Image
    except Exception:
        return None
    try:
        im = Image.open(ruta).convert('RGB')
    except Exception:
        return None
    w, h = im.size
    px = im.load()
    tol = 14

    def linea(i, vertical):
        n = h if vertical else w
        paso = max(1, n // 300)
        return [px[i, k] if vertical else px[k, i] for k in range(0, n, paso)]

    def lejos(a, b):
        return max(abs(a[0] - b[0]), abs(a[1] - b[1]), abs(a[2] - b[2])) > tol

    def banda(vertical, desde_fin):
        n = w if vertical else h
        tope = int(n * 0.25)
        pos = (lambda k: n - 1 - k) if desde_fin else (lambda k: k)
        l0 = linea(pos(0), vertical)
        ref = sorted(l0)[len(l0) // 2]
        if sum(lejos(p, ref) for p in l0) > len(l0) * 0.02:
            return 0
        for k in range(1, tope):
            l = linea(pos(k), vertical)
            f = sum(lejos(p, ref) for p in l) / len(l)
            if f > 0.6:
                l3 = linea(pos(max(k - 3, 0)), vertical)
                medio = [sorted(p[c] for p in l3)[len(l3) // 2] for c in range(3)]
                return k if max(abs(medio[c] - ref[c]) for c in range(3)) <= tol * 0.7 else 0
            if f > 0.02:
                return 0
        return 0
    r = {'izq': banda(True, False), 'der': banda(True, True), 'arriba': banda(False, False), 'abajo': banda(False, True)}
    return {k: v for k, v in r.items() if v >= 3}


def vista_con_chrome(ch, url, ruta):
    """Sin Pillow: Chrome pinta la imagen a 1000 px de ancho sobre blanco y la guarda en JPG para mirarla."""
    ch.cmd('Emulation.setDeviceMetricsOverride', {'width': 1000, 'height': 1000, 'deviceScaleFactor': 1, 'mobile': False})
    pagina = ('<html><body style="margin:0;background:#fff"><img id="i" src="%s" style="width:1000px;height:auto;display:block">'
              '</body></html>') % _html.escape(url, quote=True)
    ch.ir('data:text/html;charset=utf-8,' + urllib.parse.quote(pagina), maximo=15)
    ch.bombear(0.5)
    alto = ch.js('(document.getElementById("i") || {}).naturalWidth ? Math.round(document.getElementById("i").getBoundingClientRect().height) : 0') or 0
    if not alto:
        return False
    ch.cmd('Emulation.setDeviceMetricsOverride', {'width': 1000, 'height': min(int(alto), 2400), 'deviceScaleFactor': 1, 'mobile': False})
    ch.bombear(0.3)
    ch.captura(ruta, calidad=82)
    return True


def descargar_imagenes(urls, carpeta, ch=None):
    os.makedirs(os.path.join(carpeta, 'imagenes'), exist_ok=True)
    out = []
    try:
        from PIL import Image
        hay_pil = True
    except Exception:
        hay_pil = False
    for i, u in enumerate(urls[:12], 1):
        r = http(u, maximo=15_000_000)
        if r['status'] != 200 or not r['body']:
            out.append({'url': u, 'error': r.get('status')})
            continue
        ct = r['headers'].get('content-type', '')
        ext = 'webp' if 'webp' in ct else 'png' if 'png' in ct else 'avif' if 'avif' in ct else 'gif' if 'gif' in ct else 'jpg'
        ruta = os.path.join(carpeta, 'imagenes', 'galeria-%02d.%s' % (i, ext))
        with open(ruta, 'wb') as f:
            f.write(r['body'])
        d = {'n': i, 'url': u, 'archivo': os.path.relpath(ruta, carpeta), 'kb': len(r['body']) // 1024}
        if not hay_pil and ch and (ext != 'jpg' or d['kb'] > 900):
            try:
                j = os.path.join(carpeta, 'imagenes', 'galeria-%02d-ver.jpg' % i)
                if vista_con_chrome(ch, u, j):
                    d['para_mirar'] = os.path.relpath(j, carpeta)
            except Exception as e:
                d['vista_error'] = str(e)[:80]
        if hay_pil:
            try:
                im = Image.open(ruta)
                d['px'] = '%dx%d' % im.size
                if ext in ('webp', 'avif', 'png') or im.size[0] > 1600 or d['kb'] > 900:
                    j = os.path.join(carpeta, 'imagenes', 'galeria-%02d-ver.jpg' % i)
                    c = im.convert('RGB')
                    c.thumbnail((1280, 1280))
                    c.save(j, quality=80)
                    d['para_mirar'] = os.path.relpath(j, carpeta)
                fr = franjas(ruta)
                if fr:
                    d['franjas'] = fr
            except Exception as e:
                d['pillow_error'] = str(e)[:80]
        out.append(d)
    return out, hay_pil


def urls_galeria(inf, html_txt, base):
    urls = []
    pp = (inf.get('shopify') or {}).get('producto_principal')
    if pp:
        for i in pp['imagenes']:
            s = i['src']
            urls.append(s + ('&' if '?' in s else '?') + 'width=1400')
    else:
        grandes = ((inf.get('movil') or {}).get('primera_pantalla') or {}).get('imagenes_grandes') or []
        todas = ((inf.get('movil') or {}).get('analisis_completo') or {}).get('imagenes_grandes') or []
        vistos = set()
        # plantilla de Whop: las 5 de la galería tienen nombre fijo
        for nombre in ('product-front', 'product-back', 'info-box', 'info-how', 'info-why'):
            if re.search(r'/img/%s' % nombre, html_txt):
                urls.append(base + '/img/%s.webp' % nombre)
        for v in re.findall(r'/img/(variant-[a-z0-9-]+)\.webp', html_txt):
            u = base + '/img/%s.webp' % v
            if u not in urls:
                urls.append(u)
        if not urls:
            for x in grandes + todas:
                s = re.sub(r'([?&])(width|w)=\d+', r'\g<1>width=1400', x['src'])
                if s and s not in vistos and not s.startswith('data:'):
                    vistos.add(s)
                    urls.append(s)


    return urls


# ----------------------------------------------------------------------------------------------
# Shopify: datos públicos
# ----------------------------------------------------------------------------------------------
def datos_shopify(base, url, html_txt):
    info = {}
    r = http(urllib.parse.urljoin(base, '/meta.json'))
    if r['status'] == 200:
        try:
            m = json.loads(r['body'])
            info['tienda'] = {k: m.get(k) for k in ('name', 'myshopify_domain', 'currency', 'country', 'domain', 'published_products_count')}
            info['tienda']['envia_a_paises'] = len(m.get('ships_to_countries') or [])
            info['tienda']['envia_a_EEUU'] = 'US' in (m.get('ships_to_countries') or [])
        except Exception:
            pass
    productos = []
    r = http(urllib.parse.urljoin(base, '/products.json?limit=250'))
    if r['status'] == 200:
        try:
            productos = json.loads(r['body']).get('products', [])
        except Exception:
            productos = []
    info['productos_publicados'] = len(productos)
    handle = None
    m = re.search(r'/products/([a-z0-9][a-z0-9-]*)', urllib.parse.urlparse(url).path)
    if m:
        handle = m.group(1)
    if not handle:
        cuenta = {}
        for h in re.findall(r'/products/([a-z0-9][a-z0-9-]*)', html_txt):
            cuenta[h] = cuenta.get(h, 0) + 1
        validos = {p['handle'] for p in productos}
        orden = sorted(((c, h) for h, c in cuenta.items() if not validos or h in validos), reverse=True)
        if orden:
            handle = orden[0][1]
        elif productos:
            handle = max(productos, key=lambda p: len(p.get('images', [])))['handle']
    prod = next((p for p in productos if p.get('handle') == handle), None)
    if not prod and handle:
        r = http(urllib.parse.urljoin(base, '/products/%s.json' % handle))
        if r['status'] == 200:
            try:
                prod = json.loads(r['body']).get('product')
            except Exception:
                prod = None
    if prod:
        imgs = prod.get('images', [])
        info['producto_principal'] = {
            'handle': prod.get('handle'), 'titulo': prod.get('title'), 'tipo': prod.get('product_type'), 'vendor': prod.get('vendor'),
            'opciones': [{'nombre': o.get('name'), 'valores': o.get('values')} for o in prod.get('options', [])],
            'variantes': [{'titulo': v.get('title'), 'precio': v.get('price'), 'tachado': v.get('compare_at_price'),
                           'disponible': v.get('available'), 'sku': v.get('sku')} for v in prod.get('variants', [])][:30],
            'n_imagenes': len(imgs),
            'imagenes': [{'src': i.get('src'), 'w': i.get('width'), 'h': i.get('height'), 'alt': i.get('alt')} for i in imgs][:15],
            'descripcion_caracteres': len(re.sub(r'<[^>]+>', '', prod.get('body_html') or '')),
            'etiquetas': prod.get('tags')}
    otros = [p for p in productos if p.get('handle') != handle]
    info['otros_productos'] = [{'titulo': p.get('title'), 'precio': (p.get('variants') or [{}])[0].get('price')} for p in otros][:15]
    pols = {}
    for slug in ('refund-policy', 'shipping-policy', 'privacy-policy', 'terms-of-service', 'contact-information'):
        r = http(urllib.parse.urljoin(base, '/policies/' + slug))
        largo = len(texto_visible(r['body'].decode('utf-8', 'ignore'))) if r['status'] == 200 else 0
        pols[slug] = {'status': r['status'], 'caracteres_aprox': largo}
    info['politicas_shopify'] = pols
    return info


# ----------------------------------------------------------------------------------------------
# Resumen legible
# ----------------------------------------------------------------------------------------------
def si(v):
    return 'sí' if v else 'no'


def escribir_resumen(inf, ruta):
    L = []
    a = L.append
    a('AUDITORÍA AUTOMÁTICA — %s' % inf['url'])
    a('Fecha: %s · Dirección final: %s · HTTP %s en %ss · HTML %s KB' % (inf['fecha'], inf['http'].get('url_final'), inf['http'].get('status'),
                                                                        inf['http'].get('segundos'), inf['http'].get('kb_html')))
    a('Esto son DATOS medidos por el script. Lo que no aparece aquí, míralo en las capturas. «no detectado» ≠ «no existe».')
    if inf.get('no_publicada'):
        a('⚠⚠ LA TIENDA NO ESTÁ PUBLICADA O NO RESPONDE (%s). Nadie puede comprar: es lo primero del informe.' % inf['no_publicada'])
    if inf.get('cerrada_con_contrasena'):
        a('⚠⚠ LA TIENDA ESTÁ CERRADA CON CONTRASEÑA. Nadie puede comprar: es lo primero del informe.')
    a('')
    p = inf['plataforma']
    a('== PLATAFORMA')
    a('Plataforma: %s %s' % (p.get('nombre'), ('· tema: %s' % p['tema']) if p.get('tema') else ''))
    po = inf['plantilla_outlier']
    a('Plantilla de The Outlier Circle: %s (%d de %d señales: %s)' % (po['veredicto'], po['puntos'], po['total'], ', '.join(po['senales'][:10]) or '—'))
    if inf.get('whop_plantilla'):
        w = inf['whop_plantilla']
        a('Config de la plantilla leída del código: precio 1 ud=%s · extras=%s · post-purchase=%s · pop-up=%s · reseñas de muestra=%s · moneda por visitante=%s · ruta post-purchase en el código=%s · idiomas extra=%s · plazos=%s' % (
            w.get('precio_config'), w.get('extras_config'), w.get('post_purchase_config'), w.get('popup_config'), w.get('sampleReviews'), si(w.get('moneda_por_visitante')),
            si(w.get('ruta_post_purchase_en_codigo')), w.get('idiomas_en_codigo'), w.get('plazos')))
    a('')
    a('== DOMINIO Y TÉCNICO')
    d = inf['dominio']
    a('Dominio: %s · propio: %s%s · http→https: %s · www: %s' % (d['host'], si(d['propio']), (' (subdominio de %s)' % d['subdominio_de']) if d.get('subdominio_de') else '',
                                                               d.get('http_a_https'), d.get('www')))
    ap = inf.get('apple_pay_dominio', {})
    a('Archivo de Apple Pay del dominio (/.well-known/apple-developer-merchantid-domain-association): HTTP %s (%s bytes) → %s' % (
        ap.get('status'), ap.get('bytes'), 'parece verificado' if ap.get('status') == 200 and (ap.get('bytes') or 0) > 100 else 'no está (Apple Pay puede no salir en este dominio)'))
    s = inf['seo']
    a('SEO: title="%s" (%d car.) · description=%s · og:image=%s · og:title=%s · favicon=%s · lang=%s · hreflang=%s' % (
        s.get('title'), len(s.get('title') or ''), ('%d car.' % len(s['description'])) if s.get('description') else 'NO', si(s.get('og_image')), si(s.get('og_title')),
        si(s.get('favicon')), s.get('lang'), s.get('hreflang')))
    a('  Textos de la vista previa del enlace (DM de Instagram, Google) — ¿son de ESTA tienda y ESTE producto?')
    a('    og:title: %s' % (s.get('og_title') or '—'))
    a('    og:description: %s' % ((s.get('og_description') or '—')[:160]))
    a('    meta description: %s' % ((s.get('description') or '—')[:160]))
    a('    og:image: %s' % ((s.get('og_image') or '—')[:160]))
    a('Valoración en los datos de la página (JSON-LD aggregateRating): %s' % (inf.get('jsonld_valoracion') or 'ninguna'))
    a('Apps detectadas: %s' % (', '.join(inf['apps']) or 'ninguna reconocida'))
    pix = inf['pixeles']
    a('Píxeles en el HTML: %s · Píxeles que se dispararon al cargar: %s' % (', '.join(pix['html']) or 'ninguno', ', '.join(pix['red']) or 'ninguno'))
    if not pix['red'] and inf.get('movil', {}).get('popup_al_entrar'):
        a('  (ojo: había un aviso/pop-up al entrar; si es el de cookies, los píxeles pueden esperar al consentimiento)')
    a('')
    sh = inf.get('shopify')
    if sh:
        a('== SHOPIFY (datos públicos)')
        t = sh.get('tienda') or {}
        a('Tienda: %s · moneda base %s · país %s · envía a %s países (EE. UU.: %s) · productos publicados: %s' % (
            t.get('name'), t.get('currency'), t.get('country'), t.get('envia_a_paises'), si(t.get('envia_a_EEUU')), sh.get('productos_publicados')))
        mv = inf['plataforma'].get('moneda_visitante')
        if mv:
            a('Moneda que ve este visitante (%s): %s' % (inf['plataforma'].get('pais_visitante'), mv))
        pp = sh.get('producto_principal')
        if pp:
            a('Producto principal: "%s" (/products/%s) · %d imágenes · descripción %d car.' % (pp['titulo'], pp['handle'], pp['n_imagenes'], pp['descripcion_caracteres']))
            a('  Opciones: %s' % '; '.join('%s=%s' % (o['nombre'], o['valores']) for o in pp['opciones']))
            for v in pp['variantes'][:12]:
                a('  Variante: %-30s %8s  (tachado %s)%s' % (v['titulo'][:30], v['precio'], v['tachado'], '' if v['disponible'] else '  AGOTADA'))
            tam = ['%sx%s' % (i['w'], i['h']) for i in pp['imagenes']]
            a('  Tamaños de las imágenes: %s' % ', '.join(tam))
            a('  Alt de las imágenes: %s' % ' | '.join((i.get('alt') or '—')[:40] for i in pp['imagenes'][:8]))
        if sh.get('otros_productos'):
            a('Otros productos publicados (salen en /collections/all y en la búsqueda): %s' % ', '.join('%s (%s)' % (o['titulo'], o['precio']) for o in sh['otros_productos'][:10]))
        a('Políticas de Shopify (Settings → Policies): %s' % ', '.join('%s=%s' % (k, ('OK %d car.' % v['caracteres_aprox']) if v['status'] == 200 and v['caracteres_aprox'] > 300 else 'FALTA/VACÍA')
                                                                for k, v in sh.get('politicas_shopify', {}).items()))
        a('')
    if inf.get('paginas_plantilla'):
        a('Páginas legales de la plantilla: %s' % ', '.join('%s=%s' % (k, v) for k, v in inf['paginas_plantilla'].items()))
        a('')
    def bloque_movil(m, titulo):
        pp = m.get('primera_pantalla', {})
        a(titulo)
        if m.get('popup_al_entrar'):
            a('POP-UP/CAPA al entrar que tapa la pantalla: %s · se pudo cerrar: %s' % ('; '.join(c['texto'][:90] for c in m['popup_al_entrar']), si(m.get('popup_cerrado'))))
        if m.get('popup_tarde'):
            pt = m['popup_tarde']
            a('POP-UP que sale a los ~%ss (%s): %s' % (pt['tras_segundos'], pt['en_captura'], '; '.join(c['texto'][:110] for c in pt['popup'])))
        if m.get('popup_sobre_carrito'):
            a('POP-UP ENCIMA DEL CARRITO (tapa el botón de pagar): %s · captura movil-carrito-con-popup.jpg' % '; '.join(c['texto'][:110] for c in m['popup_sobre_carrito']))
        a('Barras fijas en el móvil: arriba %s px · abajo %s px (de 844)' % ((m.get('barras_fijas_px') or {}).get('arriba'), (m.get('barras_fijas_px') or {}).get('abajo')))
        base = m.get('primera_pantalla_sin_popup') or pp
        atc = base.get('atc') or []
        enpant = [x for x in atc if x['top'] < 844 and not x['fijo']]
        a('Botón de compra: %s' % ('; '.join('"%s" a %dpx%s' % (x['texto'], x['top'], ' (FIJO)' if x['fijo'] else '') for x in atc[:5]) or 'NO ENCONTRADO'))
        a('  ¿Se ve sin bajar (antes de 844 px)? %s' % (si(enpant or any(x['fijo'] == 'fixed' and x['top'] < 900 for x in atc))))
        pr = base.get('precios') or []
        primeros = [x for x in pr if x['top'] < 844]
        a('Precios en la primera pantalla: %s' % (', '.join('%s%s' % (x['precio'], ' (tachado)' if x['tachado'] else '') for x in primeros[:8]) or 'NINGUNO visible sin bajar'))
        a('Precios en toda la página (primeros 25): %s' % ', '.join('%s%s@%d' % (x['precio'], '~' if x['tachado'] else '', x['top']) for x in (m.get('analisis_completo', {}).get('precios') or [])[:25]))
        a('H1: %s' % ('; '.join('"%s"@%d' % (h['texto'], h['top']) for h in base.get('h1', [])) or 'sin H1'))
        ac = m.get('analisis_completo', {})
        a('Desborde horizontal (la página se mueve de lado): %s (ancho %s / %s)' % (si(ac.get('desborde_horizontal')), ac.get('ancho_doc'), ac.get('ancho_vista')))
        a('Botón de compra fijo al bajar (sticky): %s' % si(ac.get('sticky_atc')))
        a('Alto de la página: %s px · capturas bajando: %s · página entera: %s' % (ac.get('alto_pagina'), m.get('pantallas_bajando'), si(m.get('pagina_completa_capturada'))))
        a('Imágenes: %s en total · rotas: %d · borrosas (menos resolución que su tamaño en pantalla): %d · vídeos: %s' % (
            ac.get('imagenes_total'), len(ac.get('imagenes_rotas') or []), len(ac.get('imagenes_borrosas') or []), ac.get('videos')))
        for x in (ac.get('imagenes_rotas') or [])[:5]:
            a('  ROTA: %s' % x['src'][:150])
        for x in (ac.get('imagenes_borrosas') or [])[:5]:
            a('  BORROSA: %s (archivo de %spx de ancho mostrado a %dpx en una pantalla x2)' % (x['src'][:110], x.get('px_reales'), x['w']))
        tm = m.get('temporizador') or {}
        a('Temporizador: %s · texto: %s · %s' % (pp.get('timer') or ac.get('timer') or 'no detectado', pp.get('texto_timer') or ac.get('texto_timer'), tm.get('diagnostico') or ''))
        if m.get('contadores'):
            a('Contadores de urgencia/prueba social: %s · cambian al recargar: %s' % (m['contadores']['antes'] or m['contadores']['despues_de_recargar'], si(m['contadores']['cambian_al_recargar'])))
        a('Entrega estimada junto al botón: %s · pop-up de email con descuento: %s' % (ac.get('entrega_estimada') or pp.get('entrega_estimada') or 'no', ac.get('popup_email') or 'no visto'))
        r = ac.get('resenas', {})
        a('Reseñas: nota=%s · número=%s · "verified"=%s' % (r.get('nota'), r.get('numero'), si(r.get('verificado'))))
        c = ac.get('confianza', {})
        a('Confianza: garantía=%s · envío gratis=%s · plazos=%s · FAQ=%s · email=%s · seguimiento=%s · "secure checkout"=%s' % (
            c.get('garantia'), c.get('envio_gratis'), c.get('plazos'), c.get('faq'), c.get('contacto_email'), si(c.get('seguimiento')), si(c.get('pagos_seguros'))))
        o = ac.get('oferta', {})
        a('Oferta: packs=%s · más popular/mejor valor=%s · regalo=%s · mystery box=%s · garantía extra=%s · protección de envío=%s · ahorro=%s' % (
            o.get('packs'), si(o.get('mas_popular')), o.get('regalo'), si(o.get('mystery')), o.get('garantia_extra'), o.get('proteccion_envio'), o.get('ahorro')))
        pol = ac.get('politicas', {})
        a('Enlaces a políticas: %s' % ', '.join('%s=%s' % (k, 'sí' if v else 'NO') for k, v in pol.items()))
        pv = ac.get('pagos_visibles', {})
        a('Logos/menciones de pago en la página: %s' % (', '.join(k for k, v in pv.items() if v) or 'ninguno'))
        a('Selector de moneda: %s · selector de idioma: %s · logo en la cabecera: %s · fuentes: %s' % (
            si(ac.get('selectores', {}).get('moneda')), si(ac.get('selectores', {}).get('idioma')), si(ac.get('logo')), ', '.join(ac.get('fuentes') or [])))
        mt = m.get('metricas', {})
        a('Velocidad (conexión rápida, SIN simular 4G; en un móvil real será más lento): TTFB %s ms · FCP %s ms · LCP %s ms (%s) · carga %s ms · CLS %s' % (
            mt.get('ttfb'), mt.get('fcp'), mt.get('lcp'), mt.get('lcp_elemento'), mt.get('carga'), mt.get('cls')))
        a('Peso: %s KB en %s peticiones · por tipo: %s' % (mt.get('kb_transferidos'), mt.get('peticiones'), mt.get('kb_por_tipo')))
        a('Dominios de terceros: %d (%s)' % (len(mt.get('dominios_terceros') or []), ', '.join((mt.get('dominios_terceros') or [])[:15])))
        if m.get('peticiones_fallidas'):
            a('Peticiones que FALLAN: %s' % '; '.join('%s %s' % (x.get('status') or x.get('fallo'), x['url'][:90]) for x in m['peticiones_fallidas'][:8]))
        if m.get('errores_consola'):
            a('Errores de JavaScript/consola: %s' % ' | '.join(m['errores_consola'][:6]))
        ca = m.get('carrito')
        if ca:
            a('')
            a('== CARRITO (se pulsó "%s")' % ((ca.get('pulsado') or {}).get('texto') or (ca.get('pulsado') or {}).get('motivo')))
            a('Se abrió el carrito: %s · URL: %.100s · Shipping Protection: %s · temporizador del carrito: %s · regalo: %s · descuento/ahorro: %s · botón de checkout: %s' % (
                si(ca.get('abierto')), ca.get('url'), si(ca.get('proteccion')), si(ca.get('temporizador')), si(ca.get('regalo')), si(ca.get('descuento')), si(ca.get('boton_checkout'))))
            if ca.get('proteccion_marcada_de_serie') is not None:
                a('Shipping Protection marcada de serie al abrir el carrito: %s' % si(ca.get('proteccion_marcada_de_serie')))
            cj = ca.get('cart_js') or {}
            if any(re.search(r'protection|insurance|route|navidium|seel', (x.get('t') or ''), re.I) for x in (cj.get('items') or [])):
                a('⚠ La protección de envío ENTRA SOLA en el carrito (cart.js) sin que el cliente la marque')
            if ca.get('cart_js'):
                a('cart.js: %s' % json.dumps(ca['cart_js'], ensure_ascii=False)[:600])
            a('Texto del carrito: %s' % (ca.get('texto') or '')[:900].replace('\n', ' / '))
        co = m.get('checkout')
        if co:
            a('')
            a('== CHECKOUT (solo mirado, sin escribir nada)')
            a('URL: %.100s · botones exprés vistos: %s (Apple Pay solo sale en Safari: aquí no se ve aunque esté)' % (co.get('url'), co.get('exprés')))
            a('Texto: %s' % (co.get('texto') or '')[:1500].replace('\n', ' / '))
        a('')
    if inf.get('movil'):
        ruta_vista = urllib.parse.urlparse(inf['http'].get('url_final') or inf['url']).path or '/'
        bloque_movil(inf['movil'], '== MÓVIL 390x844 · %s (lo que ve quien llega desde Instagram/TikTok)' % ('PORTADA' if ruta_vista in ('', '/') else 'PÁGINA ' + ruta_vista))
    if inf.get('movil_producto'):
        bloque_movil(inf['movil_producto'], '== MÓVIL 390x844 · PÁGINA DEL PRODUCTO %s (la portada no tenía botón de compra)' % inf['movil_producto'].get('url', ''))
    e = inf.get('escritorio')
    if e:
        ae = e.get('analisis', {})
        a('== ESCRITORIO 1440x900: desborde=%s · botón de compra=%s · precios arriba=%s' % (
            si(ae.get('desborde_horizontal')), '; '.join('"%s"@%d' % (x['texto'], x['top']) for x in (ae.get('atc') or [])[:3]) or 'NO',
            ', '.join(x['precio'] for x in (ae.get('precios') or []) if x['top'] < 900)[:120]))
        a('')
    im = inf.get('imagenes')
    if im:
        a('== IMÁGENES DE LA GALERÍA DESCARGADAS (míralas UNA A UNA en grande)%s' % ('' if inf.get('pillow') else ' — sin Pillow: las franjas se buscan a ojo'))
        for x in im:
            a('  %s · %s KB · %s%s%s' % (x.get('para_mirar') or x.get('archivo') or x.get('url'), x.get('kb'), x.get('px', ''),
                                         ('  ⚠ FRANJAS %s' % x['franjas']) if x.get('franjas') else '', ('  error %s' % x['error']) if x.get('error') else ''))
        a('')
    a('== CAPTURAS (míralas todas, en orden)')
    for c in inf.get('capturas', []):
        a('  ' + c)
    if ERRORES:
        a('')
        a('== LO QUE NO SE PUDO COMPROBAR')
        for x in ERRORES:
            a('  ' + x)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


# ----------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description='Captura y mide una tienda para auditarla (solo mira; nunca compra).')
    ap.add_argument('url')
    ap.add_argument('--out', help='carpeta de salida (por defecto ./auditoria-<dominio>-<fecha>)')
    ap.add_argument('--pantallas', type=int, default=18, help='máximo de capturas bajando por la página en el móvil (18)')
    ap.add_argument('--checkout', action='store_true', help='abrir también el checkout (sin escribir nada) para ver métodos de pago y total')
    ap.add_argument('--sin-carrito', action='store_true', help='no pulsar «Add to cart»')
    ap.add_argument('--sin-escritorio', action='store_true')
    ap.add_argument('--solo-html', action='store_true', help='sin Chrome: solo el análisis del HTML')
    ap.add_argument('--chrome', help='ruta del ejecutable de Chrome/Chromium/Edge')
    a = ap.parse_args()

    url = a.url.strip()
    if not re.match(r'^https?://', url, re.I):
        url = 'https://' + url
    host = urllib.parse.urlparse(url).hostname or ''
    hoy = _dt.datetime.now().strftime('%Y-%m-%d')
    carpeta = os.path.abspath(a.out or os.path.join(os.getcwd(), 'auditoria-%s-%s' % (host.replace('www.', ''), hoy)))
    os.makedirs(os.path.join(carpeta, 'capturas'), exist_ok=True)
    aviso('Carpeta: ' + carpeta)

    inf = {'url': url, 'fecha': _dt.datetime.now().strftime('%Y-%m-%d %H:%M'), 'capturas': []}
    aviso('Bajando la página…')
    r = http(url)
    html_txt = r['body'].decode('utf-8', 'ignore')
    final = r.get('url') or url
    host_final = urllib.parse.urlparse(final).hostname or host
    base = '%s://%s' % (urllib.parse.urlparse(final).scheme or 'https', host_final)
    inf['http'] = {'status': r['status'], 'url_final': final, 'segundos': r['t'], 'kb_html': len(r['body']) // 1024,
                   'cabeceras': {k: v for k, v in r['headers'].items() if k in ('server', 'x-whop-app', 'x-shopid', 'x-powered-by', 'powered-by',
                                                                                 'content-encoding', 'cache-control', 'strict-transport-security', 'x-shopify-stage')},
                   'error': r.get('error')}
    with open(os.path.join(carpeta, 'pagina.html'), 'w', encoding='utf-8') as f:
        f.write(html_txt)
    if r['status'] == 0 or not html_txt:
        aviso('No se pudo bajar la página: %s' % r.get('error'))
    if '/password' in final or re.search(r'enter store using password|store is (currently )?password protected', html_txt[:30000], re.I):
        inf['cerrada_con_contrasena'] = True
        aviso('La tienda está cerrada con contraseña')
    if r['status'] >= 400 or r['status'] == 0 or re.search(r'is empty for now|Nothing here yet \| Whop|This store is unavailable|Only one step left', html_txt[:20000], re.I):
        inf['no_publicada'] = 'HTTP %s%s' % (r['status'], ' · ' + (re.search(r'<title[^>]*>(.*?)</title>', html_txt, re.I | re.S).group(1).strip()[:80]) if re.search(r'<title[^>]*>(.*?)</title>', html_txt, re.I | re.S) else '')
        aviso('La tienda NO responde bien: %s' % inf['no_publicada'])

    plat = detectar_plataforma(html_txt, r['headers'], host_final)
    inf['plataforma'] = plat
    texto = texto_visible(html_txt)
    señales = [n for n, p in SENALES_PLANTILLA if re.search(p, html_txt, re.I | re.S)]
    inf['plantilla_outlier'] = {'senales': señales, 'puntos': len(señales), 'total': len(SENALES_PLANTILLA),
                                'veredicto': 'SÍ, muy probable' if len(señales) >= 7 else 'quizá (parcial)' if len(señales) >= 4 else 'no'}
    # SEO
    def meta(nombre, attr='name'):
        m = re.search(r'<meta[^>]+%s=["\']%s["\'][^>]*content=["\']([^"\']*)' % (attr, re.escape(nombre)), html_txt, re.I) or \
            re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*%s=["\']%s["\']' % (attr, re.escape(nombre)), html_txt, re.I)
        return _html.unescape(m.group(1)).strip() if m else None
    t = re.search(r'<title[^>]*>(.*?)</title>', html_txt, re.I | re.S)
    inf['seo'] = {'title': re.sub(r'\s+', ' ', _html.unescape(t.group(1))).strip() if t else None, 'description': meta('description'),
                  'og_title': meta('og:title', 'property'), 'og_image': meta('og:image', 'property'), 'og_description': meta('og:description', 'property'),
                  'favicon': bool(re.search(r'<link[^>]+rel=["\'][^"\']*icon', html_txt, re.I)),
                  'lang': (re.search(r'<html[^>]+lang=["\']([^"\']+)', html_txt, re.I) or [None, None])[1],
                  'hreflang': sorted(set(x.split('-')[0] for x in re.findall(r'hreflang=["\']([^"\']+)', html_txt, re.I)))[:15],
                  'canonical': (re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', html_txt, re.I) or [None, None])[1]}
    jsonld = []
    for bloque in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html_txt, re.I | re.S)[:6]:
        try:
            jsonld.append(json.loads(bloque.strip()))
        except Exception:
            pass
    inf['jsonld_tipos'] = [j.get('@type') for j in jsonld if isinstance(j, dict)]
    inf['jsonld_valoracion'] = next((j.get('aggregateRating') for j in jsonld if isinstance(j, dict) and j.get('aggregateRating')), None)
    inf['apps'] = detectar_lista(html_txt, APPS)
    inf['pixeles'] = {'html': detectar_lista(html_txt, PIXELES_HTML), 'red': []}
    # dominio
    sub = plat.get('subdominio_de')
    dominio = {'host': host_final, 'propio': not sub, 'subdominio_de': sub}
    if not sub:
        raiz = host_final[4:] if host_final.startswith('www.') else host_final
        rr = http('http://' + raiz, seguir=False, timeout=12)
        loc = rr['headers'].get('location', '')
        dominio['http_a_https'] = 'sí (%s)' % rr['status'] if rr['status'] in (301, 302, 307, 308) and loc.startswith('https') else ('no (%s %s)' % (rr['status'], loc[:60]))
        otro = ('www.' + raiz) if not host_final.startswith('www.') else raiz
        rw = http('https://' + otro, seguir=False, timeout=12)
        lw = rw['headers'].get('location', '')
        dominio['www'] = ('%s redirige a %s' % (otro, lw[:60])) if rw['status'] in (301, 302, 307, 308) else ('%s responde %s%s' % (otro, rw['status'], ' (sin redirigir: contenido duplicado)' if rw['status'] == 200 else ''))
    inf['dominio'] = dominio
    rap = http(base + '/.well-known/apple-developer-merchantid-domain-association', timeout=12)
    inf['apple_pay_dominio'] = {'status': rap['status'], 'bytes': len(rap['body'])}
    if plat['nombre'] == 'Shopify':
        aviso('Leyendo los datos públicos de Shopify…')
        try:
            inf['shopify'] = datos_shopify(base, final, html_txt)
        except Exception as e:
            error('datos de Shopify', e)
    if plat['nombre'] == 'Whop' or inf['plantilla_outlier']['puntos'] >= 4:
        try:
            inf['whop_plantilla'] = leer_config_plantilla_whop(base, html_txt)
            pags = {}
            for slug in ('refund-policy', 'shipping-policy', 'privacy-policy', 'terms-of-service', 'contact', 'legal-notice'):
                rp = http(base + '/pages/' + slug, timeout=12)
                pags[slug] = rp['status']
            if any(v == 200 for v in pags.values()):
                inf['paginas_plantilla'] = pags
        except Exception as e:
            error('config de la plantilla', e)

    # Navegador
    chrome = None if (a.solo_html or r['status'] == 0) else buscar_chrome(a.chrome)
    if r['status'] == 0:
        error('Tienda', 'no responde (%s): sin capturas. Revisa la dirección o si la tienda está publicada' % (r.get('error') or 'sin respuesta'))
    elif not a.solo_html and not chrome:
        error('Chrome', 'no encuentro Google Chrome/Chromium/Edge: sin capturas (instala Chrome o pasa --chrome RUTA)')
    if chrome:
        aviso('Abriendo Chrome sin ventana (%s)…' % os.path.basename(chrome))
        ch = None
        try:
            ch = Chrome(chrome)
            for dom in ('Page', 'Network', 'Runtime', 'Log'):
                ch.cmd(dom + '.enable')
            ch.cmd('Page.addScriptToEvaluateOnNewDocument', {'source': JS_OBSERVADORES})
            aviso('Móvil: primera pantalla, bajando, carrito…')
            try:
                inf['movil'] = pasada_movil(ch, final, carpeta, a.pantallas, not a.sin_carrito, a.checkout, plat['nombre'] == 'Shopify')
                inf['capturas'] += inf['movil']['capturas']
                atc_home = ((inf['movil'].get('primera_pantalla') or {}).get('atc') or []) + ((inf['movil'].get('analisis_completo') or {}).get('atc') or [])
                if not atc_home:
                    prod = None
                    hp = ((inf.get('shopify') or {}).get('producto_principal') or {}).get('handle')
                    if hp:
                        prod = base + '/products/' + hp
                    else:
                        mm = re.search(r'href=["\'](/(?:products?|p|shop)/[^"\'#?]+)', html_txt)
                        if mm:
                            prod = base + mm.group(1)
                    if prod and prod.rstrip('/') != final.rstrip('/'):
                        aviso('La portada no tiene botón de compra: miro también la página del producto…')
                        try:
                            ch.red = {}
                            mp = pasada_movil(ch, prod, carpeta, a.pantallas, not a.sin_carrito, a.checkout, plat['nombre'] == 'Shopify', prefijo='producto')
                            mp['url'] = prod
                            inf['capturas'] += mp['capturas']
                            inf['movil']['urls_red'] = inf['movil'].get('urls_red', []) + mp.pop('urls_red', [])
                            inf['movil_producto'] = mp
                        except Exception as e:
                            error('página del producto', e)
                urls_red = inf['movil'].pop('urls_red', [])
                inf['pixeles']['red'] = detectar_lista('\n'.join(urls_red), PIXELES_RED)
                inf['apps'] = sorted(set(inf['apps']) | set(detectar_lista('\n'.join(urls_red), APPS)))
            except Exception as e:
                error('pasada móvil', e)
            if not a.sin_escritorio:
                aviso('Escritorio…')
                try:
                    inf['escritorio'] = pasada_escritorio(ch, final, carpeta)
                    inf['capturas'] += inf['escritorio']['capturas']
                except Exception as e:
                    error('pasada escritorio', e)
            urls = urls_galeria(inf, html_txt, base)
            if urls:
                aviso('Descargando %d imágenes de la galería…' % min(12, len(urls)))
                inf['imagenes'], inf['pillow'] = descargar_imagenes(urls, carpeta, ch)
        except Exception as e:
            error('Chrome', e)
        finally:
            if ch:
                ch.cerrar()

    # Imágenes de la galería (si Chrome no estaba, sin vistas previas hechas con Chrome)
    if 'imagenes' not in inf:
        urls = urls_galeria(inf, html_txt, base)
        if urls:
            aviso('Descargando %d imágenes de la galería…' % min(12, len(urls)))
            inf['imagenes'], inf['pillow'] = descargar_imagenes(urls, carpeta)

    inf['errores'] = ERRORES
    with open(os.path.join(carpeta, 'informe.json'), 'w', encoding='utf-8') as f:
        json.dump(inf, f, ensure_ascii=False, indent=1)
    escribir_resumen(inf, os.path.join(carpeta, 'resumen.txt'))
    aviso('Hecho. Lee primero: ' + os.path.join(carpeta, 'resumen.txt'))
    print(carpeta)


if __name__ == '__main__':
    main()
