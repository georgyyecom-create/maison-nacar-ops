# Flujo de producción de anuncios explicativos de plastilina 3D con IA (diciembre de 2026)

Notas de investigación del 8-dic-2026. Las fuentes son casi todas blogs de herramientas o creadores con producto que vender (Maxfusion, UGC Roster, Starpop, CapCut): sirven como recetas, pero sus cifras no están verificadas. No encontré nada indexado sobre el anuncio de Podaris.

## 1. Cómo mantener el mismo personaje de plastilina en todos los planos

### Takeaway
El método estándar en 2026 tiene tres pasos: (1) una imagen ancla de estilo y una hoja de personaje; (2) cada fotograma fijo se genera adjuntando esas referencias; (3) cada fijo se anima con imagen a vídeo (primer fotograma, o primero y último) más una frase de bloqueo de personaje. En Flow, las herramientas de consistencia son los «ingredientes» o referencias y los personajes guardados de Omni Flash 1.2. En pago, la más madura es Elements de Kling 3.0 Omni.

### Cited Findings
- Receta de Ori Silver (7-may-2026): generar una imagen del personaje, guardarla y añadir en cada prompt posterior «keep the character the same, execute this prompt». En el prompt de vídeo, la frase de bloqueo es «Keep character facial consistency, no character redesign, no facial feature changes.» — [Ori Silver, Substack](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- Receta de UGC Roster (5-jul-2026, actualizada el 1-oct-2026): primero un fotograma ancla de estilo y hojas de personaje (unos 20 min). Después, cada fijo en orden, adjuntando el ancla y las hojas, con «consistent with the attached reference sheet» y «Match the lighting, texture, and color palette of the attached style reference exactly». — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- Google (13-ene-2026): Veo 3.1 «Ingredients to Video» mejoró la consistencia de identidad entre escenarios y añadió el formato vertical nativo. Su consejo es crear las imágenes-ingrediente con Nano Banana Pro y pasarlas a Ingredients to Video. — [Google Blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- Estado de Flow en noviembre de 2026:
  - Veo 3.1 Lite: texto a vídeo, primer fotograma o primero y último, e ingredientes solo en clips de 8 s.
  - Omni Flash 1.2: hasta 3 imágenes de referencia, «saved characters» (una o dos imágenes y una voz), y edición de vídeo a vídeo y Extend.
  - Veo 3.1 Fast, Veo 3.1 Quality y Omni Flash 1.1 se retiran de Flow el 5-dic-2026, y Veo Extend se retiró el 5-nov-2026. — [Professionals Toolkit](https://professionalstoolkit.com/articles/google-flow-veo-vs-omni)
- Google presenta Omni Flash como «Nano Banana, pero para vídeo»: admite texto a vídeo, imagen a vídeo, referencia a vídeo y edición. El flujo que recomienda es crear el fijo con Nano Banana 2 Lite y pasarlo a Omni Flash. — [DeepMind](https://deepmind.google/models/gemini-omni/); [Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni-flash-nano-banana-2-lite/)
- Flow (27-ago-2026) añadió fotogramas inicial y final «to keep characters and narrative consistent», borradores en 360p con menos créditos y app móvil. — [Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/new-creative-controls-google-flow/)
- Límites de referencias según una guía de terceros (sin verificar): 4 imágenes de personaje en Nano Banana 2, 5 en Nano Banana Pro y 3 en Veo 3.1. — [bananabanana.pro](https://bananabanana.pro/blog/character-consistent-image-generation)
- Kling 3.0 Omni Elements: un personaje u objeto reutilizable a partir de 2–4 imágenes o un vídeo, que se puede vincular a una voz. Hay que activarlo en el modelo Omni y vincularlo en cada plano; un error frecuente es crearlo y no vincularlo. Custom Multi-Shot permite hasta 6 cortes en 15 s. — [Magic Hour](https://magichour.ai/blog/kling-30-reference-guide); [Kling blog](https://kling.ai/blog/kling-3-subject-binding-character-consistency); [Predis](https://predis.ai/resources/kling-3-character-consistency/)
- Seedance en CapCut: la guía oficial recomienda usar el fijo aprobado como inicio de la imagen a vídeo y descartar las tomas que cambien rasgos clave. — [CapCut](https://www.capcut.com/create/seedance-2-0-mini-character-consistency-guide)
- Hay quejas de deriva: ropa, pelo o voz que cambian en vídeos largos de Flow, y un hilo del foro de Google sobre fallos de identidad en vídeo a vídeo. — [Google AI forum](https://discuss.ai.google.dev/t/major-identity-drift-and-character-consistency-failure-in-video-to-video-generation/173742)

### Inferences
- Con las herramientas del dueño, lo más fiable es:
  1. Crear en Gemini una hoja de personaje (frente, perfil y ¾) y un fotograma ancla.
  2. Generar los ~15 fijos adjuntando siempre esas dos imágenes.
  3. Animar cada fijo en Flow con «primer fotograma». Así el personaje sale del fijo y no de la memoria del modelo, y la deriva queda en 3–4 s.
- La semilla apenas importa: ni Flow ni Gemini la exponen de forma útil, y ninguna fuente la menciona como método en 2026.

### Gaps
- No encontré documentación oficial actual de Google sobre «saved characters» en Omni Flash 1.2. El dato sale de un blog de terceros.
- Ninguna fuente prueba si Kling Elements u Omni mantienen la textura de plastilina (frente a una deriva hacia CGI liso).

## 2. Prompts para el aspecto de plastilina y para los cortes anatómicos sin sangre

### Takeaway
Hay que describir la textura hecha a mano: huellas, marcas de herramienta, mate y luz de estudio suave. Hay que prohibir «smooth/polished/glossy», que llevan al CGI. En vídeo, se repite un bloque de estilo «stop-motion, non-CGI». Los cortes anatómicos se piden como «capas de plastilina que se retiran» y dejan ver músculos de plastilina de colores, nunca tejido real.

### Cited Findings
- Plantilla de imagen de UGC Roster (fragmentos literales):
  - «Claymation still, [SHOT]. Handmade polymer clay texture with visible fingerprints, soft studio lighting, shallow depth of field.»
  - «[CHARACTER] in [COLOR] clay, consistent with the attached reference sheet. Warm, tactile, premium stop-motion look. Solid [BACKGROUND COLOR] background. Camera: [close-up/medium/wide]. No text, no labels, no watermarks.» — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- Plantilla de movimiento de la misma fuente: «Subtle stop-motion movement. [CHARACTER] [ACTION]. Slow [CAMERA MOVE]. Tactile clay feel, no melting or morphing. Maintain handmade stop-motion aesthetic. 5 seconds.» — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- Bloques de estilo de vídeo de Ori Silver:
  - Plastilina: «Ensure handmade stop-motion clay animation throughout the video, non-CGI, non-cinematic».
  - Pixar: «Ensure handmade pixar-art animation throughout the video, limited frame rate, non-CGI, non-cinematic».
  - Cada prompt lleva tres partes: bloqueo de personaje, dirección de cámara (push in, pan down, static, zoom out) y bloqueo de estilo.
  - Ejemplo de corte anatómico: «The camera pans down as layers of clay peel away revealing the stomach». En vez de texto en pantalla, propone mostrar un corte de plastilina o estilo Pixar. — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- Starpop (11-ago-2026) propone 4 bloques de estilo:
  - Cinematic: «hand-sculpted plasticine characters with an appealing idealized build», «matte clay skin carrying thumb-worked smoothing and fine tool striations», luz cálida práctica y rim suave.
  - Goofy.
  - Clean and simple: «smooth matte modeling clay», «refined handcrafted stop-motion feel». Es el adecuado para explicativos tranquilos.
  - Stop-motion puppet.
  - Negativos: «Never write smooth, polished or glossy» (llevan al CGI), «Non CGI. Non cartoon.», «no motion blur», sin uñas realistas y sin bordes del decorado visibles. Hay que evitar la hora dorada y el atardecer. — [Starpop](https://starpop.ai/blog/articles/ai-claymation-prompts)
- Ejemplo de anuncio anatómico de Maxfusion: la cámara baja de las piernas a los vasos linfáticos de plastilina, se ven obstruidos y luego el flujo se abre. — [Maxfusion](https://maxfusion.ai/blog/claymation-explainer-style-ad-with-ai)
- La receta «Clay Explainer» de Medeo sigue el arco problema → mecanismo → solución en 6 planos, con voz y subtítulos. — [Medeo](https://www.medeo.app/recipes/clay-explainer)

### Inferences
- Plantilla propuesta para el cuello: «Claymation cutaway of the [woman]'s neck and shoulders: the outer clay skin layer is peeled back like a cross-section model, revealing stylized smooth-matte plasticine neck muscles in soft coral and terracotta, simple rounded shapes, educational toy-model look, no blood, no realistic tissue, soft studio lighting, visible fingerprints.»
- Los colores de juguete (coral, terracota) y la palabra «model» alejan el resultado de lo gore.
- Mostrar el producto «actuando» (calor como brillo naranja suave, músculo de plastilina que se relaja) es visualmente seguro. El texto y la voz no deben decir que alivia o cura: los ejemplos de Maxfusion son de suplementos con claims de mecanismo, algo que la regla del proyecto no permite.

### Gaps
- No encontré tutoriales con prompts probados en concreto para cortes de músculos del cuello.
- No sé si la política de Meta revisa más los «cortes anatómicos con producto»; no hay fuente.

## 3. Imagen a vídeo o texto a vídeo; duración de clip, repeticiones, tiempo y coste

### Takeaway
Todas las recetas usan imagen a vídeo, desde un fijo aprobado con primer fotograma o primero y último, y clips de 4–5 s que luego se recortan a ~3 s. Hay que contar con 2–4 repeticiones por plano, y algunos necesitan 6–7. Con Flow, 15 planos cuestan unos 300–600 créditos de vídeo, así que el plan gratuito (50 al día) se queda corto para hacerlo en un día. Lo razonable es Google AI Pro o repartir el trabajo en varios días.

### Cited Findings
- Ori Silver:
  - Fotograma inicial y final para cada escena.
  - Clips de unos 4 s, porque los más largos gastan créditos en metraje que se corta.
  - Empezar con Seedance 1.5 (barato) y pasar a Kling 3 o 2.6 solo si hace falta más limpieza.
  - No da cifras de coste ni de tiempo. — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- UGC Roster:
  - Máximo 5 s por clip.
  - De media, 2–4 repeticiones por fotograma, y algunos 6–7; repetir cualquier clip con «morphing».
  - Anuncio de 75–90 s en 7 bloques.
  - «A weekend and some AI credits» frente a 15.000–40.000 $ en un estudio. — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- Créditos de Flow (finales de 2026, fuentes de terceros):
  - Veo 3.1 Lite: 10 créditos por clip de 4, 6 u 8 s a 720p, sin edición ni extensión.
  - Omni Flash 1.2: 1 crédito/s a 360p y 3 créditos/s a 720p hasta 10 s.
  - Todas las cuentas reciben 50 créditos al día. Plus, Pro y Ultra añaden 200, 1.000 o 10.000–25.000 al mes, que no se acumulan.
  - Precios en EE. UU.: Plus 4,99 $, Pro 19,99 $, Ultra desde 99,99 $. — [Professionals Toolkit](https://professionalstoolkit.com/articles/google-flow-veo-vs-omni); [Wavespeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/); [Magic Hour](https://magichour.ai/blog/google-flow)
- Las fuentes no coinciden sobre el escalado a 4K: una dice 50 créditos y otra que el escalado a 720p/1080p es gratis hasta 10 s en planes de pago. — [resultados de búsqueda, varias fuentes](https://professionalstoolkit.com/articles/google-flow-credits)
- Maxfusion afirma «menos de 15 min» en un chat con su MCP. Su modelo por defecto es Google Omni (clips de 10 s), con Seedance 2.0 (15 s), 2.5 (hasta 30 s) y MiniMax como alternativas. Es una afirmación comercial, sin coste publicado. — [Maxfusion](https://maxfusion.ai/blog/claymation-explainer-style-ad-with-ai)

### Inferences
- Cálculo para 15 planos con 3 tomas cada uno (45 generaciones):
  - Veo 3.1 Lite: 450 créditos (~9 días con el plan gratuito, o una parte del mes de Pro).
  - Omni Flash a 360p y 4 s: 4 créditos por toma, ~180 créditos; escalar luego solo las 15 buenas.
  - Lo eficiente es hacer los borradores en 360p con Omni y quedarse con los buenos.
- Tiempo realista para un principiante: 4–8 h repartidas en 1–2 días (guion, hoja de personaje, 15 fijos con repeticiones, animación y montaje). Es una inferencia a partir de los datos de repeticiones; ninguna fuente fiable lo cronometra para 60 s.
- Los clips de 4 s recortados a 2,5–3,5 s encajan con el ritmo de Podaris.

### Gaps
- No hay ninguna fuente oficial de Google con la tabla de créditos de diciembre de 2026. Conviene comprobarla en la app.
- No encontré el coste ni el límite diario de Seedance dentro de CapCut con fiabilidad: las fuentes se contradicen (créditos diarios de prueba frente a vídeo bloqueado para cuentas gratuitas, y Seedance 2.0 frente a 2.5).

## 4. Voz en off en castellano (España) en 2026

### Takeaway
Para anuncios, la opción más usada por los creadores es ElevenLabs. Starter cuesta unos 5–6 $ al mes, con unos 30.000 créditos y derechos comerciales, y el plan gratuito no los incluye. CapCut tiene TTS en español, pero no encontré confirmación de voces con acento de España. Kokoro es gratis y local, con 3 voces en español (ef_dora, em_alex, em_santa), y su calidad para anuncios no está probada de forma independiente.

### Cited Findings
- ElevenLabs (terceros, 2026):
  - Planes: Free 0 $ (10.000 créditos), Starter 6 $ (≈30.000), Creator 22 $ (≈121.000) y Pro 99 $. Otra fuente pone Starter a 5 $.
  - El plan gratuito no tiene derechos comerciales; hacen falta Starter o superior.
  - La clonación instantánea de voz está disponible desde Starter. — [DEV](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549); [BIGVU](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/)
- Consejo de voz de Ori Silver:
  - Voz de narrador de documental: suave, calmada, algo mayor y sin tono de venta.
  - Diseñarla con un prompt («a soft, older ... speaking in a calm, assured way»).
  - Activar «enhance» en la segunda pasada para quitar el tono robótico. — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- Maxfusion recomienda generar la voz aparte si se usa Seedance u otros modelos chinos, porque pronuncian mal y el error queda «horneado» en el clip. — [Maxfusion](https://maxfusion.ai/blog/claymation-explainer-style-ad-with-ai)
- Kokoro-82M incluye ef_dora (F), em_alex (M) y em_santa (M), con el fonemizador espeak-ng es. Las valoraciones de calidad se contradicen: OfflineTTS le da una C a Dora y tts.ai un 5/5. — [Hugging Face VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md); [OfflineTTS](https://offlinetts.com/voice/ef-dora/)
- CapCut tiene un generador de TTS en español, pero sus páginas no nombran voces de España. — [CapCut](https://www.capcut.com/resource/spanish-text-to-speech)

### Inferences
- Para un anuncio de pago, la opción segura es ElevenLabs Starter un mes (~5–6 $): 60 s de locución son ~1.000 caracteres, así que caben decenas de tomas.
- Si se busca coste cero, probar primero las voces de CapCut y escuchar si suenan peninsulares. Kokoro exige instalación local, lo que va contra la preferencia «sin complicaciones», y su calidad es dudosa.
- No usar el audio nativo de Flow o Omni para la locución: cada clip sería una toma distinta y el ritmo se rompería.

### Gaps
- No encontré la lista de voces de España de ElevenLabs ni de CapCut. Hay que escucharlas en la app.

## 5. Montaje: subtítulos automáticos con palabra resaltada, cortes de ~3 s y música

### Takeaway
CapCut cubre todo: la locución va primero como guía de tiempos, los clips se colocan encima y se ajustan con curvas de velocidad, la transición es un destello o un corte seco, y los subtítulos automáticos llevan una plantilla de palabra por palabra con resaltado de palabras clave. Los subtítulos se consideran imprescindibles: hay que probar el vídeo sin sonido.

### Cited Findings
- Ori Silver:
  - Colocar primero la voz y después los clips en orden.
  - Usar las curvas de velocidad (clip > speed > curve) para que un clip de 4 s cubra 2 o 6 s de narración.
  - Destello al salir de un clip y al entrar en el siguiente.
  - Uno o dos efectos de sonido y un «whoosh». — [Ori Silver](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by)
- UGC Roster:
  - Subtítulos «non-negotiable»; la cifra de «+40 % de finalización» es del autor, sin estudio.
  - Probar el vídeo sin sonido.
  - Música que siga el arco: tensa en el problema, más cálida en la revelación y segura en la llamada a la acción.
  - Cortes simples o fundidos breves.
  - Exportar en 9:16 y en 1:1 para el feed. — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- CapCut anuncia subtítulos automáticos en español y una función que detecta y resalta palabras clave en los subtítulos. — [CapCut auto caption](https://capcut.com/tools/auto-caption-app); [CapCut keywords](https://www.capcut.com/tools/video-keywords)

### Inferences
- CapCut basta y es lo que ya usa el dueño; no hace falta otro editor.
- Los subtítulos automáticos funcionan mejor sobre una locución limpia de ElevenLabs que sobre el audio nativo de los clips.

### Gaps
- No pude confirmar que el resaltado automático de palabras clave de CapCut funcione en español sobre audio de TTS. Hay que probarlo.
- La licencia de la música de CapCut para anuncios de Meta no se ha comprobado en esta investigación.

## 6. Cómo meter el producto real (vídeo del proveedor frente a producto generado)

### Takeaway
Las recetas de plastilina convierten el producto en un objeto de plastilina o lo colocan como atrezo real dentro del decorado. Ninguna fuente trata a fondo el riesgo de que el producto salga distinto. Para Zentia, lo más honesto y seguro es mezclar: el mundo de plastilina explica, y el plano final del producto real, sacado del vídeo o las fotos del proveedor, muestra lo que se compra.

### Cited Findings
- Maxfusion da a elegir entre «clay replica» y producto real «staged as a prop in the clay set», y pide subir la imagen del producto y los detalles que tienen que aparecer. Sin imagen, la herramienta «diseña» el producto. — [Maxfusion](https://maxfusion.ai/blog/claymation-explainer-style-ad-with-ai)
- UGC Roster no usa metraje real: el producto aparece como elemento de plastilina, y la llamada a la acción es «Show the product in its clay world, give the offer». — [UGC Roster](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude)
- Kling Elements y los ingredientes de Veo admiten también objetos como referencia, no solo personajes. — [Magic Hour](https://magichour.ai/blog/kling-30-reference-guide); [Google Blog](https://blog.google/technology/ai/veo-updates-flow/)

### Inferences
- Una réplica de plastilina del masajeador es legítima como ilustración. Como la regla del proyecto exige que el producto en IA sea idéntico al real, el plano de compra (precio y oferta) debe usar las fotos o el vídeo del proveedor.
- Para el producto dentro de las escenas, lo mejor es pasar la foto real como ingrediente o primer fotograma y revisar cada plano: forma, botones, color y cable.

### Gaps
- No encontré tutoriales que midan la fidelidad del producto con ingredientes de Flow o Elements de Kling. Tampoco hay datos sobre devoluciones o quejas por un producto que se ve distinto en el anuncio.

## 7. Tutoriales específicos de «claymation AI ads» o plastilina con IA, con fechas

### Takeaway
Los tutoriales en inglés de 2026 son numerosos y suelen promocionar una herramienta (Maxfusion, Higgsfield, Starpop, Medeo). En español no encontré tutoriales específicos de anuncios de plastilina con IA, solo filtros y páginas genéricas. El anuncio de Podaris no aparece indexado.

### Cited Findings
- [Ori Silver, «The Claymation Ad Workflow Used by 100+ Agencies»](https://orisilver.substack.com/p/the-claymation-ad-workflow-used-by), 7-may-2026: Nano Banana 2, Seedance 1.5/Kling, ElevenLabs y CapCut. Promociona Maxfusion.
- [UGC Roster, «MOA Claymation Ads with ChatGPT, Higgsfield & Claude»](https://www.ugcroster.com/blog/moa-claymation-ads-chatgpt-higgsfield-claude), 5-jul-2026, actualizado el 1-oct-2026.
- [Starpop, «AI Claymation Prompts: The 4 Style Blocks»](https://starpop.ai/blog/articles/ai-claymation-prompts), 11-ago-2026.
- [Maxfusion, «Claymation Explainer-Style Ad With AI in One Claude Chat»](https://maxfusion.ai/blog/claymation-explainer-style-ad-with-ai), fechas contradictorias: 22-sep-2026 en el texto y 7-dic-2026 en los metadatos.
- [Medeo, receta «Clay Explainer»](https://www.medeo.app/recipes/clay-explainer), sin fecha.
- [Intempt, skill «The Clay Director»](https://intempt.com/skills/the-clay-director), sin fecha: bloque de estilo fijo para cada plano.
- YouTube: «Veo 3.1 Character Consistency SOLVED» y «Breakthrough», con poca información fuera del título. — [YouTube](https://www.youtube.com/watch?v=o9QDE-q16i8); [YouTube](https://www.youtube.com/watch?v=3RC9F-WsoV0)
- Contexto: Apple apostó por la plastilina artesanal en stop-motion frente al vídeo con IA en sus anuncios. — [Foro3D, 2-oct-2026](https://foro3d.com/2026/octubre/apple-apuesta-por-la-arcilla-frente-al-video-generado-por-ia.html)

### Inferences
- El formato está de moda en el nicho de suplementos y salud de EE. UU. («MOA», mecanismo de acción). En España está menos explotado, aunque marcas como Podaris lo usan.

### Gaps
- Podaris: no hay resultados indexados. Habría que verlo directamente en la Biblioteca de Anuncios de Meta (skill `competencia`).
- No encontré hilos de Reddit o X de octubre a diciembre de 2026 con datos de rendimiento de estos anuncios.
