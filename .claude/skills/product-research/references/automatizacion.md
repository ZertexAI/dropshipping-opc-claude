# La pasada diaria automática

La búsqueda de productos se hace **todos los días a la hora de `hora_pasada`** (11:00 por defecto), aunque la persona no se acuerde. La lanza una tarea del ordenador, que abre Claude Code en modo automático con Chrome.

## Mac
1. Comprueba que Claude Code funciona desde Terminal: la persona tiene que haber iniciado sesión al menos una vez escribiendo `claude`. (Si solo usa Claude dentro de VS Code, el script encuentra solo el Claude de la extensión.)
2. Instala:
   ```bash
   bash scripts/instalar_pasada_diaria.sh
   ```
   - Copia la skill a `~/product-research-opc/skill` (las tareas del Mac no pueden leer el Escritorio ni Documentos).
   - Guarda dónde están Claude y python3.
   - Crea y activa la tarea del Mac `com.productresearch.pasada`.
3. Prueba de conexión (2-5 minutos), delante de la persona:
   ```bash
   bash scripts/instalar_pasada_diaria.sh --prueba
   ```
   Tiene que responder 3 líneas: Instagram con sesión, versión del artefacto y grupo de WhatsApp encontrado.
4. Si quiere ver una pasada entera ya: `bash scripts/instalar_pasada_diaria.sh --probar` (tarda horas; el registro está en `~/product-research-opc/logs/<fecha>.log`).

Qué hace cada día `scripts/pasada_diaria.sh`:
- abre Chrome;
- llama a Claude con «La pasada diaria» de esta skill y permisos mínimos: Chrome, artefactos, búsqueda web para el TAM, los scripts de la skill y escribir solo dentro de `~/product-research-opc`;
- máximo 5 horas;
- si Claude llega a su límite de uso o no deja informe, lo pone arriba del informe;
- avisa en pantalla al terminar.

## Windows (preparado, sin probar todavía)
```powershell
powershell -ExecutionPolicy Bypass -File scripts\instalar_pasada_diaria.ps1
powershell -ExecutionPolicy Bypass -File scripts\instalar_pasada_diaria.ps1 -Prueba
```
Crea la tarea «ProductResearchOPC» en el Programador de tareas. Si algo falla, mira `logs\<fecha>.log` y arréglalo con la persona delante.

## Si la tarea programada no funciona en ese ordenador
La persona dice cada día «pasada diaria» y Claude la hace en el momento, con las mismas instrucciones.

## Lo que tiene que saber la persona
- **El ordenador tiene que estar encendido y con la sesión abierta.** En Mac, si está dormido a esa hora, la pasada se hace al despertarlo.
- **Chrome tiene que estar abierto**, con Instagram y WhatsApp Web con sesión. Si falta algo, la pasada sigue con lo demás y lo avisa en el informe.
- La pasada gasta uso de Claude (es larga). Si se queda sin uso, al día siguiente sigue donde estaba.
- **Si se actualiza la skill**, hay que volver a ejecutar el instalador para que la pasada use la versión nueva.
- **Para desactivarla:** `bash scripts/instalar_pasada_diaria.sh --quitar` (o `-Quitar` en Windows).
