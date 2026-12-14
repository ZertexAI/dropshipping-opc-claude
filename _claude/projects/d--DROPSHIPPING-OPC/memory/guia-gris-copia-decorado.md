---
name: guia-gris-copia-decorado
description: "Con la guía gris poco desenfocada (gblur 3), Wan 3.0 References copia el decorado de la referencia (cuadros, repisas, árbol, objetos de arriba) aunque el prompt lo prohíba"
metadata:
  type: feedback
---

**VIGENTE desde 09-12-2026 (skill workflow-videos-ia nueva de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** la guía de vídeo ya no es el método por defecto (B-roll = Wan 3.0 Prime sin frames ni vídeo). Esto vale solo cuando se use el reel como video_references para copiar un movimiento.

05-12-2026, vídeo 4 DoxieBun (DgQhLVtIlb9), job b02eb812. Él pidió el vídeo entero en una sola generación, con todas las referencias y la guía gris.

Resultado:
- Cortes, movimientos, perro y producto salieron perfectos.
- El fondo de los planos de salón salió de la referencia: cuadro de bandera con marco, repisa de postales, contraventanas y árbol verde. Además apareció la mancha del delogo junto a las postales.
- En el unboxing salieron arriba el cojín, las velas y la manta de la referencia.
- Solo respetó lo que el prompt describía con detalle (sofá verde, manta de cuadros, suelo, bolsa roja, mangas).

**Why:** con gblur sigma 3, la guía conserva formas reconocibles y Wan las calca, aunque estén en gris.

**How to apply:**
- Si la guía es la referencia entera, rellenar de gris liso las zonas de decorado: pared y objetos de arriba. Subir el blur (sigma ≥ 8) y no usar delogo, que deja una mancha que se copia.
- En el prompt, describir el fondo de CADA plano con sus objetos («the wooden plank flag, NOT a framed flag»).
- Relacionado con [[no-video-ref-entera-con-producto]] y [[no-copiar-atrezo-de-la-ref]].
