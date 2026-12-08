# Creativos e imágenes con IA (reglas vigentes)

## Herramientas del dueño
- Imágenes: app **Gemini Pro** (gratis). Escribo los prompts con el texto incluido (Gemini rotula bien).
- Vídeo: **Google Flow** con plan Google AI **Plus**: 250 puntos (se restablecen el 6-ene; marca de agua desactivable). Veo 3.1 Lite = 10 pts por clip de 8 s → ~25 clips. (Veo, Omni Flash), tokens de **CapCut / Seedance**, ordenador potente para modelos locales.
- Montaje: `npx hyperframes` (skill hyperframes) y `marca/zentia/ads/masajeador/video-v1/montaje.py` (ffmpeg, voz Kokoro `ef_dora`, música de HeyGen con `media-use`, loudnorm).

## Formato
- Prompts de imagen **de uno en uno**, no todos de golpe.
- Imágenes **9:16 con la información dentro de la zona 4:5 central** (Meta recorta sola al feed). En 9:16, libres el 14 % de arriba y el 20 % de abajo.
- Misma modelo en toda una sesión de fotos (adjuntar la portada como referencia).
- El producto, **idéntico al real** (adjuntar foto de referencia). Si Gemini lo cambia, se repite.
- Nada de estética «AliExpress» ni de revista: pocos colores (marino + un acento), poco texto, letra grande y en negrita, ir al grano (público 40–65).

## Vídeos 9:16
- Antes de montar, leer `.claude/skills/ad-creative/references/short-form-video-specs.md`: textos solo en la franja 720×1200 (y=220 a 1420), blanco con borde negro y sin caja, estáticos; una sola música y clips sin audio salvo la voz.
- Nada de fotos de catálogo dentro de un vídeo UGC: todo dentro de la escena.
- Prompts de Flow (`research_notes/Prompts para Google Flow UGC/`): en inglés, «cámara + sujeto + acción + contexto + estilo», 80–120 palabras, un momento por clip. En Frames, describir solo el movimiento. Omni Flash: «Do not…», «in a single continuous shot», «Keep everything else the same.». Enhanced Prompt apagado; borradores a 720p; producto ya en la mano en el primer fotograma, cámara fija.

## Legal y honestidad
- Personas de IA: nunca presentarlas como clientas reales; formato «POV».
- Sin «alivia el dolor», «cura», médicos (política de salud de Meta). Sin cifras ni reseñas inventadas.
- Etiqueta «Imagen creada con IA» (Ley de IA, art. 50): el dueño decidió NO ponerla; no añadirla a los prompts.

## Ángulos que funcionan (masajeador)
- Pizarra problema → explicación (mejor CTR histórico), «6 vs 2 cabezales» (primer pedido), post-it regalo «uno para ti y otro para mamá/papá», ritual «tus 15 minutos al llegar a casa», oferta delante con precio.
- Creativos y prompts: `marca/zentia/CREATIVOS_MASAJEADOR_BF.md` (incluye «Recambio Navidad»), `marca/zentia/PROMPTS_MASAJEADOR.md`, `marca/zentia/SOCIAL_NAVIDAD.md`, `marca/zentia/VIDEO_V1_REGALO.md`.
