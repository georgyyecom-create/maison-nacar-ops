# Auditoría de la memoria del proyecto (3-dic-2026, solo lectura)

Fuentes: archivos locales del repo `/home/user/maison-nacar-ops` (rutas citadas como fuente) y el transcript `/root/.claude/projects/-home-user-maison-nacar-ops/3958263b-c4f3-563a-b41a-3a14860b8d16.jsonl`. No se ha editado nada salvo este archivo.

## 1. Contenido de CLAUDE.md: qué hay y cuánto pesa cada parte

### Takeaway
CLAUDE.md pesa 59.428 bytes en 184 líneas (algunas líneas de más de 4 KB). Aproximadamente la mitad es historia ya obsoleta (joyas, calendarios, cojín, cadenas de versiones de tema) y solo ~20 % describe el negocio activo (masajeador, Navidad, flujo contra reembolso). Las reglas permanentes están repartidas entre secciones con nombre de fecha, y la sección «Visión a largo plazo» guarda en realidad ~11 KB de bitácora de temas.

### Cited Findings
- Tamaño: 59.428 B, 184 líneas; 124 commits han tocado CLAUDE.md — [CLAUDE.md](/home/user/maison-nacar-ops/CLAUDE.md), `git log -- CLAUDE.md`.
- Bytes por sección (medido con awk sobre los `## `):
  | Sección | Bytes | Clasificación |
  |---|---|---|
  | Negocio | 628 | Obsoleta (joyas), salvo «no es autónomo» y «no mezclar cuentas» |
  | Precios y oferta (nov) | 514 | Obsoleta |
  | Productos de anuncio | 858 | Obsoleta |
  | Meta | 3.474 | ~600 B IDs vigentes (portfolio, cuenta, píxel, página, IG); ~400 B reglas de corte reutilizables; ~2,4 KB historia de campañas 1–3 de joyas |
  | Tema Shopify | 4.014 | ~1,2 KB trucos técnicos vigentes (themeDuplicate + `processing`, `updatedAt`, `"default": ""`, `header` rechazado, `{ }` en Liquid, operaciones bloqueadas); ~2,8 KB versiones v20.x de joyas |
  | Reglas fijas | 2.533 | Permanente (~2 KB); ~0,5 KB específico de joyas |
  | Calendario | 112 | Pasado (BF, CM) salvo 14-dic / 6-ene |
  | Estado y plan (7-nov) | 733 | Obsoleta |
  | Nuevo rumbo (14-nov) | 4.914 | Proyecto dormido (servicios, licitaciones, instaladoras) |
  | Calendarios de Adviento | 3.625 | Obsoleta, salvo «Playwright: bloquear siempre el píxel» (~150 B, permanente) |
  | Skills: una por función | 2.783 | Permanente (podría resumirse) |
  | Criterios para elegir producto | 546 | Permanente |
  | Zentia (17-nov) | 2.460 | Mayormente obsoleta (cojín v3/v4); vigentes logo (~400 B) y truco de subida `theme_bash`/`theme_commit` (~300 B) |
  | Lanzamiento Zentia (18-nov) | 7.648 | ~1 KB vigente (dominio, cuenta/píxel pasan a Zentia, Dropi no envía a Canarias, IG restringida hasta 19-dic); resto historia del cojín |
  | Visión a largo plazo (19-nov) | 12.191 | ~1 KB visión (permanente); ~2,5 KB datos vigentes del masajeador (producto, handle, variante, descuentos, almohadilla, PDF); ~8,5 KB bitácora v2.3–v3.5 obsoleta y mal archivada aquí |
  | 26-nov | 12.228 | ~9 KB estado actual (COD propio, Apps Script, Make, hoja, campañas BF/Navidad, inventario CONTINUE, primer pedido); ~3 KB bitácora v3.6–v4.1 y Releasit ya superados |
- Estimación de cubos (aprox., sobre 59 KB):
  - Reglas y preferencias permanentes: ~7 KB (12 %).
  - IDs y hechos técnicos vigentes: ~4 KB (7 %).
  - Estado actual de Zentia/masajeador/Navidad/flujo COD: ~12 KB (20 %).
  - Proyecto dormido (servicios/licitaciones/visión suplementos): ~5–6 KB (9 %).
  - Historia obsoleta (joyas, Adviento, cojín, versiones de tema): ~30 KB (50 %).
- La cabecera sigue siendo «Maison Nácar · memoria del proyecto» y «Negocio» describe la joyería, aunque la tienda ya es Zentia Descanso (zentiadescanso.com, tema Zentia publicado) — [CLAUDE.md](/home/user/maison-nacar-ops/CLAUDE.md) líneas 1–8 y sección «Lanzamiento Zentia España (18-nov)».

### Inferences
- Una sesión nueva lee primero la joyería y tiene que llegar al final del archivo para saber qué está vivo; el contexto ocupado (~15–17 k tokens) se paga en cada turno.
- El orden es cronológico de anexión, no temático: los datos vigentes del masajeador están dentro de «Visión a largo plazo».

### Gaps
- Las cifras por cubo son estimaciones manuales sobre el tamaño de cada sección, no un recuento línea a línea.

## 2. Otros documentos y si CLAUDE.md los cita

### Takeaway
Hay 24 .md en la raíz, 13 en `marca/zentia/`, 8 en `servicios/`, más `competencia/`, `viabilidad/`, `reports/` y 11 carpetas en `research_notes/`. CLAUDE.md cita bien los de joyas y los del flujo COD, pero no cita casi nada del masajeador ni de la investigación reciente.

### Cited Findings
- Raíz citados desde CLAUDE.md: `CAMPANA_ADVIENTO_PLAN.md`, `CHECKLIST_LANZAMIENTO_ZENTIA.md`, `CREATIVOS_ZENTIA.md`, `ESTRATEGIA_ANUNCIOS_ZENTIA.md`, `ESTRATEGIA_PRECIO_OFERTA_MARCA.md`, `LANZAMIENTO_META.md`, `PLAN_TIENDA_OFERTA.md`, `PROMPTS_ADVIENTO.md`, `PROMPTS_CREATIVOS_ADS.md`, `PROMPTS_FOTOS_TIENDA_V20.md`, `PROMPTS_ZENTIA.md`, `TRASPASO_ZENTIA.md` — [CLAUDE.md](/home/user/maison-nacar-ops/CLAUDE.md) (grep de nombres).
- Raíz NO citados (todos de joyas o cojín, obsoletos): `CAMPANA_2_NOV.md`, `DISENO_TIENDA_V20.md`, `GUIA_MONTAJE.md` («Atelier Oro Madrid», aún más antiguo), `PLAN_ANUNCIOS_META.md`, `PROMPTS_FICHAS_PRODUCTO_ESTRELLA.md`, `PROMPTS_GALA_PUNTOS_LUZ.md`, `PROMPTS_IMAGENES_TIENDA.md`, `PROMPTS_PUNTOS_DE_LUZ.md`, `PROMPTS_ZENTIA_FICHA.md`, `PROMPTS_ZENTIA_FOTOS_SECCIONES.md`, `PROMPT_LEGAL_CHAT_NAVEGADOR.md`, `PRODUCT.md` — [raíz del repo](/home/user/maison-nacar-ops).
- `PRODUCT.md` es un esquema de la skill impeccable (ya retirada) y describe el cojín «Kit Dormir de Lado»: obsoleto y engañoso para una sesión nueva — [PRODUCT.md](/home/user/maison-nacar-ops/PRODUCT.md).
- `marca/zentia/` citados: `EMAILS_ZENTIA.md`, `PEDIDOS_GOOGLE_SHEETS.md`, `PEDIDOS_GOOGLE_SHEETS_V2.md`, `PIXEL_LEAD_COD.md`, `POLITICAS_ZENTIA.md`, `PROMPTS_MASAJEADOR.md`, `ads/masajeador/video-v1/montaje.py`. NO citados (y vigentes o recientes): `CREATIVOS_MASAJEADOR_BF.md`, `ESTRATEGIA_MASAJEADOR_BF.md`, `MENSAJES_ZENTIA.md` (WhatsApp/respuestas rápidas), `SOCIAL_NAVIDAD.md` (3-dic), `VIDEO_V1_REGALO.md` (vídeo N1 «POV madre»), `PROMPT_VIDEO_A9_OMNI.md`, `PROMPTS_A10_A11_BF.md` — [marca/zentia](/home/user/maison-nacar-ops/marca/zentia).
- `servicios/`: citados `INVESTIGACION_GLOBAL_NEGOCIOS_ONLINE.md`, `INVESTIGACION_NEGOCIO_INSTALADORAS.md` y el CSV de El Ejido; no citados `GUION_LLAMADA_INSTALADORAS.md`, `MENSAJES_WEBS.md`, `PROMPTS_PISO_AMUEBLADO.md`, `PROMPT_INVESTIGACION_*.md`, `WHATSAPP_PERFIL_Y_CATALOGO.md` — [servicios](/home/user/maison-nacar-ops/servicios).
- `licitaciones/`: `scan.py`, `to_rows.py`, `viabilidad.py` citados; `competencia.py`, `index.html`, `licitaciones.json` no — [licitaciones](/home/user/maison-nacar-ops/licitaciones).
- `research_notes/`: solo se cita «Prompts para Google Flow UGC». Sin citar: «Clics vacíos Meta público 40», «Creativos en vídeo y Andrómeda», «Cómo buscan producto los dropshippers», «Marca DTC con recurrencia», «Por qué no vende la tienda», «Producto país y test con 600 euros», «Videos IA realistas», «Videos ecommerce»; «Filtrado de productos» está vacía. `reports/` tiene 5 informes finales que tampoco se citan — [research_notes](/home/user/maison-nacar-ops/research_notes), [reports](/home/user/maison-nacar-ops/reports).
- `viabilidad/` (`ZENTIA_VIABILIDAD.md`, `ZENTIA_AVATARES_ANGULOS.md`, `COJIN_OFERTA.md`) y `competencia/` (15 informes fechados) sin citar — [viabilidad](/home/user/maison-nacar-ops/viabilidad), [competencia](/home/user/maison-nacar-ops/competencia).

### Inferences
- Falta un índice de documentos: lo útil hoy (masajeador, Navidad, social, informes de research) es justo lo que no está enlazado; lo enlazado es mayoritariamente de joyas.

### Gaps
- No se leyó el cuerpo de cada documento, solo los títulos; no se verificó si su contenido está al día.

## 3. `.claude/` y otros elementos de configuración relevantes para la memoria

### Takeaway
No hay memoria automática (`memory/`) ni CLAUDE.md de usuario ni hooks: todo descansa en el CLAUDE.md del repo. Hay restos de la skill retirada impeccable.

### Cited Findings
- `.claude/settings.json`: permisos amplios (Bash, Edit, Write, Skill, Artifact, `mcp__Shopify`, lecturas de Meta) y variables de telemetría; sin hooks (ni SessionStart) — [.claude/settings.json](/home/user/maison-nacar-ops/.claude/settings.json).
- 41 skills en `.claude/skills/` (coinciden con la tabla «Skills: una por función» más `last30days` y `logo-design`, que no aparecen en la tabla) — [.claude/skills](/home/user/maison-nacar-ops/.claude/skills).
- `.agents/skills/find-skills` duplica `find-skills` de `.claude/skills/`; `skills-lock.json` (8 KB) registra versiones — [.agents](/home/user/maison-nacar-ops/.agents), [skills-lock.json](/home/user/maison-nacar-ops/skills-lock.json).
- `.impeccable/` (mocks, questions, review, surfaces) sigue en el repo aunque CLAUDE.md dice que impeccable se quitó y que `~/.impeccable` se borró el 26-nov — [.impeccable](/home/user/maison-nacar-ops/.impeccable), CLAUDE.md sección Skills.
- No existe `/root/.claude/projects/-home-user-maison-nacar-ops/memory` ni `/root/.claude/CLAUDE.md` (comprobado con `ls`).
- Las skills propias `competencia`, `creativos`, `cro-ficha`, `diagnostico-anuncios` ya están reescritas para Zentia/masajeador (según su descripción en la lista de skills y CLAUDE.md 26-nov): son memoria temática que ya funciona.

### Inferences
- Un hook SessionStart podría imprimir el «estado actual» corto, pero no es imprescindible si el núcleo de CLAUDE.md es breve.

### Gaps
- No se revisó el contenido interno de cada skill propia para ver si duplica reglas de CLAUDE.md.

## 4. Hechos contradictorios u obsoletos

### Takeaway
Hay al menos 15 contradicciones o pendientes caducados, sobre todo en versiones de tema «falta publicar» que luego se publicaron, el gasto de envío, el descuento del pack y el evento de Meta del formulario.

### Cited Findings (todas en [CLAUDE.md](/home/user/maison-nacar-ops/CLAUDE.md))
1. «Tema publicado: v20.13» en «Tema Shopify»: falso; la tienda ya es Zentia y el tema publicado es de la rama Zentia (v4.1 o anterior; la v4.2 está pendiente).
2. Cadena «falta publicar» caducada: v2.4, v2.5, v2.6, v2.7, v3.5, v3.7, v3.8, v3.9, v4.0 y v4.1 aparecen como «falta publicar», pero entradas posteriores las citan como «publicada» (p. ej. v4.0 = «duplicado de la v3.9 publicada»; v4.1 = «duplicado de la v4.0 publicada»; v3.6 «el dueño publicó la v3.6»). Solo la v4.2 (210676384084) sigue pendiente según la última entrada.
3. Perfil de envío Zentia: 17-nov «4,95 € si < 50 €»; 17-nov noche «gratis ≥ 40 €»; 24-nov «4,95 € hasta 59,99 €, gratis desde 60 €». La vigente parece la de 60 €.
4. Descuento 2372932763988: 24-nov «9,95 €/ud con mínimo 2 → pack 79,90 €»; después «14,95 €/ud» (pack 69,90 €). Se conservan ambas.
5. Nombre del pack: «Kit Cervical Relax» (24/25-nov) → «Pack Navidad» (30-nov); la foto de portada aún dice «Kit Cervical Relax».
6. Releasit: instalado el 22-nov (v2.7) y desactivado el 26-nov (COD propio); la entrada del 22-nov no avisa de que está superada.
7. Evento del formulario COD: 26-nov «enviar = Purchase con píxel personalizado»; 3-dic «debe mandar Lead»; versión en disco (commit 770673d) «el píxel personalizado NUNCA se creó». La campaña masajeador del 26-nov dice «compra con píxel (Purchase del formulario COD vía píxel personalizado)», lo que contradice que nunca existió.
8. Make: 3-dic (tarde) «→ facebook-conversions-api Purchase» y 3-dic (noche) «quitado el paso de Meta». Las dos líneas conviven.
9. «Pendiente del dueño: pegar el Apps Script v2 y publicar el tema v4.2»: sin confirmar si ya se hizo.
10. Regalo del antifaz: «1-dic: quitar el regalo»: fecha pasada y el cojín ya no se vende; sin constancia de que se hiciera.
11. «Reglas fijas: las estrellas 4,9 (368) de `aom.rating` hay que quitarlas: pendiente» (joyas) y varias alertas de reseñas falsas en Zentia («4,9 · +1500», 9 bloques «Reseña» inventados): no consta el estado final en la ficha actual (27-nov: «la ficha publicada SIGUE mostrando 4,9 · +1500»).
12. «Estado y plan (7-nov) · Pendiente» (repo GitHub, 15–25 creativos antes del 20-nov, tienda v20…): caducado.
13. «Calendario»: BF 27-nov y CM 30-nov pasados; el plazo vigente es «pedidos antes del 16-dic» (barra de Navidad), no «último pedido 14-dic».
14. «Negocio»: Yehwang, precios de joyas, «Producto: acero inoxidable…»: el proveedor actual es Dropi (y Dropify en Shopify).
15. «Zentia (17-nov) · Pendiente: guía PDF a los packs, política de 60 noches»: la guía es del cojín; la del masajeador ya existe (PDF en Shopify Files). La «política de 60 noches» choca con la garantía de 30 días del masajeador.
16. Campaña masajeador BF (26-nov): «Canarias no excluidas»; campaña de Navidad: «España sin Canarias/Ceuta/Melilla» (bien, pero conviene dejar solo la regla vigente).
17. Tarea programada «Radar de licitaciones · revisión diaria» (trig_01JBReNy13KzZTYkLdxoGx7W): no consta si sigue activa; si el proyecto está dormido, consume sesiones a diario.
18. Encabezado de sección «Zentia (17-nov-2026, marca de descanso en el Shopify de Maison Nácar)» y tema «v20.19» como base: superado (la tienda entera es Zentia).

### Inferences
- La causa común es el formato de bitácora: se añade la nueva línea sin tachar ni corregir la anterior. Un bloque «Estado actual» que se reescribe (no se anexa) evitaría casi todas.

### Gaps
- No se consultó Shopify ni Meta para confirmar qué tema está publicado hoy ni el estado real de reseñas, descuentos o tareas programadas (la auditoría era solo de archivos).

## 5. Transcript y preferencias del dueño que no están en CLAUDE.md

### Takeaway
El transcript pesa ~322 MB (322.066.729 B) con 5.523 líneas «type":"user"» (la mayoría resultados de herramientas) y ~766 mensajes de texto del dueño. Varias preferencias recurrentes no están escritas en CLAUDE.md.

### Cited Findings (fuente: transcript, mensajes de texto del dueño filtrados con jq/grep; fecha entre paréntesis)
1. Ahorrar tokens: «hace esos cambios intentando gastar los menos tokens posibles» (8-nov); «Hazlo sin gastar muchos tokens, pero hazlo bien» (9-nov); «hazlo tú desde aquí sin gastar muchos tokens» (20-nov). No está en CLAUDE.md.
2. Ir de uno en uno con prompts de imagen: «no quiero que me hagas ahora todos los prompts de las ideas, vamos a ir uno a uno» (9-nov).
3. Formato de imágenes: «siempre 9/16 pero con la información en 4/5 en el centro, para que … recorte solo» (9-nov). En CLAUDE.md solo aparece para los anuncios del masajeador.
4. Coherencia de modelo en sesiones de fotos: «la sesión de fotos tiene que ser siempre la misma … pongo de referencia la primera imagen de portada para que siempre sea la misma mujer» (8-nov). Solo parcialmente recogido (joyas idénticas).
5. Quiere vender, no «aprender»: «No quiero aprender más … Lo que quiero es ganar dinero» (16-nov); «no quiero testeos a lo tonto o para aprender … quiero vender» (18-nov).
6. Decisiones basadas en skills, no en su opinión: «no porque yo lo diga. Quiero que uses las skills para ver si realmente es buena idea» (16-nov); «quiero que utilices skills para ver qué opinas» (24-nov). CLAUDE.md tiene la regla de skills pero no este matiz (validar sus hipótesis, no darle la razón).
7. Presupuestos de prueba no ridículos: «con 12 euros al día no voy a hacer nada» (18-nov); necesita «reglas estrictas de apagado» (18-nov).
8. Automatizar sin pedir permiso: «no me gusta tener que estar aceptando todo el rato» (17-nov). Recogido solo como detalle de permisos.
9. Copiar al competidor que funciona, a fondo: «quiero que me hagas una tienda prácticamente parecida a la suya … la de Podaris» (24-nov); «mires muy bien Serenium … y hagas un mix» (25-nov). Coherente con «No inventar», pero los referentes concretos (Podaris, Serenium, Pievia) no están como regla.
10. Reseñas: «las reseñas las apago yo, eso no lo toques» (26-nov y 30-nov). No está en CLAUDE.md como regla de no tocar.
11. Sin apps de terceros si se puede hacer a mano: «no depender de ninguna app, haré los pedidos a mano mejor» (26-nov); «Ahora no quiero añadir ninguna aplicación extra» (9-nov). La decisión COD está, la preferencia general no.
12. Diseño: no recortar fotos (recogido 22-nov), pero también «no me gustan … imágenes como muy de revista … más estéticas» (11-nov, joyas) y «el banner de Black Friday sigue pareciendo de AliExpress» (22-nov): rechazo de estética «AliExpress» y de exceso de colores/texto (30-nov, recogido solo en la v4.0).
13. Delegación a otros chats/navegador: «No quiero que me haga preguntas, sino que lo haga y ya está» (20-nov), al preparar .md para su otro chat con navegador: preferencia de instrucciones autoejecutables.
14. Pide explicaciones directas: «Explícame directamente» (14-nov). Encaja con «respuestas cortas».
15. Herramientas de vídeo/imagen que ya tiene: tokens de CapCut para Seedance (21-nov), Gemini Pro, Google Flow, ordenador potente para modelos locales (30-nov). Solo Gemini y Flow están en CLAUDE.md.
16. Investigar skills nuevas actualizadas antes de tareas grandes: «quiero que hagas una búsqueda de skills lo más actualizada posible» (30-nov); «busca si hay alguna skill … muy popular y usada» (20-nov).
17. Urgencia real en la oferta: «tiene que parecer que es exclusiva de ahora» (8-nov) y «Que tengan urgencia a la hora de comprar» (30-nov). Compatible con Ómnibus/sin contadores falsos.
18. Plan de capitalización y frustración: «Por qué nunca nos sale, algún día podré ganar algo de dinero» (29-nov): contexto emocional útil (ser honesto y concreto, no vender humo).
- Nota: el 9-nov pidió tachados inventados («quien va a denunciar si nadie lo sabe de antes, hazlo y punto») y se rechazó; CLAUDE.md ya recoge el rechazo.

### Inferences
- Las preferencias 1, 2, 5, 6, 10, 11 y 13 son de alto valor y caben en 6–8 líneas del núcleo.

### Gaps
- Solo se analizaron mensajes de texto plano (no los que traen imágenes o adjuntos en array) y solo con palabras clave; puede haber más preferencias expresadas de otra forma. No se buscaron en el transcript los mensajes de Claude.

## 6. Propuesta de reestructuración

### Takeaway
Pasar de un CLAUDE.md de 59 KB a un núcleo de ~8–10 KB (≤ 150 líneas, ~2,5 k tokens) con reglas, IDs vigentes y un bloque «Estado actual» que se reescribe, más archivos temáticos importados con `@ruta` solo los que hacen falta siempre, y el resto enlazados y un archivo histórico.

### Cited Findings
- El núcleo actual mezcla los 5 cubos medidos en la sección 1 (50 % obsoleto) — [CLAUDE.md](/home/user/maison-nacar-ops/CLAUDE.md).

### Inferences (propuesta concreta)
**CLAUDE.md núcleo (objetivo 8–10 KB):**
1. Idioma y estilo (español, corto, móvil, ahorrar tokens, explicar directo).
2. Quién es el dueño y su objetivo (capitalizarse; visión suplementos en 2 líneas; no autónomo).
3. Reglas fijas (skills de verdad y decir cuáles; no inventar/copiar al que vende; sin reseñas ni tachados falsos, Ómnibus, LSSI, Meta sin claims de salud; reseñas las toca el dueño; sin apps si se puede a mano; Playwright con píxel bloqueado; Meta escribe con permiso).
4. IDs vigentes en tabla: tienda, dominio, tema publicado y pendiente, producto/variante/handle del masajeador y almohadilla, descuentos activos, perfil de envío, cuenta/píxel/página/IG, hoja de Google, escenario de Make, webhook, conexiones.
5. **Estado actual (se reescribe, no se anexa)**: campaña activa y su corte, último tema, pendientes del dueño con fecha, pedidos.
6. Índice de archivos temáticos (una línea cada uno).

**Archivos temáticos nuevos (en `memoria/` o `docs/`):**
- `memoria/SHOPIFY_TEMA.md`: método de subida (themeDuplicate, `processing`, `theme_bash`/`theme_commit`, URL, `updatedAt`), trampas de Liquid/esquema, límite de 20 temas, lista de versiones solo con la vigente y la pendiente.
- `memoria/PEDIDOS_COD.md`: flujo formulario → Apps Script → hoja → Make → borrador → WhatsApp → Shopify «Marcar como pendiente» → Dropi contrareembolso; columnas de la hoja; qué NO hacer (`draftOrderComplete` por API); fuente única de la Compra en Meta. Puede absorber o enlazar `marca/zentia/PEDIDOS_GOOGLE_SHEETS_V2.md` y `PIXEL_LEAD_COD.md`.
- `memoria/META_ADS.md`: cuenta/píxel, reglas de lanzamiento y corte (consolidadas), trucos de API (creatividad de una imagen, error #1815589, `explore` obsoleto, `frequently_in`), lecciones (Reels de IG = toques sin querer, cookies, mirar Clarity/hoja) y bitácora resumida de campañas Zentia (una línea por campaña con gasto y resultado).
- `memoria/MASAJEADOR.md`: producto, oferta y precios, descuentos, competencia de referencia (Pievia, Velluto, Podaris, Serenium), ficha y secciones, creativos vigentes (enlace a `CREATIVOS_MASAJEADOR_BF.md`, `SOCIAL_NAVIDAD.md`, `VIDEO_V1_REGALO.md`).
- `memoria/CREATIVOS_IA.md`: reglas de imagen y vídeo (Gemini, Flow, vídeo 9:16, montaje, 9:16 con 4:5 centrado, misma modelo de referencia, etiqueta IA decidida).
- `memoria/SKILLS.md`: la tabla de skills (hoy 2,8 KB en el núcleo).
- `memoria/INDICE_DOCUMENTOS.md`: qué hay en `research_notes/`, `reports/`, `competencia/`, `viabilidad/`, `servicios/`, `licitaciones/` y para qué sirve.
- `memoria/PROYECTOS_DORMIDOS.md`: servicios, licitaciones (y estado de la tarea programada del radar), visión de suplementos, criterios de producto (o criterios al núcleo).

**Archivo histórico `memoria/ARCHIVO_HISTORICO.md`** (no se importa, solo se enlaza): Maison Nácar joyas (negocio, precios, conjuntos, campañas 1–3, tema v20.x), calendarios de Adviento, cojín de rodillas (temas v2.x, Releasit, campañas BF del cojín), versiones de tema Zentia v2.3–v4.1, contradicciones resueltas. Mover también a `archivo/` los .md de raíz de joyas y cojín no citados (12 archivos) y `PRODUCT.md`.

**Mantenimiento:**
- Regla en el núcleo: «al cerrar una tarea, reescribir Estado actual (máx. 15 líneas) y mover lo superado al histórico; no anexar bitácora al núcleo».
- Opcional: hook SessionStart que muestre `Estado actual` y la fecha de la última actualización (skill `session-start-hook` o `update-config`).
- Borrar o archivar `.impeccable/` y el duplicado `.agents/skills/find-skills`.

### Gaps
- La división exacta en archivos depende de si el dueño prefiere pocos archivos grandes o muchos pequeños; no se le ha preguntado.
- No se ha verificado si Claude Code de este entorno resuelve `@imports` en CLAUDE.md; si no, los temáticos deben enlazarse como rutas y leerse bajo demanda.
