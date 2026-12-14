"""Control de ritmo de Instagram (Dylan, 04-12-2026). Cuenta páginas y lecturas y no deja pasarse.
Uso (PR_DIR = carpeta de trabajo):
  ritmo.py estado
  ritmo.py pedir paginas N    (N de 1 a 5)  → antes de abrir páginas de instagram.com
  ritmo.py pedir reels N      (N de 1 a 60) → antes de ig_meta.py
  ritmo.py aviso "texto"      → Instagram ha avisado: queda todo parado
  ritmo.py reanudar           → SOLO cuando Dylan diga que la cuenta está bien
Sale con código 1 y «NO» si no se puede; entonces no se abre nada."""
import datetime as dt, json, os, sys, time

CICLO = 30          # segundos mínimos de página a página (medido sin avisos el 03-12: 36)
BLOQUE = 25         # páginas seguidas antes de descansar
DESCANSO = 5 * 60  # segundos de descanso entre bloques (Dylan 13-12-2026: 5 min)
BASE, SUBE, MAXIMO = 90, 15, 150   # páginas al día: +15 por cada 2 días limpios (de 60 páginas o más)
REELS = 250         # lecturas de ig_meta al día
F = os.path.join(os.environ['PR_DIR'], 'registro', 'ritmo.json')


def carga():
    try:
        return json.load(open(F, encoding='utf8'))
    except FileNotFoundError:
        return dict(dias={}, bloque=0, libre=0, ultimo=0, aviso=None, limpio_desde='2026-12-04')


def guarda(e):
    json.dump(e, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


def tope(e, hoy):
    limpios = sum(1 for d, v in e['dias'].items() if e['limpio_desde'] <= d < hoy and v.get('paginas', 0) >= 60)
    return min(MAXIMO, BASE + SUBE * (limpios // 2))


def no(t):
    print('NO:', t); sys.exit(1)


def main(a, ahora=None):
    ahora = ahora or time.time(); hoy = dt.datetime.fromtimestamp(ahora).strftime('%Y-%m-%d')
    e = carga(); d = e['dias'].setdefault(hoy, dict(paginas=0, reels=0)); T = tope(e, hoy)
    cmd = a[0] if a else 'estado'
    if cmd == 'aviso':
        e['aviso'] = dict(cuando=hoy, texto=' '.join(a[1:])); guarda(e); print('PARADO. Avisa a Dylan y no abras Instagram.'); return
    if cmd == 'reanudar':
        e['aviso'] = None; e['limpio_desde'] = (dt.date.fromisoformat(hoy) + dt.timedelta(days=1)).isoformat(); guarda(e); print('Reanudado; el tope vuelve a', BASE); return
    if cmd == 'estado':
        print(f"hoy {d['paginas']}/{T} páginas · {d['reels']}/{REELS} lecturas · bloque {e['bloque']}/{BLOQUE}"
              + (f" · descanso {int(e['libre']-ahora)} s" if e['libre'] > ahora else '') + (f" · PARADO: {e['aviso']['texto']}" if e['aviso'] else '')); return
    if cmd != 'pedir' or len(a) < 3 or a[1] not in ('paginas', 'reels'):
        sys.exit(__doc__)
    n = int(a[2])
    if e['aviso']:
        no('Instagram avisó (' + e['aviso']['texto'] + '); lo reanuda Dylan')
    if a[1] == 'reels':
        if not 1 <= n <= 60: no('de 1 a 60 por petición')
        if d['reels'] + n > REELS: no(f"tope de {REELS} lecturas al día; van {d['reels']}")
        d['reels'] += n; guarda(e); print('OK', f"{d['reels']}/{REELS}"); return
    if not 1 <= n <= 5: no('de 1 a 5 páginas por petición')
    if ahora < e['libre']: no(f"espera {int(e['libre']-ahora)+1} s")
    if d['paginas'] + n > T: no(f"tope de {T} páginas hoy; van {d['paginas']}")
    if ahora - e['ultimo'] >= DESCANSO: e['bloque'] = 0
    e['bloque'] += n; d['paginas'] += n
    fin = ahora + n * CICLO; e['ultimo'] = fin; e['libre'] = fin
    if e['bloque'] >= BLOQUE: e['libre'] = fin + DESCANSO; e['bloque'] = 0
    guarda(e); print('OK', f"{d['paginas']}/{T} páginas · una por llamada, {CICLO} s o más entre páginas" + (f" · después, descanso de {DESCANSO//60} min" if e['libre'] > fin else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
