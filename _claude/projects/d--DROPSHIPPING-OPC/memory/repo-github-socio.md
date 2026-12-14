---
name: repo-github-socio
description: "D:\\DROPSHIPPING-OPC es un repo git (lista blanca) para compartir memoria+skills con el socio y otros PCs; GitHub privado, falta crear el remoto y hacer push (14-12)"
metadata:
  node_type: memory
  type: project
  originSessionId: 431e7d6d-7861-4522-a24b-bbee3c40f87e
  modified: 2026-12-14T15:21:42.924Z
---

14-12-2026: el usuario quiere que su socio (y él desde otro ordenador) trabaje exactamente igual. Decisión: **"cerebro" en GitHub privado, material pesado en Google Drive** ([[entrega-google-drive]]).

- `D:\DROPSHIPPING-OPC` es el propio repo (rama `main`). `.gitignore` en **lista blanca** (`/*` + `!` para lo que entra): `.claude/skills` (sin `herramientas/ffmpeg`, `herramientas/rife`, `flowframes-integrado/bin`), `_claude/settings.json`, `_claude/projects/d--DROPSHIPPING-OPC/memory/`, `_instalacion/`, `_fuentes/`, `prompts/`, `skills_para_claude_app/`, `edicion_config.md`, `MEMORIA_PARA_CLAUDE_APP.md`, `LEEME.md`. Nunca credenciales, `_claude.json`, historial ni vídeos.
- `.gitattributes` `* -text`: los .sh tienen que quedar en LF.
- `_instalacion\`: `INSTALAR.bat` (D: o subst, clona en D:, variables CLAUDE_CONFIG_DIR/HF_HOME/PIP_CACHE_DIR, descarga ffmpeg de gyan.dev y RIFE 20221029 de GitHub, crea `.venv-img` desde `requirements_venv.txt`), `ACTUALIZAR.bat` (pull) y `GUARDAR.bat` (commit + pull --rebase + push). Cada PC firma como `usuario (PC)` con un email `.local`. Nunca se usa el email real.
- Remoto: **https://github.com/ZertexAI/dropshipping-opc-claude** (PRIVATE, cuenta GitHub del usuario = ZertexAI), subido 14-12. `gh` portátil en `D:\DROPSHIPPING-OPC\_tools\gh\bin\gh.exe`, config en `_tools\gh_config` (variable de usuario `GH_CONFIG_DIR`); `gh auth setup-git` hecho, así que git push va solo. Falta que el usuario invite al socio (Settings → Collaborators).
- **Material pesado para el socio:** copiado el 14-12 a `H:\Mi unidad\ESPACIO DE TRABAJO` (Drive de la cuenta zertexai.contacto, compartida con el socio; ~3 GB), con la misma estructura que D:\DROPSHIPPING-OPC y su LEEME.txt. Sin «Para validar» de SofaRoll, sin GlintRun/LoopCradle, sin cachés. Esto **NO** cambia la regla de entrega: los vídeos finales siguen yendo a G: ([[entrega-google-drive]]). Lo de H: es solo para que el socio tenga el espacio de trabajo; actualizarlo solo si lo pide.
- Sustituye a [[paquete-portatil-drive]] para memoria y skills.

**Why:** que se sincronice en los dos sentidos con historial, sin copias que se pisen en Drive.
**How to apply:** cuando pida "sincroniza" o "guarda en GitHub", ejecutar GUARDAR (o sus pasos de git). Tras cambiar memoria o skills, recordarle hacer GUARDAR. Si hay un conflicto en MEMORY.md, unir las dos listas.
