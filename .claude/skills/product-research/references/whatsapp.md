# WhatsApp: el grupo «Product Research OPC»

Cada producto nuevo del artefacto llega a un grupo de WhatsApp de la persona con un mensaje de 3 líneas. Todo lo demás (descripción, cifras, %, veredicto) va en el artefacto.

## El mensaje (formato fijo)
```
Producto N
Vídeo: https://www.instagram.com/<cuenta>/reel/<código>/
Brief completo: <url del artefacto>#p-<slug>
```
- El enlace del vídeo, siempre con la cuenta delante (`instagram.com/<cuenta>/reel/<código>/`): el corto (`instagram.com/reel/<código>/`) a veces no abre (ver `references/instagram.md` §10).
- `N` es correlativo: `numero_producto` de config.json + 1. Guárdalo después de enviar, también en `registro/productos.json` («enviados»).
- Sin descripción, sin cifras, sin emojis y sin líneas en blanco (al pegar en WhatsApp salen dobles).
- Un mensaje por producto. Si la pasada no encuentra ninguno, no se manda nada.

## Montar el grupo (solo la primera vez, con el OK de la persona)
1. La persona abre `https://web.whatsapp.com` en Chrome, escanea el QR con su móvil (WhatsApp → Dispositivos vinculados) y deja la sesión abierta.
2. Pregúntale a qué número quiere recibir los productos, con prefijo de país (+34…). Puede ser el suyo, el de un socio o el de su asistente.
3. Dile lo que vas a hacer y espera su OK: «Voy a crear el grupo de WhatsApp “Product Research OPC” con el número +34… para mandarte ahí los productos».
4. En una pestaña tuya de WhatsApp Web: Nuevo chat → Nuevo grupo → busca el número o el nombre del contacto → nombre del grupo **Product Research OPC** → crear.
   - **Si el número no sale al buscarlo:** tiene que estar guardado en los contactos del móvil de la persona. Pídele que lo guarde (por ejemplo, como «Product Research») y espera 1-2 minutos a que aparezca en WhatsApp Web.
   - **Si el número es el mismo con el que tiene abierto WhatsApp Web:** WhatsApp no deja crear un grupo sin nadie más. Dos opciones: crear el grupo con otro número (un socio o un segundo móvil) y después quitarlo, de modo que el grupo queda solo con ella, o mandar los productos al chat «Tú» (mensajes a uno mismo). Que elija ella.
5. Guarda en `config.json` → `whatsapp.grupo` el título EXACTO del chat donde se mandan (con emojis, si los tiene).

## Enviar (cada producto)
1. Abre una pestaña NUEVA tuya en `https://web.whatsapp.com`. Si sale «WhatsApp está abierto en otra ventana»:
   - en una conversación, pregúntale a la persona antes de pulsar «Usar aquí» (la sacarías de su ventana);
   - en la pasada automática, pulsa «Usar aquí» (lo dejó configurado así) y dilo en el informe.
2. Busca el grupo con el buscador de chats (escribe el nombre exacto), pulsa el resultado y **comprueba el título** del chat abierto (`#main header`) antes de escribir nada.
3. Pega el texto con JS (escribir con el teclado manda cada salto de línea como un mensaje aparte):
   ```js
   const box=document.querySelector('footer div[contenteditable="true"]'); box.focus();
   const dt=new DataTransfer(); dt.setData('text/plain', TEXTO);
   box.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true})); box.innerText
   ```
   (`TEXTO` con saltos de línea simples `\n`.)
4. Comprueba que el texto del cuadro es exactamente el de las 3 líneas y pulsa el botón de enviar (`footer button[aria-label="Enviar"]` o `[aria-label="Send"]`; si no aparece, haz una captura y púlsalo).
5. Comprueba que el último mensaje del chat es el tuyo.
6. Al terminar: `window.onbeforeunload=null` y cierra tu pestaña. Las pestañas de la persona no se tocan.

## Nunca
- Escribir en otro chat que no sea el de la configuración ni abrir chats personales.
- Mandar textos largos, resúmenes o cifras por WhatsApp: eso va en el artefacto.
- Volver a mandar un producto que ya está en «enviados».
