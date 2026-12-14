# Editor de vídeos virales (skill gratis para Claude Code)

Le pasas tus clips y una canción, y Claude te monta el vídeo entero, listo para subir a Reels, TikTok o Shorts:

- corta los clips sin tiempo muerto;
- pone los cortes al ritmo de la música, con el momento fuerte en el drop;
- añade un zoom suave en cada plano, como los keyframes de CapCut;
- pone el texto con letra blanca y borde negro, con emojis de Apple, donde Instagram y TikTok no lo tapan;
- añade tu CTA al final ("Comment 'WORD' if you want one 👇");
- lo pasa a 60 fps con un toque de color y nitidez;
- y lo revisa con una checklist antes de dártelo.

No hace falta saber editar ni programar: se lo pides hablando.

---

## Lo que necesitas
- **Un ordenador** (Mac, Windows o Linux).
- **Claude Code**, la versión de Claude que trabaja en tu ordenador. Necesitas una cuenta de Claude de pago (Pro o Max).
  Instálalo desde **claude.com/claude-code** (hay app de escritorio y versión para la terminal).

Nada más. ffmpeg, Python y el resto los instala Claude por ti la primera vez, pidiéndote permiso.

## Instalación (2 minutos)
1. **Descomprime** el archivo `.zip` que has descargado. Te queda una carpeta llamada `editor-videos-virales`.
2. **Crea una carpeta para tus vídeos**, por ejemplo `Mis vídeos` en el Escritorio.
3. **Abre Claude Code en esa carpeta.**
4. **Pega este mensaje** (cambiando la ruta por donde esté tu carpeta descomprimida; puedes arrastrar la carpeta a
   Claude para que se escriba sola):

   > Instala la skill que está en la carpeta `/ruta/a/editor-videos-virales` copiándola en `~/.claude/skills/` y luego configúrala.

5. **Cierra y vuelve a abrir Claude Code** en tu carpeta de vídeos y dile: **"configura la skill de edición"**.
   Te hará unas preguntas rápidas (qué vendes, idioma, tu palabra del CTA, tu canción, si quieres 60 fps) y te creará
   tres carpetas: `clips`, `musica` y `salidas`.

> ¿Prefieres hacerlo a mano? Copia la carpeta `editor-videos-virales` dentro de `~/.claude/skills/`
> (en Windows, `C:\Users\<tu usuario>\.claude\skills\`). Tiene que quedar `.../skills/editor-videos-virales/SKILL.md`.

## Cómo se usa
1. Mete tus clips en la carpeta **clips** (grabados con el móvil o hechos con IA, da igual).
2. Mete tu canción en **musica** (o pásale un enlace de YouTube).
3. Dile a Claude **"edita mis vídeos"**.

Te propone cómo lo va a montar (orden de los planos, texto, canción), lo monta, lo revisa y te lo abre. Los vídeos
terminados quedan en **salidas**.

### Ejemplos de cosas que le puedes decir
- "Edita los 5 vídeos de la carpeta clips, uno con cada canción."
- "Monta estos clips: el primero es el gancho, luego el unboxing y el último es el final."
- "Ponle el texto 'Every dog mom NEEDS this… 🐶😍'."
- "En el vídeo 2 el tercer plano dura demasiado, recórtalo medio segundo."
- "Cambia la canción por esta: [enlace]."
- "Quita los 60 fps."
- "Revisa este vídeo antes de subirlo."

Si algo no te gusta, díselo: lo apunta como regla y no lo vuelve a hacer.

## Preguntas frecuentes
- **¿Genera los clips?** No. Esta skill solo edita: tú pones los clips (grabados o hechos con la IA que uses).
- **¿Cuánto tarda?** El montaje, segundos. El paso a 60 fps, 1-3 minutos por vídeo según tu ordenador.
- **¿Puedo cambiar la configuración?** Sí, cuando quieras: díselo a Claude o edita `edicion_config.md` en tu carpeta.
- **¿Y la música?** La skill no trae canciones. Tú eliges la tuya y respondes de sus derechos.
- **Algo falla al instalar.** Dile a Claude "comprueba la instalación de la skill de edición" y te dice qué falta.

## Créditos
- Fuente Inter: licencia SIL Open Font License.
- Emojis de Apple: del proyecto emoji-data (iamcal/emoji-datasource); úsalos según sus condiciones.
- RIFE (60 fps): rife-ncnn-vulkan, licencia MIT; se descarga de su repositorio oficial en GitHub.
