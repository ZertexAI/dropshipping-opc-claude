---
name: twilightdrive-web-whop
description: La web twilight-drive.whop.site es un app del constructor de Whop (TanStack Start); cómo editarla y desplegarla
metadata:
  node_type: memory
  type: reference
  originSessionId: 7ec26098-bf12-4be8-be04-4136172122d4
  modified: 2026-11-22T18:21:17.321Z
---

La landing de **TwilightDrive** está en `twilight-drive.whop.site`, construida con el **constructor de webs de Whop** (NO Higgsfield). Es un app de tipo `website`.

- App id: `app_rEnLzAdz3wocs0` · negocio `biz_BtsK3a7m31eGNx` · producto `prod_6f6E8JKtDZJpz`
- Ojo: `apps_list` del negocio devuelve vacío, pero el app existe. Se obtiene con `apps_get` id `app_rEnLzAdz3wocs0` (la URL del dashboard muestra `?site=app_...`).
- Stack: React 19 + TanStack Start + Vite 8 + Cloudflare Worker. Página principal en `src/routes/index.tsx`; datos de tienda en `src/lib/store.ts`.

**Flujo para editar y desplegar por MCP de Whop (sin CLI ni token):**
1. `apps_get` → `production_web_build.source_url` = zip del código fuente. Descargar local.
2. Editar. Compilar: `npm install` + `npm rebuild esbuild lightningcss` + `npm run build`. El plugin de Whop empaqueta solo `dist/whop-build.zip` (contiene `client/`, `server/`, `manifest.json`) — ese es el artefacto a subir. sha256 del zip = checksum.
3. Subir build y fuente: `files_create` (visibility private) → `PUT` bytes a `upload_url` con `Content-Type: application/zip` → confirmar `ready` con `files_get`.
4. `app-builds_create` (platform `web`, `attachment`=build, `source_attachment`=fuente, `checksum`=sha256) → crea build `draft`, la web en vivo NO cambia.
5. `app-builds_promote` con el id del build → pasa a `pending`→`approved` + `is_production:true`. Ya está en vivo. Rollback: promocionar el build anterior.

Si Whop pide autenticación: es un MCP local, se autoriza con `/mcp` en Claude Code (no desde Plugins de claude.ai). Higgsfield con generación = conector personalizado `mcp.higgsfield.ai/mcp` (el "Higgsfield AI" de Comunidad NO genera).

Fotos de reseñas actuales (22/11/2026): 7 generadas con Higgsfield (5 de paquete + coche + camión), originales en `D:\DROPSHIPPING-OPC\HaulVisor\resenas_nuevas`. El usuario NO quiere fotos de la carpeta de referencia del producto en las reseñas.

Copia local más reciente del código (22/11/2026, build `apbu_33uRlPuWpJikU`: logo azul + línea gris header + checkout lee rating/nº reseñas de `STORE`, ya no hardcodeado): `D:\DROPSHIPPING-OPC\HaulVisor\web_whop\prod_src_v5`. La carpeta `twilight-drive` está desfasada. Ante la duda, bajar siempre el `source_url` de producción antes de editar.

**Dominio propio (22/11/2026):** `twilightdrive.com` comprado en IONOS. Dado de alta en Whop: `dom_Ejvh7Y3bC6I4DQ` (raíz, registro A → 162.159.143.118 + TXT `_whop`) y `dom_Zq1ebItzMdbxaQ` (www, CNAME → dns.whop.site + TXT `_whop.www`), ambos con website = `app_rEnLzAdz3wocs0`. Verificación caduca 24/11/2026 si no se publican los DNS. Comprobar estado con `domains_get`.

**Auditoría 22/11/2026 (solo lectura, sin cambios):** web, dominios y checkout OK (quote en USD, impuesto incluido). Pendientes que le apunté: cobros a tarjeta activos pero **retiros (payout) inactivos** → falta verificación de identidad; datos fiscales antes del 30/11; 2FA; sin píxel de Meta en el dominio; `STORE.domain` y enlace social aún en whop.site; reseñas/500 con 0 ventas; selector de moneda muestra EUR pero cobra USD; aviso legal sin titular/NIF.

El sandbox de Higgsfield rechaza las URLs firmadas de S3 (credenciales) — compilar en local. Ver [[haulvisor-producto]].

**Sistema de reseñas (ya construido en index.tsx, data-driven):** `STORE.rating` + `STORE.reviewCount` (resumen) y arrays `MINI_REVIEWS` (3, bajo el botón) y `REVIEWS` (las 3 primeras destacadas con foto + resto en rejilla). Fotos en `public/img/review-NN.webp` (+ `-400.webp` para rejilla), 4:5.

**Atajo para cambiar solo imágenes (sin compilar):** descargar `file_url` (build) y `source_url` (fuente) del build en producción, sustituir los archivos dentro de los zips con Python `zipfile` (en el build van en `client/img/`, en la fuente en `public\img\` con barras invertidas), y seguir desde el paso 3. Usado el 22-11-2026 para pasar el logo de morado #38307E a azul marino #14213D (build `apbu_zuANnzE7yps5Z`; el anterior era `apbu_QnByP4KRmxnNi`). Originales morados en `HaulVisor/branding/web_logo_azul_marino/originales/`.

**Galería nueva (22/11/2026, build en vivo `apbu_3Ujn628Pqh0oo` — gal-04 corregida: cada lente 32 cm de largo × 12 cm de alto, lentes alargadas apiladas; antes `apbu_a1ebaVZXanMCR`; el anterior era `apbu_33uRlPuWpJikU`):** `GALLERY` pasa a 6 fotos `gal-01`..`gal-06` (mockup azul marino con etiquetas, panel noche/día, comparativa con lente/sin lente, medidas, camión al atardecer, pickup de noche) y la sección "Made for the drive home" usa `drive-home.webp` (costa al anochecer). Generadas con gpt_image_2_6; originales y prompts en `D:\DROPSHIPPING-OPC\HaulVisor\web_fotos_nuevas`. Fuente subida = `web_whop/prod_src_v6.zip` (código local sigue en la carpeta `prod_src_v5`). twilight-drive.whop.site redirige a twilightdrive.com. Estilo que le gusta: infografías con fondo azul marino #14213D y píldoras de texto; NO quiere fotos de la carpeta de referencia del producto en la web.

**30-11-2026:** por orden del usuario se mandaron a la papelera todas las carpetas de trabajo de este producto en D: (vídeos, imágenes, web). Los datos de esta memoria se conservan; los archivos ya no están en D:.
