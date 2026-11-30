# Creativos en vídeo que venden masajeadores de cuello (ES e internacional, nov-2026)

Notas tomadas el 30-nov-2026. Fuentes: API de la Biblioteca de Anuncios de Meta (herramienta `ads_library_search`), bibliotecas públicas de terceros (AdManage.ai, Octer, AdsTurbo, Promer, Modash) y páginas de políticas de Meta. Complementa a `research_notes/Por qué no vende la tienda/competencia_masajeador.md` (ofertas y precios de Pievia, Podaris, Velluto, Rogue…), sin repetirlo.

**Límites de las herramientas (valen para todo el documento):**
- La API de la Biblioteca de Anuncios de Meta devuelve por anuncio: id, página, **título del enlace**, fecha de creación, fecha de inicio y moneda. **No** devuelve el texto principal, el formato (vídeo o imagen), el creativo, el alcance ni el gasto. Ordena de lo más reciente a lo más antiguo, con un máximo de 50 filas por consulta. Por eso no se ven los anuncios antiguos de larga duración.
- La página `facebook.com/ads/library/?id=…` responde 403 desde aquí: no se ha podido ver ningún vídeo ES.
- TikTok (`tiktok.com/discover/neck-massager`) solo devuelve el título de la página. Creative Center Top Ads pide iniciar sesión para ver la base completa. No hay token de Apify en la sesión.
- Todas las cifras de visitas, días activos y número de anuncios son las que muestran las fuentes citadas. No se ha inventado ninguna.

---

## 1. Biblioteca de Anuncios de Meta (ES, y también GB y US): anunciantes, vídeo frente a imagen, duración y variantes

### Takeaway
En España hay unos 109 anuncios activos para «masajeador cervical» y unos 235 para «masajeador cuello» (el segundo con ruido). Casi todo son tiendas de dropshipping que lanzan tandas de 3 a 15 copias con el mismo título cada pocos días. Nada visible en ES tiene más de una semana. En inglés sí hay datos de duración gracias a AdManage.ai. Las marcas que duran meses (HiZoo, con 246 días; Neckline, con 180) se apoyan en **vídeo testimonial en primera persona** con ganchos de «causa oculta» (joroba cervical, mareos, dolor de cabeza, papada) y en **cientos de variantes**. Un caso aparte, Banasuer, mantiene **2 vídeos** con ángulo de **regalo** durante **1.198 días**.

### Cited Findings
**España (API de Meta, consulta del 30-nov, solo anuncios activos)**
- Recuento estimado: 109 anuncios activos para «masajeador cervical» y 235 para «masajeador cuello» en ES. El segundo incluye belleza, moda y otros productos. En GB hay unos 978 para «neck massager». — [Biblioteca, masajeador cervical ES](https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ES&q=masajeador%20cervical); [masajeador cuello ES](https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ES&q=masajeador%20cuello); [neck massager GB](https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=GB&q=neck%20massager)
- Podaris, Teravo y Kroos suman en total unos 399 anuncios en ES (activos e inactivos). Esto indica un testeo masivo. — [consulta por página: Podaris](https://www.facebook.com/ads/library/?id=1148932097718071)
- **Podaris** lanza tandas con un título distinto por ángulo: «Las buenas mañanas empiezan la noche antes» (3 anuncios, 30-nov), «Empieza en la nuca», «El problema es mecánico», «No son nervios. Es tu cuello.», «Empieza en la base del cuello» y «Escucha lo que dicen quienes lo usan | Ahora -50 % 👉» (28-nov). Antes había usado «No era el oído. Era el cuello.», «¿Y si no fueran los nervios?» y «“Los médicos decían que era estrés” | -50 % 👉» (24-nov). — [1525462506308138](https://www.facebook.com/ads/library/?id=1525462506308138); [1658480239350738](https://www.facebook.com/ads/library/?id=1658480239350738); [1148932097718071](https://www.facebook.com/ads/library/?id=1148932097718071); [1847938773186085](https://www.facebook.com/ads/library/?id=1847938773186085); [1658992542637553](https://www.facebook.com/ads/library/?id=1658992542637553)
- **Teravo** usa un único título, «Alivia las molestias hoy | 52 % de descuento 👉», en al menos 17 anuncios creados en tandas el 23, 24, 26 y 28-nov. — [1708148967597801](https://www.facebook.com/ads/library/?id=1708148967597801); [1485763013051000](https://www.facebook.com/ads/library/?id=1485763013051000)
- **Kroos** tiene 13 anuncios «Alivio del dolor respaldado por la ciencia» (28-nov) y 6 de tipo advertorial (29-nov): «5 señales de nervio pinzado en el cuello y 1 solución sencilla» y «Las 3 últimas etapas antes de que el dolor de cuello se vuelva crónico». — [1381198760609004](https://www.facebook.com/ads/library/?id=1381198760609004); [1500965335548440](https://www.facebook.com/ads/library/?id=1500965335548440); [2381370482686180](https://www.facebook.com/ads/library/?id=2381370482686180)
- Hay páginas con nombre de médico: «Dr. Alejandro Martínez» tiene 11 anuncios en USD dirigidos a ES («¿Molestias cervicales que vuelven una y otra vez?», 26-nov). En GB aparece «Dr. Ethan Collinson, MD» («Smart Neck Massage Pillow - Your daily 15-Minute Neck Reset»). — [2982592508742040](https://www.facebook.com/ads/library/?id=2982592508742040); [2682773902193761](https://www.facebook.com/ads/library/?id=2682773902193761)
- Otros anunciantes ES activos el 29 y 30-nov, con título de enlace:
  - Nuvela Beauty: «Masajeador cervical EMS - Neck Pulse» (3 anuncios).
  - Norvian: «Masaje con calor en casa, sin citas».
  - Norvexa: «Tu momento de bienestar empieza aquí».
  - Rogue accesorios: «Masajeador de cuello con calor · 59,95 €».
  - Niuracasa: «Masajeador 4D con calor – 39,99 €».
  - Belvua: «“Tu cuello te lo va a agradecer”».
  - Calmavia: «Pack de 2 por 89,95 €: último día».
  - Lunez: «Pack Lunez: máscara LED + masajeador».
  - Rekko: «Envio 24/48h» (4 anuncios).
  - Cabriole: «El masaje que estabas esperando.»

  — [1876407753399904](https://www.facebook.com/ads/library/?id=1876407753399904); [1204426775581343](https://www.facebook.com/ads/library/?id=1204426775581343); [4325716254386060](https://www.facebook.com/ads/library/?id=4325716254386060); [2031751854171667](https://www.facebook.com/ads/library/?id=2031751854171667); [1468988675365949](https://www.facebook.com/ads/library/?id=1468988675365949); [1379474017457937](https://www.facebook.com/ads/library/?id=1379474017457937); [1810484886888503](https://www.facebook.com/ads/library/?id=1810484886888503); [2018865029498960](https://www.facebook.com/ads/library/?id=2018865029498960); [2082428042464703](https://www.facebook.com/ads/library/?id=2082428042464703); [1621148209262373](https://www.facebook.com/ads/library/?id=1621148209262373)
- Formato en ES: según una nota interna del 24-nov, sin verificar hoy, Podaris usaba vídeo con historia larga («no era el oído, era el cuello»), Teravo combinaba vídeo e imagen con texto largo en primera persona y Velluto tenía un vídeo de regalo para mamá. — nota interna en `research_notes/Por qué no vende la tienda/competencia_masajeador.md` (línea «Formato»), que remite a `marca/zentia/ESTRATEGIA_MASAJEADOR_BF.md`

**GB y US (API de Meta, 30-nov, y AdManage.ai)**
- En GB, títulos activos de anunciantes de cuello:
  - Levide Therapy: «Customer Rating 4.8/5+ Stars!🌟150,000+ Reviews!» (7 anuncios, 29-nov).
  - Simply Grace: «Physical Therapy Left Her in TEARS But This $80 Device Relieved Her Shoulder Pain in 2 Weeks» (4 anuncios, advertorial).
  - Página «Unexplained dizziness»: «Dizzy? This Could Be The Real Cause» (3).
  - Mornavia: «Neck & Shoulder Pain After a Long Day? Try This!».
  - Trivaze «Pain Relief Store»: «This Thing Is A Game-Changer» (4).
  - Machrono M: «Vibrate Away Tension» (5).

  — [2367556797412808](https://www.facebook.com/ads/library/?id=2367556797412808); [2337987633711829](https://www.facebook.com/ads/library/?id=2337987633711829); [1506535208110332](https://www.facebook.com/ads/library/?id=1506535208110332); [2356025408496733](https://www.facebook.com/ads/library/?id=2356025408496733); [2326078991524831](https://www.facebook.com/ads/library/?id=2326078991524831); [30424296143838877](https://www.facebook.com/ads/library/?id=30424296143838877)
- **HiZoo**, masajeador de cuello de 4 puntas «que se siente como manos reales»: 2.399 anuncios en total y 2.071 activos, de los que 1.644 son vídeo y 709 imagen. Se anuncia desde abr-2025. Titulares con más días: «Your Double Chin Isn't Fat. It's Forward Head Posture.» (132 anuncios, 246 días); «The Lazy Girl's Secret to a Depuffed, Youthful Glow» (77, 246 días); «The muscle your chiropractor never mentioned.» (67, 239 días); «No Headaches for Two Weeks.» (31, 246 días); «I knew it was water retention» (36, 246 días). Todos los ángulos listados son vídeo. — [AdManage.ai, HiZoo](https://admanage.ai/ad-library/hizoo)
- **Neckline** (US), masajeador 4 en 1 con tracción y calor: 110 anuncios activos desde may-2026, de los que 103 son imagen (94 %) y 7 vídeo. Su anuncio más largo lleva 180 días; el titular «Finally get relief» está en 72 anuncios. Ganchos con más días: «Only 27 units left at 50% OFF!» (158 días), «helps relieve unexplained symptoms…» (154), «This is the lowest price we've ever run» (142) y «I have to warn you.» (136). En noviembre lanzó 49 anuncios nuevos, 38 con «Black Friday Sale Ends Soon». — [AdManage.ai, Neckline](https://admanage.ai/ad-library/neckline-us)
- **Banasuer**, masajeador de cuello y hombros con calor: 2 anuncios, los 2 en vídeo, activos desde ago-2023 (1.198 días). Gancho: «Embrace Bliss and relaxation on another level!». El texto incluye «Perfect Gift!», «Therapeutic Heat!» y «Risk Free: 30…», y no hace reclamos médicos. — [AdManage.ai, Banasuer](https://admanage.ai/ad-library/banasuer)

### Inferences
- En ES nadie demuestra todavía un ganador por antigüedad: las fechas son de la última semana, por el Black Friday y el reinicio de tandas. La señal útil es quién sigue duplicando el mismo título (Teravo, Podaris, Kroos), no la duración.
- En inglés hay dos modelos que duran meses. El primero es el de **volumen e historia médica**: HiZoo, con cientos de vídeos testimoniales y ganchos de causa oculta. El segundo es el **sobrio de regalo**: Banasuer, con 2 vídeos de relax y regalo y sin reclamos, activos más de 3 años. El segundo es el único que encaja con nuestras reglas.
- Neckline indica que, en ese nicho, la imagen estática también puede durar 150–180 días con ganchos de precio o escasez.

### Gaps
- No se ha podido ver qué anuncios ES son vídeo ni cuánto duran: la API no lo da y la página de la Biblioteca da 403. Hay que abrir los `ad_snapshot_url` en el móvil.
- No hay gasto ni alcance de ningún anuncio comercial: la Biblioteca solo los da para anuncios políticos o de la UE dentro de la propia web.
- No se han consultado datos de AdManage.ai para Podaris, Teravo o Velluto. Podría probarse con `admanage.ai/ad-library/<marca>`.

---

## 2. TikTok (Creative Center y búsquedas en inglés): ganchos, visitas y formatos

### Takeaway
Desde aquí no se pudo acceder a TikTok ni a Creative Center. Lo que se ve por terceros es **UGC demostrativo, corto (12–30 s) y en primera persona**: colocarlo, ver los nodos amasando y llevarlo en varias situaciones (escritorio, sofá, cama). Hay un vídeo japonés de TikTok Shop con 1,3 M de visitas **sin gancho verbal**. En las publicaciones de creadores de Nekteck las visitas suelen quedarse en 1–25 mil.

### Cited Findings
- TikTok Shop Japón, creadora «R I O N A» (27-sep-2026): masajeador de hombro y cuello, plano POV. 0:00 instrucciones (ponerlo en el hombro, apretar la correa, pulsar); 0:06 escenarios (escritorio, cintura, gemelos); 0:12 llamada a la acción para «quien tenga dolor de hombro y cuello»; primer plano de los cabezales con luz rosa. Octer lo clasifica como «No Hook». Métricas que muestra la página: 1,3 M de visitas, 3,3 mil me gusta, 94 comentarios y 194 veces compartido. Producto a ¥3,3 mil, con un GMV de 30 días de ¥1,8 M (atribuido al producto, no solo al vídeo). — [Octer, desglose](https://octer.ai/tiktok-shop-video-generator/7690201520461139221/riona369-com-3)
- Creadores de Nekteck en TikTok (ago–oct-2026): duraciones de 0:20 a 1:54 y textos tipo «all the work, they deserve THIS! 😍🙌🏽», «Add this to your self-care routine», «#tiktokshopblackfridaysale». El primer número que muestra la página (probablemente visitas, sin etiqueta) va de 490 a 23,3 mil. Ningún vídeo usa el ángulo de regalo. La mayoría son de masajeadores de pies o piernas, no de cuello. — [Modash, Nekteck](https://www.modash.io/content-library/brands/nekteck-examples)
- Según HuffPost, el hashtag #nekteckmassager acumulaba 3,2 M de visitas en TikTok (dato citado por el resumen del buscador; la página no se abrió). — [HuffPost](https://preview.www.huffpost.com/entry/ekteck-neck-shoulder-massager-sale_l_65b7cf26e4b01c5c3a379ba4)
- Creative Center: el panel Top Ads se filtra por país, periodo, sector y objetivo, y muestra métricas de anuncios ajenos, pero hay que iniciar sesión para ver la base completa. — [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter/tiktok-topads-spotlight/pc/en); [Ayuda de Creative Center](https://ads.tiktok.com/help/article/creative-center)
- La página `discover/neck-massager` de TikTok no devuelve contenido sin navegador. — [TikTok discover](https://www.tiktok.com/discover/neck-massager)

### Inferences
- En TikTok manda la **demostración táctil**: los nodos moviéndose, el sonido del motor y el gesto de colocarlo. El vídeo más visto que se ha encontrado no tiene gancho hablado. El primer fotograma ya es la acción.

### Gaps
- No se han verificado vídeos de «tiktok made me buy it neck massager» ni de «gift for mom neck massager», ni sus visitas: hace falta la app, Creative Center con sesión o un actor de Apify para TikTok (no hay token en la sesión).

---

## 3. Desgloses de anuncios ganadores (agencias, bibliotecas y Reddit)

### Takeaway
Los desgloses públicos coinciden en tres estructuras de vídeo: **unboxing POV → colocación → macro de los nodos → otro uso** (12 s, sin voz); **testimonio en primera persona con causa oculta** (HiZoo); y **«cómo se usa + dónde lo uso»** (TikTok Shop). En imagen, los ganadores visibles marcan el calor con brillo naranja sobre el cuello o usan un bodegón minimalista. No se han encontrado desgloses públicos de Comfier, RENPHO ni Medisana.

### Cited Findings
- EETTSY (Facebook), vídeo de 12 s:
  - 0–3 s: apertura POV de una caja regalo verde sobre tela de cuadros roja.
  - 3–5 s: lo coloca en la nuca.
  - 5–8 s: macro de los nodos de silicona amasando.
  - 8–10 s: uso en la pierna.
  - 10–12 s: movimiento continuo y portabilidad.

  No tiene voz (música electrónica, zumbido del motor) y no se documenta texto en pantalla. El texto del anuncio habla de prueba «sin riesgo», 30 días de devolución, «más de 18.000» clientes, «2+ horas» de batería y «calor terapéutico». La página muestra 1,2 mil visitas, 7 me gusta y 2 veces compartido, así que no está claro que sea un ganador. — [AdsTurbo, EETTSY](https://adsturbo.ai/explore/207)
- Imagen 1:1 en Facebook e Instagram: el masajeador junto a un modelo con brillo naranja en el cuello para indicar calor, poco texto y la batería inalámbrica destacada. No da fechas ni métricas. — [Promer](https://promer.ai/winning-ad-library/massage-and-relaxation/creative/neck-massager-1ae112d4-8168-49f9-8d63-e36857af6f83)
- Imagen 1:1 «Product Hero»: masajeador 4D sobre madera con tela gris, piedras y toalla, luz cálida, sin personas ni texto. No da métricas. — [Promer](https://promer.ai/winning-ad-library/massage-and-relaxation/creative/neck-shoulder-massager-eb5eb7ad-6ae6-4fe3-8896-af44d4fe69bd)
- HiZoo: ganchos de vídeo literales en primera persona: «I haven't had a single headache since using this massager.», «I spent two years trying to fix the bump at the back of my neck.», «I've had this bump at the base of my neck since forever.», «The Doc was right.», «If you have a double chin and you're not overweight — read this.», «Forget complicated beauty routines.». — [AdManage.ai, HiZoo](https://admanage.ai/ad-library/hizoo)
- Chirp (Contour), según Motion: vídeo con aire UGC, cortes rápidos mezclados con planos fijos, «spa en casa» y elegible para FSA/HSA. — [Motion, Chirp](https://library.motionapp.com/chirp)
- Auvon: un documento de producción creativa atribuye el alcance de su anuncio a vincular el producto con la mala postura. No da cifras. — [Coda](https://coda.io/@creative-team/creative-production-process)
- Reddit: no se ha encontrado ningún hilo con datos reales de masajeadores. Un post de r/dropshipping usa como umbral CTR > 2,5 % y un 3-s view rate > 30 %; es el criterio de un usuario, no un estándar. — [resumen del buscador; podcads/dropcommerce](https://blog.dropcommerce.com/posts/reddit-ads-for-dropshipping)
- SaleHoo: los masajeadores de cuello tienen su pico de interés en diciembre y el mínimo en junio. Rango de precio típico, 40–65 USD. Se basa en señales relativas de interés, no en ventas. — [SaleHoo neck massager](https://www.salehoo.com/trends/neck-massager); [SaleHoo electric neck massager](https://www.salehoo.com/trends/electric-neck-massager)

### Inferences
- La estructura EETTSY (caja regalo → nuca → macro de nodos) sirve directamente para Navidad: abre con el regalo y no necesita voz ni reclamos.
- Desde la Biblioteca de Meta no se puede saber si los vídeos de la competencia están hechos con IA. Ninguna fuente lo indica.

### Gaps
- No hay desgloses públicos verificados de Comfier, RENPHO, Medisana ni Nekteck como anunciantes en Meta. Foreplay, Minea y PiPiADS no tienen páginas públicas de masajeadores de cuello: son de pago.
- No se sabe en qué proporción se usa UGC real, actores o IA.

---

## 4. Ganchos compatibles con la política de salud de Meta y quién usa reclamos médicos arriesgados

### Takeaway
Meta prohíbe afirmar que un producto cura enfermedades, los antes y después en salud y las promesas de resultados poco realistas. Una gran parte del nicho los usa igualmente: Teravo («Alivia las molestias»), Kroos («Alivio del dolor respaldado por la ciencia», «nervio pinzado»), Podaris («No era el oído», «Los médicos decían que era estrés»), Neckline (mareos y compresión nerviosa), HiZoo (dolor de cabeza, joroba, papada, «cure»), Simply Grace (fisioterapia y dolor) y las páginas con nombre de médico. Los ganchos seguros que se ven son de **relax, calor, rutina, momento y regalo**: Banasuer, Norvian, Norvexa, Belvua, Cabriole y Machrono.

### Cited Findings
- Política de Meta: prohíbe afirmar que un producto cura ciertas afecciones y los antes y después; los productos de salud personal no pueden implicar una autopercepción negativa. Una política aparte de «resultados poco realistas» cubre los reclamos de salud irreales o garantizados. — [Meta, Health and Wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness); [Meta, Unrealistic outcomes](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes)
- Una guía de terceros afirma que la landing también puede causar el rechazo por reclamos engañosos aunque el texto del anuncio cumpla. — [AuditSocials](https://www.auditsocials.com/blog/meta-ad-misleading-claims-personal-attributes-prohibited-content-policy-2026)
- Reclamos médicos o de dolor en ES:
  - Teravo: «Alivia las molestias hoy».
  - Kroos: «Alivio del dolor respaldado por la ciencia», «nervio pinzado» y «dolor de cuello… crónico».
  - Podaris: «No era el oído. Era el cuello.» y «Los médicos decían que era estrés».
  - «Dr. Alejandro Martínez»: «¿Molestias cervicales…?».

  — [1485763013051000](https://www.facebook.com/ads/library/?id=1485763013051000); [1381198760609004](https://www.facebook.com/ads/library/?id=1381198760609004); [1847938773186085](https://www.facebook.com/ads/library/?id=1847938773186085); [1658992542637553](https://www.facebook.com/ads/library/?id=1658992542637553); [2982592508742040](https://www.facebook.com/ads/library/?id=2982592508742040)
- Reclamos médicos en inglés:
  - Neckline: «helps relieve unexplained dizziness», «blocked cervical nerves» y «release nerve compression»; además, «Developed with osteopaths».
  - HiZoo: dolor de cabeza, joroba cervical, «Moon Face Cure» y drenaje linfático.
  - Simply Grace: «Relieved Her Shoulder Pain in 2 Weeks».
  - Página «Unexplained dizziness».

  — [AdManage.ai, Neckline](https://admanage.ai/ad-library/neckline-us); [AdManage.ai, HiZoo](https://admanage.ai/ad-library/hizoo); [2337987633711829](https://www.facebook.com/ads/library/?id=2337987633711829); [1506535208110332](https://www.facebook.com/ads/library/?id=1506535208110332)
- Ganchos sin reclamo de salud:
  - Banasuer: «Embrace Bliss and relaxation…», «Perfect Gift!» (1.198 días).
  - Norvian: «Masaje con calor en casa, sin citas».
  - Norvexa: «Tu momento de bienestar empieza aquí».
  - Belvua: «Tu cuello te lo va a agradecer».
  - Cabriole: «El masaje que estabas esperando.»
  - Podaris: «Las buenas mañanas empiezan la noche antes».
  - Machrono M: «Vibrate Away Tension».
  - Serana Beauty (GB): «Your Daily Relaxation Starts Here».

  — [AdManage.ai, Banasuer](https://admanage.ai/ad-library/banasuer); [1204426775581343](https://www.facebook.com/ads/library/?id=1204426775581343); [4325716254386060](https://www.facebook.com/ads/library/?id=4325716254386060); [1379474017457937](https://www.facebook.com/ads/library/?id=1379474017457937); [1621148209262373](https://www.facebook.com/ads/library/?id=1621148209262373); [1525462506308138](https://www.facebook.com/ads/library/?id=1525462506308138); [30424296143838877](https://www.facebook.com/ads/library/?id=30424296143838877); [1876659373367963](https://www.facebook.com/ads/library/?id=1876659373367963)
- Prueba social de fiabilidad dudosa como gancho: Levide Therapy anuncia «150,000+ Reviews!». No se ha verificado. — [2367556797412808](https://www.facebook.com/ads/library/?id=2367556797412808)

### Inferences
- Que estos anuncios sigan activos no prueba que Meta los acepte: puede rechazarlos o volver a revisarlos en cualquier momento (lo dice su propia página de normas). Las cuentas con muchas copias y páginas con nombre de médico en USD sugieren que rotan de cuenta, algo que Zentia no puede permitirse.
- Para Navidad, el patrón seguro y duradero es el de Banasuer y EETTSY: un vídeo corto sin voz, con caja regalo, colocación, macro de los nodos con calor y el texto «el regalo» o «tu momento». La oferta va en el texto o en la tarjeta final, no en un reclamo de salud.

### Gaps
- No se sabe cuántos de los anuncios con reclamos médicos rechaza Meta ni cuánto tardan en caer: la Biblioteca no muestra los rechazos.
- No se ha confirmado si Meta clasifica un masajeador como «producto de salud personal» o como producto de consumo general.
