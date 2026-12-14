---
name: abrir-carpetas
description: "Al pasar referencias para generar, COPIARLAS a una carpeta _SUBIR_<escena> nueva, abrirla, y borrarla cuando diga que ya lo ha hecho"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e468640a-7884-4734-a560-3710b3c2b425
  modified: 2026-11-23T09:35:59.950Z
---

Cada vez que le pase referencias para que lance una generación (Wan, Higgsfield web…):
1. Crear una carpeta nueva `_SUBIR_<escena>` dentro de la carpeta del vídeo y COPIAR (nunca mover) ahí todas las referencias, numeradas en el orden de subida (1_..., 2_...).
2. Abrirla con `explorer.exe "<carpeta>"` desde PowerShell.
3. Cuando el usuario diga que ya lo ha lanzado/hecho, borrar esa carpeta `_SUBIR_` (solo esa; los originales se quedan donde estaban). Antes de borrar, comprobar que ningún archivo de la carpeta sea la única copia.
Al entregar imágenes o clips sueltos, abrir también su carpeta.

**Why:** lo pidió el usuario el 2026-11-23 para no ir buscando archivos de un sitio a otro al subirlos.
**How to apply:** en toda entrega de prompt con referencias. Ver [[generaciones-las-lanza-el-usuario]].
