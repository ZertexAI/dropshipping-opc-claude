# Formato de vídeo de producto (orgánico, 12-13 s)

Sacado de dos referencias editadas que el usuario quiere como estándar (2026-11-18). Vale para CUALQUIER producto
(luces LED, paraguas, gadget…): cambia el producto, no el formato. Leer junto a `acabado-pro.md`.

- **R-A** — vídeo del usuario (GlintRun, CapCut): `D:\DROPSHIPPING-OPC\GlintRun\concepto1\edicion\referencia_capcut.mov`
- **R-B** — competencia "Comment “I RUN” if you want this": `D:\DROPSHIPPING-OPC\referencias\comment_I_RUN\video.mp4`

## 1. Estructura (los dos siguen la misma)
| Bloque | Duración | Qué se ve | R-A | R-B |
|---|---|---|---|---|
| 1. Gancho / problema | 3-5 s | Acción rara o el problema, ya en movimiento desde el fotograma 1 | 0-5,17 "The concept": móviles como luz, se le caen | 0-3,55 POV: le lanzan la caja a las piernas |
| 2. Contraste / producto | 1-2 s | Aparece el producto (caja, unboxing, "VS") | 5,17-7,0 escalera + caja | 3,55-4,80 unboxing en la mesa |
| 3. Pago (funciona) | 1,5-2 s | Primer plano del producto funcionando. Entra en el golpe más fuerte | 7,0 "The result": luz roja en la calle | 4,80-6,97 se enciende en los talones |
| 4. Showcase | 3-4 s | 3-4 planos de ~1 s, usuarios y sitios distintos, cada uno en un beat | 7,0-11,43 | 6,97-11,30 grupo, pies, parque, selfie |
| 5. CTA | 1,1-1,5 s | Último plano, diferente y bonito; solo aquí el CTA | 11,43-12,53 | 11,30-12,70 |

- **Planos:** el gancho puede ser un plano largo (2-3,5 s) si dentro pasa algo. A partir del pago, los planos duran 0,9-1,3 s.
- **Duración total:** 12,5-12,7 s en las dos referencias.

## 2. Música: cómo encaja (lo más importante)
- Las dos canciones van a **~123 BPM**: un beat cada 0,49 s y un medio beat cada 0,245 s.
- **Todos los cortes caen en un beat o en un medio beat** (±0,07 s). R-B: 3,55 (beat), 4,80 (medio beat), 6,97 (beat), 7,97 (beat), 8,90 (beat), 10,02 (medio beat) y 11,30 (beat).
- **Hay dos tipos de canción, y el montaje cambia según cuál sea:**
  - **Con parón + drop (R-A).** La música casi desaparece unos 0,75 s (5,25-6,0) y el drop entra en 6,08. El plano de contraste ("VS") se pone **en el parón**, la revelación del producto **en el drop** y el pago en el siguiente golpe fuerte (7,01). Así el cambio de imagen "rompe" con la música.
  - **Sin parón, con beat continuo desde el segundo 0 (R-B).** Aquí no hay drop que esperar. El ritmo lo marcan los cortes: el gancho más largo y, desde el pago, un corte por compás (~1 s = 2 beats).
- **Cómo cuadrar la canción:**
  1. `ritmo.py` sobre la canción para sacar beats, golpes fuertes y huecos de volumen (RMS por cada 0,25 s).
  2. Con parón: se elige `--musica_inicio` para que el drop caiga donde entra el producto o el pago.
  3. Luego cada corte se mueve al beat o medio beat más cercano, alargando o recortando el plano anterior. Nunca se cambia la velocidad para cuadrar.
- **El sonido de la referencia es la primera opción.** Si se usa otra canción, que tenga un tempo parecido (115-130 BPM) y un drop o golpe claro.
- **Comprobación final:** correlar el audio del MP4 final con el de la referencia. Desfase 0,00 s = bien.

## 3. Texto en pantalla
- **Un solo texto durante casi todo el vídeo.** R-B: "Every RUNNER needs this 👀" de 0 a 11,30. R-A cambia de texto con cada bloque ("The concept 🤢" → "Vs...👀" → "The result 🤝"). Los dos valen: con bloques muy marcados, un texto por bloque; si no, uno solo.
- **El texto cambia exactamente en el corte**, y si es de bloque, en el beat.
- **Fórmulas:** "Every [NICHO] needs this 👀" · "The concept [emoji]" / "Vs...👀" / "The result 🤝".
- **CTA:** solo en el último plano, en 2 líneas: `Comment “PALABRA”` / `if you want this [emoji del nicho]`. Con comillas tipográficas “ ” y la palabra en mayúsculas, que sea el nicho o la acción: RUN, I RUN…
- **Estilo:** blanca, peso medio, borde negro fino y sombra suave, emoji del tamaño de la letra. Es la letra por defecto de `montar_video.py`. Nunca gorda ni enorme: es para móvil.
- **Altura:** R-A centra el texto hacia y≈0,17 y R-B hacia y≈0,28. Las dos están dentro de la zona segura. Por defecto se usa la parte de arriba en 0,15; se baja si tapa una cara.
- **Réplicas:** los textos y emojis se copian EXACTOS mirando el fotograma a resolución completa, y se mide el tamaño de cada uno.

## 4. Checklist rápida del formato (además de R1-R20)
- ¿El gancho está en movimiento desde el fotograma 1 y se entiende sin sonido?
- ¿El producto aparece antes de los 5,5 s?
- ¿El pago, el producto funcionando, entra en el golpe más fuerte o en el drop?
- ¿Desde el pago, un corte por compás, cada uno en beat o medio beat?
- ¿Showcase con 3-4 sitios o personas distintas?
- ¿CTA solo en el último plano, de 1,1-1,5 s, en 2 líneas?
