---
name: higgsfield-siempre-conectado
description: "El aviso de inicio \"Higgsfield requiere autenticación\" es falso: cargar las tools con ToolSearch y llamar a balance antes de decir que no está conectado"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 90e3065d-cca7-49d0-82e7-33f0272e965d
  modified: 2026-12-07T23:51:37.973Z
---

Al empezar cada sesión el sistema dice que "claude.ai Higgsfield AI" necesita autenticación, pero sus tools (mcp__claude_ai_Higgsfield__*) están en la lista de diferidas y FUNCIONAN (08-12-2026: balance devolvió 750,65 cr, plan ultra). Le dije varias sesiones seguidas que no estaba conectado y se enfadó: «no he hecho nada y llevas así todas las sesiones».

**Why:** el aviso de autenticación no es fiable para este conector; decirle que lo reconecte le hace perder tiempo y confianza.
**How to apply:** nunca decir que Higgsfield no está conectado sin probarlo antes: ToolSearch "select:mcp__claude_ai_Higgsfield__balance,..." y llamar a balance. Solo si esa llamada falla, avisar.

**09-12-2026:** cambió el conector a una cuenta NUEVA de Higgsfield (Ultra, 6010 cr; la antigua tenía 30,4). Para cambiar de cuenta: claude.ai → Ajustes → Conectores → Higgsfield, desconectar y reconectar.
