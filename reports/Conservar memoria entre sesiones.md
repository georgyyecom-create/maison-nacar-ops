# Ordena la memoria y empieza limpio

**Sí se puede pasar a una sesión nueva sin perder nada importante, pero solo si antes se ordena la memoria y se sube a la rama principal.** Una sesión nueva solo sabe lo que está en GitHub: el CLAUDE.md, los documentos y las skills. Hoy eso tiene dos problemas. El primero: el CLAUDE.md pesa 59 KB y la mitad es historia de joyas, calendarios y cojín. Además se contradice (temas «falta publicar» que ya se publicaron, el evento de Meta del formulario, el envío gratis). El segundo, más grave: **todo el trabajo desde el 7-nov está en la rama `claude/cool-cerf-l4p95s`, con 337 commits que no están en `main`**. Una sesión nueva clona `main` por defecto, así que arrancaría con la memoria de hace un mes. El plan tiene tres partes. Antes de cerrar, Claude rehace la memoria: un núcleo corto, archivos por tema, un archivo histórico, un bloque «Estado actual» nuevo y tus preferencias sacadas de la conversación. Después lo une a `main` y lo sube. Tú abres una sesión nueva en el mismo entorno y pegas un primer mensaje que te doy abajo. Lo que no se recupera es el archivo interno de la conversación (~320 MB), que vive en la máquina y desaparece con ella. Esta conversación sí seguirá en claude.ai para leerla.

## Una sesión nueva solo sabe lo que está en GitHub

Cada sesión en la nube arranca en una máquina nueva con **un clon limpio del repositorio** ([Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)). Lo que solo está en el disco de la máquina se pierde: archivos sin subir, el scratchpad y lo instalado a mano. La conversación es otra cosa. Se guarda en los servidores de Anthropic. Se puede leer subiendo en claude.ai o en la app, aunque esté compactada ([Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)). Pero la sesión nueva no la ve. Desde el móvil tampoco hay forma de «continuar» la vieja con otro contexto: `/resume` no existe en la nube y teleport exige un ordenador con la terminal (misma fuente).

El entorno sí se conserva. Las variables, los **secretos de red**, el acceso a la red y el script de instalación se aplican a todas las sesiones nuevas de ese entorno ([Cloud environments](https://code.claude.com/docs/en/cloud-environments.md)). Por eso hay que abrir la sesión nueva **en el mismo entorno**. Los conectores (Shopify, Meta, Make, Google) son de tu cuenta, no de la máquina. Deberían seguir funcionando, aunque esto no está comprobado en la documentación. Lo instalado a mano a mitad de sesión (Playwright, ffmpeg, hyperframes) **no pasa** a la sesión nueva salvo que esté en el script de instalación.

Lo que se pierde para siempre es el transcript interno (`~/.claude/projects/…/<sesión>.jsonl`, ~322 MB). Su formato es interno y cambia entre versiones ([Manage sessions](https://code.claude.com/docs/en/sessions)). No sirve como documento: lo valioso de él hay que extraerlo ahora y escribirlo en archivos.

## La sesión larga ya rinde peor que una limpia

Anthropic reconoce el «context rot»: **el modelo rinde peor cuanto más crece el contexto**. Cada compactación resume y pierde detalle. Su consejo es empezar una sesión nueva para cada tarea nueva ([blog de Anthropic](https://claude.com/blog/using-claude-code-session-management-and-1m-context)). Tras compactar solo vuelven enteros el CLAUDE.md de la raíz, unas pocas skills y archivos recientes. Lo que dijiste solo en el chat puede perderse ([Context window](https://code.claude.com/docs/en/context-window)).

El CLAUDE.md actual agrava el problema. Anthropic pide **menos de 200 líneas** y avisa de que los archivos largos «reducen el cumplimiento» ([Memory](https://code.claude.com/docs/en/memory)). El nuestro tiene 184 líneas, pero cada línea es un párrafo: unos 15.000 tokens que se pagan en cada mensaje. Si dos instrucciones se contradicen, Claude puede elegir una al azar (misma fuente). Hay estudios que muestran que el rendimiento baja al crecer el número de instrucciones: el mejor modelo solo acierta el 68 % con 500 a la vez ([IFScale](https://arxiv.org/abs/2507.11538)). También baja más con distractores del mismo tema ([Chroma](https://research.trychroma.com/context-rot)), como nuestras decenas de versiones de tema con IDs parecidos.

Un detalle técnico importa para el diseño. Importar archivos con `@ruta` **no ahorra nada**: se cargan siempre, junto al CLAUDE.md ([Memory](https://code.claude.com/docs/en/memory)). Lo que ahorra es nombrar la ruta en texto normal para que Claude la abra solo cuando haga falta. Por eso lo crítico (reglas legales, IDs del día a día, estado actual) debe quedarse en el núcleo. Un índice solo funciona si Claude decide abrir el archivo.

## Lo que hará Claude antes de cerrar esta sesión

Este es el patrón oficial: un núcleo corto siempre cargado, archivos por tema que se leen bajo demanda y un estado que **se reescribe, no se va añadiendo** ([Best practices](https://code.claude.com/docs/en/best-practices); [Anthropic, agentes de larga duración](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)).

| Paso | Qué queda |
|---|---|
| 1. Núcleo `CLAUDE.md` | 8–10 KB. Idioma y estilo, quién eres y tu objetivo, reglas fijas (skills de verdad, Ómnibus, nada de reseñas falsas, LSSI, nada de claims de salud), tabla de IDs vigentes, bloque **Estado actual** (máx. 15 líneas) e índice de archivos. |
| 2. Archivos por tema en `memoria/` | `SHOPIFY_TEMA.md` (cómo subir temas y trampas), `PEDIDOS_COD.md` (formulario → hoja → Make → Shopify → Dropi), `META_ADS.md` (reglas de corte, trucos de la API, una línea por campaña), `MASAJEADOR.md`, `CREATIVOS_IA.md`, `SKILLS.md`, `PROYECTOS_DORMIDOS.md` (licitaciones, servicios, suplementos) e `INDICE_DOCUMENTOS.md`. |
| 3. Archivo histórico | `memoria/ARCHIVO_HISTORICO.md` con joyas, Adviento, cojín y las versiones viejas de tema. Los 12 `.md` viejos de la raíz y `PRODUCT.md` (describe el cojín) pasan a `archivo/`. |
| 4. Contradicciones | Se resuelven las 18 detectadas. Donde no se sepa la verdad (¿publicaste la v4.2? ¿pegaste el Apps Script v2? ¿siguen las «4,9 · +1500»?), queda como **pregunta abierta** en Estado actual. No se inventa. |
| 5. Tus preferencias | Sacadas de tus ~766 mensajes, solo con cita literal: gastar pocos tokens, ir de uno en uno, imágenes 9:16 con lo importante en 4:5 centrado, la misma modelo en cada sesión de fotos, «quiero vender, no aprender», validar con skills en vez de darte la razón, presupuestos que no sean ridículos y cortes estrictos, «las reseñas las apago yo», sin apps si se puede a mano, copiar a fondo al que vende (Podaris, Serenium, Pievia), nada con estética de AliExpress. |
| 6. Regla de mantenimiento | «Al cerrar una tarea, reescribir Estado actual y mover lo superado al histórico.» |
| 7. Subir y unir a `main` | Commit, push y unión de la rama a `main`. **Sin esto, la sesión nueva no ve nada.** |
| 8. Repaso | Claude abre una sesión de prueba (o un subagente) que solo lee el repo y comprueba que responde bien: qué campaña está activa, cómo entra un pedido, qué tema falta publicar. |

Opcional: copiar el transcript comprimido a tu Google Drive como copia de seguridad. No sirve para trabajar, pero no se pierde.

## Lo que haces tú, desde el móvil

Primero, contesta las preguntas abiertas que Claude te deje (son 3 o 4, de sí o no). Después, en claude.ai/code, abre una **sesión nueva con el mismo repositorio, rama `main` y el mismo entorno**. No archives ni borres la vieja: archivarla no deja escribir, pero se puede leer y desarchivar ([Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)). Si la borras, se pierde para siempre. Primer mensaje:

```
Sesión nueva. Lee CLAUDE.md y el bloque «Estado actual». Abre memoria/INDICE_DOCUMENTOS.md y los archivos de memoria/ que toquen a lo que hay pendiente. Luego dime en 5 líneas: qué está activo, qué falta mío y qué harías hoy. No cambies nada todavía.
```

Si en algún momento falta algo, no lo expliques otra vez de memoria. Dile: «búscalo en la sesión vieja», o pega el trozo de la conversación vieja. Y pídele que lo apunte en el archivo de memoria que toque. Si te vuelve a pedir una clave que ya diste, avísale: los secretos guardados en el entorno ya deberían estar.

## Conclusión

El riesgo real no es perder la conversación. Esa sigue en claude.ai. El riesgo es que la sesión nueva lea una memoria vieja o liosa y actúe con seguridad sobre datos falsos: un tema que no está publicado o un evento de Meta que ya no existe. Por eso lo decisivo es ordenar, quitar contradicciones y unir a `main`, no copiar el chat. A partir de ahora, la costumbre que evita repetir esto es simple: una sesión por tema grande (por ejemplo, «campaña de Navidad» o «pedidos contra reembolso») y, al cerrarla, «actualiza Estado actual y sube a main». No hay cifra oficial de cuándo una sesión es «demasiado larga». Esta, con casi un mes y cientos de MB, pasó ese punto hace tiempo.
