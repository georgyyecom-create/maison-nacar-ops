# APIs de pago por uso para vídeo e imagen con IA (a 8-dic-2026): precios, funciones, términos y fiabilidad

Investigación hecha el 8-dic-2026 con unas 17 búsquedas y lecturas de páginas. Presupuesto previsto: 20–30 USD. Etiquetas: **[OFICIAL]** = página del propio proveedor leída ahora; **[3.º]** = agregador o blog; **[VIEJO]** = fuente de hace más de 3 meses; **[SIN VERIFICAR]** = solo un fragmento de búsqueda o un dato contradictorio.

## ¿Qué modelos de vídeo hay en cada plataforma, cuánto cuestan por segundo (720p/1080p) y qué funciones tienen?

### Takeaway
La vía más barata y estable para clips verticales cortos es **Veo 3.1 Lite**: 0,05 $/s a 720p y 0,08 $/s a 1080p, con audio incluido, 4/6/8 s, vertical, imagen a vídeo y primer/último fotograma. Un clip de 8 s a 720p sale por unos 0,40 $, así que con 20–30 $ salen unos 50–70 clips. Kling 4.0 (≈0,16 $/s a 720p en fal, hasta 30 s, fotograma inicial, final y hasta 8 intermedios) es la opción para clips más largos o con más control. kie.ai anuncia los precios «desde» más bajos, pero no se pudo comprobar el precio completo de cada configuración.

### Cited Findings
**Google (Gemini API / AI Studio / Vertex), oficial**
- Veo 3.1 Lite: 0,05 $/s a 720p y 0,08 $/s a 1080p, con audio. Texto a vídeo e imagen a vídeo, vertical y horizontal, clips de 4, 6 u 8 s. Se lanzó el 31-mar-2026 **[VIEJO, pero el precio coincide con tablas de dic-2026]** — [The Decoder](https://the-decoder.com/googles-veo-3-1-lite-cuts-video-generation-costs-by-more-than-half/); [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/)
- Veo 3.1 Lite admite primer y último fotograma, y el audio va sincronizado — [OpenRouter](https://openrouter.ai/google/veo-3.1-lite)
- Veo 3.1 Lite solo está en el nivel de pago de la Gemini API y AI Studio (no en la app de Gemini) — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/); [Android Authority](https://www.androidauthority.com/google-veo-3-1-lite-3653697/)
- Veo 3.1 Fast: 0,10 $/s a 720p, 0,12 $/s a 1080p y 0,30 $/s en 4K, con audio siempre activado (rebaja del 7-abr). Veo 3.1 estándar: 0,40 $/s a 720p–1080p y 0,60 $/s en 4K. Artículo del 6-ago-2026 **[VIEJO]** — [InVideo](https://invideo.io/blog/ai-video-model-pricing)
- Tabla del 29-nov y 6-dic-2026: Veo 3.1 estándar en Vertex (oficial) a 0,20 $/s sin audio y 0,40 $/s con audio. Toda la familia Veo 3.1 tiene un **tope de 8 s por petición** — [json2video](https://json2video.com/video-models/)
- Aviso de facturación: un usuario vio en AI Studio «0,05 $» por vídeo, pero un clip de 8 s le costó 0,40 $. Se cobra por segundo — [Foro de Google AI](https://discuss.ai.google.dev/t/veo-3-1-lite-pricing-shows-0-05-per-video-but-actually-costs-8-times-more/143844)
- La página oficial de precios (ahora aistudio.google.com/docs/pricing) no mostró la sección de Veo en las dos partes leídas. No se pudo confirmar en la fuente oficial el precio de Veo de diciembre — [AI Studio pricing](https://aistudio.google.com/docs/pricing)

**fal.ai**
- Veo 3.1 Fast (texto a vídeo, imagen a vídeo y **primer-último fotograma**): 0,15 $/s. Kling v3 Pro/Standard: 0,14 $/s. **Kling O3 (Omni)** Pro/Standard: 0,14 $/s. Seedance 2.0 Fast: 0,0112 $ por 1.000 tokens; Seedance 2.0 Mini: 0,007 $ por 1.000 tokens. Wan 3.0 / 3.0 Prime: 0,05 $/s — [fal pricing [OFICIAL]](https://fal.ai/pricing)
- **Kling 4.0 imagen a vídeo** en fal: 0,157 $/s a 720p, 0,235 $/s a 1080p y 0,549 $/s en 4K. **De 3 a 30 s** (5 por defecto). Fotograma inicial obligatorio, **final opcional y hasta 8 fotogramas intermedios**, y `multi_prompt` por plano. El precio con o sin audio no aparece — [fal Kling 4.0 llms.txt [OFICIAL]](https://fal.ai/models/kling/v4/image-to-video/llms.txt)
- El catálogo de fal incluye Kling 4.0, Kling v3 Pro, Kling 2.5 Turbo Pro, Veo 3.1, Seedance 2.0 y 2.5 (con «Reference to Video») y Wan 3.0 / Wan 3.0 Prime. Hailuo no aparecía en la parte visible — [fal models [OFICIAL]](https://fal.ai/models)
- El precio exacto de cada modelo está en `https://fal.ai/models/<endpoint>/llms.txt`. Se paga con **crédito prepago**, y no se cobran los errores del servidor — [fal pricing](https://fal.ai/pricing)

**kie.ai** (precios «desde», es decir, la configuración más barata; 1 crédito ≈ 0,005 $)
- Veo 3.1: desde 0,025 $ por vídeo (29 opciones, sin desglose Lite/Fast/Quality). Kling 2.5 Turbo: 0,315 $ por vídeo. Kling 3.0: 0,0755 $/s. **Kling 4.0: 0,0425 $/s**. Kling 3.0 Omni: 0,0755 $/s. Seedance 2.0: 0,057 $/s; 2.0 Fast: 0,034 $/s; 2.5: 0,085 $/s. Hailuo 02: 0,06 $ por vídeo; Hailuo 2.3: 0,15 $ por vídeo. Wan 2.6: 0,35 $ por vídeo; Wan 2.7: 0,08 $/s; Wan 3.0: 0,04 $/s — [kie.ai pricing [OFICIAL, pero solo precios mínimos]](https://kie.ai/pricing)
- No cobra las tareas fallidas. La página no indica ni la recarga mínima ni los medios de pago (solo que hay bonificación en recargas grandes, por ejemplo +10 % con 1.250 $) — [kie.ai pricing](https://kie.ai/pricing)
- Según un blog, Veo 3.1 en Kie cuesta en torno al 25 % del precio directo de Google. Veo 3.1 Quality a 1080p ≈ 1,28 $ por vídeo, unos 0,16 $/s — [Bitdoze [3.º, SIN VERIFICAR]](https://www.bitdoze.com/kie-ai-video-generation/)
- Tabla del 6-dic-2026: Seedance 2.0 Fast en Kie a 0,124 $/s (720p) y Seedance 2.0 Mini a 0,041 $/s. Wan 2.7 a 0,08 $/s (720p) y 0,12 $/s (1080p). Esto **contradice** los precios «desde» de la propia Kie, seguramente porque son otra resolución o duración — [json2video](https://json2video.com/video-models/)

**Replicate / WaveSpeed / Runware / Runway API / Atlas** (tabla del 29-nov y 6-dic-2026)
- Veo 3.1 Lite: 0,05 $/s (720p) y 0,08 $/s (1080p) en WaveSpeed y Atlas. Veo 3.1 Fast en WaveSpeed: 0,10 $/s sin audio y 0,15 $/s con audio (1080p). En Atlas: 0,08 $/s sin audio y 0,096 $/s con audio (720p) — [json2video](https://json2video.com/video-models/)
- Kling 4.0: 0,157 $/s en Replicate con entrada de texto o imagen. Kling 4.0 Flash: 0,063 $/s en Replicate (con vídeo de entrada). Kling 3.0 Turbo: 0,0952 $/s (720p) y 0,119 $/s (1080p) en Atlas — [json2video](https://json2video.com/video-models/)
- Seedance 2.0: 0,18 $/s en Replicate (720p). WaveSpeed: 0,24 $/s de tarifa y 0,216 $/s en promoción — [json2video](https://json2video.com/video-models/)
- Hailuo 2.3 en Replicate: 0,056 $/s a 768p y 0,0817 $/s a 1080p. Wan 3.0 en Replicate: 0,07 $/s (720p) y 0,14 $/s (1080p). Luma Ray 3.2 en Replicate: 0,09–0,36 $/s. Runway Gen-4.5: 0,12 $/s — [json2video](https://json2video.com/video-models/)
- Runware: un solo endpoint con Veo, Kling, Seedance y Wan, pago por uso sin suscripción. En su página no hay precios concretos (solo promociones de Wan 3.0: −70 % Standard y −50 % Prime) — [Runware [OFICIAL, marketing]](https://runware.ai/video-generation-api). Seedance 2.5 en Runware: 0,1025 $/s a 480p — [Infrabase [3.º]](https://infrabase.ai/blog/image-video-generation-apis-compared)
- WaveSpeed: Kling 3.0, Veo 3.1 y Seedance 2.0 con una sola cuenta. Veo 3.1 Fast a 0,15 $/s y estándar a 0,40 $/s — [WaveSpeed blog [OFICIAL, marketing]](https://wavespeed.ai/blog/posts/best-runwayml-alternatives-2026/)

**Kling (API oficial)**
- Se cobra en unidades prepago: 1,0 unidad/s a 720p, 1,5 a 1080p y 0,6 para Flash. En el resultado no aparece el valor en dólares de cada unidad. Kling 3.0 Turbo: ¥0,8/s (≈0,11 $) solo a 720p **[VIEJO, agosto]** — [resumen de búsqueda [SIN VERIFICAR]](https://creaa.ai/blog/kling-4); [InVideo](https://invideo.io/blog/ai-video-model-pricing)
- Según UnificAlly, el lanzamiento de Kling 4.0 tuvo un −10 % hasta el 29-oct-2026: 0,126 $/s Standard 720p y 0,189 $/s Pro 1080p, con audio estéreo — [UnificAlly [3.º, SIN VERIFICAR]](https://unifically.com/blogs/kling-4.0)

**BytePlus ModelArk (Seedance, oficial)**
- Seedance 2.5 en ModelArk: 0,231 $/s (720p) y 0,569 $/s (1080p), con audio. Es la ruta más cara de Seedance — [json2video](https://json2video.com/video-models/)
- Seedance 2.x se factura por tokens; ≈ ¥1/s (≈0,14 $/s) es una estimación — [InVideo [VIEJO]](https://invideo.io/blog/ai-video-model-pricing)

**MiniMax/Hailuo (oficial)**
- MiniMax-H3: 0,13 $/s a 2K, con audio estéreo nativo. Los modelos anteriores se cobran por vídeo: 0,28 $ (6 s, 768p), 0,49 $ (6 s, 1080p) y 0,56 $ (10 s, 768p) **[VIEJO, agosto]** — [InVideo](https://invideo.io/blog/ai-video-model-pricing)

### Inferences
- Para clips de plastilina de 4–8 s en vertical, Veo 3.1 Lite (8 s a 720p ≈ 0,40 $, con audio) da el mejor precio por clip entre los modelos con la tarifa confirmada en varias fuentes. Kling 4.0 en fal (5 s a 720p ≈ 0,79 $) cuesta el doble, pero permite primer/último fotograma, fotogramas intermedios y hasta 30 s.
- Para mantener el personaje, Seedance 2.0/2.5 «Reference to Video» (fal) y Kling O3/Omni (fal, 0,14 $/s) son las opciones con referencias múltiples. Sus precios por clip son 2–4 veces los de Veo Lite.
- Con 20–30 $: o unos 50–70 clips con Veo Lite, o unos 25–35 clips de 5 s con Kling 4.0 en fal. Salen los ~10–20 clips de un test sin problema.

### Gaps
- No se pudo leer en la página oficial de Google el precio de Veo de diciembre (la sección no salió en lo leído). Se usan The Decoder (marzo), InVideo (agosto) y json2video (6-dic), que coinciden.
- Precio en euros de la API oficial de Kling, recarga mínima y paquetes: no se encontraron.
- Recarga mínima y medios de pago de fal, kie.ai, Replicate, WaveSpeed y Runware: no aparecen en las páginas leídas. No se pudo comprobar la disponibilidad para un particular en España.
- Hailuo en fal, Veo 3.1 Lite en fal y Seedance 2.5 en fal: no aparecieron en la página de precios de fal.
- Luma API oficial y Runway API oficial: solo hay precios de terceros (Replicate / json2video).
- Las funciones de referencia múltiple (Kling Elements u Omni, Seedance Reference) no se revisaron en detalle: número de imágenes y precio extra. Segmind cita Kling 4.0 con vídeos de referencia a 0,2656 $/s (720p) y 0,3979 $/s (1080p) [SIN VERIFICAR] — [Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)

## ¿Se pueden usar los vídeos e imágenes de cada API en anuncios de pago?

### Takeaway
La **API oficial de Kling** dice de forma explícita que el contenido generado es del usuario y que su uso comercial «no está restringido», aunque otra cláusula contradice eso en parte. **Google** (Gemini API) no reclama la propiedad de lo generado; en la UE solo se pueden usar servicios de pago. **fal** remite a la licencia de cada modelo («Commercial use» frente a «Research only»). No se pudieron leer las cláusulas de propiedad de BytePlus/Seedance ni de Replicate o kie.ai.

### Cited Findings
- **Kling API**, contrato del servicio de pago (abril de 2026). §6.3: «los derechos de propiedad intelectual del contenido generado por IA siguen siendo tuyos». §6.4: «el uso del contenido generado por IA con fines comerciales no está restringido», aunque pide evaluar el riesgo de infracción. **Contradicción:** la §8.2.3 prohíbe usar los servicios de la API «con ánimo de lucro» salvo permiso expreso, y prohíbe revender. Saldo: no hay reembolsos (§2.5.2) y el saldo no caduca (§2.5.4). El particular («the individual accepting») puede ser titular de la cuenta — [Kling API paid-service [OFICIAL]](https://kling.ai/document-api/guides/protocols/paid-service.md)
- Términos de Kling (consumidor): Kling se queda con una licencia amplia para usar entradas y salidas, y prohíbe usar las salidas para entrenar otros modelos — [ConductAtlas [3.º]](https://conductatlas.com/platform/kling-ai/kling-ai-terms-of-service/)
- **Gemini API** (términos adicionales, versión de dic-2025): «Google no reclamará la propiedad» del contenido generado, aunque puede generar algo parecido para otros. El usuario responde de su uso. **En el EEE, Suiza y el Reino Unido solo se pueden usar los servicios de pago** al ofrecer clientes de la API. Con pago, Google no usa los prompts ni las respuestas para mejorar sus productos — [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms-archive/terms_12_18_25); [vigente](https://ai.google.dev/terms)
- Versión de mar-2026 de los términos de la Gemini API: hay que cumplir la ley al usar lo generado, y eso puede exigir atribución — [Gemini API terms](https://ai.google.dev/terms)
- **BytePlus Seedance**: tiene un acuerdo propio («Specific Terms for the BytePlus Video Generation Model Services»), que manda sobre los términos de ModelArk. La licencia es no exclusiva, revocable y limitada. Prohíbe entrenar otros modelos con las salidas y saltarse los filtros, y exige autorización del titular para usar un retrato o una voz. Las reglas de copyright y retrato están en un documento aparte — [BytePlus specific terms](https://docs.byteplus.com/en/docs/ModelArk/Specific_Terms_for_the_BytePlus_Video_Generation_Model_Services) (la página necesita JavaScript; el texto completo no se pudo leer)
- Que una ruta de Seedance tenga la etiqueta de uso comercial no da derechos en otra ruta o endpoint — [CapCut [3.º]](https://www.capcut.com/create/seedance-2-0-mini-commercial-use-rights)
- **fal**: cada modelo tiene su licencia, con la insignia «Commercial use» o «Research only». «La mayoría de endpoints» se pueden usar comercialmente. En sus términos (8-sep-2026), fal no garantiza que las salidas sean originales y deja el riesgo al cliente — [fal FAQ](https://docs.fal.ai/model-apis/faq); [fal terms](https://fal.ai/legal/terms-of-service); [Oakgen [3.º]](https://oakgen.ai/blog/oakgen-commercial-use-licensing)
- Black Forest Labs (Flux), términos para desarrolladores: el usuario es dueño de la salida — [BFL developer terms](https://bfl.ai/legal/developer-terms-of-service)

### Inferences
- Para anuncios en Meta, Google (Veo/Nano Banana) con facturación activa es la vía con menos dudas legales: no reclama la propiedad y el pago es obligatorio en la UE de todos modos.
- Kling por API es probablemente apto (§6.4). La §8.2.3 parece dirigida a revender el servicio, no a usar los vídeos; es una interpretación, no algo confirmado.
- Con agregadores (fal, kie, Replicate, WaveSpeed) se aplican a la vez los términos de la plataforma y los del modelo de origen. Hay que comprobar la insignia o licencia del endpoint concreto antes de publicar.

### Gaps
- **No se leyó la cláusula de los términos de Dreamina/ByteDance para consumidores** sobre uso comercial (se pedía de forma explícita). Queda pendiente.
- No se pudo leer el texto completo de los términos de BytePlus para vídeo: propiedad, publicidad y obligación de marca de agua o C2PA.
- Términos de kie.ai, Replicate, WaveSpeed y Runware sobre la propiedad de la salida: no se encontraron.
- No se encontró si Veo o SynthID exigen etiquetar el contenido como IA en anuncios (más allá de las reglas de Meta).

## Imagen: ¿qué APIs sirven para fotos fijas de un personaje coherente, a qué precio y con edición por imagen de referencia?

### Takeaway
Nano Banana (Gemini 2.5 Flash Image) cuesta 0,039 $ por imagen en la API oficial (0,0195 $ por lotes), y todos los Nano Banana tienen endpoints de edición con referencia. Por agregador, kie.ai es la más barata (Nano Banana desde 0,02 $; Seedream 5.5 desde 0,0072 $; GPT Image 2 desde 0,03 $; Flux Kontext desde 0,025 $).

### Cited Findings
- Gemini API, nivel de pago: Gemini 2.5 Flash Image (Nano Banana) a 0,039 $ (hasta 1024²; 0,0195 $ por lotes). Gemini 3 Pro Image (Nano Banana Pro): 0,134 $ en 1K/2K y 0,24 $ en 4K. Gemini 3.1 Flash Image (Nano Banana 2): 0,045 $ (0,5K), 0,067 $ (1K), 0,101 $ (2K) y 0,151 $ (4K). Nano Banana 2.1: 0,0336 $ (1K) y 0,0168 $ por lotes. Nano Banana 2 Lite: 0,0336 $ (1K). **Ninguno tiene nivel gratuito** — [AI Studio pricing [OFICIAL, dic-2026]](https://aistudio.google.com/docs/pricing)
- fal: Nano Banana a 0,0398 $ (con endpoint `/edit`), Nano Banana 2 a 0,08 $, Nano Banana Pro a 0,15 $ y Seedream 4.5 a 0,04 $. Seedream 5.0 Pro, GPT Image 2 y Nano Banana 2.1 se cobran «por unidad» — [fal pricing [OFICIAL]](https://fal.ai/pricing)
- kie.ai (desde): Nano Banana 0,02 $, Nano Banana 2 0,04 $, Pro 0,09 $. Seedream 4.5 0,0325 $, 5.5 0,0072 $, 5 Flash 0,0162 $. Flux Kontext 0,025 $. GPT Image 1.5 0,02 $ y GPT Image 2 0,03 $ — [kie.ai pricing](https://kie.ai/pricing)

### Inferences
- Para 10–30 fotos fijas de personaje, el coste es irrelevante (menos de 2 $ con cualquier opción). Lo que cuenta es la coherencia: Nano Banana Pro y Nano Banana 2 por la API oficial, con varias referencias, es lo más seguro en términos.

### Gaps
- No se comprobó cuántas imágenes de referencia admite cada modelo de imagen ni el precio oficial de OpenAI para GPT Image 2.

## ¿Qué quejas y qué fiabilidad tienen fal, kie.ai y Replicate en 2026?

### Takeaway
Sobre fal hay quejas concretas en 2026: cobros inesperados, cuentas bloqueadas, saldo que no aparece y peticiones atascadas. No se encontraron quejas concretas sobre kie.ai ni sobre Replicate (eso no las descarta: no se encontró información).

### Cited Findings
- fal no cobra los errores del servidor, pero sí las peticiones que fallan por la entrada del usuario. **El saldo prepago no es un tope de gasto** (puede quedar en negativo) — [WaveSpeed blog (competidor) [3.º]](https://wavespeed.ai/blog/ai-api-pricing/fal-ai-billing-failed-requests-unexpected-charges/)
- Sep-2026: un vídeo de 80 s en un endpoint de reescalado se facturó como 10.272 s, con un cargo de 40.500 $ y la cuenta bloqueada. fal lo compensó, pero tardó más de 48 h en responder — [WaveSpeed blog [3.º, competidor]](https://wavespeed.ai/blog/ai-api-pricing/fal-ai-billing-failed-requests-unexpected-charges/)
- Trustpilot 2026: cuenta bloqueada tras pedir el reembolso de generaciones fallidas, 20 $ de crédito que no aparecieron, quejas de facturación (feb-2026) — [Trustpilot fal.ai](https://ca.trustpilot.com/review/fal.ai)
- Issue de GitHub #939 (24-mar-2026): peticiones atascadas en IN_PROGRESS — [DEV Community](https://dev.to/q2408808/falai-concurrent-request-bug-stuck-inprogress-slots-with-no-fix-developers-are-switching-58l9)
- kie.ai dice no cobrar las tareas fallidas — [kie.ai pricing](https://kie.ai/pricing)

### Inferences
- Con un presupuesto de 20–30 $, conviene recargar poco cada vez y poner límites en el código (duración, número de llamadas), sobre todo en fal, donde el saldo puede quedar en negativo.

### Gaps
- No salieron hilos de Reddit (r/aivideo) ni reseñas de kie.ai o Replicate. Las fuentes sobre fal son en parte de un competidor (WaveSpeed) o anécdotas de Trustpilot.
