# Revisión del vídeo antes de entregar

Se revisa POR ESCRITO, punto por punto (sí/no), sobre la hoja de fotogramas del MP4 terminado (antes de los 60 fps).
Un solo "no" = se arregla antes de entregar. Si no se puede arreglar con los clips que hay, se le dice al usuario
claramente qué pasa, en vez de entregarlo "porque está casi".

```
python3 <SKILL>/scripts/fotogramas.py _trabajo/01_final.mp4 --salida _trabajo/hoja_01 --fps 2 --zona_segura 0.5,<mitad>,<CTA>
python3 <SKILL>/scripts/detectar_flashes.py _trabajo/01_final.mp4
python3 <SKILL>/scripts/check_arranque.py _trabajo/01_final.mp4
```
Mira la hoja y las imágenes de zona segura (las de los tres segundos que pases en `--zona_segura`).

## Checklist R1-R20
**Arranque y ritmo**
- R1. ¿Arranca ya en acción (nadie quieto más de 0,5 s al principio)? ¿`check_arranque.py` da OK?
- R2. ¿El arranque de cada clip se midió con `analizar_clip.py` y no a ojo?
- R3. ¿Sin tiempo muerto en ningún plano (manos paradas, cola quieta, persona esperando)?
- R4. ¿El momento fuerte entra en el drop y los demás cortes caen en beats (`ritmo.py`)?
- R5. ¿Ningún clip acelerado ni ralentizado para cuadrar?

**Planos**
- R6. ¿`detectar_flashes.py` da PLANOS COLADOS: 0?
- R7. ¿Cada plano tiene un encuadre distinto del anterior? ¿Ningún plano sobra o se repite?
- R8. ¿El producto se ve bien, centrado y del derecho en los planos importantes, y con la misma forma en todos?
- R9. ¿Nada raro en los tramos usados (deformaciones, manos de más, objetos que aparecen, logos o marcas de agua)?
- R10. ¿Cada plano (menos los de "pago") tiene keyframe de `keyframes.py`, alternando OUT/IN, hacia el centro y sin temblor?

**Texto**
- R11. ¿Letra de la casa (Inter blanca con borde negro)?
- R12. ¿Texto arriba en y≈0.15 (nunca <0.12) y dentro del 66 % del ancho (nunca >82 %) en la zona segura?
- R13. ¿Sin tapar ninguna cara? Si va en 3 líneas, ¿letra más pequeña?
- R14. ¿Termina con 1-2 emojis (nicho + emoción) que se ven bien sobre el fondo?
- R15. ¿El CTA entra en la última escena y no antes? ¿El texto cambia justo en el corte?

**Audio y final**
- R16. ¿Lleva canción y pega con el producto o el nicho? ¿Distinta de la del vídeo anterior de la tanda?
- R17. ¿Ningún clip trae música propia que choque? ¿Los sonidos reales se oyen por debajo?
- R18. ¿Final seco, sin fundido a negro ni de audio? ¿El primer fotograma no es negro y ya suena?
- R19. ¿Dura lo del config (13-16 s por defecto) y no más que la canción?
- R20. ¿Se leyeron `acabado-pro.md` y `errores.md` antes de montar?

En el mensaje de entrega no hace falta pegar la checklist entera: basta con "Revisión R1-R20: todo sí" o, si algo no
pudo cumplirse, cuál y por qué.
