# Sesiones en la nube de Claude Code (claude.ai/code, app Claude): qué se conserva y qué se pierde (dic-2026)

Fuentes principales: documentación oficial de Claude Code (code.claude.com, consultada el 3-dic-2026) y el blog de Anthropic. Las incidencias de la comunidad (espejo claudeissues.com de los issues de GitHub) se marcan como «comunidad»; ese dominio está bloqueado en la red de esta sesión, así que solo se leyeron sus títulos y resúmenes del buscador, no el texto completo.

## 1. ¿Se conserva la conversación cuando se recupera el contenedor? ¿Se puede reabrir y seguir? ¿Qué pasa con los archivos sin commit/push?

### Takeaway
La conversación se guarda en el servidor y sobrevive a la recuperación de la VM. Al reabrir la sesión desde claude.ai/code se crea una VM nueva y se puede seguir hablando. Hay dos estados distintos. Si la VM solo está **pausada por inactividad**, conserva los archivos y vuelve tal cual. Si la VM ha sido **recuperada** («Environment expired»), se crea una VM nueva a partir de un clon limpio del repositorio, y lo que no estaba en git remoto (commit + push) se pierde. Esto último es una inferencia muy sólida, y la comunidad lo confirma.

### Cited Findings
- «The session keeps running after you close your laptop, and you can check on it or steer it from any device.» — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Inactividad: «after a few minutes without activity, a session's VM pauses with its files saved. Your next message restores the same VM and starts Claude Code again.» — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- Recuperación: «if the paused VM has since been reclaimed, reopening the session provisions a fresh VM.» Además: «Its VM pauses on its own once the session is idle, and you can't pause it yourself.» — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- «Cloud sessions stop after a period of inactivity and the session's VM is reclaimed. A session counts as inactive while it waits for you to approve an MCP connector tool call or to sign in to an MCP server, and it can expire during that wait.» — [Use Claude Code in the cloud › Environment expired](https://code.claude.com/docs/en/claude-code-on-the-web)
- Al reabrir una sesión expirada, la documentación dice que se restauran el historial de la conversación y el seguimiento de las tareas MCP de conectores. No se restauran los comandos de shell en marcha, los subagentes (Claude recibe aviso de cuáles se pararon y cuáles se pueden reanudar) ni las tareas programadas de la propia sesión (`/loop`, etc.). — [Use Claude Code in the cloud › Environment expired](https://code.claude.com/docs/en/claude-code-on-the-web)
- Cada sesión arranca en una VM nueva: «each session gets a fresh virtual machine (VM) running Ubuntu 24.04 … with your repository cloned». Además: «Cloud sessions start from a fresh clone of your repository.» — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- Si Claude hace una pregunta y la sesión se queda quieta, «you can still answer when you come back, up to environment expiry, and the session continues from your answer.» — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Al reabrir una sesión expirada se recupera su modo de permisos. — [Use Claude Code in the cloud › Permission modes](https://code.claude.com/docs/en/claude-code-on-the-web)
- Las sesiones archivadas no admiten mensajes nuevos: «cloud session <id> is archived and cannot accept new messages … Start a new session instead». Para recuperar una sesión archivada se usa claude.ai/code/sessions › pestaña Archived › Unarchive. Borrar una sesión elimina para siempre la sesión y sus datos. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Comunidad: un informe dice que, tras unos 7 días, las sesiones en la nube terminan sin aviso y que el contexto no subido a GitHub no se pudo recuperar. — [claudeissues #50177](https://claudeissues.com/issue/50177-cloud-sessions-silently-terminate-after-7-days-with-no-warning-or-documentation). Hay peticiones de documentar el TTL ([#50195](https://claudeissues.com/issue/50195-document-cloud-session-ttl-and-expiration-policy-for-claude-code-on-the-web)) y de avisar antes de la expiración ([#50197](https://claudeissues.com/issue/50197-add-expiration-warnings-before-cloud-session-termination)).
- Comunidad: según el resumen del buscador, en el informe «VM reclamation severely breaks the dynamic workflow» el trabajo en curso se perdió sin ningún error y el issue se cerró como «not planned». — [claudeissues #84718](https://claudeissues.com/issue/84718-bug-claude-code-web-vm-reclamation-severely-breaks-the-dynamic-workflow-afk-life). Otros informes: un contenedor restaurado a un commit antiguo ([#67211](https://claudeissues.com/issue/67211-claude-code-on-the-web-session-container-restores-to-a-stale-commit-predating-cu)) y trabajo perdido cuando se cuelga un `git push` ([#51579](https://claudeissues.com/issue/51579-bug-cloud-agent-silently-loses-all-work-when-git-push-hangs-50-reproduction-rate)).
- Comunidad: según el resumen del buscador, Claude Code v2.1.196 añadió la recuperación automática de sesiones cortadas a mitad de turno por un reinicio del servidor, y la documentación no lo recoge. — [claudeissues #72381](https://claudeissues.com/issue/72381-docs-claude-code-on-the-web-docs-omit-mid-turn-remote-session-auto-resume-after)

### Inferences
- Lo que sobrevive con seguridad a la recuperación de la VM es lo que vive fuera de ella. Eso incluye la conversación (en claude.ai), el repositorio remoto en GitHub (solo lo empujado), la configuración del entorno (variables, secretos y script de instalación) y los servicios externos (Shopify, Meta, Make, Google Sheets).
- Se pierde todo lo que solo estaba en el disco de la VM. Eso incluye los archivos sin commit, los commits sin push, los paquetes instalados a mano a mitad de sesión, el scratchpad y los procesos en marcha. La documentación no lo dice con estas palabras, pero se deduce de «fresh VM» y «fresh clone», y los informes de la comunidad lo confirman.
- Esta sesión lo muestra en la práctica. El directorio del transcript existe desde el 7-nov y el archivo `.jsonl` pesa ~308 MB (comprobado con `ls` el 3-dic). La VM se ha ido pausando y restaurando con sus archivos durante casi un mes, pero eso no garantiza nada: la VM se puede recuperar en cualquier momento.
- Hábito recomendado: hacer commit y push a GitHub al final de cada bloque de trabajo, y de inmediato cuando haya documentos o notas importantes.

### Gaps
- La documentación oficial no da cifras: no dice cuánto tarda en pausarse una VM («a few minutes») ni cuánto tarda en recuperarse una VM pausada. El «~7 días» viene de la comunidad, y la documentación solo cita ~7 días para la caducidad de la caché del entorno, que es otra cosa.
- No se encontró ninguna declaración oficial sobre cuánto tiempo guarda Anthropic el historial de una sesión en la nube no borrada, ni sobre las sesiones archivadas.

## 2. ¿Dónde está el transcript (.jsonl)? ¿Se pierde con el contenedor? ¿Se puede exportar o descargar?

### Takeaway
La CLI guarda el transcript en `~/.claude/projects/<proyecto>/<session-id>.jsonl`. En la nube, ese archivo está en el disco de la VM y se pierde con ella. La conversación que se ve en claude.ai/code está guardada en el servidor de Anthropic, por separado, y es la que se restaura. Para tener una copia propia: `/export` a un archivo y commit al repositorio, o copiar el `.jsonl` al repositorio o a Drive mientras la VM exista.

### Cited Findings
- «By default, Claude Code stores transcripts as JSONL at `~/.claude/projects/<project>/<session-id>.jsonl`». El formato «is internal to Claude Code and changes between versions». La retención local es de 30 días por defecto (`cleanupPeriodDays`). — [Manage sessions](https://code.claude.com/docs/en/sessions)
- «Run `/export` to open a menu that lets you copy the current conversation to your clipboard or save it as a plain-text file. Pass a filename to skip the menu and write directly to that file.» — [Manage sessions](https://code.claude.com/docs/en/sessions)
- Las sesiones en la nube admiten los comandos integrados «that produce text output»; los que solo funcionan en la interfaz del terminal, como `/resume`, no están disponibles. — [Use Claude Code in the cloud › Manage context](https://code.claude.com/docs/en/claude-code-on-the-web)
- Un hook `SessionEnd` puede archivar el transcript a partir de `transcript_path`. — [Manage sessions](https://code.claude.com/docs/en/sessions)
- Se puede compartir una sesión con un enlace (Private/Team/Public). Quien lo recibe ve toda la conversación, con llamadas a herramientas, archivos leídos y, ojo, también las credenciales que aparezcan en el texto. El enlace sigue funcionando aunque se archive la sesión, y deja de funcionar si se borra. — [Share a cloud or Remote Control session](https://code.claude.com/docs/en/share-sessions.md)
- Tras una compactación, para leer los mensajes originales, «scroll up in the cloud session on claude.ai or in the Claude mobile app». Es decir, el servidor guarda el historial completo aunque el contexto del modelo esté resumido. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)

### Inferences
- Desde el móvil, la copia de seguridad más práctica es pedirle a Claude, antes de cerrar, que escriba un resumen de traspaso (decisiones, IDs, pendientes) en un `.md` del repositorio y haga push. El CLAUDE.md de este proyecto ya cumple ese papel de memoria duradera. Otra opción es `/export notas.txt` más commit.
- El `.jsonl` de esta sesión (~308 MB) es demasiado grande para subirlo a git de forma cómoda. Si se quiere guardar, mejor comprimirlo y subirlo a Drive. Además, su formato es interno y no sirve como documento legible.

### Gaps
- No se encontró confirmación oficial de que `/export` funcione en sesiones en la nube, ni de que claude.ai/code tenga un botón de «descargar transcript». Habría que probarlo.

## 3. --resume / --continue / /resume, teleport e historial en claude.ai/code

### Takeaway
`--resume`, `--continue` y `/resume` son de la CLI local: leen transcripts del disco de ESA máquina y no muestran sesiones en la nube (`/resume` ni siquiera existe dentro de una sesión en la nube). Para seguir una sesión en la nube se reabre desde la barra lateral de claude.ai/code o la app. Para llevarla al ordenador se usa **teleport** (`claude --teleport`), que solo funciona en un sentido (nube → terminal) y hace una copia independiente. `claude --cloud "tarea"` crea una sesión nueva en la nube; no mueve la local.

### Cited Findings
- `claude --continue` reabre la sesión más reciente del directorio, `claude --resume` abre el selector (también por nombre, ID o ruta del `.jsonl`) y `/resume` cambia de sesión desde dentro. — [Manage sessions](https://code.claude.com/docs/en/sessions)
- «`--resume` reopens a conversation from this machine's local history and doesn't list cloud sessions.» — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Teleport: `claude --teleport` (selector) o `claude --teleport <session-id>`; `/teleport` o `/tp` desde la CLI; desde `/tasks`, tecla `t`. Dentro de la sesión en la nube, `/teleport` devuelve el comando exacto. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- «From the CLI, session handoff is one-way: you can pull cloud sessions into your terminal with `--teleport`, but you can't push an existing terminal session to the cloud.» — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Requisitos de teleport: git limpio, un checkout del mismo repositorio (no un fork), la rama de la sesión empujada al remoto y la misma cuenta de claude.ai. Exige autenticación por suscripción de claude.ai; no funciona con clave de API. — [Use Claude Code in the cloud › Teleport requirements](https://code.claude.com/docs/en/claude-code-on-the-web)
- «If Claude Code has compacted the cloud session … the earlier messages it summarized aren't copied to your terminal. Claude continues from the summary.» — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- «The terminal gets its own copy of the session: new work there stays local and doesn't appear in the cloud session». Para seguir manejándola desde el móvil, se usa `/remote-control` en la sesión local. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- `claude -p "mensaje" --cloud <session-id>` añade un mensaje a una sesión existente en la nube. `--fork-session` no puede bifurcar una sesión en la nube. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- En claude.ai/code, la barra lateral permite revisar cambios, compartir, archivar o borrar sesiones. Las archivadas están en claude.ai/code/sessions › Archived. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- `/clear` en la nube «Starts a fresh conversation with empty context in the same cloud session»; `/compact [instrucciones]` y `/context` también funcionan. — [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
- Comunidad: hay informes de teleport que restaura solo el primer turno porque la sesión nunca empujó su rama ([#94836](https://claudeissues.com/issue/94836-bug-teleport-of-a-web-session-restores-only-the-first-turn-later-turns-missing)) y de errores «Session expired» al hacer teleport; la búsqueda de la sesión anterior cita un hilo de GitHub ([issue 41128](https://github.com/anthropics/claude-code/issues/41128)), pero no se leyó, así que no está verificado que trate de esto.

### Inferences
- Para el dueño, que trabaja desde el móvil, teleport no aporta casi nada: exige un ordenador con la CLI y un checkout del repositorio. El camino práctico es seguir la misma sesión desde claude.ai/code, o abrir una sesión nueva que lea el CLAUDE.md y los documentos de traspaso del repositorio.
- Hay una opción intermedia sin perder la VM: `/clear` deja el contexto vacío dentro de la misma sesión y conserva los archivos del disco (scratchpad, `.jsonl`).

### Gaps
- No se encontró documentación sobre un «continuar en sesión nueva con resumen» automático en claude.ai/code. El diálogo «Resume this conversation? / Start a new conversation» de la CLI está documentado solo para la CLI local.

## 4. ¿Se degrada una sesión muy larga? ¿Cuándo empezar una nueva?

### Takeaway
Sí. Anthropic reconoce el «context rot», es decir, que el rendimiento baja cuando crece el contexto. La compactación automática resume y pierde detalle: solo se reinyectan el CLAUDE.md de la raíz, la memoria automática, las skills (con tope) y unos pocos archivos recientes. Lo demás queda como resumen. La recomendación oficial es empezar sesión nueva para cada tarea nueva. No se encontró ninguna fuente oficial que relacione las sesiones largas con los fallos de formularios de credenciales.

### Cited Findings
- «model performance degrades as context grows» (context rot). También: «the model is at its least intelligent point when compacting». Y: «when you start a new task, you should also start a new session.» `/clear` tiene «Zero rot»; `/compact` es «lossy». — [Thariq Shihipar, Anthropic, 15-abr-2026](https://claude.com/blog/using-claude-code-session-management-and-1m-context)
- Lo que sobrevive a la compactación: el prompt del sistema, el CLAUDE.md de la raíz y las reglas sin `paths` (se releen del disco), la memoria automática, las descripciones de skills, el plan, hasta 5 archivos recientes (cada uno de 5.000 tokens o menos) y los cuerpos de skills (5.000 tokens por skill y 25.000 en total, empezando a descartar por las más antiguas). Todo lo demás, incluido el contexto añadido por hooks, se resume. — [Explore the context window](https://code.claude.com/docs/en/context-window.md)
- En la nube, la sesión se compacta sola antes de llenar la ventana de auto-compactación. Se puede compactar antes poniendo `CLAUDE_CODE_AUTO_COMPACT_WINDOW` (por ejemplo, 150000) como variable del entorno. Con Haiku/Sonnet/Opus 4.5 o anteriores, y con 4.6 de contexto extendido, se puede llegar al límite antes de compactar. — [Use Claude Code in the cloud › Manage context](https://code.claude.com/docs/en/claude-code-on-the-web)
- Consejos oficiales: `/compact` con foco antes de una tarea larga, `/clear` al cambiar de tarea, delegar lecturas grandes a subagentes, `/rewind` para descartar intentos fallidos. — [Explore the context window](https://code.claude.com/docs/en/context-window.md); [blog de Anthropic](https://claude.com/blog/using-claude-code-session-management-and-1m-context)
- En la CLI, al reanudar una conversación larga después de una pausa larga puede salir el aviso «Resume this conversation?», con una estimación de cuánto del límite de 5 horas consumirá. Las conversaciones largas cuestan más uso. — [Manage sessions](https://code.claude.com/docs/en/sessions)
- Comunidad (blogs de terceros): los síntomas típicos son funciones duplicadas y convenciones olvidadas. Se recomienda compactar de forma proactiva y apuntar en CLAUDE.md las decisiones duraderas antes de empezar de cero. — [DEV: Claude Code /compact vs /clear 2026](https://dev.to/stacknotice/claude-code-compact-vs-clear-2026-managing-long-sessions-without-losing-quality-4dhm); [DEV: keep sessions sharp](https://dev.to/claudeguide/claude-code-context-management-keep-sessions-sharp-2026-5230)

### Inferences
- Esta sesión lleva activa desde el 7-nov, con un transcript de ~308 MB, y ha pasado por muchas compactaciones. Los detalles antiguos solo sobreviven si están en CLAUDE.md o en archivos del repositorio, que es justo lo que este proyecto ya hace.
- Práctica recomendada: una sesión por tema o tarea grande (por ejemplo, «campaña de Navidad» o «flujo de pedidos COD»). Antes de cerrarla, actualizar CLAUDE.md o un documento de traspaso, hacer commit y push, y después abrir una sesión nueva en el mismo entorno.
- Sobre los formularios de credenciales: no se encontró ninguna fuente que diga que fallan por la longitud de la sesión. Lo documentado es que una sesión puede expirar mientras espera una aprobación o un inicio de sesión de MCP. Que una sesión vieja tenga más fallos de herramientas es una hipótesis plausible, pero no está verificada.

### Gaps
- No hay ninguna cifra oficial del tamaño de contexto a partir del cual se nota la degradación.
- No se encontraron incidencias sobre `request_credential` ni sobre formularios de credenciales en sesiones largas.

## 5. Entornos: ¿se conservan los secretos, las variables y el script de instalación entre sesiones?

### Takeaway
Sí. El entorno es una configuración guardada en claude.ai, independiente de cualquier sesión. Las variables de entorno, los **secretos de red** (los inyecta el proxy, y la VM nunca los ve), el acceso a la red y el script de instalación se aplican a todas las sesiones nuevas de ese entorno. Un secreto guardado una vez queda disponible en las sesiones siguientes. Lo instalado a mano dentro de una sesión NO pasa a las demás; para eso hay que meterlo en el script de instalación.

### Cited Findings
- «A network secret is an API key or token you store on a cloud environment so Claude can call that API from any session in the environment without seeing the key. Anthropic's agent proxy adds the key to requests for the hosts you list, after each request leaves the session's VM». Además: «The secret applies to the environment's sessions, whoever started them». — [Cloud environments › Add network secrets](https://code.claude.com/docs/en/cloud-environments.md)
- El valor de un secreto no se puede volver a ver después de guardarlo. Para cambiarlo hay que borrarlo y añadirlo de nuevo. No llega a GitHub (va por su propio proxy) ni a las peticiones del script de instalación. — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- Variables de entorno: cualquiera que use el entorno puede leerlas, así que no deben contener secretos. Una sesión las lee al crearse y cada vez que su VM se restaura o se reconstruye; un cambio solo llega a una sesión existente en ese momento. — [Cloud environments › Set environment variables](https://code.claude.com/docs/en/cloud-environments.md)
- Script de instalación: se ejecuta la primera vez y, si termina en unos 5 minutos o menos, se guarda una instantánea del disco que sirve de punto de partida a las sesiones siguientes. Se vuelve a ejecutar si cambian el script o los hosts permitidos, o cuando la caché caduca (~7 días). No se ejecuta al restaurar una VM pausada. — [Cloud environments › Setup scripts](https://code.claude.com/docs/en/cloud-environments.md)
- «You can also ask Claude to install packages mid-session, but those installs don't carry over to other sessions.» — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- Las preferencias personales que no se quieran en el repositorio pueden ir en un script de instalación que escriba `~/.claude/CLAUDE.md`. Las sesiones en la nube no cargan los plugins ni los MCP del `~/.claude` local del usuario: tienen que estar en el repositorio (`.mcp.json`, `.claude/settings.json`). — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- Archivar un entorno puede cortar el acceso de las sesiones que usan sus secretos, y los secretos pueden seguir guardados después: hay que borrarlos. — [Cloud environments › Archive an environment](https://code.claude.com/docs/en/cloud-environments.md)
- Los cambios de acceso a la red llegan a las sesiones existentes en ~1 minuto. — [Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)

### Inferences
- Para este proyecto: las credenciales ya guardadas como secretos de red en el entorno siguen disponibles en una sesión nueva, sin volver a pedirlas. Los conectores de claude.ai (Shopify, Meta, Make, Google) pertenecen a la cuenta, no a la VM. Esto es una inferencia: la documentación de conectores no se consultó aquí.
- Lo que hay que rehacer en una sesión nueva: los paquetes instalados a mano (Playwright, ffmpeg, hyperframes…) si no están en el script de instalación, los archivos del scratchpad y lo que no esté en git.

### Gaps
- No se comprobó qué secretos y variables tiene ahora el entorno de esta sesión (se puede ver con `get_environment`).
