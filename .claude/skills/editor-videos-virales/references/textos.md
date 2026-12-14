# Textos en pantalla: fórmulas, letra, posición, emojis y CTA

## 1. Fórmulas que funcionan
Sacadas de vídeos virales de producto. Se usan IGUAL o casi igual cambiando solo [NICHE] (cómo se llama la gente del
nicho: hockey moms, gymnasts, Swifties, dog lovers…), [STORE] o el comprador. **Nunca un texto descriptivo inventado**
("This product made my life 10x better" no funciona). Idioma: el del config (inglés por defecto).

| Fórmula | Encaja con |
|---|---|
| Every [NICHE] NEEDS this… | alguien usando o enseñando el producto |
| DO NOT show this to a [NICHE]… | reacción fuerte, sorpresa, regalo |
| Don't walk… RUN to [STORE] for the viral [NICHE] [product] | producto en una tienda, alguien que lo descubre |
| [NICHE] moms… you NEED to see this 😱 | demostración, el producto funcionando |
| POV: you found the perfect gift for a [NICHE] | regalo, unboxing |
| The perfect gift for a [NICHE] doesn't exi- | te lo regalan, lo abren |
| [NICHE]s, this one's for you… | el producto en su ambiente |
| Send this to a [NICHE]! | cualquiera, para que lo compartan |
| "Babe stop buying [NICHE] stuff 🙄" / Me: 😎 | proceso o producto funcionando (nunca una pareja quieta) |
| What people think we sell 🤮 / VS… / What we actually sell 😌 | algo cutre frente al producto real |

**Remate a mitad** (`--texto2`): "Jk, we make them 🤭\n(Link in bio)".
**CTA (solo en la última escena):** `Comment "[PALABRA]" if you want one 👇` / `if you NEED this 👇` / `for the link 👇`
o `Link in bio 😮‍💨`. Una palabra fija por producto (la del config).

Elegir: que el texto cuadre con lo que se ve; apuntar al COMPRADOR cuando se pueda (madres, parejas); dentro de una tanda,
un texto distinto por vídeo. Al replicar un reel viral: su frase adaptada y su posición, pero con nuestra letra.

## 2. Letra de la casa (SIEMPRE)
Inter peso 700, **blanca con borde negro grueso**, emojis de Apple a color. La generan los scripts
(`montar_video.py`, `montar_escenas.py`, `poner_textos.py`, `textos_capa.py`). Nunca la tipografía del vídeo de referencia.

## 3. Posición segura (Reels y TikTok en móviles altos)
Los móviles altos recortan ~9 % por cada lado del 9:16 y la interfaz tapa ~12 % de arriba y ~20 % de abajo.
- **Texto de arriba:** centrado, parte superior en **y=0.15** (nunca por encima de 0.12). **Ancho máx. 66 %** (máximo
  absoluto 82 %; variable de entorno `ANCHO_TEXTO`).
- **2 líneas cortas** mejor que una larga; si no cabe, **3 líneas** con la letra un 20 % más pequeña (lo hace el script).
  Tamaño base ~74-90 px.
- **"Me: 😎"**: x=0.14, y=0.44, a la izquierda. **"Link in bio 😮‍💨"**: centrado, y=0.72. **"VS…"**: centrado, y=0.16.
- Nunca tapando una cara: si la cabeza cae en la zona del texto, texto más pequeño o en 3 líneas.
- Comprobar con `fotogramas.py --zona_segura` antes de entregar.

## 4. Emojis
**Todo texto termina con 1-2 emojis: uno del nicho + uno de emoción**, al final de la última línea.
Ejemplos: "Every hockey mom NEEDS this… 😍🏒" · "Do NOT show this to a dog lover… 🐶😱" · "Me: 😎" · "Link in bio 😮‍💨".
Emociones más usadas: 😍 (lo necesita) · 😱/😳 (no se lo enseñes) · 🏃‍♀️ (corre a la tienda) · 😎 · 🙄 · 😭 💀 🔥 🤯 👀 🎁 · 🤭/😅.
Evita emojis grises, negros o muy claros sobre fondos parecidos (🐾, 🖤, ⚪ sobre blanco): se pierden.
