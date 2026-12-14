# DROPSHIPPING-OPC: cómo trabajar con Claude igual que en el PC principal

Este repositorio es el "cerebro" del trabajo con Claude Code:

- **Memoria** (`_claude/projects/d--DROPSHIPPING-OPC/memory/`): todas las reglas aprendidas: modelos y costes, cómo se hacen los frames y los vídeos, qué no hacer, estado de cada producto y feedback del mentor. `MEMORY.md` es el índice.
- **Skills** (`.claude/skills/`): workflow-videos-ia, editor-videos-virales, skill-ahorro, flowframes-integrado, auditoria-tienda y product-research.
- **Ajustes** (`_claude/settings.json`), `edicion_config.md`, fuentes (`_fuentes/`), prompts y archivos para la app del móvil.

**No está aquí** (a propósito):
- Vídeos, referencias, avatares y música. Eso está en el Drive de ZertexAI (`ESPACIO DE TRABAJO`).
- Sesiones y contraseñas. Cada uno entra con su propia cuenta.
- Historial de chats.

## Instalar en un ordenador nuevo (una vez)

1. Instala **Git** (git-scm.com) y **VS Code** con la extensión **Claude Code**.
2. Acepta la invitación al repositorio privado que te llega por email de GitHub.
3. Abre PowerShell y ejecuta (si no tienes disco D:, el instalador crea uno virtual):
   ```
   git clone https://github.com/ZertexAI/dropshipping-opc-claude.git "$env:USERPROFILE\Desktop\dropshipping-opc-claude"
   ```
   Si pide iniciar sesión en GitHub, se abre el navegador: entra con tu cuenta.
4. Entra en la carpeta `_instalacion` del clon y haz doble clic en **INSTALAR.bat**. Hace lo siguiente:
   - deja todo en `D:\DROPSHIPPING-OPC` (la memoria depende de esa ruta exacta);
   - pone Claude y sus cachés en D:;
   - descarga ffmpeg y RIFE;
   - crea el entorno de Python.
   Después puedes borrar la copia del Escritorio.
5. Cierra VS Code del todo, vuelve a abrirlo, abre la carpeta `D:\DROPSHIPPING-OPC` e inicia sesión en Claude.
6. **Material pesado** (vídeos, referencias, avatares, música, research de las tiendas): está en el Drive de ZertexAI, en `Mi unidad\ESPACIO DE TRABAJO`. Copia todo su contenido dentro de `D:\DROPSHIPPING-OPC` (acepta combinar carpetas).
7. En claude.ai, ve a **Ajustes > Conectores** y conecta **Higgsfield**, **Google Drive** y **Shopify** con tu cuenta. Para gastar los mismos créditos de Higgsfield, pide que te añadan al workspace.

## Día a día

En `D:\DROPSHIPPING-OPC\_instalacion\`:

| Cuándo | Qué | Qué hace |
|---|---|---|
| Al empezar | **ACTUALIZAR.bat** | Trae las reglas y skills nuevas del otro |
| Al terminar | **GUARDAR.bat** | Sube tus memorias y cambios nuevos, y trae los del otro |

También se lo puedes pedir a Claude: "sincroniza con GitHub".

Si sale un aviso de **choque**, es que los dos habéis tocado el mismo archivo. No se pierde nada: dile a Claude "arregla el conflicto de git y sincroniza".

## Reglas

- **Nada de vídeos ni material pesado aquí.** Va a Drive. El `.gitignore` ya lo bloquea.
- **Nunca subas** `.credentials.json`, `_claude.json` ni contraseñas o claves. El `.gitignore` ya los deja fuera.
- Si cambias una regla de trabajo, díselo a Claude para que actualice la memoria. Luego haz GUARDAR.
