---
name: abrir-imagenes-en-pantalla
description: Cada frame o comparativa se ABRE en pantalla con Start-Process, no se da la ruta de la carpeta
metadata:
  type: feedback
---

Cuando le enseñe un frame, una comparativa o cualquier imagen, **abrirla directamente** en su pantalla (`Start-Process "<ruta>"` en PowerShell, que la abre con el visor de Windows). No vale con decirle en qué carpeta está ni pegar la ruta.

**Why:** 10-12-2026, al enseñarle el F1 del gancho de la cesta le di la ruta del archivo y me dijo: «no entiendo por qué todo el rato me dices que está en la carpeta cuando yo quiero que me lo abras aquí directamente».

**How to apply:** tras generar cada imagen, `Start-Process` del archivo (y de la comparativa si la hay) en la misma respuesta en que se la enseño; la ruta, si acaso, como apunte al final. Relacionado: [[ensenar-frames-antes-de-corregir]], [[comparar-frame-con-referencia]], [[abrir-carpetas]].
