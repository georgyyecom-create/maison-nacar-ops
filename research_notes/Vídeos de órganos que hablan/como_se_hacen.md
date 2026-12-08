# Cómo se hacen los vídeos de «órganos que hablan» (3D tipo Pixar) con IA · finales 2025 – dic. 2026

Notas de investigación (8-dic-2026). Fuentes mayoritariamente de blogs de herramientas (calidad «de marketing»); lo oficial de Google se marca como tal. Lo que no está citado va en «Inferencias» o «Huecos».

## 1. Qué herramientas se usan en 2026, puntos fuertes, coste y calidad en español

### Takeaway
El formato «órganos que hablan» es un subtipo del «talking object» que explotó a finales de enero de 2026; se hace con imagen (Nano Banana/Gemini) + vídeo con audio nativo (Veo 3.1 / Omni Flash en Flow, Kling 3.0, Seedance 2.0, Grok) o imagen + audio propio + lip-sync (Hedra). **Ojo: desde el 5-dic-2026 Flow ya no tiene Veo 3.1 Fast ni Quality**; quedan Veo 3.1 Lite y Omni Flash 1.2. Para español, la única con español nativo documentado (de fuente secundaria) es Kling 3.0.

### Cited Findings
**Formato**
- Los vídeos de órganos son un subtipo de «talking object»: órganos animados con personalidad que explican cómo funciona el cuerpo, reaccionan a hábitos y discuten entre ellos — [OpusClip / resumen de búsqueda](https://www.opus.pro/blog/ai-talking-object-videos); [Hooked (herramienta de pago, marketing)](https://www.hooked.so/tools/ai-talking-organ-video-generator)
- Clippie sitúa el inicio de la tendencia a finales de enero de 2026 en TikTok, Instagram y Facebook — [Clippie](https://clippie.ai/blog/how-to-make-ai-talking-object-videos)
- Herramientas «todo en uno» específicas (AITuber, Hooked: 12 órganos con caras fijas) existen, pero son de pago y sus promesas no están verificadas; Clippie desde 19,99 $/mes sin plan gratis — [AITuber](https://aituber.app/tools/ai-organ-animation-video-generator/); [Hooked](https://www.hooked.so/tools/ai-talking-organ-video-generator); [Clippie](https://clippie.ai/blog/how-to-make-ai-talking-object-videos)

**Google Flow (oficial, ayuda de Google)**
- Costes por generación: Veo 3.1 Lite (4/6/8 s) 10 créditos (5 en Ultra); Veo 3.1 Fast 20; Veo 3.1 Quality 100; Omni Flash 1.2: 1 crédito/s a 360p, 3 créditos/s a 720p (hasta 10 s; 11–15 s en planes de pago a 2 o 6 créditos/s extra); subir a 720p/1080p gratis hasta 10 s — [Google Flow Help: Manage your credits](https://support.google.com/flow/answer/16526234?hl=en)
- «On December 5, 2026, Veo 3.1 Fast, Veo 3.1 Quality, and Omni Flash 1.1 will be retired.» Veo Extend retirado el 5-nov-2026 — [Google Flow Help](https://support.google.com/flow/answer/16526234?hl=en)
- Créditos: sin suscripción 50/día; AI Plus 200/mes; AI Pro 1.000/mes; Ultra 10.000 o 25.000/mes; no se acumulan — [Google Flow Help](https://support.google.com/flow/answer/16526234?hl=en)
- Precios (USD, nov-2026): AI Plus 4,99 $; AI Pro 19,99 $; Ultra 99,99 $ / 199,99 $ — [WaveSpeed (3.º, 18-nov-2026)](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- Omni Flash: audio nativo (diálogo, ambiente, música) en la misma pasada; clips hasta 10 s; consejo: escribir cada línea de diálogo y decir quién la dice — [MindStudio](https://www.mindstudio.ai/blog/how-to-use-google-flow-gemini-omni-video-editing); [Promptslove](https://promptslove.com/blog/google-omni-prompting-guide/). Fuentes discrepan sobre si acepta audio de entrada — [Nereo](https://www.nereo.io/blog/google-flow-omni); [useapi](https://useapi.net/docs/articles/omni-flash-bash)
- Voces en Flow: voces predefinidas o voz personalizada (voz base + descripción); se citan con @Voice; «You can add voice references only to video generations that use ingredients»; requiere Omni Flash. La página no dice idiomas ni permite subir audio propio — [Google Flow Help: Create videos](https://support.google.com/flow/answer/16353334?hl=en&co=GENIE.Platform%3DDesktop)

**Veo 3.1 y español**
- Comparativa: Veo 3.1 genera diálogo, pero su fuerte es el sonido ambiente; «English-centric», sin lip-sync multilingüe explícito como Kling 3.0 — [Atlas Cloud (revendedor)](https://www.atlascloud.ai/blog/guides/ai-video-models-native-audio-compared)
- Consejo: frases de menos de 7 palabras para mejor lip-sync; la calidad del diálogo varía entre tiradas — [yingtu.ai (3.º)](https://yingtu.ai/en/blog/veo-3-1-audio-quality)
- Veo 3.1 Lite se posiciona como la opción barata con audio integrado — [Artlist](https://artlist.io/blog/new-veo-3-1-lite/); [Model card DeepMind (8-abr-2026)](https://deepmind.google/models/model-cards/veo-3-1-lite/)

**Kling 3.0**
- Audio nativo en 5 idiomas: inglés, chino, japonés, coreano y **español**; algún artefacto en escenas con diálogo + mucho ambiente — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/ai-video-models-native-audio-compared)
- API oficial: con audio nativo 0,126 $/s (720p) y 0,168 $/s (1080p); lip-sync aparte 0,07 $/5 s — [Kling API pricing](https://kling.ai/document-api/pricing/base/video.md). Precios en créditos de la app: no verificados (las cifras de terceros no cuadran) — [Kling blog](https://kling.ai/blog/kling-video-3-0-credit-cost-guide)
- OpusClip: Kling 3.0 destaca en expresión emocional y tono sarcástico — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)

**Seedance 2.0 (CapCut/Dreamina)**
- Llegó a CapCut el 26-mar-2026 — [TechCrunch](https://techcrunch.com/2026/03/26/bytedances-new-ai-video-generation-model-dreamina-seedance-2.0-comes-to-capcut/)
- Genera audio a la vez que el vídeo (diálogo estéreo, efectos, fondo) y «mejor lip-sync» (según CapCut) — [CapCut](https://www.capcut.com/ideas/seedance-2-0-for-ai-voiceover); despliegue escalonado, primero a usuarios de pago, incluye Europa — [CapCut Newsroom](https://www.capcut.com/newsroom/dreamina-seedance-2)
- Dreamina tiene una página de doblaje/lip-sync en español, sin pruebas de calidad publicadas — [Dreamina](https://dreamina.capcut.com/fr-fr/ai-video/spanish-dubbing-lip-sync-ai)
- Seedance 2.0: 2.º en Artificial Analysis en varias categorías — [DeepLearning.AI The Batch](https://www.deeplearning.ai/the-batch/bytedance-adds-state-of-the-art-seedance-2-0-video-to-capcut-while-openai-retreats)

**Hedra (audio propio → lip-sync)**
- Character-3: una imagen + un audio → vídeo con labios sincronizados. Precio: 540p 2,5 ¢/s, 720p 5 ¢/s, 1080p 6,25 ¢/s — [Hedra](https://www.hedra.com/models/video/hedra/character-3); 3–6 créditos/s — [Hedra docs](https://hedra.com/docs/pages/studio/billing/how-credits-work)
- Planes (reseña 2026, puede estar desfasado): gratis con marca de agua; Basic 15 $/mes (1.500 créditos); Creator 30 $/mes (5.400) — [Fluxnote](https://fluxnote.io/guides/hedra-ai-review)

**Voz**
- Kokoro tiene voces españolas ef_dora (mujer), em_alex y em_santa (hombre), con `lang_code='e'` — [Kokoro VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md). Calidad de Dora: nota «C», útil para borradores — [OfflineTTS](https://offlinetts.com/voice/ef-dora/) (otra web le da 5/5, promocional — [tts.ai](https://tts.ai/voices/kokoro-dora/?lang=eo))
- ElevenLabs/OpenAI TTS citados como herramientas de voz del formato — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)

### Inferencias
- Con lo que ya tiene el dueño, hay **3 rutas**: (A) Flow + Omni Flash/Veo 3.1 Lite con diálogo nativo (más barato, español dudoso); (B) Seedance 2.0 en CapCut con diálogo nativo (ya tiene tokens; español sin probar); (C) voz propia en ElevenLabs/Kokoro + lip-sync (Hedra o lip-sync de CapCut/Dreamina): **la más fiable para español de España**, pues la voz se controla al 100 %. Kling 3.0 solo si A y B fallan en español.
- Kokoro en español sirve para borradores; para anuncios, ElevenLabs suena mejor (inferencia por la nota «C»).
- Las guías y tutoriales que hablan de «Veo 3.1 Fast» ya están desfasados para Flow desde el 5-dic-2026.

### Huecos
- No hay pruebas independientes del español de España en Omni Flash, Veo 3.1 Lite ni Seedance 2.0: hay que hacer 2–3 clips de prueba.
- No encontré la lista oficial de idiomas de las voces de Flow ni si Omni Flash admite 9:16 y audio de entrada (fuentes contradictorias).
- No encontré hilos de Reddit (r/aivideo) sobre órganos concretamente; las fuentes son blogs de herramientas.
- Midjourney vídeo, Higgsfield, Runway y Hailuo: no investigados por límite de tiempo.

## 2. Flujo típico y cómo se mantiene el mismo personaje

### Takeaway
Flujo estándar: guion (Gemini Gem) → imagen del personaje (Nano Banana) → imagen-a-vídeo con diálogo o lip-sync → CapCut (subtítulos, 9:16). La consistencia se consigue con **imágenes de referencia («ingredientes»)** sobre fondo liso, proporciones fijas descritas siempre igual y la misma fórmula de prompt; no con semillas.

### Cited Findings
- Flujo de un tutorial (28-ene-2026): Gemini Gem «Talking Object» que actúa como animador 3D y devuelve prompt de imagen + prompt de vídeo + guion; luego Nano Banana (imagen), Grok (vídeo) y CapCut (montaje). Pasos 2–4 de pago — [Sifu Yik Substack](https://sifuyik.substack.com/p/tutorial-create-viral-3d-talking)
- Flujo OpusClip (6-may-2026): objeto + conflicto → guion < 50 palabras (planteamiento, queja, escalada, remate) → vídeo → reencuadre 9:16 y subtítulos → texto y hashtags — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)
- Ingredients to Video (Veo 3.1, 13-ene-2026): «Keep your characters looking the same even as the setting changes»; primera vez con 9:16 nativo; disponible en Flow, app de Gemini, YouTube Shorts, Gemini API — [Blog de Google](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- Google aconseja crear las imágenes de ingredientes con Nano Banana Pro — [Blog de Google (resumen de búsqueda)](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/). Límite de referencias: 3 según unas fuentes, 4 según Hedra — [Google Developers Blog](https://developers.googleblog.com/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/); [Hedra](https://www.hedra.com/video-models/veo-31)
- Consejos oficiales de Flow: «For the best results, provide subject or product references on a plain or segmented background»; un aspecto coherente entre todas las imágenes de ingredientes ayuda a mezclarlas; se citan con @ — [Google Flow Help](https://support.google.com/flow/answer/16353334?hl=en&co=GENIE.Platform%3DDesktop)
- Medium (James Palm): crear el personaje una vez y repetir proporciones fijas, con tamaño y posición de ojos explícitos — [Medium (403, resumen de búsqueda)](https://james-palm.medium.com/veo3-consistent-characters-talking-object-channel-a5ba4100da52)
- Tutorial: hacer imagen base y usar Nano Banana para cambiar expresión o accesorios sin cambiar la cara — [Picassoia](https://blog.picassoia.com/pixar-style-ai-character-prompts-examples-free-ways-to-animate-them)
- Kling ofrece guías de consistencia con material de referencia — [Kling](https://kling.ai/blog/ai-character-consistency-guide?tab=all)

### Inferencias
- Para una serie: hacer **una hoja de personaje** (frente, ¾, 3 expresiones) en Nano Banana, sobre fondo liso, y guardar un «bloque fijo» de descripción (color, ojos, extremidades) que se pega en cada prompt. Las semillas no aparecen en ninguna fuente como método en Flow.

### Huecos
- No se pudo leer el artículo completo de Medium (403) ni los pasos de pago de Sifu Yik.

## 3. Patrones de prompt, duración, 9:16 y cómo evitar lo grotesco

### Takeaway
Clips de 8–15 s, guion < 50 palabras, frases cortas, cara grande en plano, 9:16, y prompt estructurado: personaje → escenario → frase entre comillas con tono → cámara/luz. Para órganos: estilo «cute cartoon / Pixar», sin anatomía realista.

### Cited Findings
- Plantilla (literal): «Photorealistic [object] in [setting]. The [object] turns toward the camera.» / «A face with eyes and a mouth appears on its surface.» / «The [object] speaks in a [tone] voice, saying: "[your script]".» / «Cinematic close-up shot, natural lighting, 9:16 aspect ratio, subtle hand-held camera movement.» — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)
- Ejemplo literal: «Photorealistic pillow on an unmade bed. The pillow lifts slightly and a sarcastic face appears.» / «The pillow says: "Oh, you're 'sleeping on it'? You've been 'sleeping on it' for three years, Karen."» / «Soft morning light, handheld camera, 9:16.» — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)
- Duración 8–15 s; 5–15 min por vídeo; cara grande en plano; tono exasperado o sarcástico, no neutro — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)
- Estructura de prompt de imagen para órganos: aspecto del órgano como personaje Pixar, emoción, entorno interior del cuerpo, dirección de la luz, 9:16 — [Medium (kvxxpb, resumen)](https://medium.com/@kvxxpb/i-made-50-viral-ai-talking-object-videos-in-one-week-heres-the-exact-prompt-system-i-used-bf87e115097c); el mismo autor: ~1 de cada 6 vídeos pasó de 1M vistas (anecdótico)
- Estilo «Pixar-level 3D mixed with realistic cinematic rendering», elegir 9:16 — [Startuplexa](https://startuplexa.com/talking-fruits-ai-animation)
- Frases < 7 palabras para mejor lip-sync (Veo) — [yingtu.ai](https://yingtu.ai/en/blog/veo-3-1-audio-quality)
- Omni Flash: escribir cada línea y quién la dice — [Promptslove](https://promptslove.com/blog/google-omni-prompting-guide/)

### Inferencias (prompts propuestos, adaptados de lo anterior; no probados)
- Imagen (Nano Banana): «Personaje 3D estilo animación Pixar: una vértebra cervical simpática, color marfil suave, ojos grandes y brillantes, boca expresiva, bracitos cortos, gesto cansado con la mano en la nuca. Fondo liso beige claro. Sin sangre, sin tejido realista, sin venas. Iluminación cálida de estudio. Vertical 9:16.»
- Vídeo (Flow, Ingredientes con @Vertebra): «@Vertebra mira a cámara, suspira y dice en español de España, voz cansada y graciosa: "Ocho horas mirando el móvil… y yo aquí aguantando." Primer plano, luz cálida, 9:16, cámara casi fija.»
- Negativos: anatomía estilizada (vértebra, músculo «de peluche»), nunca órganos húmedos o realistas.
- Regla del proyecto: el órgano puede quejarse del móvil o del cansancio, pero **sin claims de salud** («alivia», «cura»).

### Huecos
- Ninguna fuente da prompts literales probados de órganos en Veo/Flow; los de arriba son adaptaciones.

## 4. Meter el producto real (masajeador) al final

### Takeaway
Dos opciones: (1) ingrediente de producto en Flow (foto real del masajeador sobre fondo liso); (2) más fiable: cerrar con **un plano real del producto** (vídeo/foto real) montado en CapCut. La IA puede deformar el producto.

### Cited Findings
- Flow: referencias de producto en fondo liso o recortado dan mejor resultado — [Google Flow Help](https://support.google.com/flow/answer/16353334?hl=en&co=GENIE.Platform%3DDesktop)
- Veo 3.1 Ingredients mantiene «the integrity of your setting and the objects within it» — [Blog de Google](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- Ingredientes pueden ser imágenes de personaje, producto o estilo y clips de movimiento de hasta 3 s — [Imagine.art (3.º)](https://www.imagine.art/blogs/guide-to-gemini-omni-flash-video-generation)

### Inferencias
- Regla del proyecto: imágenes de IA con el producto idéntico al real; si el masajeador sale deformado, usar el plano real. Último plano: órgano señalando + corte a vídeo real + precio y texto «Envío en 24–72 h» solo si es real.

### Huecos
- No hay pruebas publicadas de fidelidad de producto con Omni Flash.

## 5. Tiempo por vídeo y coste mensual (3–5 vídeos/semana)

### Takeaway
5–15 min por vídeo según OpusClip (optimista); con tiradas fallidas, calcular 30–60 min. Con AI Pro (~20 $/mes) da para 12–20 vídeos/mes en Flow si cada vídeo son 2–3 clips.

### Cited Findings
- 5–15 min por vídeo con voz y subtítulos — [OpusClip](https://www.opus.pro/blog/ai-talking-object-videos)
- Un tercero calcula ~16 clips útiles Veo 3.1 Fast con AI Pro, a 3 intentos por clip bueno — [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- Costes por crédito en Flow — [Google Flow Help](https://support.google.com/flow/answer/16526234?hl=en)

### Inferencias (cálculo propio)
- Vídeo de ~20 s = 3 clips de 8 s. Veo 3.1 Lite: 10 créd. × 3 clips × 3 intentos = 90 créd./vídeo → AI Pro (1.000) ≈ 11 vídeos/mes; Omni Flash 1.2 a 720p 8 s = 24 créd./clip → ~216/vídeo ≈ 4–5 vídeos/mes; probando a 360p (8 créd.) y subiendo solo el bueno (gratis hasta 10 s) baja mucho. Los 50 créditos diarios gratis suman ~1.500/mes extra (oficial: 50/día sin suscripción; confirmar si se suman a AI Pro — WaveSpeed dice que sí).
- 12–20 vídeos/mes: AI Pro 19,99 $ + ElevenLabs Starter (~5 $, no verificado aquí) o Kokoro (0 €) + CapCut ya pagado ≈ **20–30 €/mes**. Con Hedra Basic +15 $.
- Tiempo realista: 3 h/semana para 4 vídeos.

### Huecos
- Precio en euros de AI Pro en España y de ElevenLabs no verificados.
- Coste de Seedance 2.0 en tokens de CapCut no encontrado.
