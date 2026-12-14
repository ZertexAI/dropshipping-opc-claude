---
name: haulvisor-producto
description: "Producto nuevo en test (nov 2026) — parasol día/noche clip-on, nicho camioneros; tienda referencia haulvisor.shop"
metadata:
  node_type: memory
  type: project
  originSessionId: a3ddb881-da89-465c-a73a-1ac26d843105
  modified: 2026-11-24T08:04:36.705Z
---

Desde 2026-11-21 el usuario testea un parasol de doble lente con clip (amarilla para la noche, ahumada para el día; 32x12 cm; sin herramientas) enfocado al nicho de **camioneros**.
**Nombre de la marca propia del usuario: TwilightDrive** (página de producto en su Whop). HaulVisor es solo la tienda de referencia (competencia).
Tienda de referencia: https://haulvisor.shop/ (19,99 $, packs 2/3, envío gratis, garantía 30 días; sin reseñas; hay gifs de noche/sol/instalación).
El usuario me pasará conceptos y guiones generados por Museai (análisis de cuentas en Meta) para crear los vídeos uno a uno con [[formato-video-producto]].

Vídeo 1 «Ciervo»: guion, escenas y estado en `D:\DROPSHIPPING-OPC\HaulVisor\video1_ciervo\guion_escenas.md` (formato del vídeo de referencia «Truckers this one's for you»). Avatar definitivo = E1_cabina_v2_avatar.png (barba gris arreglada, gorro negro, chaqueta de lona marrón, franela roja). El usuario pidió cabina BIEN ILUMINADA (luces blancas del techo), no oscura.

Vídeo 2 «Deslumbrado» (2026-11-21): réplica del vídeo «Comment CAR» (madre en coche → camionero en camión). Los 3 clips están aprobados (ver el estado en `D:\DROPSHIPPING-OPC\HaulVisor\video2_car\guion_escenas.md`). Falta el montaje. En el modo References de Wan 3.0, los planos POV copian el volante y el techo del vídeo de referencia aunque el prompt lo prohíba.

Vídeo 2 v3 (2026-11-22): rehecho con la estructura de la referencia del gancho (`gancho_nuevo\ref_gancho.mp4`), con una microescena nueva de la bisagra y el CTA Comment "DRIVER". Salida `salidas\2026-11-22\04_haulvisor_driver.mp4`; detalle en guion_escenas.md. Lección: en microescenas de producto, primero un frame con gpt_image_2_6 (referencia + foto del producto + salpicadero de camión) y luego Wan a partir de ese frame; el fotograma de otro clip no basta.

Vídeo 3 «VISOR» (2026-11-22): réplica de «Comment VISOR for the link», casi igual que Comment CAR pero con otro final (POV de sol que ciega). La protagonista es una camionera; el avatar lo pasa el usuario. El análisis y el estado están en `D:\DROPSHIPPING-OPC\HaulVisor\video3_visor\guion_escenas.md`.

Vídeo 4 (2026-11-23): el «DRIVER» (04_haulvisor_driver.mp4) fue el que más visitas tuvo en todas las plataformas → se replica con otro avatar y algunas escenas cambiadas. Análisis y estado en `D:\DROPSHIPPING-OPC\HaulVisor\video4_replica_driver\guion_escenas.md`.

Vídeo 5 (2026-11-23): réplica de «Comment CAR for the link» 2.ª versión (12,66 s, enfermera), con el plano 1 de perfil, accidente tras un deslumbramiento fuerte y final nuevo (lateral + POV con la lente bajada). Avatar chica rubia de jersey verde. Montado el 2026-11-23: `salidas\2026-11-23\07_twilightdrive_car_accidente.mp4` (12,67 s; el bloque del medio es el del vídeo 4 v2 sin la bisagra; el drop cae en el corte al POV de día, como en la ref). Lección: para cuadrar la canción con la ref, correlacionar el audio de la ref con la canción y sacar el desfase exacto. Análisis y estado en `D:\DROPSHIPPING-OPC\HaulVisor\video5_car2\guion_escenas.md`.

Logo de perfil para redes (2026-11-22): `D:/DROPSHIPPING-OPC/HaulVisor/branding/` — v1 neón fondo negro (1024 px) y v2 azul marino (2048 px), sol+carretera + TWILIGHT/DRIVE en 2 líneas; prompts en logo_perfil_prompts.md. Los PNG de GPT Image 2.6 salieron con FONDO TRANSPARENTE (mi visor lo pinta en negro y me engañó): comprobar canal alfa y componer sobre color sólido. Finales: logo_perfil_v1_negro.png y logo_perfil_v2_azul_marino.png.

Feedback del mentor (2026-11-24): advierte que **el visor es un producto flojo** (bajo valor percibido, no convierte alto, global/mal target, ya saturado — ver criterios en [[conceptos-al-testear]]); conviene tenerlo presente al decidir cuánto esfuerzo meter. Fallos de la **web a corregir**: imágenes más realistas (se ven falsas) → 1ª foto producto con embalaje de marca de fondo, luego instalación y antes/después; **reseñas con números no redondos** (p.ej. 572, no 500) y **con foto**; botón "Añadir al carrito" con el **texto no en negro**. Ver [[twilightdrive-web-whop]].

**Why:** contexto del producto y del nicho para todos los vídeos de este test.
**How to apply:** guiones y escenas centrados en el camionero (cabina, noche, carretera, faros largos, sol bajo); generaciones las lanza el usuario ([[generaciones-las-lanza-el-usuario]]).

**30-11-2026:** por orden del usuario se mandaron a la papelera todas las carpetas de trabajo de este producto en D: (vídeos, imágenes, web). Los datos de esta memoria se conservan; los archivos ya no están en D:.
