# Vídeos de plastilina/3D con IA como anuncios en Meta: rendimiento y normas (España/UE, dic-2026)

Notas de investigación, 8-dic-2026. La mayoría de las fuentes de rendimiento son blogs de vendedores; se marca en cada punto.

## 1. Rendimiento: ¿funcionan los anuncios animados/plastilina con IA frente a UGC y estáticos?

### Takeaway
No hay datos independientes de rendimiento de anuncios de plastilina con IA. Solo hay una marca documentada que los usa a largo plazo (champú Regrowth+, Golfo, no UE), sin cifras. Los estudios amplios dicen que lo hecho con IA rinde parecido a lo humano en CTR, sin ventaja en conversión. Lo de «2–3× CTR» es publicidad de un vendedor.

### Cited Findings
- En el Ad Library, el 17-nov-2026 se encontraron 10 anuncios de plastilina claramente hechos con IA, **todos de una sola marca** (Regrowth+ / Gulf Health Science, champú vendido en países del Golfo). Se revisaron 736 imágenes de 9 marcas y no apareció una segunda marca de plastilina. — [Ghostfeed (vendedor)](https://ghostfeed.ai/blog/claymation-ads-with-ai)
- Esos anuncios duran entre 47 s y 2 min 38 s (mediana 1 min 10 s). 7 de 10 empezaron entre el 23 y el 30-abr-2026 y seguían activos el 17-nov (unos 7 meses). Estructura: el problema de un público concreto en la primera frase; el producto aparece hacia el 62 % del vídeo; mecanismo → producto → uso → oferta sin riesgo → CTA. El de 47 s tiene 17 planos de unos 2,8 s y un narrador con unas 150 palabras. — [Ghostfeed](https://ghostfeed.ai/blog/claymation-ads-with-ai)
- **Sin datos de rendimiento**: el Ad Library no muestra gasto ni vistas fuera de la UE/política; que «funcionen» se deduce solo de que llevan tiempo activos (interpretación del autor). — [Ghostfeed](https://ghostfeed.ai/blog/claymation-ads-with-ai)
- Un vendedor afirma que los anuncios de plastilina logran un CTR 2–3× por encima de la media del feed, sin muestra, periodo ni método. **No verificado.** — [Heyoz (página de venta)](https://heyoz.com/blogs/claymotion-ads-meta-free-claude-code-skill)
- Estudio académico con Taboola (Columbia, Harvard, TUM, CMU): CTR bruto del 0,76 % en anuncios con IA frente al 0,65 % en los humanos. **No hubo efecto significativo de las imágenes de IA en la conversión** en campañas de compra. Es display de Taboola, no Meta, y son imágenes, no vídeo animado. — [Alex Neiman, resumen](https://alexneiman.com/ai-generated-ads-meta/)
- Benchmark de terceros: vídeo con IA en Meta 1,2–1,8 % de CTR en frío, frente al 1,4–2,1 % del vídeo hecho por personas. Método poco claro. — [Social Operator](https://socialoperator.ai/learn/ai-ad-creative-benchmarks/)
- Motion, Creative Benchmarks 2026: 1.290 M$ de gasto, 578.750 creativos, 6.015 cuentas, 1-sep-2025 a 1-ene-2026. Solo un ~5 % de creativos son «ganadores» (≥10× el gasto mediano de la cuenta y ≥500 $). Mide gasto, no ROAS ni conversión. — [Motion/Runneth](https://runneth.com/library/research/creative-benchmarks-2026/)
- Según resúmenes secundarios del mismo informe, la tasa de acierto por formato sería: solo texto ~11,6 %, imagen de producto + texto ~8,75 %, UGC ~7,56 % (unboxing 9,8 %). Las cuentas pequeñas aciertan menos (micro ~4 %, frente al ~8,8 % de las grandes). **Cifras sin verificar en la fuente primaria**; no encontré dato de «animación/plastilina». — [Sepia Lab](https://sepia-lab.com/en/blog/ad-creative-volume-benchmarks); [Heista](https://www.heista.co/intelligence/creative-benchmarks-2026)
- Ad Library, España, activos el 8-dic-2026, búsqueda «masajeador cuello»: unos **302 anuncios** (Teravo, Confortly, OMVLA, Cabriole, Avelora, Belvua…). Titulares tipo «Alivia las molestias hoy | 52 % de descuento» o «Cómpralo hoy y llega antes de Navidad». La búsqueda por texto no permite ver el estilo, así que no encontré ningún competidor español identificable con plastilina. — Meta Ad Library (consulta vía API, ES, ACTIVE)

### Inferences
- La plastilina con IA es un formato **sin probar** en España para este nicho. Puede destacar por novedad, pero no hay pruebas de CPA. La única marca a largo plazo hace vídeos largos (~1 min) de problema → mecanismo, con un producto de fórmula y no un aparato.
- El cuello de botella de Zentia, según la memoria del proyecto, es la ficha y el margen (hace falta convertir 3–4 %; real 0,85 %). Un creativo con mejor CTR no arregla eso: el estudio de Taboola sugiere que lo de IA sube los clics, no la conversión.
- Con 302 anuncios activos de competidores casi idénticos, la diferenciación creativa tiene valor. Pero las cuentas pequeñas aciertan con ~4 % de los creativos: hacen falta muchas pruebas, no un solo vídeo.

### Gaps
- No encontré datos (hook rate, CTR, CPA) que comparen plastilina/3D con UGC o estático en Meta, ni hilos de Reddit con resultados.
- No encontré ninguna marca de la UE o España usándolo a largo plazo.
- Vídeo largo (1–3 min) frente a 15–30 s: solo el caso Regrowth+ (mediana 70 s), sin cifras.
- No pude abrir las subpáginas de Motion por formato visual.

## 2. Políticas de Meta: etiquetas de IA y anuncios de salud

### Takeaway
En anuncios comerciales Meta **pone la etiqueta «Información de IA» de forma automática** (herramientas propias, metadatos C2PA y, desde el 1-jun-2026, detección automática de herramientas de terceros). La autodeclaración obligatoria es para anuncios políticos o sociales. La política de salud se aplica a **lo que el anuncio afirma**, y el «antes/después» y los atributos personales («¿te duele el cuello?») son el riesgo real. La anatomía animada en sí no aparece prohibida.

### Cited Findings
- La etiqueta «AI info» aparece en «Sobre este anuncio» (menú de tres puntos) y a veces junto a «Publicidad»; se aplica a imágenes creadas o muy editadas con IA de Meta o de terceros. Los retoques menores no la activan. — [Meta Help Center](https://www.meta.com/help/artificial-intelligence/355108217670024/)
- Desde el 1-jun-2026 Meta usa detección automática para identificar contenido de anuncios creado con IA de terceros, además de la autodeclaración. Cuando la IA genera una persona fotorrealista, la etiqueta va junto a «Publicidad». — [Meta Help Center](https://www.meta.com/help/artificial-intelligence/355108217670024/); [Meta Newsroom, feb-2025](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/)
- La autodeclaración obligatoria aplica a anuncios sobre temas sociales, elecciones o política. — [Meta, SIEP](https://transparency.meta.com/policies/ad-standards/SIEP-advertising/SIEP/)
- Meta no ha publicado datos de que la etiqueta reduzca el rendimiento; el riesgo es el rechazo con personas IA fotorrealistas no declaradas. Fuente de agencia y **contradictoria** con otras sobre si la declaración es «obligatoria para todo anuncio comercial desde marzo de 2026» (no verificado). — [Common Thread Co.](https://commonthreadco.com/blogs/coachs-corner/meta-ai-ad-labels-mandatory-disclosure-ecommerce-2026); [Digital Applied](https://www.digitalapplied.com/blog/ai-content-labeling-rules-advertisers-2026-reference)
- Atributos personales: los anuncios no pueden afirmar ni insinuar atributos personales del usuario, incluidas condiciones de salud físicas o mentales. — [Meta, Personal attributes](https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-attributes)
- Política de Salud y Bienestar: según un rastreador de cambios, el 23-jul-2026 se reorganizó y unificó la sección de pérdida de peso y estética; las versiones de la página no coinciden. Según una guía de 2026, Meta la aplica sobre lo que afirma el anuncio, no sobre lo que muestra. — [Meta, Health and Wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness); [ConductAtlas](https://conductatlas.com/change/2026-07-23-meta-ads-meta-advertising-policies-3936/); [Accelerated Digital Media](https://www.accelerateddigitalmedia.com/insights/guide-to-social-media-health-ad-restrictions-2026/)

### Inferences
- Un vídeo de plastilina probablemente recibirá la etiqueta «Información de IA» si la herramienta escribe C2PA (Veo, Sora, Firefly…); queda escondida en el menú y no hay pruebas de que penalice.
- Personajes de plastilina (no fotorrealistas) evitan el caso más delicado: personas IA fotorrealistas presentadas como clientas.
- Riesgo de rechazo: guiones del tipo «¿Te duele el cuello?» (atributo personal) o «alivia el dolor» (claim de salud). Mejor «Para tu rato de descanso en el sofá».

### Gaps
- No encontré texto oficial de Meta que prohíba o permita expresamente la «anatomía animada» (músculos, vértebras); la política se aplica sobre el claim, así que un cuello de plastilina con «nudos» que «se deshacen» puede leerse como claim terapéutico.
- No pude confirmar si Meta exige autodeclaración de IA en anuncios comerciales de la UE.

## 3. Ley de IA de la UE (art. 50) y ley española

### Takeaway
El art. 50 se aplica desde el **2-ago-2026** y el Ómnibus Digital no lo retrasó (solo dio a los proveedores hasta el 2-dic-2026 para el marcado técnico). La obligación de etiquetar del anunciante (desplegador) es para **deepfakes**: contenido que se parece a personas, objetos o lugares reales y que parecería auténtico. Un personaje de plastilina evidente no encaja como deepfake y, aunque encajara, la excepción de obra «evidentemente artística o de ficción» reduce la obligación a un aviso discreto. La ley española sigue en tramitación.

### Cited Findings
- Art. 50(4): el desplegador que genere o manipule imagen, audio o vídeo que constituya un deepfake debe revelar que es artificial. Si forma parte de una obra «evidentemente artística, creativa, satírica, de ficción o análoga», basta revelarlo «de forma adecuada que no dificulte la exhibición o disfrute de la obra». — [AI Act art. 50](https://artificialintelligenceact.eu/article/50/)
- Art. 3(60): un deepfake es contenido generado o manipulado por IA «que se asemeja a personas, objetos, lugares, entidades o sucesos existentes y que puede inducir a una persona a pensar erróneamente que son auténticos». — [AI Act art. 50/3](https://artificialintelligenceact.eu/article/50/)
- Art. 50(2): el **proveedor** (la herramienta de IA) debe marcar las salidas en formato legible por máquina. Hay excepción para la función de asistencia en edición estándar. — [AI Act art. 50](https://artificialintelligenceact.eu/article/50/)
- Fechas: el art. 50 aplica desde el 2-ago-2026. El Ómnibus Digital (aprobado en jun-2026) retrasa el alto riesgo al 2-dic-2027 y el anexo I al 2-ago-2028. Solo da una gracia hasta el **2-dic-2026** al marcado 50(2) de sistemas ya en el mercado. Multas del art. 50: hasta 15 M€ o el 3 %; para pymes, la cifra menor. — [Jones Walker](https://www.joneswalker.com/en/insights/blogs/ai-law-blog/yes-august-2-still-matters-the-eu-approved-a-high-risk-ai-delay-but-most-trans.html); [Usercentrics](https://usercentrics.com/knowledge-hub/eu-ai-act-high-risk-delay-article-50-transparency-consent/). Se cita como Reglamento (UE) 2026/1744 en [ActuIA](https://www.actuia.com/en/news/ai-act-obligations-in-force-and-delays-under-omnibus-2026-1744/) (número no verificado en EUR-Lex).
- La Comisión habría publicado el Código de Buenas Prácticas (voluntario) sobre transparencia de contenido de IA el 10-jun-2026 y directrices del art. 50 el 20-jul-2026. **Sin verificar en la fuente primaria.** — [búsqueda: Opsio / LMXAI](https://lmxai.com/insights/eu-ai-act-article-50-transparency.html)
- España: el Consejo de Ministros aprobó en segunda vuelta (finales de may-2026) el proyecto de ley de buen uso y gobernanza de la IA (carácter orgánico) y lo envió al Congreso. Prohíbe los deepfakes sexuales, obliga a avisar del contenido generado o manipulado artificialmente y prevé multas de hasta 35 M€ o el 7 % (prácticas prohibidas). AESIA es el supervisor. **No encontré que esté aprobada ni publicada en el BOE a dic-2026.** — [Newtral](https://www.newtral.es/ley-ia-gobierno-reglamento-europeo/20260528/); [Infobae](https://www.infobae.com/espana/2026/05/26/el-gobierno-aprueba-la-ley-de-ia-multas-de-hasta-35-millones-prohibicion-de-los-deepfakes-sexuales-y-mas-control-sobre-contenidos-manipulados/)

### Inferences
- Un vídeo de plastilina claramente caricaturesco, sin personas reales, probablemente **no es un deepfake** (no «parecería auténtico»). Aun así, poner «Animación creada con IA» en el texto o en un rótulo pequeño cuesta cero y cubre el riesgo, además de cumplir el espíritu del Código de Autocontrol.
- Sí sería deepfake o engañoso un vídeo realista de una «clienta» o un «fisio» generados con IA.

### Gaps
- Número exacto del Reglamento Ómnibus y texto de las directrices del art. 50 sin verificar en EUR-Lex.
- Estado parlamentario de la ley española después de mayo de 2026.

## 4. Normas publicitarias españolas

### Takeaway
El RD 1907/1996 prohíbe, en productos con pretendida finalidad sanitaria, asegurar alivio o curación y usar testimonios de pacientes «reales o supuestos». Un personaje animado que «se cura» el cuello cae ahí. La LCD prohíbe reseñas y testimonios falsos desde 2022. Autocontrol pide cautelas cuando la publicidad se crea con IA.

### Cited Findings
- RD 1907/1996, art. 4, prohíbe la publicidad que: «asegure alivio o curación cierta» (4.4); aporte testimonios de profesionales sanitarios, famosos o «pacientes reales o supuestos» como medio de inducción al consumo (4.7); sugiera mejorar el rendimiento físico (4.12); use «natural» con efectos terapéuticos (4.13); o presente el producto como sustituto de la consulta médica (4.15). En general, también la que atribuya efectos preventivos o terapéuticos sin pruebas suficientes (4.16). — [BOE, RD 1907/1996 consolidado](https://www.boe.es/eli/es/rd/1996/08/02/1907/con)
- El RDL 24/2021 modificó la LCD y el TRLGDCU sobre reseñas falsas y prácticas engañosas (art. 27 LCD, en vigor desde el 28-may-2022). Las acciones de la LCD son declarativa, de cesación y de remoción. — [Cuatrecasas](https://www.cuatrecasas.com/es/global/propiedad-intelectual/art/resenas-reventa-entradas-nuevos-tipos-art-27-lcd); [Garrigues](https://www.garrigues.com/es_ES/noticia/fake-reviews-real-decreto-ley-242021-introduce-nuevas-medidas-evitar-resenas-falsas-bienes-o)
- Código de Conducta de Publicidad con Influencers (AEA, Autocontrol e IAB Spain), en vigor desde el 1-oct-2025: cuando la comunicación comercial se genere o modifique esencialmente con IA, hay que cumplir la ley y tomar cautelas para que no confunda al consumidor. Solo obliga a los adheridos, pero sirve de guía. — [Cuatrecasas](https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/nuevo-codigo-conducta-publicidad-influencers-contenido-claves-practicas)

### Inferences
- Un guion de «cuello de plastilina con dolor → masajeador → ya no duele» se parece mucho a «asegurar alivio» (4.4). Un personaje que cuenta «a mí me curó» sería un testimonio de paciente supuesto (4.7). Hace falta un guion de **confort y regalo** (calor, ratito de sofá, Navidad), no de dolor.
- Un muñeco de plastilina que habla como «cliente» con frases de reseña inventadas roza el art. 27 LCD y la regla del proyecto de «nada falso».

### Gaps
- No encontré una guía específica de Autocontrol sobre IA en publicidad (2026) más allá del código de influencers.
- No encontré resoluciones del Jurado de Autocontrol sobre anuncios animados con IA.

## 5. Coste-beneficio: alcance orgánico de contenido animado con IA (TikTok/Reels)

### Takeaway
Las plataformas dicen que la etiqueta de IA no reduce el alcance. La penalización es para el contenido **realista sin etiquetar**. Instagram (2-dic-2026) excluye de recomendaciones el IA realista no declarado y exime expresamente los dibujos y el contenido estilizado. La plastilina está, por tanto, en zona segura.

### Cited Findings
- Instagram (anuncio del 2-dic-2026): el contenido de IA realista sin etiqueta deja de recomendarse a nuevas audiencias y quien reincide pierde la elegibilidad. «El contenido claramente estilizado no necesita aviso» (dibujos y arte digital). Las etiquetas son informativas y no afectan a la distribución. El artículo no habla de anuncios. — [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- Desde el 31-ago-2026, en Instagram, los perfiles con una persona generada por IA y sin la etiqueta «perfil generado por IA» pierden alcance. — [Viraly / búsqueda](https://viraly.io/blog/ai-content-label) (secundaria)
- TikTok: según su ayuda, la etiqueta de contenido generado por IA no afecta a la distribución si se cumplen las normas. El IA realista sin etiqueta puede eliminarse o restringirse. Un estudio citado en un blog dice que los posts etiquetados reciben un 7–8 % menos de «me gusta» por vista (secundario, no verificado). — [Primores](https://primores.org/blog/tiktok-ai-generated-content-label/)
- Las fuentes secundarias se contradicen sobre si el IA declarado se frena algo. — [SocialPilot](https://www.socialpilot.co/blog/how-social-media-platforms-handle-ai-slops)

### Inferences
- Para el plan orgánico hasta Reyes (órganos que hablan), la plastilina es compatible: es estilizada, no requiere etiqueta en Instagram y no se penaliza. Lo prudente es activar igualmente la etiqueta de IA de TikTok.
- Coste-beneficio para Zentia: producir el vídeo es barato (IA), pero el CPA es desconocido y el problema demostrado es la ficha y el margen. Como anuncio de pago, solo tendría sentido como 1 de 3–5 creativos dentro de un test con tope y regla de corte, y primero validarlo gratis en orgánico (si un vídeo pasa las 5.000 visualizaciones, se promociona).

### Gaps
- No hay datos públicos fiables del alcance orgánico de animación de plastilina con IA frente a otros formatos en 2026.
- No encontré si la etiqueta de IA en anuncios de Meta afecta a la subasta o al CPM.
