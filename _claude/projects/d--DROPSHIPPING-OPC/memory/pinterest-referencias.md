---
name: pinterest-referencias
description: "Buscar referencias en Pinterest con gallery-dl por búsqueda, sin Chrome ni login (probado nov 2026)"
metadata:
  node_type: memory
  type: reference
  originSessionId: e554bcd2-b98c-4735-89fc-eb5a3f128a82
  modified: 2026-11-24T10:44:45.957Z
---

**VIGENTE desde 02-12-2026 (manda la skill workflow-videos-ia de Raúl, ver [[skills-mentor-workflow]]; lo de abajo que choque es histórico):** las habitaciones y salones NO se pasan como referencia a los modelos: se describen en el prompt. Fotos reales solo de tiendas/logos, avatares y props. Guardar en research/<nicho>/ con _INDICE.md.

El usuario quiere pedir en lenguaje natural ("búscame X paisaje/tienda/lugar") y que yo traiga referencias de Pinterest.

Probado el 2026-11-24: gallery-dl 1.32.21 descarga desde la búsqueda pública **sin Chrome y sin cookies**:
`gallery-dl -D <carpeta> --range "1-20" -o videos=false "https://www.pinterest.com/search/pins/?q=<consulta>"`
Sin `-o videos=false` también baja mp4/mp3 (y avisa de que no encuentra ffmpeg).

**How to apply:** traducir su descripción a una consulta en inglés, bajar ~15-20, abrir cada imagen con Read, quedarme solo con las que encajan y borrar el resto. Guardar en `D:\DROPSHIPPING-OPC\referencias\<producto>\<paisajes|tiendas|lugares>\`. Muchos resultados son imágenes hechas con IA; avisar si importa. Caras de personas reales: solo como inspiración de estilo, no para clonar (avatares → [[carpeta-avatares]]). Chrome solo hace falta para tableros privados. Ver también [[guardarframes-herramienta]].
