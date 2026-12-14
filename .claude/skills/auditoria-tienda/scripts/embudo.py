#!/usr/bin/env python3
"""Diagnóstico del embudo de una tienda: dónde se pierde la gente y qué arreglar primero.

Uso (pon solo los datos que tengas; todos del MISMO periodo):
  python3 embudo.py --visitas 1200 --carritos 70 --checkouts 30 --pedidos 9 [--ingresos 412.5] [--precio 39.99]
                    [--postcompra 2] [--paises "US:55,IN:12,GB:8,BR:6"] [--dias 7]

- visitas    = visitas (o sesiones) a la tienda.
- carritos   = veces que se añadió al carrito (Shopify: «Added to cart»; Whop/panel: carritos).
- checkouts  = veces que se llegó al checkout (Shopify: «Reached checkout»).
- pedidos    = pedidos pagados (sin pruebas, sin reembolsos).
- ingresos   = lo cobrado en esos pedidos (para el ticket medio). precio = precio de 1 unidad.
- postcompra = ofertas de después de pagar aceptadas (si la tienda la tiene).
- paises     = reparto de las visitas por país en % (código:porcentaje).

Las horquillas son ORIENTATIVAS para tráfico orgánico de vídeos cortos (Reels/TikTok) a una tienda de un producto en
móvil. Sirven para saber dónde mirar primero, no son una nota. Con pocos datos, el script lo dice y no saca conclusiones.
"""
import argparse
import math

# 13 países que, según el método, ven mucho y compran poco (se restringen en Instagram)
PAISES_FLOJOS = {'IR', 'IQ', 'ID', 'EG', 'BD', 'IN', 'SA', 'AF', 'BR', 'PH', 'TR', 'NG', 'PK'}

TRAMOS = {
    # etapa: (bajo, bueno) en %
    'visita→carrito': (3.0, 8.0),
    'carrito→checkout': (35.0, 60.0),
    'checkout→pedido': (30.0, 55.0),
    'visita→checkout': (1.2, 3.5),
    'visita→pedido': (0.8, 2.0),
}

QUE_MIRAR = {
    'visita→carrito': [
        'Primera pantalla del móvil: el producto en grande, el MISMO que en el vídeo, y el botón de compra a la vista (fijo abajo vale).',
        '¿Lo que promete el vídeo se ve en la tienda? Si el vídeo enseña un efecto (humo, luz, movimiento) y la tienda no, la gente se va.',
        'Precio y oferta: packs 1/2/3 claros, ahorro real, regalo; el precio se ve en el primer gesto.',
        'Confianza: reseñas REALES (si las hay), garantía, plazos de entrega creíbles, FAQ.',
        'Velocidad: si la página tarda en enseñar la foto, en Instagram se van antes de verla.',
        'Pop-ups al entrar que tapan el producto.',
    ],
    'carrito→checkout': [
        'Sorpresas en el carrito: gastos de envío que no se habían dicho, extras metidos solos (protección de envío marcada de serie).',
        'El carrito tiene que dejar claro: pack, regalo, ahorro y total, con UN botón de pagar bien visible.',
        'Pop-ups que salen encima del carrito y tapan el botón de pagar.',
        'Precio raro al cambiar de moneda (€68,32 en vez de €67,99): huele a tienda poco cuidada.',
    ],
    'visita→checkout': [
        'Nadie llega a pagar: precio, oferta y confianza de la ficha (caso real del método: 234 visitas y 0 intentos de pago a 59,99 $; se bajó a 49,99 $).',
        'Que el botón de compra funcione de verdad en el móvil (añade, abre el carrito y lleva al checkout).',
    ],
    'checkout→pedido': [
        'Métodos de pago: Apple Pay y Google Pay activos (en el móvil mucha gente solo paga así), y PayPal si se puede.',
        'Moneda: que el cliente pague en la suya y el total sea el mismo que vio en la tienda (impuesto incluido, envío gratis de verdad).',
        'Que el checkout no pida cosas raras ni falle (teléfono con prefijo claro, países abiertos).',
        'Confianza en el checkout: logo, resumen claro, políticas enlazadas.',
        'Si hay intentos de pago fallidos en el panel (tarjeta rechazada, 3-D Secure), no es la tienda: es el procesador; mira el panel de pagos.',
    ],
}


def prob_como_mucho(k, n, p):
    """P(X <= k) con X ~ Binomial(n, p)."""
    if n <= 0:
        return 1.0
    if k >= n:
        return 1.0
    if n > 5000:  # aproximación normal
        mu, sd = n * p, math.sqrt(n * p * (1 - p)) or 1.0
        return 0.5 * (1 + math.erf((k + 0.5 - mu) / (sd * math.sqrt(2))))
    total = 0.0
    lp, lq = math.log(p), math.log(1 - p)
    for i in range(0, k + 1):
        total += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
    return min(1.0, total)


def pct(a, b):
    return 100.0 * a / b if b else None


def main():
    ap = argparse.ArgumentParser(description='Diagnóstico del embudo de una tienda')
    ap.add_argument('--visitas', type=float)
    ap.add_argument('--carritos', type=float)
    ap.add_argument('--checkouts', type=float)
    ap.add_argument('--pedidos', type=float)
    ap.add_argument('--ingresos', type=float)
    ap.add_argument('--precio', type=float)
    ap.add_argument('--postcompra', type=float)
    ap.add_argument('--paises')
    ap.add_argument('--dias', type=float)
    a = ap.parse_args()

    print('EMBUDO' + (' (%g días)' % a.dias if a.dias else ''))
    etapas = [('visita→carrito', a.visitas, a.carritos), ('carrito→checkout', a.carritos, a.checkouts),
              ('checkout→pedido', a.checkouts, a.pedidos), ('visita→checkout', a.visitas, a.checkouts), ('visita→pedido', a.visitas, a.pedidos)]
    peores = []
    for nombre, base, siguiente in etapas:
        if base is None or siguiente is None:
            continue
        if not base:
            print('  %-17s sin datos (0 en la etapa anterior)' % nombre)
            continue
        if siguiente > base:
            print('  %-17s %g → %g  ⚠ el segundo número es mayor que el primero: datos de periodos o fuentes distintos' % (nombre, base, siguiente))
            continue
        r = pct(siguiente, base)
        bajo, bueno = TRAMOS[nombre]
        medio = (bajo + bueno) / 2.0
        # ¿Qué probabilidad tendría una tienda normal (mitad de la horquilla) de sacar tan poco? Si es < 5 %, no es mala suerte.
        prob = prob_como_mucho(int(siguiente), int(base), medio / 100.0)
        if r < bajo and prob < 0.05:
            nota = 'BAJO de verdad (una tienda normal sacaría tan poco solo un %.1f%% de las veces) · normal: %g-%g%%' % (100 * prob, bajo, bueno)
            compuesta = nombre in ('visita→checkout', 'visita→pedido') and a.carritos is not None and a.checkouts is not None
            if not compuesta:  # si están las etapas sueltas, la culpable es una de ellas
                peores.append((bajo / max(r, 0.05), nombre))
        elif r < bajo:
            nota = 'bajo, pero con %g datos aún puede ser mala suerte (%.0f%% de probabilidad) · normal: %g-%g%%' % (base, 100 * prob, bajo, bueno)
        elif r >= bueno:
            nota = 'bueno'
        else:
            nota = 'normal (%g-%g%%)' % (bajo, bueno)
        print('  %-17s %6g → %-6g = %5.1f%%   %s' % (nombre, base, siguiente, r, nota))

    if a.pedidos and a.ingresos:
        ticket = a.ingresos / a.pedidos
        linea = '  Ticket medio: %.2f' % ticket
        if a.precio:
            u = ticket / a.precio
            linea += ' = %.2f × el precio de 1 unidad' % u
            if u < 1.15:
                linea += ' → casi nadie coge packs ni extras: revisa la oferta (packs con ahorro claro, extras proporcionales, regalo) y el post-purchase'
            elif u > 1.6:
                linea += ' → los packs y extras funcionan bien'
        print(linea)
    if a.postcompra is not None and a.pedidos:
        r = pct(a.postcompra, a.pedidos)
        print('  Post-purchase aceptado: %g de %g pedidos = %.0f%% (orientativo: 5-15%% es normal; 0 con más de 30 pedidos = revisa la oferta o que salga)' % (a.postcompra, a.pedidos, r))

    if a.paises:
        reparto = {}
        for parte in a.paises.split(','):
            if ':' in parte:
                k, v = parte.split(':', 1)
                try:
                    reparto[k.strip().upper()] = float(v.strip().rstrip('%'))
                except ValueError:
                    pass
        flojos = sum(v for k, v in reparto.items() if k in PAISES_FLOJOS)
        compradores = sum(v for k, v in reparto.items() if k in ('US', 'CA', 'GB', 'AU', 'DE', 'NL', 'CH', 'AT', 'IE', 'NZ', 'SE', 'NO', 'DK', 'FR', 'BE'))
        print('  Países: %.0f%% de las visitas de países que ven mucho y compran poco · %.0f%% de países que compran' % (flojos, compradores))
        if flojos >= 30:
            print('   → Gran parte del tráfico no es comprador. Antes de tocar la tienda: restringe esos países en Instagram,')
            print('     nicho más concreto y ligado a EE. UU., textos y keyword en inglés. La tienda no puede arreglar eso.')
            peores.append((5.0, 'tráfico'))

    print()
    if not peores:
        print('DIAGNÓSTICO: ninguna etapa está claramente floja con estos datos.')
        print('Si hay pocas ventas, suele ser volumen de tráfico (más vídeos que lleguen a la tienda), no la tienda.')
        return
    peores.sort(reverse=True)
    print('DIAGNÓSTICO: donde más se pierde → %s' % peores[0][1])
    for _, n in peores[:2]:
        if n in QUE_MIRAR:
            print('Qué mirar primero en «%s»:' % n)
            for x in QUE_MIRAR[n]:
                print('  - ' + x)


if __name__ == '__main__':
    main()
