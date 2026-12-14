---
name: skills-mentor-workflow
description: Skills del mentor — workflow-videos-ia (versión del 09-12-2026, instalada 10-12 con el paso 9b de metadatos) y flowframes-integrado; decisiones del usuario y regla: manda la skill
metadata:
  node_type: memory
  type: project
  originSessionId: 62d81b41-8156-4c9e-98cf-b820df8cce02
---

**workflow-videos-ia, versión del 09-12-2026 (instalada el 10-12, sustituye a la del 02-12):** el usuario la trajo de Descargas y pidió instalarla. Se instaló literal + se le volvió a añadir el paso **9b. Borrar metadatos** (nuestro, ver [[borrar-metadatos-video]]), que la versión de Raúl no trae. Novedades: Nano Banana 3 para todas las imágenes (0,75 cr); gancho con Wan 3.0 Prime solo con start_image (13,75 cr/5 s); resto del vídeo de una con Wan 3.0 Prime ~15 s sin frames, solo fotos del producto (41,25 cr); Wan One solo para copiar movimientos; MAGI-2 como alternativa a 1080p; Kling 4.0 fuera; Topaz solo desde la web (2k, Proteus). Precios comprobados con estimate el 09-12. Si se vuelve a actualizar la skill, recordar reañadir el 9b. La skill sigue diciendo «Vídeos listos en el escritorio»: vale la entrega de abajo (D: + Drive).

**Historial:** el 02-12-2026 el usuario trajo la versión actualizada de su mentor y pidió sustituir y borrar del todo la anterior. Instalada LITERAL en `D:\DROPSHIPPING-OPC\.claude\skills\workflow-videos-ia\SKILL.md` (sin references ni copia vieja). Es la base.

**flowframes-integrado:** 60 fps con RIFE v4.6, detecta cortes, prioridad baja, crf 14. Python `.venv-img`, ffmpeg de la skill de edición en el PATH, RIFE por junction. Nunca ejecutar instalar_rife.py (descarga a C:). Sustituye a `pulir_60fps.py`.

**Decisiones del usuario (26-11, siguen valiendo):** Wan 3.0 a 720p + Topaz (desde 04-12 a 2048 px, ver [[topaz-a-2048]]) solo lo aprobado diciendo el coste antes; montaje en bruto con su sonido (edita él) salvo que pida edición; flowframes al final.
**Entrega:** `D:\DROPSHIPPING-OPC\Vídeos listos` (el escritorio está en C:, no usarlo) + SIEMPRE su carpeta del Drive de ZertexAI `H:\Mi unidad\<Tienda>\Vídeos` (desde 14-12), copia comprobada con hash. Ver [[entrega-google-drive]].

**DECIDIDO 02-12-2026:** «cambiar todo a la skill nueva… ahora mismo prevalece lo que diga Raúl» (su mentor). En cualquier choque entre memoria y workflow-videos-ia, manda la SKILL. La memoria solo vale en lo que la skill no contradice.
**Why:** quiere trabajar como Raúl.
**How to apply:** seguir la skill paso a paso. Las correcciones que haga el usuario DESPUÉS del 02-12 sí mandan sobre la skill: apuntarlas en memoria con fecha.
