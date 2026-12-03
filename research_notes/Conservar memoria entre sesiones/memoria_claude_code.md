# Claude Code: memoria persistente entre sesiones (estado a diciembre de 2026)

Fuentes principales: documentación oficial en code.claude.com (páginas memory, best-practices, context-window, skills, sub-agents, errors) y el CHANGELOG oficial de anthropics/claude-code (última versión vista: 2.1.335). Lo que viene de la comunidad va marcado como **[comunidad]**.

Dato del proyecto (medido el 3-dic-2026): `/home/user/maison-nacar-ops/CLAUDE.md` = **184 líneas, 59.428 bytes**. No hay `CLAUDE.local.md`, ni `.claude/rules/`, ni `~/.claude/CLAUDE.md`, ni carpeta de auto memory en `~/.claude/projects/-home-user-maison-nacar-ops/memory/` en este contenedor.

---

## 1. Cómo se cargan los CLAUDE.md (raíz, subcarpetas, ~/.claude, CLAUDE.local.md)

### Takeaway
Al arrancar se cargan enteros todos los CLAUDE.md / CLAUDE.local.md del directorio de trabajo y de los de encima, más el de usuario y el gestionado; se concatenan (no se pisan). Los de subcarpetas se cargan bajo demanda cuando Claude lee, escribe o edita un archivo de esa subcarpeta.

### Cited Findings
- Ubicaciones, por orden de carga (de más general a más concreta): política gestionada (`/etc/claude-code/CLAUDE.md` en Linux, `/Library/Application Support/ClaudeCode/CLAUDE.md` en macOS, `C:\Program Files\ClaudeCode\CLAUDE.md` en Windows), usuario (`~/.claude/CLAUDE.md`), proyecto (`./CLAUDE.md` o `./.claude/CLAUDE.md`) y local (`./CLAUDE.local.md`, para meter en `.gitignore`) — [Memory docs](https://code.claude.com/docs/en/memory)
- «Claude Code loads `CLAUDE.md` and `CLAUDE.local.md` from your current working directory and every directory above it.» Todo lo encontrado se concatena; el orden va de la raíz del sistema de archivos hacia el directorio de trabajo, y en cada carpeta `CLAUDE.local.md` va después de `CLAUDE.md` — [Memory docs](https://code.claude.com/docs/en/memory#how-claude-md-files-load)
- Subcarpetas: «Instead of loading them at launch, Claude Code loads each one once Claude reads, writes, or edits another file in that subdirectory.» También cuenta como lectura un `cat` o `head` de un solo archivo por Bash — [Memory docs](https://code.claude.com/docs/en/memory#how-claude-md-files-load). Esto se añadió en la v2.1.293 («Fixed path-scoped rules and nested CLAUDE.md files not loading when Claude views a file with a single-file cat, head, tail, sed -n or grep») — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- El contenido de CLAUDE.md se entrega «as a user message after the system prompt, not as part of the system prompt itself», y no hay garantía de que se cumpla a rajatabla — [Memory docs, Troubleshoot](https://code.claude.com/docs/en/memory#claude-isnt-following-my-claude-md)
- Los comentarios HTML de bloque (`<!-- ... -->`) se quitan antes de inyectar el CLAUDE.md, así que no gastan tokens (los que van dentro de bloques de código se mantienen) — [Memory docs](https://code.claude.com/docs/en/memory#how-claude-md-files-load)
- `--add-dir`: los CLAUDE.md de esas carpetas no se cargan salvo con `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` — [Memory docs](https://code.claude.com/docs/en/memory#load-from-additional-directories)
- `claudeMdExcludes` (en cualquier capa de settings; los arrays se suman) salta CLAUDE.md o reglas por ruta o glob. El gestionado no se puede excluir — [Memory docs](https://code.claude.com/docs/en/memory#exclude-specific-claude-md-files)
- `managed-settings.json` admite la clave `claudeMd` con el texto en línea (solo en settings gestionados) — [Memory docs](https://code.claude.com/docs/en/memory#deploy-organization-wide-claude-md)
- AGENTS.md (v2.1.277 o posterior): por defecto se lee solo si no hay ningún CLAUDE.md, `.claude/CLAUDE.md` ni `CLAUDE.local.md` en el directorio de trabajo o encima. Se cambia en `/config` → «Project instructions» (`claude-md-or-agents-md` por defecto, `claude-md-and-agents-md`, `claude-md`, `managed-only`) — [Memory docs, AGENTS.md](https://code.claude.com/docs/en/memory#agents-md)
- Los subagentes no fork cargan toda la jerarquía de CLAUDE.md (usuario, reglas, local, gestionado). No la cargan los integrados Explore, Plan y web-fetch, ni los que tienen `omitClaudeMd` — [Sub-agents docs](https://code.claude.com/docs/en/sub-agents)
- Para comprobar qué se cargó: `/context all` → «Memory files». Los CLAUDE.md de subcarpetas no salen ahí; al cargarse aparece una línea `Loaded <ruta>`. El hook `InstructionsLoaded` registra qué se carga, cuándo y por qué — [Memory docs](https://code.claude.com/docs/en/memory#claude-isnt-following-my-claude-md)
- `--bare` se salta los CLAUDE.md, hooks, skills y MCP — [Best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- En sesiones en la nube como esta, `~/.claude/` vive en el contenedor. Solo persiste entre sesiones lo que está en el repositorio (CLAUDE.md, `.claude/rules/`, `.claude/skills/`). Un `CLAUDE.local.md` en `.gitignore` o el `~/.claude/CLAUDE.md` no sobreviven a un contenedor nuevo.

### Gaps
- La documentación no dice si un CLAUDE.md de subcarpeta ya cargado se vuelve a inyectar al tocar otro archivo de esa misma carpeta (parece que solo una vez).

---

## 2. Importaciones `@ruta` en CLAUDE.md

### Takeaway
`@ruta/archivo` expande el archivo dentro del contexto **al arrancar, junto al CLAUDE.md que lo importa**. No es bajo demanda y no ahorra tokens. Admite recursión hasta 4 saltos.

### Cited Findings
- «Imported files are expanded and loaded into context alongside the CLAUDE.md that references them.» Sirven rutas relativas (al archivo que importa, no al directorio de trabajo) y absolutas, incluida `@~/...` — [Memory docs](https://code.claude.com/docs/en/memory#import-additional-files)
- «Imported files can recursively import other files, with a maximum depth of four hops.» — [Memory docs](https://code.claude.com/docs/en/memory#import-additional-files) (versiones antiguas de la documentación hablaban de 5 saltos **[recuerdo previo, sin verificar ahora]**; la cifra actual oficial es 4)
- Rutas con espacios: hay que escapar cada espacio con `\` (`@Design\ Docs/api.md`). Una ruta entre comillas no se importa. Dentro de `` `código` `` o de bloques de código no se importa nada, así que para mencionar una ruta sin cargarla se escribe entre comillas invertidas — [Memory docs](https://code.claude.com/docs/en/memory#import-additional-files)
- Importaciones externas (fuera del directorio de trabajo) en archivos de proyecto: la primera vez sale un diálogo de aprobación; si se rechaza, quedan desactivadas. En `~/.claude/CLAUDE.md` se cargan sin diálogo (salvo en Cowork) — [Memory docs](https://code.claude.com/docs/en/memory#import-additional-files)
- «Splitting into `@path` imports helps organization but doesn't reduce context, since imported files load with the CLAUDE.md importing them.» — [Memory docs, My CLAUDE.md is too large](https://code.claude.com/docs/en/memory#my-claude-md-is-too-large)
- Los archivos importados por un CLAUDE.md de subcarpeta también tienen el límite por archivo de los que se cargan bajo demanda (ver punto 3) — [Memory docs](https://code.claude.com/docs/en/memory#claude-ignores-the-end-of-my-subdirectory-claude-md)

### Inferences
- Pasar los documentos de detalle a `@importaciones` no adelgaza el contexto. Para que algo se cargue solo cuando haga falta, hay que **mencionar la ruta en texto plano o entre comillas invertidas** (Claude la abre con Read si la necesita), o moverlo a reglas con `paths:` o a skills.

### Gaps
- Ninguna.

---

## 3. Tamaño recomendado del CLAUDE.md, coste en tokens, avisos y truncado

### Takeaway
Anthropic recomienda **menos de 200 líneas por CLAUDE.md**. Un CLAUDE.md de raíz se carga **entero hasta 4 MiB** (no se trunca), pero gasta contexto y empeora el cumplimiento. Si un archivo pasa de la longitud recomendada sale un aviso al arrancar y en `/status`. Un archivo de ~59 KB (~15k tokens) está muy por encima de lo recomendado.

### Cited Findings
- «**Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence.» — [Memory docs, Write effective instructions](https://code.claude.com/docs/en/memory#write-effective-instructions)
- «Claude gets the whole of each CLAUDE.md file that loads at launch, as long as the file is 4 MiB or smaller. Claude Code skips a file over 4 MiB and loads none of it.» — [Memory docs, How it works](https://code.claude.com/docs/en/memory#how-it-works)
- «If one of your instruction files is over the recommended length, you see a warning at startup and when you run `/status`. You also see a warning when files that are each within that length add up past a combined limit at session start. Each CLAUDE.md, rules file, and `@path` import counts as a separate file.» — [Memory docs, My CLAUDE.md is too large](https://code.claude.com/docs/en/memory#my-claude-md-is-too-large). El aviso combinado llegó en la v2.1.281 («Improved the large CLAUDE.md startup notice to also count instruction files together…») — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- Umbral del aviso: la documentación oficial no da la cifra. **[comunidad]** Issues y blogs dan 40.000 caracteres fijos («Large CLAUDE.md will impact performance (X chars > 40.0k)») — [claudeissues #56406](https://claudeissues.com/issue/56406-make-the-40-000-char-claude-md-warning-threshold-configurable-or-scale-with-cont); [ivanmagda.dev](https://ivanmagda-dev.pages.dev/posts/fixing-40k-claude-md-warning-monorepo)
- Archivos que se cargan bajo demanda (CLAUDE.md de subcarpeta y lo que importen, reglas con `paths:`, reglas de `.claude/rules/` de subcarpetas): por encima del límite por archivo, Claude solo recibe el principio, con una nota para leer el resto con Read. Límite: **40.000 caracteres con ventana de 200K**; con ventana de 1M, 200.000 caracteres en Opus 4.6 y Sonnet 4.6 y 150.000 en modelos posteriores. Se aplica desde la v2.1.309 — [Memory docs](https://code.claude.com/docs/en/memory#claude-ignores-the-end-of-my-subdirectory-claude-md)
- Coste: CLAUDE.md, auto memory, nombres de herramientas MCP y descripciones de skills se cargan «before you type anything». En el ejemplo oficial, el CLAUDE.md del proyecto son 1.800 tokens y el MEMORY.md 680 — [Context window docs](https://code.claude.com/docs/en/context-window)
- «every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not». Debe contener solo lo que Claude no puede deducir del código: comandos para verificar, partes engañosas del código, decisiones que no están en el repo y cosas corregidas dos veces — [Best practices, Keep CLAUDE.md short](https://code.claude.com/docs/en/best-practices#keep-claude-md-short)
- Contra el énfasis: «If Claude keeps ignoring a line that *is* in `CLAUDE.md`, adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook.» Además, «piling on emphasis mostly makes Claude over-apply the rule» — [Best practices](https://code.claude.com/docs/en/best-practices)
- Las reglas sin excepciones van a hooks (PreToolUse, Stop), reglas de denegación o settings gestionados, no a CLAUDE.md — [Best practices](https://code.claude.com/docs/en/best-practices); [Memory docs](https://code.claude.com/docs/en/memory)
- Herramientas: `/init` genera o mejora el archivo; `/doctor` propone recortes (quita lo que se deduce del código y deja trampas, razones y convenciones); `/doctor prompt-audit` (v2.1.283 o posterior) busca instrucciones desfasadas, rutas inexistentes y contradicciones — [Memory docs](https://code.claude.com/docs/en/memory#audit-your-instruction-files)
- Changelog: en la v2.1.335 el error «Autocompact is thrashing» pasa a nombrar los archivos de instrucciones como CLAUDE.md cuando son lo que más contexto ocupa. Hay arreglos de «Prompt is too long» tras compactar «in sessions whose very large CLAUDE.md changed since it was last sent» — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)

### Inferences
- Este CLAUDE.md (59.428 bytes, 184 líneas muy largas) cumple el «< 200 líneas» solo de forma nominal: cada línea es un párrafo. Por tamaño (~15k tokens a ~4 caracteres por token) multiplica por ~8 el ejemplo oficial y supera el umbral de 40k caracteres que da la comunidad, así que lo normal es que salga el aviso al arrancar. No se trunca (está muy por debajo de 4 MiB), pero se paga en cada petición (con caché, a precio rebajado) y diluye las reglas fijas.
- Si ese mismo contenido estuviera en un CLAUDE.md de subcarpeta o en una regla con `paths:`, con ventana de 200K solo llegarían los primeros 40.000 caracteres.

### Gaps
- Anthropic no publica la cifra exacta del aviso por archivo ni la del aviso combinado; los 40k caracteres vienen de la comunidad.

---

## 4. `.claude/rules/`, reglas con `paths:` y skills como conocimiento bajo demanda

### Takeaway
Las reglas sin `paths` cuestan lo mismo que CLAUDE.md (se cargan al arrancar). Las que llevan `paths:` solo entran al tocar archivos que coincidan. Las skills solo dejan en contexto su nombre y descripción (truncada a 1.536 caracteres); el cuerpo entra al invocarlas. Es la forma oficial de sacar procedimientos y conocimiento de dominio del contexto fijo.

### Cited Findings
- `.claude/rules/*.md` se descubren de forma recursiva (admiten subcarpetas y enlaces simbólicos). «Rules without `paths` frontmatter are loaded at launch with the same priority as `.claude/CLAUDE.md`.» — [Memory docs](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/)
- Frontmatter `paths:` (lista YAML o cadena separada por comas, con globs y llaves `{ts,tsx}`; tope de 1.000 patrones expandidos y 4 MiB por regla). La regla se carga cuando Claude usa Read, Write o Edit sobre un archivo que coincide, o un `cat`/`head` de un solo archivo. `paths` es el único campo que se lee; si el YAML no se puede leer, la regla se carga como si no tuviera `paths` — [Memory docs, Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules)
- Las reglas de usuario (`~/.claude/rules/`) se cargan antes que las del proyecto; si se contradicen, Claude puede seguir cualquiera — [Memory docs](https://code.claude.com/docs/en/memory#user-level-rules)
- Nota oficial: «For task-specific instructions that don't need to be in context all the time, use skills instead, which only load when you invoke them or when Claude determines they're relevant to your prompt.» — [Memory docs](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/)
- «Keep it to facts Claude should hold in every session… If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a skill or a path-scoped rule instead.» — [Memory docs](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md)
- Skills: «For a skill Claude can start on its own, it sees the name and description in every session, but only reads the full file when the task calls for it. A long release procedure sitting in a skill doesn't weigh on your unrelated bug fix the way it would in CLAUDE.md.» — [Best practices, Put team procedures in skills](https://code.claude.com/docs/en/best-practices#put-team-procedures-in-skills)
- Carga según el frontmatter: por defecto, la descripción está en contexto y el cuerpo entra al invocarla; con `disable-model-invocation: true` la descripción tampoco está y solo arranca con `/nombre`. `description` + `when_to_use` se truncan a 1.536 caracteres en el listado. Se recomienda SKILL.md de menos de 500 líneas, con el material de referencia en archivos aparte que se leen bajo demanda. Una vez invocada, el cuerpo se queda en la conversación (no se vuelve a leer el archivo en turnos siguientes). Las skills también admiten `paths:` — [Skills docs](https://code.claude.com/docs/en/skills)
- Memoria de subagentes: campo `memory` con alcance `user` (`~/.claude/agent-memory/<agente>/`), `project` (`.claude/agent-memory/<agente>/`, versionable) o `local` (`.claude/agent-memory-local/<agente>/`). Carga los primeros 200 líneas o 25 KB de su MEMORY.md — [Sub-agents docs](https://code.claude.com/docs/en/sub-agents)

### Inferences
- Para este proyecto, el patrón oficial sería: CLAUDE.md corto (reglas fijas, identificadores clave, dónde está cada cosa), el historial fechado de campañas y temas en archivos `.md` que se mencionan sin `@` (o en skills ya existentes como `diagnostico-anuncios` y `creativos`) y las reglas de tema Shopify en `.claude/rules/shopify.md` con `paths: ["theme/**"]`. Ojo: si el trabajo se hace por MCP (sin tocar archivos locales que coincidan), una regla con `paths` no se activa nunca; para eso vale más una skill.

### Gaps
- No se ha encontrado el presupuesto total oficial del listado de skills (por ejemplo, el % de la ventana). Solo está el tope de 1.536 caracteres por skill.

---

## 5. Auto memory, MEMORY.md, `/memory` y el atajo `#`

### Takeaway
Auto memory (v2.1.59 o posterior, activa por defecto en local) guarda notas que escribe el propio Claude en `~/.claude/projects/<proyecto>/memory/`. Al arrancar solo se cargan las **primeras 200 líneas o 25 KB de MEMORY.md**; los archivos de tema se leen bajo demanda. Es local de la máquina y **no se comparte entre máquinas ni entornos en la nube**. El atajo `#` **se quitó** en la v2.0.70.

### Cited Findings
- Tipos de nota (campo `type` en el frontmatter): `user`, `feedback`, `project`, `reference`. No guarda lo que se deduce del código ni lo que ya dice CLAUDE.md — [Memory docs, Auto memory](https://code.claude.com/docs/en/memory#auto-memory)
- Ubicación: `~/.claude/projects/<project>/memory/`, derivada del repo git (compartida entre worktrees y subcarpetas). Se cambia con `autoMemoryDirectory` (ruta absoluta o con `~/`) o `CLAUDE_CODE_PROJECT_DIR_NAME` — [Memory docs, Storage location](https://code.claude.com/docs/en/memory#storage-location)
- «Auto memory is machine-local… Files are not shared across machines or cloud environments.» Las notas no se borran con la limpieza de `cleanupPeriodDays` — [Memory docs](https://code.claude.com/docs/en/memory#storage-location)
- «the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, load at session start… Claude Code doesn't load topic files… at startup. Claude reads them on demand.» — [Memory docs, How it works](https://code.claude.com/docs/en/memory#how-it-works)
- Si una escritura deja MEMORY.md por encima del límite, la escritura se hace igual, pero Claude recibe un error («Rewrite it to under 140 lines now…»); cerca del límite recibe un recordatorio más suave. El frontmatter y los comentarios HTML no cuentan desde la v2.1.211 — [Errors docs](https://code.claude.com/docs/en/errors); en el CHANGELOG: tope de 25 KB añadido en la v2.1.83 y error explícito en la v2.1.210 — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- Activar o desactivar: el interruptor de `/memory` (guarda `autoMemoryEnabled` en `~/.claude/settings.json`), `autoMemoryEnabled: false` por proyecto o `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. Está apagada por defecto en entornos autoalojados; no se puede encender desde sesiones en segundo plano ni desde sesiones lanzadas por otra sesión — [Memory docs](https://code.claude.com/docs/en/memory#enable-or-disable-auto-memory)
- La auto memory de la conversación principal no se carga en los subagentes (sí en los forks) — [Memory docs](https://code.claude.com/docs/en/memory#how-it-works)
- `/memory` lista los CLAUDE.md, CLAUDE.local.md y demás archivos de memoria (incluso los que aún no existen, que crea al abrirlos), tiene el interruptor de auto memory y abre la carpeta. «Remember X» → auto memory; «add this to CLAUDE.md» → CLAUDE.md — [Memory docs, View and edit with /memory](https://code.claude.com/docs/en/memory#view-and-edit-with-%2Fmemory)
- Atajo `#`: añadido en la v0.2.54 («Quickly add to Memory by starting your message with '#'») y **quitado en la v2.0.70** («Removed # shortcut for quick memory entry (tell Claude to edit your CLAUDE.md instead)») — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- Otros hitos del CHANGELOG: v2.1.59 «Claude automatically saves useful context to auto-memory»; v2.1.63, auto memory compartida entre worktrees; v2.1.74, `autoMemoryDirectory` — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)

### Inferences
- En sesiones en la nube (claude.ai/code), la auto memory vive en el contenedor y se pierde con él. Para que algo sobreviva tiene que estar en el repositorio, o se puede apuntar `autoMemoryDirectory` a una carpeta del repo y hacer commit. Esta segunda opción es una deducción a partir de la documentación, no una recomendación oficial: revisar cómo encaja con la confianza del workspace.

### Gaps
- No hay documentación oficial sobre cómo se comporta la auto memory dentro de las sesiones en la nube de claude.ai/code, más allá de «not shared across… cloud environments».

---

## 6. Compactación (`/compact`, auto-compact): qué sobrevive

### Takeaway
Tras compactar, el CLAUDE.md de la raíz, las reglas sin `paths` y la auto memory **se releen del disco y se vuelven a inyectar**. Los CLAUDE.md de subcarpetas y las reglas con `paths:` se resumen con la conversación y solo vuelven bajo demanda. Las instrucciones dadas solo en el chat se pierden en el resumen.

### Cited Findings
- Tabla oficial «What survives compaction»: system prompt y output style siguen; «Project-root CLAUDE.md and unscoped rules: Re-injected from disk»; «Auto memory: Re-injected from disk»; las descripciones de skills se reconstruyen (v2.1.304 o posterior); el plan del modo plan se vuelve a inyectar; reglas con `paths:` y CLAUDE.md de subcarpetas se recargan bajo demanda; se releen hasta 5 archivos (los modificados más recientemente; los de más de 5.000 tokens vuelven solo como referencia); los cuerpos de skills invocadas se reinyectan con tope de 5.000 tokens por skill y 25.000 en total (las más antiguas se descartan); el contexto que añadieron los hooks se resume; los hooks SessionStart con fuente `compact` se vuelven a ejecutar — [Context window docs](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- «If a rule must persist across compaction, drop the `paths:` frontmatter or move it to the project-root CLAUDE.md.» — [Context window docs](https://code.claude.com/docs/en/context-window#what-survives-compaction)
- «If an instruction disappeared after compaction, it was given only in conversation… Add conversation-only instructions to CLAUDE.md to make them persist.» — [Memory docs](https://code.claude.com/docs/en/memory#instructions-seem-lost-after-compact)
- Auto-compact: salta al acercarse a la ventana configurada; se cambia con `/autocompact <tokens>` (p. ej. `500k`) o con una fila en `/config`. En la mayoría de los modelos actuales de 1M el valor automático ronda los 400K (v2.1.3xx) — [Context window docs](https://code.claude.com/docs/en/context-window#when-your-context-fills-up); [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- Compactación por inactividad: una conversación de más de 200K tokens que lleva ~54 minutos parada se compacta antes de que caduque la caché de 1 h. Se desactiva con `"idleCompaction": false`; el mínimo se cambia con `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md); [Best practices](https://code.claude.com/docs/en/best-practices)
- `/compact <enfoque>` («/compact keep the API changes…») sirve para elegir qué conserva el resumen; `/rewind` → «Summarize from here / up to here»; `/clear` entre tareas que no tienen que ver — [Context window docs](https://code.claude.com/docs/en/context-window); [Best practices](https://code.claude.com/docs/en/best-practices)
- Arreglos relevantes: v2.1.311 «Fixed Claude seeing stale MEMORY.md and CLAUDE.md content right after automatic compaction when those files were edited earlier in the session»; v2.1.309, un CLAUDE.md de subcarpeta por encima del límite provocaba compactaciones repetidas y ahora carga solo su principio — [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- Best practices: con ventanas de 1M y compactación automática, «running out is rare», pero cada petición reenvía toda la conversación (rebajada con la caché caliente y a precio completo cuando caduca) — [Best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- Como el CLAUDE.md de la raíz se vuelve a inyectar entero en cada compactación, un CLAUDE.md de ~15k tokens se paga otra vez después de cada compactación. Y, según la v2.1.335, puede ser el culpable que se nombre en un error «Autocompact is thrashing» si es lo que más contexto ocupa.

### Gaps
- Ninguna relevante.
