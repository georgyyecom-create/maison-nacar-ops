# Calidad de modelos de vídeo/imagen IA para anuncios de plastilina + voz en español de España (dic-2026)

Investigado el 8-dic-2026. Aviso general: casi todas las comparativas de estilo «plastilina» son blogs de proveedores o revendedores; el único dato ciego independiente es Artificial Analysis (AA), que **no tiene categoría de animación/estilizado**. Runway y Luma no aparecen en los rankings de AA.

## 1. Rankings ciegos y comparativas (sobre todo estilizado/animación)

### Takeaway
En los rankings ciegos de AA (diciembre de 2026), Seedance 2.5 y Kling 4.0 son las opciones fuertes con API que están en la parte alta. Veo 3.1 (Lite/Fast/Quality) se ha quedado bastante por detrás, por debajo de Kling 3.0. No existe ningún ranking ciego específico de plastilina: lo de la plastilina sale de casos prácticos, no de pruebas controladas.

### Cited Findings
- AA Image-to-Video v2.1 (lo más relevante, porque partimos de fotogramas aprobados), Elo / precio por minuto vía API: 1. Seedance 2.5 1163 (jul-2026, 34,12 $/min); 2. MAGI-2 1162 (4,80 $); 5. Seedance 2.0 1141 (22,45 $); 6. **Kling 4.0 1140** (oct-2026, 12,60 $); 7. MiniMax H3 768p 1136 (4,80 $); 8. **Seedance 2.5 Flash 720p 1130** (nov-2026, 9,00 $); 14. MiniMax H3 Max 1118 (9,60 $); 16. Wan 3.0 1112 (12 $); 22. PixVerse V6 Max 1051 (7,47 $). Fuera del top 25: Kling 3.0 Omni Pro 1005 (8,40 $), Kling 3.0 Pro 1000 (ancla, 10,08 $), **Veo 3.1 952 (24 $)**, **Veo 3.1 Lite 935 (4,80 $)**, **Veo 3.1 Fast 934 (7,20 $)**, PixVerse V6 935 — [AA I2V](https://artificialanalysis.ai/video/leaderboard/image-to-video)
- AA Text-to-Video v2.1: Wan 3.0 y Utopai X empatan en 1172; MiniMax H3 1163; Seedance 2.5 1151; Kling 4.0 1143; Veo 3.1 962, Lite 953, Fast 952 (puestos 30–32) — [AA T2V](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- AA solo filtra por «Overall», con o sin audio y modelos abiertos: no hay ranking de animación, 3D ni estilizado — [AA T2V](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- Las capturas de AA que circulan no coinciden entre sí (en septiembre, Gemini Omni Flash 1238 encabezaba T2V con audio, otra escala) — [Benchmarklist T2V](https://benchmarklist.com/benchmarks/artificial_analysis_text_to_video/)
- Comparativas generales: Seedance 2.5 y Kling 4.0 son «las más completas», con clips de hasta 30 s con audio; Kling 3.0 es «el líder en movimiento y física»; Veo 3.1 gana en realismo y sincronía labial, pero los clips base son de 8 s — [WaveSpeed](https://wavespeed.ai/blog/posts/ai-video-generation-models-2026/); [OpenCreator](https://opencreator.io/blog/ai-video-models-comparison-2026)
- Runway Gen-4.5: los proveedores lo describen como fuerte en consistencia de personaje a partir de una sola referencia; 25 créditos por segundo; Gen-4.5 solo hace T2V e I2V (las referencias pueden ir con otros modelos). En Luma (Ray3.x) el resultado puede alejarse de la referencia hacia un estilo «cinematográfico interpretativo». Las fuentes son de un revendedor o de la propia Luma, no independientes — [DataCamp](https://www.datacamp.com/tutorial/runway-gen-4-5); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/kling-ai-vs-runway-vs-luma); [Luma](https://lumalabs.ai/news/runway-ai)
- Caso real de plastilina (videoclip, agosto de 2026): Kling para acciones sueltas y momentos de emoción (andar, pararse, levantar la vista, lágrimas); Seedance para secuencias de varios pasos que enlazan planos. Prompt de Kling: velocidad → mirada → emoción → cámara, más «no dialogue, no lip sync, no character deformation». Prompt de Seedance: «Preserve the character, miniature landscape, lighting and clay texture across every shot». Problemas que se querían evitar: movimiento demasiado suave, personaje distinto entre planos, demasiada acción en un plano. Regla: una acción y una emoción por plano — [note.com EMC AI Lab](https://note.com/emc_ai_lab/n/na7ecd7868a7c?hl=en)
- Método de anuncios de plastilina «usado por más de 100 agencias» (may-2026, algo antiguo): imágenes con Nano Banana 2 o GPT Image; vídeo con Seedance 1.5 por defecto («9 de cada 10 veces basta») y Kling 3/2.6 solo si hace falta más limpieza; **clips de 4 s**; en cada prompt, la línea de estilo «Ensure handmade stop-motion clay animation throughout the video, non-CGI, non-cinematic» (para estilo Pixar, «limited frame rate») — [Ori Silver Substack](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)

### Inferences
- Para plastilina con un solo personaje y API, el orden razonable por evidencia es: **Kling 4.0 (Omni/Elements) ≈ Seedance 2.5 > Seedance 2.5 Flash (relación calidad-precio) > MiniMax H3 / Wan 3.0 > Kling 3.0 > PixVerse V6 > Veo 3.1 (cualquier versión)**. Veo 3.1 Lite es barato, pero en las pruebas ciegas queda claramente por debajo.
- El riesgo de que salga «CGI brillante» o de movimiento demasiado suave se combate con el prompt (non-CGI, limited frame rate, clay texture) más que eligiendo un modelo concreto: ninguna fuente atribuye ese fallo a un modelo en particular.

### Gaps
- No encontré pruebas ciegas de plastilina o stop-motion, ni hilos de Reddit o comparativas de YouTube de oct–dic 2026 con datos concretos.
- No hay datos de Hailuo como marca separada (en AA sale como MiniMax H3), ni de Runway o Luma en AA.
- «Kling 4.0 Turbo» y «Seedance 2.0 Mini» no aparecen con evaluaciones propias.

## 2. Consistencia del personaje y varias referencias (personaje + producto)

### Takeaway
Kling 4.0 (Omni Reference / Elements) y Seedance 2.5 son los que admiten de forma nativa varias referencias de imagen (personaje + producto) en una sola generación. Veo 3.1 acepta hasta 3 imágenes («Ingredients»). Para las imágenes fijas, Nano Banana (2/Pro) y Seedream 5 aceptan hasta unas 14 referencias.

### Cited Findings
- Kling 4.0: Omni Reference con hasta 7 elementos (3 de ellos de vídeo) y hasta 15 recursos de referencia en total (imágenes, vídeos, voces, elementos); primer y último fotograma, y como novedad sobre la 3.0, hasta 10 fotogramas clave. Kling 4.0 Flash: 3–20 s, 720p. Se anunció el 28-sep-2026 con lanzamiento completo en octubre (AA lo lista como «Oct 2026») — [Kling 4.0 guía](https://kling.ai/quickstart/kling-4-model-user-guide); [Kling 4 vs 3](https://kling.ai/blog/kling-4-vs-3?tab=product-features)
- Biblioteca de Elements de Kling: el personaje se crea una vez con 2–4 imágenes (frente y otros ángulos) y se cita con @ en cada generación — [PromptsRush](https://promptsrush.com/blog/how-to-keep-characters-consistent-in-kling-ai)
- Seedance 2.5: según un proveedor, admite hasta 30 imágenes más referencias de vídeo y audio en una petición. BytePlus **no admite subir referencias con caras humanas reales** (con un personaje de plastilina no afecta) — [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters); [Seedance 2 reference resumen](https://opencreator.io/blog/ai-video-models-comparison-2026)
- Seedance 2.0: hasta 9 imágenes de referencia — [OpenCreator](https://opencreator.io/blog/ai-video-models-comparison-2026)
- Veo 3.1: «Ingredients to Video» con hasta 3 imágenes de referencia, más primer y último fotograma — [Hedra](https://www.hedra.com/models/video/google/veo-31-fast); [Google Developers](https://developers.googleblog.com/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)
- Imágenes fijas, AA: en texto a imagen lidera GPT Image 2.5 (Elo 1196); Nano Banana 2 (Gemini 3.1 Flash Image, feb-2026) está 6.º con 1123. En edición, que es lo que importa para insertar el producto, lidera MAI-Image-2.7 (1217), seguido de Kling Image 4.0 (1184) y GPT Image 2 high (1141); FLUX 3 Image Klein está en 1067 entre los abiertos — [AA T2I](https://artificialanalysis.ai/image/leaderboard/text-to-image?category=uiux_design); [AA Editing](https://artificialanalysis.ai/image/leaderboard/editing)
- Nano Banana frente a Seedream: Nano Banana 2/Pro admite hasta unas 14 referencias; Seedream 5.0 Pro, hasta 14. Las conclusiones se contradicen: Runware dice que Seedream 5.5 gana a Nano Banana 2.1 manteniendo la identidad en varias ediciones (y Decrypt coincide), mientras que una prueba de e-commerce prefiere Nano Banana Pro para fotos de producto uniformes en lote — [Runware](https://runware.ai/blog/seedream-5-5-vs-nano-banana-2-1); [Decrypt](https://decrypt.co/359700/image-ai-leap-google-bytedances-latest-models); [DEV](https://dev.to/preecha/e-commerce-showdown-nano-banana-pro-vs-seedream-4-for-product-imagery-d36); [fal](https://fal.ai/learn/devs/seedream-5-0-pro-vs-nano-banana-2)

### Inferences
- Flujo recomendado: hoja de personaje de plastilina (frente, 3/4 y perfil) → Element de Kling o referencia de Seedance → cada plano por imagen a vídeo a partir de una imagen aprobada.
- Para imágenes con el producto: Nano Banana o Seedream con la foto real del producto como referencia. MAI-Image y Kling Image 4.0 encabezan la edición en AA, pero no hay pruebas concretas de fidelidad de producto.

### Gaps
- No hay métricas independientes de consistencia de personaje entre modelos de vídeo; las cifras de referencias que admite cada uno salen de documentación o revendedores.
- No hay datos sobre Flux Kontext (parece sustituido por FLUX 2/3) ni sobre Seedream 4 en los rankings actuales.

## 3. Buenas prácticas: imagen a vídeo, primer y último fotograma, duración del clip

### Takeaway
El consenso es imagen a vídeo desde imágenes aprobadas (nunca texto a vídeo), primer y último fotograma cuando haya un cambio de pose, y clips de unos 4–5 s con una sola acción por plano.

### Cited Findings
- Cada imagen sirve de fotograma inicial o final y el modelo genera el movimiento entre ambos. Clips de 4 s (al ritmo del anuncio y sin gastar créditos en metraje que luego se corta). Tres bloques en cada prompt: bloqueo del personaje, dirección de cámara y bloqueo del estilo — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- Una acción y una emoción por plano; meter demasiada acción en un plano causa fallos — [note.com](https://note.com/emc_ai_lab/n/na7ecd7868a7c?hl=en)
- Primer y último fotograma disponibles en Veo 3.1 / Lite / Fast (fal: first_frame_url + last_frame_url, siempre con audio), Kling 3.0 y 4.0 (la 4.0 añade hasta 10 fotogramas clave) — [fal Veo 3.1 Lite FLF](https://fal.ai/models/fal-ai/veo3.1/lite/first-last-frame-to-video/api); [Kling 4 vs 3](https://kling.ai/blog/kling-4-vs-3?tab=product-features)
- Precios de Veo 3.1 por segundo (Google): Lite 0,05 $ a 720p y 0,08 $ a 1080p; Fast 0,10 $ a 720p y 0,12 $ a 1080p desde el 7-abr; Quality 0,40 $ — [Google blog Veo 3.1 Lite](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/)

### Inferences
- Para unos 15 planos de 4 s (unos 60 s), el coste de generación por API, con 2–3 intentos por plano, sería aproximadamente: Seedance 2.5 Flash, ~18–27 $; Kling 4.0, ~25–38 $; Seedance 2.5, ~68–100 $ (calculado con los $/min de AA). Es una estimación, no una cita.

### Gaps
- No encontré medidas de a partir de qué duración aumentan los fallos en cada modelo; lo de los 4 s es experiencia de practicantes.

## 4. Mantener el producto real idéntico

### Takeaway
No hay ninguna fuente que garantice que un modelo de vídeo reproduce el producto exacto. Lo más seguro es meter el producto en la imagen fija con la foto real como referencia, que en el vídeo se mueva poco y, en los planos del producto, usar el vídeo del proveedor (o la foto real con un movimiento de cámara).

### Cited Findings
- El método de agencias sube referencias de imagen del producto al generador de prompts, pero no explica cómo se mantiene uniforme entre escenas — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- Nano Banana Pro, recomendado para fotos de producto uniformes en lote — [DEV](https://dev.to/preecha/e-commerce-showdown-nano-banana-pro-vs-seedream-4-for-product-imagery-d36)
- La propia guía de Kling 4.0 advierte de que las cifras de referencias son límites, no objetivos recomendados — [AIIDEList](https://aiidelist.com/blog/kling-4)

### Inferences
- Planos de plastilina solo con el personaje y planos del producto con el vídeo del proveedor o la foto real, montados en CapCut. Así se cumple la regla del proyecto de que el producto sea idéntico al real.
- Si el producto sale dentro de un plano de plastilina, mejor que esté quieto o en movimiento lento y revisar fotograma a fotograma los logotipos, botones y la forma.

### Gaps
- No hay pruebas publicadas de fidelidad de producto en vídeo (deformación del logotipo o de la forma) por modelo.

## 5. Plano «en corte» anatómico de plastilina (músculos del cuello en capas, sin sangre)

### Takeaway
No encontré ninguna fuente que pruebe este tipo de plano. Hay que tratarlo como una imagen fija hecha con el generador de imágenes y animarla poco.

### Cited Findings
- No hay fuentes con datos.

### Inferences
- Un corte estilizado de «capas de plastilina» se parece más a una ilustración que a algo médico. Además, la regla del proyecto prohíbe claims de salud: el texto no puede decir «alivia» ni «cura».

### Gaps
- No hay pruebas por modelo ni datos de rechazos por filtros de contenido en planos anatómicos.

## 6. Voz en off en español de España por API y marcas de tiempo por palabra

### Takeaway
ElevenLabs es la referencia de calidad en castellano (0,08 $ por cada 1.000 caracteres con v3/Multilingual v2; derechos comerciales desde el plan Starter de 6 $/mes; hay voces castellanas en su biblioteca). Gemini TTS, Azure y OpenAI son entre 5 y 10 veces más baratos. Para los subtítulos: la alineación forzada de ElevenLabs o Scribe (0,20 $/hora).

### Cited Findings
- API de ElevenLabs: Eleven v3 y Multilingual v2, 0,08 $ por 1.000 caracteres; Flash/Turbo, 0,04 $. Planes: Starter 6 $/mes (1 $ el primer mes), Creator 22 $, Pro 99 $, Scale 299 $, Business 990 $. Con el plan Free (pago por uso) no se pueden usar las voces de la Voice Library por API — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Uso comercial desde Starter; el plan gratuito no lo incluye — [BIGVU](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/); [DEV techsifted](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549). Otras fuentes de septiembre daban 0,10 $ por 1.000 caracteres: los precios cambian — [ModelsLab](https://modelslab.com/elevenlabs-api-pricing)
- Voces castellanas oficiales: David Martin (narración), Carmelo (narración), Sara Martin (educativa) — [ElevenLabs castellano](https://elevenlabs.io/es/text-to-speech/spanish-castilian-accent)
- La alineación forzada de ElevenLabs se cobra igual que la conversión de voz a texto; máximo de 3 GB, 10 h y 675.000 caracteres; no admite diarización — [ElevenLabs Forced Alignment docs](https://elevenlabs.io/docs/overview/capabilities/forced-alignment). Scribe por lotes, 0,20 $/hora — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Gemini 3.8 Flash TTS (preview): 0,50 $ por millón de tokens de entrada y 9 $ por millón de tokens de audio de salida hasta el 31-dic-2026, **el doble desde el 1-ene-2027**; 25 tokens por segundo de audio. Unos 0,0135 $ por minuto. Azure Neural, unos 15 $ por millón de caracteres (HD, 22 $) y 500.000 caracteres al mes gratis; unos 0,011 $ por minuto. OpenAI gpt-4o-mini-tts: 0,60 $ por millón de entrada + 12 $ por millón de audio, unos 0,015 $ por minuto, **con cierre anunciado el 6-ene-2027** (junto con tts-1 y tts-1-hd) — [Stork](https://www.stork.ai/blog/text-to-speech-api-phone-calls-test-2026); [AssemblyAI](https://www.assemblyai.com/blog/tts-api-pricing); [Denebly](https://denebly.com/insights/text-to-speech-api-pricing-comparison/)
- Consejo práctico: voz tranquila, tipo narrador de documental; usar «enhance» en la segunda pasada para que no suene robótica — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)

### Inferences
- Un guion de 60 s tiene unos 900 caracteres: con ElevenLabs v3 sale a unos 0,07 $ por toma. El coste real es el plan Starter (6 $/mes) por la licencia comercial y para usar voces de la biblioteca por API.
- Azure tiene voces neuronales es-ES y 500.000 caracteres gratis al mes, una alternativa a 0 € si ElevenLabs no convence. No compararía OpenAI TTS (va a cerrarse).
- Subtítulos: alineación forzada (ElevenLabs) con el guion exacto, más precisa que transcribir con Whisper.

### Gaps
- No encontré precios ni calidad de Google Cloud TTS Chirp 3 HD en es-ES, ni pruebas ciegas de voces castellanas entre proveedores.
- No hay un precio actual verificado de Whisper (OpenAI) por minuto en dic-2026; la cifra conocida (0,006 $/min) es de 2024–25 y puede haber cambiado.
- No encontré el texto exacto de la licencia comercial de ElevenLabs por plan en la página oficial; solo fuentes de terceros.
