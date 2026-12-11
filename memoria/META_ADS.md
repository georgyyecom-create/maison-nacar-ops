# Meta Ads · Zentia (3-dic-2026)

## Cuentas
- Portfolio «Maison Nácar» (4435821363365536). Cuenta publicitaria **963612299940558** (EUR, Madrid). Píxel **1097392456530786**.
- Página de Facebook 1385865237950664 e IG 17841414544553605 (zentia_descanso; compartir enlaces restringido hasta el 19-dic: no poner enlaces en los textos de IG).
- No usar: cuenta Zentia Strips (38382984761301065, USD), @zentiastrips, catálogo pknpca-cw.
- Shopify → Eventos de clientes: Facebook & Instagram (servidor + web, «Optimizado»: dejarlo así; «Siempre activo» ignora las cookies) y Microsoft Clarity («Siempre activo»: se aconsejó pasarlo a Optimizado, decide el dueño).
- Escrituras en Meta (crear, activar, cambiar): solo con el sí del dueño.

## Campaña activa: Navidad
- «Nueva campaña de Ventas» (120252860259030623), conjunto «Campaña Navidad» (120252860259050623): 30 €/día desde el 3-dic 07:00, compra con píxel, 40–65 sugerencia A+A, España sin Canarias/Ceuta/Melilla, solo móvil; FB feed, Stories y Reels + IG feed, Stories y Explorar.
- Anuncios (CTA «Pedir ahora», UTM `utm_campaign=zn-navidad`, Advantage+ creative apagado): N1 vídeo POV madre (120252860466380623), N2 post-it (120252860466680623), N3 6 vs 2 (120252860466910623).
- Día 1 cerrado (3-dic): 30,19 €, 2.001 impresiones, 56 clics (CTR 4,2 %, CPC 0,54 €, CPM 15 €), frecuencia 1,2. N1 2,00 € / 2 clics; N2 26,01 € / 46 clics / 0 pedidos; N3 2,18 € / 8 clics / 1 pedido (#1004). Meta cuenta 2 compras (duplicado del CAPI de Make). Hoja: 1 pedido real; Clarity: 38 visitas de Meta.

## Clarity (API conectada el 3-dic)
- Token en Network secrets (`www.clarity.ms`, Bearer). `GET https://www.clarity.ms/export-data/api/v1/project-live-insights?numOfDays=1|2|3` (+ `dimension1..3`: Source, Device, Browser, OS, Country, Campaign, URL…). **Máx. 10 llamadas al día y solo los últimos 1–3 días**: guardar cada resultado.
- Día 1 (3-dic): 38 sesiones de Meta en móvil (≈ los 38 clics: los clics llegan), scroll medio ~20 %, ~30 s activos, 1 página por sesión, 0 clics de rabia o muertos. **26 % de las sesiones de Meta con errores de JavaScript** (sin identificar).
- Últimas 24 h (consulta 4-dic): 25 sesiones de Meta, scroll medio **11 %** en móvil, 0 clics de rabia, muertos o con error. Por anuncio: N3 7 ses., scroll ~23 %, ~26 s activos, sin errores · N2 17 ses., scroll ~8 %, ~10 s activos, 5 con error · N1 2 ses., scroll ~18 %, ~40 s, 2 con error. Errores JS en el 21 % de las sesiones, pero nadie hace clic en ellos: no bloquean. Lo que falla es la primera pantalla.

- 4-dic: **N2 pausado** con el sí del dueño (38,82 €, 53 clics, 0 pedidos; superó 2 × el coste por pedido de equilibrio y llevaba un «-50 %» que no es real).

- 4-dic: 26,28 € (N2 14 € antes de pausar, N3 11,65 €, N1 0,63 €), 0 pedidos. 5-dic (parcial): 9,92 €, 0 pedidos. Total campaña ~66,5 €, 1 pedido. N3 CTR 4,6 → 3,0 → 2,2 %, CPC 0,31 → 1,07 €. N1 casi no se entrega. Del margen de 40 € de N1+N3 desde el 4-dic quedan ~17,8 €.

- 5-dic: N3 pausado (sí del dueño); el vídeo N1 queda solo, corte 40 €. 5-dic 24,56 €, 6-dic (parcial) 11,53 €. Total campaña ~92,6 €, 1 pedido. N1 solo: 21,64 €, 28 clics, 0 pedidos.
- Clarity 5–6 dic: 54 sesiones Meta, scroll medio 16 %; N1 ~14 % y ~16 s activos; N3 ~22 % y ~59 s. En la barra publicada sigue «Pack Navidad -50%» (falso) y «4,9 · +1500 opiniones verificadas» (falso, avisado). Tema v4.4 duplicado (210845204820) para la primera pantalla, sin cambios aún.

## Reglas de decisión (acordadas)
- Días 1–3 no tocar. Revisar el 5-dic por la noche.
- Escalar +20 % cada 48 h si hay ≥3 pedidos y el coste por pedido de la hoja es < 15 € (margen para rechazos COD).
- Corte de la campaña (4-dic): a 45,53 € gastados había 1 pedido (#1004). Desde el 4-dic, N1+N3 tienen 40 € (2 × equilibrio) para sacar el 2.º pedido; si no llega, se para la campaña.
- Apagar un anuncio si gasta 2 × el coste por pedido de equilibrio (~40 €) sin pedidos, o si CTR < 0,8 % o si gasta mucho sin pedidos al día 3 (vigilar N2). Vigilar frecuencia > 3.
- FB Reels: quitar si < 20 % de los clics llegan a la web.
- Contar pedidos en la **hoja**, no en Meta (cookies y duplicados).
- Propuesta (Marc Llopis, `research_notes/marc_llopis_tiktok.md`), pendiente del sí del dueño: juzgar por el coste por pedido del **conjunto**, no apagar un anuncio solo por no tener pedidos atribuidos; los recambios, en un **conjunto nuevo**, sin meterlos en el que funcione; frecuencia > 2,5 como aviso.

## Reglas de montaje que funcionan
- Imagen única; Advantage+ creative apagado; sin Audience Network, sin Reels de IG (toques sin querer: 0–4 % llegaban a la web).
- Si la imagen cambia por ubicación, la API deja el anuncio sin imagen y da error #1815589: usar creatividad de UNA imagen con `object_story_spec.link_data` (9:16; Meta recorta al centro en feed).
- Las ubicaciones antiguas `frequently_in` las reinyecta la API.
- Excluir Canarias: no hay clave de región fiable por API; el formulario ya rechaza sus CP.

## Historial resumido
- Joyas Maison Nácar (nov): ~270 € sin ventas. Cojín Zentia: ~122 € sin ventas. Masajeador BF (27–28-nov): 48 €, 0 pedidos (CPM de Black Friday 27–58 €). Navidad: primera venta el 3-dic.
- Lecciones: los anuncios sí consiguen clics (CTR 2–5 %); el problema era la página y la confianza. Los mayores de 55 se llevan mucho gasto.
- Detalle: `memoria/ARCHIVO_HISTORICO.md`, `reports/Clics vacíos Meta público 40.md`, `reports/Creativos en vídeo y Andrómeda.md`.

## Plan test Reyes (9-dic) · reglas de corte y escalado
- 1 campaña Ventas, 1 conjunto (amplio, 35–65, España peninsular + Baleares, Advantage+ ubicaciones), **33 €/día**, **límite de gasto de campaña 100 €**. Optimiza a Compra.
- 5 anuncios: comentarios v4 · plastilina gancho dato (h3) · plastilina gancho regalo (h2) · estático «¿No sabes qué regalarle a tus padres?» · estático «Fisio frente a sofá». Reserva: «No lo compres si…», plastilina h4.
- Margen pack ~34 € = CPA de equilibrio. Con CPC 0,54–0,79 € hace falta convertir ~1,6–2,3 %.
- Reglas automáticas de Meta (solo con métricas que no dependen de cookies):
  - Anuncio: gastado > 17 € y CTR de enlace < 0,8 % (vida) → apagar.
  - Anuncio: gastado > 25 € y CPC de enlace > 1,20 € (vida) → apagar.
- Reglas a mano cada mañana (pedidos de la hoja y Shopify, no de Meta):
  - Anuncio con ≥ 51 € (1,5× margen) y 0 pedidos → apagar.
  - Campaña al llegar a 100 € con < 2 pedidos → apagar todo y revisar oferta/producto.
  - Nada se toca las primeras 48 h salvo las reglas automáticas.
- Escalar: ≥ 3 pedidos con CPA ≤ 25 € → +20 % de presupuesto cada 72 h. El anuncio ganador se itera (nuevos ganchos del mismo concepto) en el mismo conjunto.
- Fuentes (blogs de agencia, orientativas): bind.media, roaz.app, kkeyqik.com, cropink.com, bir.ch.

## Revisión previa al lanzamiento (9-dic, datos comprobados)
- v4.4 ya publicada (MAIN). Cuenta activa con método de pago.
- Ficha publicada: 18× «Compra verificada», «+1500», «-50 %» con tachado 139,98 € (compare-at 69,99 € nunca cobrado). Pendiente del dueño; bloquea el lanzamiento.
- Píxel: desde el 1-dic no llega ningún InitiateCheckout ni Lead del navegador (ni el día del pedido real). Las Purchase llegan solo por servidor (Make). Hacer pedido de prueba y mirar el Administrador de eventos antes de lanzar.
- Histórico: ~267 € gastados en la cuenta (cojín y masajeador); CTR de enlace 2,4–5,8 % y CPC de enlace 0,74–0,91 € en los anuncios a ficha; 1 venta real (N3 «6 vs 2 cabezales», 1 unidad, 54,85 €, entregada).
- Descuentos Pack Navidad y almohadilla activos en Shopify. Los pedidos contra reembolso no pasan por Shopify: confirmar con Dropi que la almohadilla va en el pedido.

## Campaña Test Reyes (borrador creado el 9-dic)
- Campaña 120252997286230623 «Zentia · Test Reyes · 5 creativos»: Ventas, límite de gasto 250 €. Presupuesto en el CONJUNTO (ABO, 50 €/día, menor coste) desde el 9-dic: con CBO, Meta no deja crear reglas de rendimiento.
- Conjunto 120252997288130623: España sin Canarias/Ceuta/Melilla, Advantage+ audiencia y ubicaciones, optimiza a Compra (píxel 1097392456530786), 7 días clic + 1 día visualización. DSA: Zentia.
- Es BORRADOR: al publicarlo en el Administrador sale ACTIVO. El dueño sube los anuncios y publica.
- Reglas automáticas (las crea el dueño a mano, 9-dic; la conexión no puede y no hay token de API). Nivel anuncio, campaña Test Reyes, gasto de todo el periodo, revisión continua: 5 € y CTR enlace < 1 % → apagar · 10 € y CPC enlace > 1 € → apagar · 29 € y 0 compras → **solo aviso** · 45 € y coste/compra > 29 € → **solo aviso** (Meta no ve todas las compras por las cookies: antes de apagar, contar pedidos en la hoja y en Shopify). Escalar +20 % cada 48–72 h con ≥ 3 pedidos reales a < 29 €. (Margen del pack 28,7 € con la almohadilla a 5,43 €.)
- 9-dic: 5 anuncios creados en el borrador (sin publicar), CTA «Pedir ahora», UTM `utm_campaign=zn-reyes`, mejoras Advantage+ apagadas: R1 6 vs 2 UGC (120252997475060623) · R2 comentarios v4 (120252997475110623) · R3 plastilina h3 (120252997475220623) · R4 regalo padres, imagen única 4:5 (120252997475720623; 9-dic: imagen 1080×1350, creativo 1887697975695252; con 4:5 + 9:16 por ubicación el borrador se quedó SIN imagen: no usar placement_customizations) · R5 «¿Llegas a las 7 con el cuello cargado?» UGC (`marca/zentia/estaticos_ugc/ZN_cuello_cargado_ugc_45.png`; antes «Cuánto te cuesta» y «serie en el sofá», descartados por el dueño: atraen curiosos y el producto se ve mal) (120252997475740623; 9-dic: imagen reescalada a 1080×1350, creativo 2096706164500683, porque Meta marcaba avisos por ubicación con la de 928×1152). Meta vuelve a meter SPAIN_FINSERV en el conjunto si se edita en el Administrador: revisar antes de publicar. Sin errores de validación. Textos sin «-50 %» ni fecha de Nochebuena («Sale mañana mismo»). Subir por API funcionó (ads_create_upload_url + curl + ads_finalize_upload).
- 9-dic: conjunto Test Reyes en **ubicaciones Advantage+** (todas). Quitar plataformas por la API (con o sin posiciones) deja el conjunto con el error #2446045 en el Administrador: para quitar Audience Network, hacerlo A MANO en el Administrador (Ubicaciones → Manual → desmarcar). Meta vuelve a meter SPAIN_FINSERV: revisar antes de publicar.

## Campaña Test Reyes v2 (rehecha de cero el 9-dic, la v1 120252997286230623 se borró)
- Campaña 120252997825570623 «Zentia · Test Reyes v2 · 5 creativos»: Ventas, SIN presupuesto de campaña (ABO, para que funcionen las reglas), límite de gasto 250 €.
- Conjunto 120252997825810623: 50 €/día, menor coste, Compra (píxel 1097392456530786), España sin Canarias/Ceuta/Melilla, Advantage+ audiencia con edad 30-65 como SUGERENCIA (no límite), ubicaciones Advantage+ (todas). Sin SPAIN_FINSERV.
- Anuncios: R1 120252997826100623 (creativo 29780956098256403) · R2 120252997826530623 (1697856258559518) · R3 120252997826620623 (1719893869686902) · R4 120252997827100623 (1887697975695252, 1080×1350) · R5 120252997827170623 (2096706164500683, 1080×1350). Sin errores.
- Lección: no tocar ubicaciones por la API (error #2446045); si se quiere quitar Audience Network, a mano en el Administrador.

- 10-dic: R4 «Regalo padres» pausado (4,55 €, 2 clics, 0,9 % de clics al enlace). R1 se mantiene pese a 1,13 €/clic por ser el único creativo con venta real (#1004); apagar si llega a 20 € sin pedidos.

## Reglas de corte revisadas (10-dic, tras investigar)
- Lanzar de madrugada no cambia el gasto del día: con presupuesto diario, Meta reparte el día según las horas que quedan (doc. de Meta). El primer día y en aprendizaje gasta más agresivo; con 50 €/día nunca saldrá del aprendizaje (pide ~50 compras/semana): es normal, no es un fallo.
- CTR y coste por clic = señal de atención, no de beneficio. Solo para apagar lo claramente malo: anuncio con ≥10 € y CTR del enlace < 0,7 % o coste por clic > 1,5 €.
- Corte principal: anuncio que llega a 29 € (1× margen del pack) sin pedidos en la hoja/Shopify → apagar. R1 incluido (sustituye al corte de 20 €).
- Campaña: 125 € sin pedidos → parar todo. Con 3 pedidos a < 29 € → subir presupuesto un 20 % cada 48–72 h.
- No tocar nada más en 72 h (cada cambio reinicia el aprendizaje).
- 10-dic tarde: R5 «Cuello cargado» pausado a petición del dueño (5,01 €, 1 clic, 5,01 €/clic). Quedan R1, R2 y R3; Meta concentra casi todo en R1.
- Clarity conectado (10-dic): API de exportación `https://www.clarity.ms/export-data/api/v1/project-live-insights?numOfDays=1..3&dimension1=URL|Browser|OS|Device|Source|Campaign` (token en Network secrets; máx. 10 llamadas/día). 10-dic Test Reyes: 38 sesiones, scroll medio ~15 % (Android Chrome 8 %, FB Android 14 %, IG Android 18 %), 20 s activos de media, 0 clics de rabia; errores de script en ~50 % de las sesiones de las apps de FB/IG en Android (en iOS 0).
- 10-dic noche: quitados Audience Network (18 clics basura por 1 €) e Instagram Reels (6,65 €, 1 clic) del conjunto de Test Reyes v2 por API, publicado sin error (ubicaciones manuales: FB todas, IG feed/stories/explorar/perfil/búsqueda, Threads). Límite de gasto de la campaña bajado a 155 € (Meta no dejaba menos de 152,14 €). Corte real: 125 € sin clientes nuevos (el pedido de R1 era de una clienta de Navidad).

## Cierre Test Reyes v2 (11-dic)
- Apagada por el dueño con 88,56 € gastados, 0 clientes nuevos. R1: 66,88 €, 83 clics, CTR 3,6 %, 0 carritos. Masajeador parado.
