"""Receptor local: pasa datos de la pestaña de Instagram al terminal sin copiarlos a mano.
Instagram no deja hacer fetch a localhost (CSP), así que la pestaña navega a
  http://127.0.0.1:<puerto>/recv/<nombre>#<datos con encodeURIComponent>
y esta página manda los datos por POST a /<nombre>, que se guardan en <carpeta>/<nombre>.json.
Después se vuelve a instagram.com.
Uso: python3 receptor.py <carpeta> [puerto=8797] &        Para pararlo: pkill -f "receptor.py"
Si el puerto está ocupado, usa otro (8798, 8799...) y cámbialo también en la URL."""
import http.server, os, sys

D = sys.argv[1]
PUERTO = int(sys.argv[2]) if len(sys.argv) > 2 else 8797
os.makedirs(D, exist_ok=True)


class H(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()

    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0)); b = self.rfile.read(n)
        name = os.path.basename(self.path.strip('/')) or 'datos'
        with open(os.path.join(D, name + '.json'), 'wb') as f:
            f.write(b)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok %d' % n)

    def do_GET(self):
        name = os.path.basename(self.path.split('#')[0].strip('/')) or 'datos'
        html = ("<!doctype html><meta charset=utf-8><body>enviando...<script>"
                "fetch('/%s',{method:'POST',body:decodeURIComponent(location.hash.slice(1))})"
                ".then(r=>r.text()).then(t=>{document.body.textContent='RECIBIDO '+t;document.title='RECIBIDO'})"
                "</script>" % name).encode()
        self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers(); self.wfile.write(html)

    def log_message(self, *a):
        pass


print(f'Receptor en http://127.0.0.1:{PUERTO}/recv/<nombre> → {D}', flush=True)
http.server.ThreadingHTTPServer(('127.0.0.1', PUERTO), H).serve_forever()
