#!/usr/bin/env python3
"""Precios de referencia del método (packs, tachados, extras y post-purchase) y comparación con los de una tienda.

Uso:
  python3 precios.py 39.99
  python3 precios.py 39.99 --visto "pack1=39.99/55.99, pack2=67.99/111.99, pack3=89.99/167.99, mystery=4.99, garantia=4.99, proteccion=3.99, postcompra=27.99"

- El precio es el de 1 unidad en la moneda en la que vende la tienda (normalmente USD).
- En --visto, «pack2=67.99/111.99» es precio/tachado; el tachado es opcional. Claves: pack1 pack2 pack3 mystery garantia
  proteccion postcompra (otras se ignoran).
- La fórmula es la de la plantilla de tienda (todo acaba en .99):
    tachado 1 = precio × 1,4 · pack 2 = 2 × precio × 0,85 · pack 3 = 3 × precio × 0,75 · tachado de cada pack = unidades × tachado 1
    Mystery Box ≈ precio × 0,215 (2,99-39,99) · garantía ≈ precio × 0,11 (mín. 1,99) · Shipping Protection ≈ precio × 0,09 (2,99-9,99)
    post-purchase: otra unidad a ≈ precio × 0,62, y si dice que no, la Mystery Box a su precio (20 minutos)
- No es una ley: si el dueño ha decidido otros precios, se respetan. El script solo marca lo que se sale de lo razonable
  (extras desproporcionados, packs que no ahorran, tachados incoherentes, precios que no acaban en .99).
"""
import re
import sys


def a99(n):
    return round(round(n + 0.01) - 0.01, 2)


def entre(v, lo, hi):
    return max(lo, min(hi, v))


def referencia(p):
    c1 = a99(p * 1.4)
    r = {
        'pack1': (p, c1), 'pack2': (a99(2 * p * 0.85), a99(2 * c1)), 'pack3': (a99(3 * p * 0.75), a99(3 * c1)),
        'mystery': entre(a99(p * 0.215), 2.99, 39.99), 'garantia': max(1.99, a99(p * 0.11)),
        'proteccion': entre(a99(p * 0.09), 2.99, 9.99), 'postcompra': a99(p * 0.62),
    }
    return r


def leer_visto(txt):
    out = {}
    for parte in re.split(r'[,;]\s*', txt or ''):
        if '=' not in parte:
            continue
        k, v = parte.split('=', 1)
        k = k.strip().lower()
        nums = [float(x.replace(',', '.')) for x in re.findall(r'\d+(?:[.,]\d{1,2})?', v)]
        if not nums:
            continue
        out[k] = (nums[0], nums[1] if len(nums) > 1 else None) if k.startswith('pack') else nums[0]
    return out


def pct(a, b):
    return round(100 * (1 - a / b)) if b else 0


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    p = float(sys.argv[1].replace(',', '.'))
    visto = leer_visto(sys.argv[sys.argv.index('--visto') + 1]) if '--visto' in sys.argv else {}
    r = referencia(p)
    print('REFERENCIA DEL MÉTODO para un precio de %.2f' % p)
    for i in (1, 2, 3):
        pr, ta = r['pack%d' % i]
        print('  Pack %d: %7.2f  (tachado %7.2f · SAVE %d%% · %.2f por unidad)' % (i, pr, ta, pct(pr, ta), pr / i))
    print('  Mystery Box: %.2f · Garantía ampliada: %.2f · Shipping Protection (solo en el carrito, desmarcada): %.2f · Regalo sorpresa: GRATIS' % (
        r['mystery'], r['garantia'], r['proteccion']))
    print('  Post-purchase de un clic: otra unidad a %.2f (≈ %d%% menos) → si dice que no, Mystery Box a %.2f · ventana de 20 min' % (
        r['postcompra'], pct(r['postcompra'], p), r['mystery']))
    print('  Con moneda por visitante (tasas de la plantilla): EUR ≈ %.2f · GBP ≈ %.2f por unidad' % (
        max(.99, round(p * 0.92 + .01) - .01), max(.99, round(p * 0.79 + .01) - .01)))
    if not visto:
        return
    print()
    print('COMPARACIÓN CON LO QUE SE VE EN LA TIENDA')
    avisos = []
    for k, v in visto.items():
        if k.startswith('pack'):
            pr, ta = v
            for x in (pr, ta):
                if x is not None and abs(round(x % 1, 2) - 0.99) > 0.001:
                    avisos.append('%s: %.2f no acaba en .99 (el método redondea todo a .99; prioridad baja)' % (k, x))
        elif abs(round(v % 1, 2) - 0.99) > 0.001 and v > 0:
            avisos.append('%s: %.2f no acaba en .99 (prioridad baja)' % (k, v))
    p1 = visto.get('pack1', (p, None))[0]
    for i in (2, 3):
        k = 'pack%d' % i
        if k in visto:
            pr, ta = visto[k]
            ref_pr, ref_ta = r[k]
            unidad = pr / i
            print('  %s: %.2f (referencia %.2f) · %.2f por unidad%s' % (k, pr, ref_pr, unidad, '' if ta is None else ' · tachado %.2f (ref. %.2f) · SAVE %d%%' % (ta, ref_ta, pct(pr, ta))))
            if unidad >= p1 - 0.01:
                avisos.append('%s NO ahorra por unidad (%.2f frente a %.2f del pack 1): nadie tiene motivo para coger más' % (k, unidad, p1))
            elif unidad > p1 * 0.95:
                avisos.append('%s ahorra muy poco por unidad (%.2f frente a %.2f): el salto no se nota' % (k, unidad, p1))
            if ta is not None and visto.get('pack1', (None, None))[1]:
                esperado = i * visto['pack1'][1]
                if abs(ta - esperado) > 1.5:
                    avisos.append('%s: el tachado (%.2f) no es %d × el tachado del pack 1 (%.2f): el ahorro mostrado no cuadra' % (k, ta, i, esperado))
    if 'pack1' in visto:
        pr, ta = visto['pack1']
        print('  pack1: %.2f%s' % (pr, '' if ta is None else ' · tachado %.2f · SAVE %d%%' % (ta, pct(pr, ta))))
        if ta is not None and ta / pr > 2.2:
            avisos.append('pack1: el tachado es más del doble del precio (%.2f → %.2f): parece inventado y resta credibilidad' % (ta, pr))
    for k, lo, hi, nombre in (('mystery', 0.12, 0.35, 'Mystery Box'), ('garantia', 0.05, 0.2, 'Garantía ampliada'), ('proteccion', 0.04, 0.15, 'Shipping Protection')):
        if k in visto:
            v = visto[k]
            ratio = v / p1 if p1 else 0
            print('  %s: %.2f (referencia %.2f · %d%% del precio)' % (nombre, v, r[k], round(100 * ratio)))
            if ratio > 0.5:
                avisos.append('%s a %.2f es más de la MITAD del producto (%.2f): queda absurdo y frena la compra. Ponla en ≈ %.2f' % (nombre, v, p1, r[k]))
            elif ratio > hi:
                avisos.append('%s a %.2f está cara para un producto de %.2f (%d%%). Referencia ≈ %.2f' % (nombre, v, p1, round(100 * ratio), r[k]))
            elif ratio < lo and k != 'proteccion':
                avisos.append('%s a %.2f está muy barata para un producto de %.2f: deja dinero en la mesa. Referencia ≈ %.2f' % (nombre, v, p1, r[k]))
    if 'proteccion' in visto and not (2.49 <= visto['proteccion'] <= 9.99):
        avisos.append('Shipping Protection fuera de lo normal (2,99-9,99): %.2f' % visto['proteccion'])
    if 'postcompra' in visto:
        v = visto['postcompra']
        print('  Post-purchase: %.2f (referencia %.2f · %d%% de descuento sobre %.2f)' % (v, r['postcompra'], pct(v, p1), p1))
        if v >= p1:
            avisos.append('La oferta de después de pagar (%.2f) no tiene descuento sobre el precio (%.2f): no hay motivo para aceptarla' % (v, p1))
    print()
    if avisos:
        print('AVISOS')
        for x in avisos:
            print('  - ' + x)
    else:
        print('Sin avisos: los precios encajan con el método (o son una decisión razonable del dueño).')


if __name__ == '__main__':
    main()
