#!/usr/bin/env python3
"""Capa de texto PNG 1080x1920 con la letra de la casa (Inter 700, blanco con borde negro, emojis de Apple)
en la posición que se quiera: sirve para textos sueltos tipo "Me: 😎" a la izquierda, "Link in bio 😮‍💨" abajo,
"VS…", o para copiar la maqueta de un vídeo de referencia (se copia la frase y la posición, NUNCA su tipografía).

Uso:
  python3 scripts/textos_capa.py salida.png "texto|x|y|tam|alinear" ["texto|x|y|tam|alinear" ...]
    x, y relativos (0-1) · tam en px (por defecto 90) · alinear: c (centrado en x) o l (empieza en x)
    "\\n" parte líneas.
Posiciones seguras validadas (Instagram/TikTok en móviles altos):
    texto de arriba: x=0.5 y=0.15 c (nunca y<0.12) · "Me:": x=0.14 y=0.44 l · "Link in bio": x=0.5 y=0.72 c
    ancho máximo 66 % (la letra se reduce sola si no cabe).
"""
import os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_video import fuente, _tokens, _emoji_img, W, H  # noqa: E402

SAFE_W = float(os.environ.get("ANCHO_TEXTO", "0.66"))


def capa(salida, elementos):
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    emo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    for el in elementos:
        partes = el.split("|")
        partes += [""] * (5 - len(partes))
        texto, x, y, tam, alin = partes[:5]
        x = float(x or 0.5); y = float(y or 0.15); tam = int(tam or 90); alin = alin or "c"
        if y < 0.12:
            print(f"AVISO: '{texto[:20]}…' por encima de y=0.12: la interfaz lo tapará.")
        lineas = texto.replace("\\n", "\n").split("\n")

        def ancho(linea, f, t):
            return sum(d.textlength(v, font=f) if k == "t" else int(t * 1.17) for k, v in _tokens(linea))

        f = fuente(tam)
        if len(lineas) == 1 and ancho(lineas[0], f, tam) > W * SAFE_W:
            # una línea larga: mejor 2-3 líneas equilibradas que letra diminuta
            pal = lineas[0].split(" ")
            for n in (2, 3):
                if len(pal) < n:
                    break
                import itertools
                mejor = min(([" ".join(pal[i:j]) for i, j in zip((0,) + c, c + (len(pal),))]
                             for c in itertools.combinations(range(1, len(pal)), n - 1)),
                            key=lambda ls: max(ancho(l, f, tam) for l in ls))
                lineas = mejor
                if max(ancho(l, f, tam) for l in lineas) <= W * SAFE_W:
                    break
        while tam > 44 and max(ancho(l, f, tam) for l in lineas) > W * SAFE_W:  # nunca pegado a los bordes
            tam -= 4
            f = fuente(tam)
        esz, gap, lh = int(tam * 1.05), int(tam * 0.12), int(tam * 1.12)
        yy = int(H * y)
        for linea in lineas:
            toks = _tokens(linea)
            anchos = [d.textlength(v, font=f) if k == "t" else esz + gap for k, v in toks]
            xx = W * x - sum(anchos) / 2 if alin == "c" else W * x
            for (k, v), a in zip(toks, anchos):
                if k == "t":
                    d.text((xx, yy), v, font=f, fill="white", stroke_width=max(1, round(tam * float(os.environ.get("BORDE_CAPA", "0.045")))), stroke_fill="black")
                else:
                    ei = _emoji_img(v, esz)
                    if ei is not None:
                        emo.alpha_composite(ei, (int(xx + gap / 2), int(yy + tam * 0.02)))
                xx += a
            yy += lh
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(txt)
    out.alpha_composite(emo)
    out.save(salida)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    capa(sys.argv[1], sys.argv[2:])
    print("OK", sys.argv[1])
