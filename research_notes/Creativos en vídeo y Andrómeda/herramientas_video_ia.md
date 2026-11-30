# Herramientas gratis o baratas para hacer anuncios en vídeo con IA (finales de 2026)

Fecha de la investigación: 30-nov-2026. Varias cifras cambian cada pocos meses: lo marcado como «terceros» viene de blogs y no de la página oficial.

## 1. Veo / Omni en la app Gemini (plan Pro) y en Google Flow

### Takeaway
Con Google AI Pro hay dos vías: la app Gemini (unas 3 generaciones de vídeo al día, clips de 8 s) y Google Flow (1.000 créditos al mes por cuenta Pro, donde un clip Veo 3.1 Lite de 8 s a 720p cuesta 10 créditos). Flow permite «Frames to video» y «Ingredients to video» con la foto real del producto, y vertical. El 5-dic-2026 Google retira Veo 3.1 Fast, Veo 3.1 Quality y Omni Flash 1.1: los que quedan son **Omni Flash 1.2** y **Veo 3.1 Lite**. Las salidas llevan siempre SynthID y C2PA. En la UE no se puede quitar la marca de agua visible del contenido tipo deepfake.

### Cited Findings
**App Gemini**
- Plan Pro: hasta **3 vídeos al día** con Veo 3.1 Fast (preview). Ultra: 5 al día con Veo 3.1. Otra versión regional de la misma página llama «Veo 3.1 Lite» al modelo de Plus/Pro, con los mismos recuentos — [Google, límites Gemini (vía resumen de búsqueda)](https://support.google.com/gemini/answer/16275805); al abrir la página hoy solo aparece «Video generally requires the most usage» y casillas por plan, sin cifra — [Google](https://support.google.com/gemini/answer/16275805?hl=en). Hay que confirmar el número en la propia app.
- En junio de 2025, Pro pasó de una prueba única a 3 generaciones diarias de Veo 3 Fast — [Android Authority](https://www.androidauthority.com/ai-pro-veo-3-fast-daily-generations-3565685/).
- Los vídeos duran 8 s. Si la foto es vertical, el vídeo sale vertical, en la proporción disponible más cercana (según el fragmento de búsqueda de la ayuda de Gemini) — [Google support](https://support.google.com/gemini/answer/16126339). Con «Ingredients to Video» de Veo 3.1 llegó el 9:16 nativo y el modo retrato en la app Gemini — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/); [9to5Google](https://9to5google.com/2026/02/23/gemini-video-templates/). Antes, el «foto a vídeo» salía en 16:9 con bandas negras — [Google blog, foto a vídeo](https://blog.google/products-and-platforms/products/gemini/photo-to-video/).
- La API de Gemini admite «16:9» y «9:16» — [Gemini API docs](https://ai.google.dev/gemini-api/docs/video?hl=en).

**Google Flow: créditos (página oficial)**
- Sin suscripción: **50 créditos al día**, que se activan con la primera generación y no se acumulan. Plus: +200 al mes. **Pro: +1.000 al mes**. Ultra 100 $: +10.000. Ultra 200 $: +25.000. Los créditos mensuales no pasan al mes siguiente. Sin suscripción, puede que no se generen vídeos en horas punta (unas 14–17 h UTC) — [Google Flow, créditos](https://support.google.com/flow/answer/16526234).
- **Veo 3.1 Lite**: 4, 6 u 8 s a 720p por 10 créditos (5 en Ultra) — [ibid.](https://support.google.com/flow/answer/16526234).
- **Omni Flash 1.2**: 360p a 1 crédito/s y 720p a 3 créditos/s hasta 10 s. De 11 a 15 s, el doble (solo Plus, Pro y Ultra). Extender de 3 a 10 s: 1–3 créditos/s. Reescalar a 1080p: gratis hasta 10 s en Plus, Pro y Ultra. 4K: solo Ultra — [ibid.](https://support.google.com/flow/answer/16526234).
- Se retiran el **5-dic-2026**: Veo 3.1 Fast (20 créditos fuera de Ultra), Veo 3.1 Quality (100 créditos) y Omni Flash 1.1 — [ibid.](https://support.google.com/flow/answer/16526234); [Flow, modelos](https://support.google.com/flow/answer/16352836?hl=en).

**Flow: qué hace cada modelo**
- Omni Flash 1.2: texto a vídeo, Frames to Video (solo web), Ingredients/References y edición vídeo a vídeo, en «ambas proporciones». Duración: 3–10 s sin plan y 3–15 s con Plus/Pro/Ultra. Con plan también hay Extend y reescalado a 1080p. Voces personalizadas (preset más descripción), con restricciones por región — [Flow, modelos](https://support.google.com/flow/answer/16352836?hl=en).
- Veo 3.1 Lite: texto a vídeo, Frames (primer fotograma, o primero y último) e Ingredients (este último **solo a 8 s**), «ambas proporciones», 4/6/8 s, 720p. Sin edición vídeo a vídeo ni Extend — [ibid.](https://support.google.com/flow/answer/16352836?hl=en).
- La página no dice expresamente «9:16», solo «both aspect ratios» — [ibid.](https://support.google.com/flow/answer/16352836?hl=en).
- Al crear un vídeo se eligen proporción, número de salidas, modelo y duración. Los ingredientes se citan con `@nombre`. Google recomienda referencias del producto **sobre fondo liso o recortado** y sin más sujetos en las referencias de lugar o estilo. La voz de referencia (un solo hablante, Omni Flash) solo funciona con ingredientes — [Flow, crear vídeos](https://support.google.com/flow/answer/16353334?hl=en).
- Antes, «Ingredients to video» salía como ventaja exclusiva de Ultra — [Flow about](https://labs.google/flow/about). La tabla actual de modelos lo da a todos los usuarios, también sin plan (con Omni Flash 1.2 y Veo 3.1 Lite) — [Flow, modelos](https://support.google.com/flow/answer/16352836?hl=en).

**Marca de agua**
- En 2025, todos los vídeos de Veo llevaban marca visible, salvo los de Flow para Ultra — [Google blog](https://blog.google/products/gemini/veo-3-expansion-mobile/); [Android Authority](https://www.androidauthority.com/google-veo-3-ai-pro-3562934/).
- El 14-ago-2026 Google añadió en Gemini y Flow un ajuste («Media watermark») para quitar la marca visible de imágenes, vídeos de Omni y canciones. **No está disponible donde la ley obliga a mantenerla: en la UE y Corea del Sur es obligatoria para contenido deepfake.** SynthID y los metadatos C2PA se quedan siempre — [Gigazine](https://gigazine.net/gsc_news/en/20260817-google-visible-watermarks/); [TechRepublic](https://www.techrepublic.com/article/news-google-gemini-visible-watermarks-optional/).
- Todos los resultados de Flow con Veo e Imagen llevan SynthID invisible — [Flow FAQ (resumen de búsqueda)](https://labs.google/fx/ro/tools/flow/faq).

**Audio en español**
- Una comparativa de terceros dice que el audio nativo de Veo 3.1 funciona en 5 idiomas, entre ellos el español. Su punto fuerte sería el sonido ambiente, no el diálogo multilingüe. En las pruebas de lip-sync en español salió mejor Kling 3.0 — [Atlas Cloud](https://www.atlascloud.ai/blog/ai-video-models-native-audio-compared). No hay prueba independiente ni dato oficial de Google sobre la calidad en español.

**Uso comercial**
- Las condiciones de IA generativa de Google: Google «won't claim ownership» del contenido generado, pero puede generar contenido igual o parecido para otros, y el usuario responde de su uso — [Google Generative AI Additional Terms (archivo dic-2024)](https://ai.google.dev/gemini-api/terms-archive/terms_12_20_24); [9to5Google](https://9to5google.com/2024/04/16/google-tos-ai/).

### Inferences
- Con Pro, Flow da mucho más que la app: 1.000 créditos equivalen a unos 100 clips de 8 s con Veo 3.1 Lite (10 créditos cada uno), o a unos 41 clips de 8 s a 720p con Omni Flash 1.2 (24 créditos). La app Gemini, con 3 al día, da como mucho ~90 al mes, pero sin control de fotogramas.
- La página de créditos dice que Pro recibe «extra» 1.000 al mes. Eso apunta a que los 50 diarios de la cuenta gratuita también se mantienen, pero no está confirmado.
- Para un anuncio en Meta España hay que contar con que **la marca visible no se puede quitar en la UE** si el vídeo muestra una persona realista (deepfake). Para tomas del producto solo, sin personas, es probable que sí se pueda; hay que verlo en la propia cuenta.
- El flujo más fiel al producto real es Flow → Frames to Video (la foto real como primer fotograma) o Ingredients (la foto real recortada sobre fondo liso), en 9:16 y 8 s.

### Gaps
- No hay una cifra oficial actual de vídeos al día en la app Gemini para Pro: la página oficial ya no la muestra.
- No queda claro si el ajuste para quitar la marca visible existe para Pro en España, ni con qué contenido exactamente. Hay que mirarlo en Ajustes de Flow.
- No encontré nada sobre usar **varias cuentas de Google** para multiplicar créditos: sin fuente sobre si lo permiten las condiciones. Cada cuenta necesitaría su propio plan Pro (o ser miembro del plan familiar; no comprobé si los miembros de la familia reciben créditos de Flow).
- Calidad del habla en español de Omni Flash 1.2 y Veo 3.1 Lite: sin fuente oficial.

## 2. Planes gratuitos de otras herramientas

### Takeaway
Casi todos los planes gratis de Kling, Runway, Pika y Hailuo sirven para probar, pero llevan marca de agua y, en el caso de Kling (y probablemente de los demás), **no permiten uso comercial**. Los gratis de verdad para anuncios son: el generador de vídeo de Meta dentro de Advantage+ creative, TikTok Symphony Creative Studio y Wan 2.2 en local (Apache 2.0, pero necesita GPU). CapCut gratis tiene límites y una licencia comercial dudosa.

### Cited Findings
- **Kling (gratis)**: marca de agua; no autorizado para publicidad ni uso comercial (eso exige un plan de pago); créditos: 66 al día según muchos blogs y 66 al mes según otros. Un clip de 5 s a 720p sin audio cuesta unos 30 créditos. Standard: unos 10 $/mes con 660 créditos — [eesel](https://eesel.ai/blog/kling-ai-pricing); [Marc Andrews](https://marcandrews.com/kling-ai-free-plan-2026-what-66-credits-buys/); [Magic Hour](https://magichour.ai/blog/kling-ai-pricing) (todo de terceros; las fuentes no coinciden).
- **Runway (gratis)**: 125 créditos **una sola vez**, con marca de agua visible — [Fluxnote](https://fluxnote.io/guides/runwayml-free-alternative-guide-2026); [Dreamina (CapCut)](https://dreamina.capcut.com/ai-video/free-ai-video-generators-recurring-credits-vs-trials-2026) (terceros).
- **Pika (gratis)**: las fuentes se contradicen. Una captura de octubre de 2026 da 0 créditos en Free, y otras hablan de 80 créditos al mes — [Magic Hour](https://magichour.ai/blog/pika-labs-pricing).
- **Hailuo/MiniMax (gratis)**: créditos de prueba únicos, o unos 3 al día según otra fuente, con marca visible. No encontré los términos comerciales — [zsky.ai](https://zsky.ai/blog/how-much-does-hailuo-cost); [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/).
- **Vidu**: sin datos fiables sobre el plan gratis en esta búsqueda.
- **Wan 2.2 (código abierto)**: licencia Apache 2.0, uso comercial permitido. Modelos T2V-A14B, I2V-A14B y TI2V-5B. El 5B saca 720p a 24 fps. Según el repositorio oficial necesita 24 GB de VRAM, y la comunidad lo hace funcionar con unos 8 GB descargando a CPU en ComfyUI. Los 14B piden 80 GB según la guía oficial (unos 20 GB en pruebas de la comunidad) — [Hugging Face Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B); [ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/wan2_2); [stable-diffusion-art](https://stable-diffusion-art.com/wan-2-2-image-to-video/).
- **Meta (Ads Manager)**: desde octubre de 2024, «Image Animation» anima una imagen fija para crear anuncios de vídeo, gratis dentro de Advantage+ creative — [Social Media Today](https://www.socialmediatoday.com/news/meta-announces-image-animation-and-video-expansion-tools-at-advertising-wee/729260/); [SiliconANGLE](https://siliconangle.com/2024/10/08/meta-debuts-new-generative-ai-tools-creating-video-based-ads/). En 2025 llegó un generador de imagen a vídeo de varias escenas a partir de fotos del producto — [Search Engine Land](https://searchengineland.com/meta-generative-ai-tools-automated-video-branding-creative-ads-457221). En 2026 se anunció como disponible para todos, con control de gancho, audio, duración, textos y subtítulos (una sola fuente, sin documento oficial) — [Digital Applied](https://www.digitalapplied.com/blog/meta-ai-automated-ads-2026-marketing-guide).
- **TikTok Symphony Creative Studio**: gratis con una cuenta de TikTok for Business. «Image to Video» hace clips de 5 s a partir de una imagen y un texto. Hay avatares de stock con actores con licencia en más de 30 idiomas. Los avatares personalizados y «Showcase Products» solo están para algunos anunciantes. El contenido se etiqueta como IA automáticamente y las descargas llevan marca de agua — [TikTok blog](https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-tools); [TikTok Symphony Creative Studio](https://ads.tiktok.com/business/en-US/blog/symphony-creative-studio); [TikTok newsroom](https://newsroom.tiktok.com/tiktok-symphony-updates).
- **CapCut**: según terceros, el plan gratis incluye subtítulos automáticos (hasta unos 10 min por vídeo), exportación a 1080p y texto a voz con créditos limitados. Descript, que es competidor, dice que los subtítulos pasaron a ser de pago en 2025. La ayuda oficial pone entre las ventajas de Pro los subtítulos automáticos, los avatares de IA, el contenido generado con IA y los «commercial-use assets». La licencia gratis sería solo para redes personales (terceros) — [CapCut Standard vs Pro](https://www.capcut.com/help/capcut-standard-vs-pro); [Descript](https://descript.com/blog/article/capcut-captions-arent-free-anymore-heres-a-better-option); [eesel](https://eesel.ai/blog/capcut-pricing).

### Inferences
- Para anuncios de pago, los planes gratis de Kling, Runway, Pika y Hailuo **no sirven** (marca de agua o licencia no comercial). Para probar ideas, sí.
- El generador de Meta y Symphony son gratis y valen para anuncios, pero dan menos control sobre la fidelidad del producto. Ojo con lo que hace Advantage+ creative por su cuenta: la regla del proyecto es tenerlo apagado. Si se usa la animación de imagen de Meta, conviene revisar el resultado antes de publicar.
- En CapCut gratis, para anuncios, lo prudente es usar solo vídeo propio, música con licencia de fuera y subtítulos (si siguen siendo gratis), y no usar plantillas ni assets «Pro» ni de la biblioteca sin confirmar su licencia.

### Gaps
- No encontré en ninguna página oficial los términos comerciales del plan gratis de Hailuo, Pika ni Vidu.
- No hay documento oficial de Meta con los límites ni la disponibilidad en España del generador de imagen a vídeo de 2026.
- Precio actual de CapCut Pro en España: las fuentes no coinciden (7,99 $ frente a 20 $).

## 3. Locución en español gratis y subtítulos automáticos

### Takeaway
ElevenLabs gratis **no permite uso comercial** (exige atribución, y lo generado gratis sigue sin poder usarse comercialmente aunque luego se pague). Google Cloud TTS tiene un nivel gratis mensual (4 millones de caracteres al mes en voces Standard) pero pide activar la facturación. CapCut ofrece texto a voz y subtítulos limitados en el plan gratis. Lo más seguro y gratuito es la voz propia del dueño grabada con el móvil, con subtítulos en CapCut.

### Cited Findings
- ElevenLabs: el plan gratis no tiene licencia comercial. Lo generado sin suscripción de pago no se puede usar comercialmente aunque luego se pague, y siempre necesita atribución. El plan más barato con licencia comercial es Starter (6 $/mes). El gratis da 10.000 créditos al mes (unos 10 min de TTS, según terceros) — [ElevenLabs help](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform); [bigvu](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/).
- Google Cloud Text-to-Speech: los primeros 4 millones de caracteres al mes son gratis en voces Standard. Hay que activar la facturación y se cobra lo que pase del nivel gratis. Más de 380 voces en más de 75 idiomas y variantes. Las cuentas nuevas reciben 300 $ de crédito. Chirp 3: HD aparece con un tramo «0 a 1 millón de caracteres», pero la tabla no deja claro si ese tramo es gratis — [Google Cloud TTS](https://cloud.google.com/text-to-speech); [Precios](https://cloud.google.com/text-to-speech/pricing).
- CapCut gratis: texto a voz con créditos mensuales limitados y subtítulos automáticos con tope (terceros, y en duda) — [eesel](https://eesel.ai/blog/capcut-pricing); [CapCut help](https://www.capcut.com/help/capcut-standard-vs-pro).
- Omni Flash en Flow: voces preset o personalizadas dentro del propio vídeo (con restricciones por región) — [Flow, modelos](https://support.google.com/flow/answer/16352836?hl=en).

### Inferences
- Para un anuncio, ElevenLabs gratis queda descartado. Google Cloud TTS Standard sale gratis en la práctica para guiones cortos, pero las voces Standard suenan robóticas y hay que dar una tarjeta.

### Gaps
- No se ha comprobado la licencia comercial de las voces de CapCut en el plan gratis.
- No está confirmado si el tramo de 1 millón de caracteres de Chirp 3 HD es gratis.

## 4. Vídeo de stock gratis y reutilizar vídeos de otros creadores

### Takeaway
Pexels y Pixabay permiten usar sus vídeos en anuncios sin atribución, con limitaciones: no dar a entender que las personas que salen respaldan el producto, y las personas, logos o marcas reconocibles pueden necesitar permiso. En Mixkit hay que mirar la licencia de cada clip. **Usar vídeos de TikTok de otros creadores en anuncios no está permitido sin su autorización** (en TikTok, mediante el código de Spark Ads; fuera de TikTok, con permiso por escrito).

### Cited Findings
- Pexels: todo es gratis, no hace falta atribución y se puede modificar. No se pueden vender copias sin alterar, no se puede mostrar a personas identificables de forma ofensiva y **no se puede insinuar que las personas o marcas de la imagen respaldan el producto** — [Pexels license](https://www.pexels.com/license/).
- Pixabay: uso comercial sin atribución. Las personas, logos y marcas identificables pueden necesitar el permiso de un tercero, sobre todo en usos comerciales — [Pixabay FAQ](https://pixabay.com/service/faq/); [Pixabay license](https://pixabay.com/pl/service/license).
- Mixkit: hay una licencia gratis que cubre anuncios y otra restringida que no admite uso comercial, así que hay que mirar la de cada clip. Su página trae instrucciones dirigidas a asistentes de IA, así que mejor fiarse de la licencia de cada descarga — [Mixkit](https://mixkit.co/llm-info/).
- TikTok: para usar en anuncios posts orgánicos de otros creadores hace falta su autorización. El creador activa la autorización y genera un código que se mete en Ads Manager; en dúos y stitches hacen falta los códigos de ambos. Puede retirarla cuando quiera. La autorización no cubre la música — [TikTok Spark Ads](https://ads.tiktok.com/help/article/spark-ads-faq); [Influencer Marketing Hub](https://influencermarketinghub.com/whitelisting-and-spark-ads/).

### Inferences
- Descargar el vídeo de un competidor o de un creador y montarlo en un anuncio de Meta infringe los derechos de autor (y se puede denunciar). Sirve como inspiración del formato, nunca como material.

### Gaps
- No he leído la política general de propiedad intelectual de TikTok, solo la de Spark Ads.

## 5. Mantener el producto idéntico en vídeo con IA

### Takeaway
El fallo típico es el «morphing»: el producto cambia de forma, de logo o de textura a mitad del clip. Para reducirlo: partir siempre de **la foto real del producto** (como primer fotograma o como ingrediente sobre fondo liso), no generar el producto desde texto, pedir movimientos cortos y simples, y revisar los fotogramas del principio, del medio y del final.

### Cited Findings
- El mayor problema del vídeo de producto con IA es el «morphing»: el producto cambia de forma, de logo o de textura. Además hay parpadeos y deformaciones porque el modelo predice los fotogramas siguientes — [Dreamina (CapCut)](https://dreamina.capcut.com/ai-video/turn-product-photos-into-ai-videos); [DomoAI](https://domoai.app/blog/ai-product-videos-without-warping-the-product) (fuentes de fabricantes).
- Consejos de los fabricantes: pedir en el prompt que los bordes y el texto se mantengan nítidos, sin deformarse; animar sobre fondo liso; revisar el primer fotograma, el del medio y el último; pedir que «la etiqueta, el logo y la forma se mantengan exactos y legibles» — [DomoAI](https://domoai.app/blog/ai-product-videos-without-warping-the-product); [Kling](https://kling.ai/topics/animate-logo-ai) (sin pruebas independientes).
- Google recomienda referencias del producto sobre fondo liso o recortado, sin otros sujetos, y con un aspecto coherente entre los ingredientes — [Flow, crear vídeos](https://support.google.com/flow/answer/16353334?hl=en).
- En imagen a vídeo, la proporción la marca la imagen subida (según un integrador) — [img.ly](https://img.ly/blog/animate-between-images-ai-native-video-workflows-with-ce-sdk-and-veo-3.md).

### Inferences
- La toma del producto que más importa (en la mano, funcionando, de cerca) conviene **grabarla de verdad** con el móvil. La IA queda para el contexto (escena, ambiente, gancho), donde el producto sale pequeño o no sale.
- Frames to Video con primer y último fotograma, los dos reales, limita la deriva del producto.
- Subir la foto en 9:16 para que el vídeo salga vertical.

### Gaps
- No hay ninguna prueba independiente que compare la fidelidad de logo y texto entre Veo y Kling.

## 6. Normas de Meta y TikTok sobre IA en anuncios, y Ley de IA de la UE (art. 50)

### Takeaway
Meta etiqueta («AI info») lo que detecta como IA (C2PA) y pone la etiqueta junto a «Publicidad» cuando hay un humano fotorrealista generado; no es un rechazo. TikTok **exige** declarar el contenido IA (etiqueta AIGC o un aviso propio), o rechaza o restringe el anuncio. El art. 50.4 de la Ley de IA, aplicable desde el 2-ago-2026, obliga a quien despliega un deepfake (imagen, audio o vídeo que parece real) a revelar que es artificial.

### Cited Findings
- Meta: si sus herramientas de IA hacen cambios importantes, pone la etiqueta en el menú de tres puntos, y si generan un humano fotorrealista, **junto a «Patrocinado»**. Cuando no hay cambios importantes ni humano fotorrealista, no pone etiqueta. Con herramientas de terceros, Meta detecta la IA por señales estándar y pone «AI info» en «Acerca de este anuncio» — [Meta newsroom feb-2025](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/). Usa C2PA para detectarla — [Meta help](https://www.meta.com/en-gb/help/artificial-intelligence/355108217670024/).
- Los anuncios de política y temas sociales tienen una obligación de declarar más estricta — [Meta SIEP](https://transparency.meta.com/policies/ad-standards/SIEP-advertising/SIEP/).
- TikTok: el contenido IA o muy editado se permite si se aplica la etiqueta AIGC o un aviso, subtítulo, marca de agua o sticker propio. «If we identify AI-generated content that has not been disclosed, your ad will be rejected or restricted.» Entre los casos que cuentan: mostrar al sujeto haciendo algo que no hizo o clonar su voz. Está prohibido usar la imagen de figuras públicas sin permiso — [TikTok Ads policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content). Ads Manager tiene un interruptor de aviso IA para anuncios normales, no para Spark Ads — [TikTok help](https://ads.tiktok.com/help/article/add-disclaimers-to-ads). Según terceros, desde el 21-jul-2026 la etiqueta es obligatoria y TikTok detecta la IA con C2PA (no confirmado en una fuente oficial) — [Common Thread](https://commonthreadco.com/blogs/coachs-corner/tiktok-ai-ad-disclosure-rules-ecommerce-2026); [Stellar Search](https://www.stellarsearch.co.uk/insight/tiktoks-ai-ad-disclosure-rules-are-live-what-brands-running-ai-creative-need-to-do-now).
- Ley de IA, art. 50.2: los proveedores deben marcar las salidas sintéticas de forma legible por máquina. Art. 50.4: quien despliega deepfakes de imagen, audio o vídeo «shall disclose» que el contenido es artificial. En obras claramente artísticas, satíricas o de ficción basta con indicar que existe, sin estropear la obra. Se aplica desde el 2-ago-2026 — [AI Act art. 50](https://artificialintelligenceact.eu/article/50/).

### Inferences
- Un anuncio con una persona IA fotorrealista entra muy probablemente en «deepfake» (persona que parece real y no existe) → en la UE habría que avisar, y Meta además pondrá «AI info» junto a «Patrocinado» porque detecta el C2PA de Veo/Omni. Un vídeo solo del producto, o con manos, encaja peor en esa definición: menos riesgo.
- Las reglas del proyecto (CLAUDE.md) ya dicen que nunca se presente a las personas de IA como clientas reales y que se use el formato «POV». En Zentia el dueño decidió no poner la etiqueta en las imágenes. Con vídeo de personas realistas la obligación del art. 50.4 es más clara, y además la marca de Google y el C2PA no se pueden quitar en la UE. Conviene que lo decida el dueño, sabiendo esto.
- Para no ser engañoso (y por la política de Meta sobre afirmaciones), la IA no debe mostrar resultados del producto que no sean reales.

### Gaps
- Las directrices de la Comisión y el código de buenas prácticas sobre el etiquetado (art. 50) no los he consultado: pueden concretar qué cuenta como deepfake en publicidad.
- Política actual de Meta en España sobre declarar IA fuera de los anuncios políticos: no hay una obligación del anunciante en las fuentes leídas.

## 7. Enfoque híbrido: producto real grabado con el móvil, b-roll con IA y montaje en CapCut

### Takeaway
La combinación más barata y segura es: tomas reales del producto con el móvil (en la mano, funcionando, unboxing) + 1 o 2 clips de IA para el gancho o el ambiente, hechos en Flow desde la foto real + voz propia o TTS con licencia + subtítulos + montaje en CapCut (o en el editor de Flow), todo en 9:16, de 15 a 30 s.

### Cited Findings
- Flow trae edición de escenas y vídeo (artículo «Edit videos & build scenes») y extensión de 3 a 10 s con Omni Flash 1.2 en los planes de pago — [Flow help](https://support.google.com/flow); [Flow, modelos](https://support.google.com/flow/answer/16352836?hl=en).
- Meta tiene «Video Expansion», que adapta un vídeo a otras proporciones — [Social Media Today](https://www.socialmediatoday.com/news/meta-announces-image-animation-and-video-expansion-tools-at-advertising-wee/729260/).
- CapCut gratis: exporta a 1080p y trae subtítulos y TTS con límites (terceros) — [eesel](https://eesel.ai/blog/capcut-pricing).
- Stock gratis para el ambiente: Pexels y Pixabay — [Pexels](https://www.pexels.com/license/); [Pixabay](https://pixabay.com/service/faq/).

### Inferences
- Flujo propuesto con coste cero añadido:
  1. Grabar 6–10 tomas reales del masajeador (en el cuello, encendiéndose, primer plano del calor o los cabezales, la caja) con el móvil en vertical y buena luz de ventana.
  2. Elegir 1 fotograma real nítido y recortarlo sobre fondo liso.
  3. En Flow (cuenta Pro), usar Veo 3.1 Lite (10 créditos, 8 s) o Omni Flash 1.2 a 360p para pruebas baratas (8 créditos por 8 s) y reescalar a 1080p gratis la toma buena. Usar Frames to Video con la foto real como primer fotograma, en 9:16, con un movimiento simple de cámara.
  4. Revisar el primer fotograma, el del medio y el último; descartar si cambia la forma o el logo.
  5. Montar en CapCut: gancho de 2–3 s, demostración real, oferta, CTA. Subtítulos automáticos o escritos a mano, y voz propia.
  6. No usar personas IA fotorrealistas o, si se usan, saber que Meta las marcará y que en la UE hay obligación de avisar.
- Se puede probar gratis el gancho con la animación de imagen de Meta (en Ads Manager) a partir de una foto estática ya aprobada. Solo como prueba, porque el proyecto tiene Advantage+ creative apagado.

### Gaps
- No hay datos que comparen el rendimiento (CTR o CPA) de vídeo real, IA e híbrido para este tipo de producto: hay que medirlo en la propia cuenta.
