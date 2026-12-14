---
name: proyecto-claude-app-movil
description: "Memoria exportada a un Proyecto de claude.ai (\"Dropshipping vídeos IA\") para trabajar desde el iPhone; regenerar el archivo cuando cambie la memoria"
metadata:
  node_type: memory
  type: project
  originSessionId: e69d8ec3-c5d6-46de-97b9-6a15748a3d18
  modified: 2026-11-26T10:20:55.661Z
---

El 2026-11-26 el usuario creó en claude.ai el proyecto «Dropshipping vídeos IA» para seguir haciendo prompts desde el iPhone. Le subió `D:\DROPSHIPPING-OPC\MEMORIA_PARA_CLAUDE_APP.md` en Archivos y puso instrucciones de proyecto. Ese archivo resume toda esta memoria, la skill AHORRO y el formato de vídeo de producto, sin lo que solo funciona en el PC. Comprobó que funciona. También subió la skill AHORRO como skill de su cuenta en claude.ai (Plugins → Subir plugin; zip en `D:\DROPSHIPPING-OPC\skills_para_claude_app\`). Si cambia la skill, rehacer el zip con Python zipfile: el Compress-Archive de PowerShell 5.1 mete `\` en las rutas y claude.ai lo rechaza («path with invalid characters»). La skill de edición no se sube (660 MB y depende del PC).

**12-12-2026:** archivo rehecho (reglas vigentes, DoxieBun, sin tiendas antiguas) + `WORKFLOW_RAUL.md` y `workflow-videos-ia.zip` en `skills_para_claude_app\`; copias en `G:\Mi unidad\CLAUDE CODE PORTATIL\PARA_CLAUDE_AI_APP`. Falta que él los suba al proyecto.

**Why:** quiere trabajar desde el móvil con las mismas reglas, y la memoria local no se sincroniza sola.
**How to apply:** cuando haya cambios importantes en la memoria (producto nuevo, reglas nuevas, estado de vídeos), ofrecer regenerar ese archivo para que lo vuelva a subir al proyecto.
