# Errores típicos tras el patrón «clics baratos + CTR alto + casi 0 ventas + scroll muy bajo» (Meta Ads, dropshipping España, 2025–2026)

Datos del caso usados en los cálculos (los aporta el dueño, no son de fuentes externas): masajeador 92,6 €, unos 85 clics, 1 pedido, CTR 2–4 %, CPC 0,3–1 €, scroll medio 11–16 % (Clarity), casi todo móvil. Almohada: unas 235 visitas, 0 ventas. Joyas: 0 ventas. Presupuesto cercano a 30 €/día.

## 1. ¿Son clics accidentales o de mala calidad (Audience Network, Reels, Stories, navegador interno)? ¿Cómo se comprueba?

### Takeaway
Es una causa posible pero secundaria. En campañas optimizadas para compra, Meta casi no lleva gasto a Audience Network. Antes de culpar a las ubicaciones, hay que comparar clics en el enlace con visitas a la página de destino (LPV), desglosar por ubicación y medir la velocidad de carga en el móvil. Un scroll del 11–16 % encaja más con gente que llega y se va en la primera pantalla (rebote) que con gente que ni siquiera llega a la página.

### Cited Findings
- Audience Network (Native, Banner, Interstitial) es la ubicación más problemática cuando se optimiza para clics o LPV: clics accidentales, fraude y visitas muy cortas. Los objetivos de conversión, sobre todo de compra, «rara vez» llevan gasto a Audience Network. Las ubicaciones overlay y post-loop de Reels de Facebook dan alcance muy barato con poca interacción. El artículo es de agosto de 2025 y se actualizó en abril de 2026 — [Jon Loomer, How to Spot Problematic Meta Ad Placements](https://www.jonloomer.com/spot-problematic-meta-ad-placements/)
- Método recomendado: Desglose › Entrega › Ubicación. Hay que buscar mucho gasto en una sola ubicación con resultados baratos y después mirar en la analítica de la web la duración de las visitas y las conversiones por ubicación. Para no apagar Advantage+, es mejor bajar la puja de esa ubicación con reglas de valor que quitarla — [Jon Loomer](https://www.jonloomer.com/spot-problematic-meta-ad-placements/)
- Según un proveedor antifraude (con interés comercial), Stories y Reels tienen un riesgo «bajo-medio» y Audience Network banner/interstitial uno «muy alto». Aconseja comparar el rebote y la conversión de cada ubicación — [ClickCease](https://www.clickcease.com/blog/are-meta-placements-causing-terrible-traffic-quality/)
- Desde 2017 Meta no cobra ni cuenta los clics involuntarios en Audience Network — [TechCrunch](https://techcrunch.com/?p=1524391); [Meta Newsroom 2017](https://about.fb.com/news/2017/08/updates-to-clicks-and-impression-reporting/)
- La LPV se cuenta cuando la página carga y el píxel se dispara. Comparar LPV con clics en el enlace muestra cuánta gente se va antes de que cargue la web. Hay profesionales que hablan de pérdidas de hasta el 50 %, pero es un dato anecdótico — [Carbon6](https://www.carbon6.io/blog/facebook-ads-landing-page-views); [Jon Loomer, glosario LPV](https://www.jonloomer.com/glossary/landing-page-view/)
- Muchos clics y pocas LPV suele indicar una página lenta o clics accidentales — [Segwise](https://segwise.ai/blog/facebook-ads-not-converting-diagnostic)
- Velocidad en móvil: las sesiones que rebotan cargaban de media unos 2,5 s más lento que las que no (Google/SOASTA, 2016). Según datos de Pingdom, el rebote es del 7 % con 1 s, del 11 % con 3 s y del 38 % con 5 s. No encontré ningún estudio específico del navegador interno de Facebook/Instagram — [Google Think](https://business.google.com/uk/think/marketing-strategies/mobile-page-speed-load-time/); [Blogging Wizard](https://bloggingwizard.com/page-load-time-statistics/)

### Inferences
- Con optimización de compra y Advantage+ en ubicaciones, es poco probable que Audience Network explique por sí solo el patrón. Aun así, hay que comprobarlo con el desglose.
- Qué mirar, en orden: (1) el ratio LPV/clics en el enlace. Si está por debajo del 70–75 %, el problema es de carga o de clic accidental (umbral orientativo, no oficial). (2) Desglose por ubicación: gasto, CTR, LPV y compras. (3) Clarity filtrado por móvil y por referente (facebook/instagram): tiempo en página, rebote y grabaciones de las primeras pantallas. (4) PageSpeed Insights en móvil sobre la URL exacta del anuncio, con sus parámetros.
- Un scroll del 11–16 % con un CTR alto apunta sobre todo a que la primera pantalla no confirma lo que prometía el anuncio, o a que el precio o la marca generan desconfianza al instante. Eso es un problema de página o de oferta, no de ubicación.

### Gaps
- No hay datos públicos de 2025–2026 sobre la tasa de clics accidentales en Reels y Stories ni sobre el tiempo de carga del navegador interno de Meta.
- No he visto los datos reales de LPV y del desglose por ubicación de la cuenta. Hay que consultarlos en Ads Manager.

## 2. Creatividad de curiosidad o clickbait frente a intención de compra, y desajuste entre anuncio y página

### Takeaway
Un CTR alto con conversión casi nula es la firma típica de una creatividad que atrae curiosos, o de una promesa que la página no cumple en la primera pantalla. En la era Andromeda, la creatividad hace de segmentación: un gancho de curiosidad le enseña al algoritmo a buscar más curiosos.

### Cited Findings
- Un CTR alto con muy poco tiempo en página y conversión casi nula indica clics de curiosidad, no compradores. Los ganchos de curiosidad o los descuentos grandes atraen a gente que nunca iba a comprar a precio completo — [Writem Substack](https://writem.substack.com/p/youre-getting-high-clicks-on-your); [LeadEnforce](https://leadenforce.com/blog/why-high-ctr-facebook-ads-dont-convert)
- Las causas habituales del «muchos clics, cero ventas» son una página móvil lenta, una página que no encaja con el anuncio o un checkout que falla. Lo primero es revisar el seguimiento, porque una venta que Meta no ve parece que no existe — [Segwise](https://segwise.ai/blog/facebook-ads-not-converting-diagnostic); [Shoutdigital](https://www.shoutdigital.com.au/blog/social-media-ads-clicks-no-sales-diagnosis/)
- Con Andromeda, «la creatividad es la nueva segmentación»: Meta decide a quién enseña el anuncio según su contenido — [Jon Loomer, podcast sept. 2025](https://pubcast.jonloomer.com/creative-diversification-is-the-new-targeting/); [Triple Whale](https://www.triplewhale.com/blog/creative-targeting-ai-driven-delivery)

### Inferences
- Si el anuncio enseña el calor o el «masaje» de forma llamativa y la página abre con otra imagen o con un precio de 69,90 € sin contexto, el usuario no ve continuidad y se va. Eso encaja con un scroll del 11–16 %.
- Qué comprobar: poner la primera pantalla del móvil al lado de cada anuncio (misma imagen, misma promesa, mismo precio u oferta). Ver en Clarity si la gente sale en los primeros 3–5 s.
- La barra con un «-50 %» falso puede generar clics con expectativa de chollo que la página después no confirma (el ahorro real es del 30 %). Además es un riesgo legal (ver punto 4).

### Gaps
- No encontré informes de Motion, Foreplay o Varos con datos que cuantifiquen la relación entre ganchos de curiosidad y conversión.

## 3. Fase de aprendizaje: optimizar para compra con menos de 50 conversiones por semana y unos 30 €/día. Recomendaciones para presupuestos bajos (ABO/CBO, segmentación amplia, diversidad creativa en Andromeda)

### Takeaway
Con 30 €/día es matemáticamente imposible salir del aprendizaje con compras: harían falta unos 50 pedidos por semana, es decir, un CPA de unos 4,2 €. El conjunto se queda en «Aprendizaje limitado». Esto no impide vender, pero hace que la entrega sea inestable y que las métricas varíen mucho. Los expertos coinciden en que, con poco presupuesto, conviene una sola campaña con pocos conjuntos, segmentación amplia y pocos anuncios, pero de conceptos realmente distintos.

### Cited Findings
- La norma oficial es de unos 50 eventos de optimización en 7 días desde la última edición significativa. Cambiar el presupuesto, la creatividad o la audiencia reinicia el aprendizaje — [PPC Land](https://ppc.land/learning-phase/); [Hightouch](https://hightouch.com/blog/the-learning-phase)
- Jon Loomer vio en algunas cuentas la variante «10 eventos en 3 días», pero la documentación seguía diciendo 50/7 y podía ser una prueba — [Jon Loomer](https://www.jonloomer.com/qvt/is-the-learning-phase-changing/)
- «Aprendizaje limitado» aparece cuando Meta prevé que no llegará a 50 eventos. Las causas típicas son presupuesto bajo, audiencia estrecha o un evento poco frecuente — [Hightouch](https://hightouch.com/blog/the-learning-phase)
- Hay opiniones distintas. Unos dicen que es solo contexto y que subir el gasto únicamente para quitar la etiqueta quema el presupuesto de prueba. Otros dan como suelo orientativo «CPA × 50 ÷ 7» al día. Si el CPA es aceptable, se puede seguir — [AdsX](https://adsx.com/blog/meta-ads-campaign-budget-too-low-symptoms-fix); [Entreresource](https://entreresource.com/facebook-ads-dropshipping/)
- Estructura que se suele recomendar con poco presupuesto: una campaña, 1–3 conjuntos y 3–5 anuncios. Segmentación amplia o Advantage+ (algunas fuentes prefieren la amplia manual) — [Entreresource](https://entreresource.com/facebook-ads-dropshipping/); [Winning Hunter](https://winninghunter.com/blog/facebook-ads-for-dropshipping)
- Andromeda premia los conceptos distintos (gancho, formato, ángulo) y trata casi como un solo anuncio las variaciones mínimas, por ejemplo cinco fotos de producto con textos parecidos. Añadir conceptos solo al ritmo que permita el presupuesto: unas 2× el CPA por concepto, o empezar con unas 3× el CPA diario. Son cifras de agencias, no de Meta — [Jon Loomer, Meta Andromeda](https://www.jonloomer.com/meta-andromeda/); [Motion, Andromeda & BFCM](https://motionapp.com/blog/andromeda-impact-on-bfcm); [Convert](https://www.convert.com/blog/growth-marketing/meta-andromeda-cro-guide/)
- Hay quien sostiene que Andromeda favorece a los presupuestos pequeños si se usa una estructura simple — [Lets Run Facebook Ads podcast](https://www.buzzsprout.com/265021/episodes/18243050-why-the-andromeda-update-is-great-for-small-budget-advertisers?t=0)

### Inferences
- Cálculo con los datos del caso: 30 €/día son 210 €/semana. Para 50 compras haría falta un CPA de 4,2 €, imposible con un producto de 49,90–69,90 €. El aprendizaje no es «la causa» de no vender, pero con 1 venta en 92 € el algoritmo apenas tiene señal y optimiza a ciegas. Por eso encuentra a quien hace clic, no a quien compra.
- Alternativas con poco presupuesto, todas de opinión profesional: (a) mantener la compra como objetivo, aceptar el aprendizaje limitado y juzgar por el CPA real tras 2–3× el CPA objetivo. (b) Optimizar temporalmente para un evento más frecuente (iniciar pago o añadir al carrito). Ojo: el envío del formulario contra reembolso tiene que dispararse como evento estándar. Es un compromiso en la calidad de la señal. (c) No tocar el conjunto durante 3–7 días, porque las ediciones reinician el aprendizaje.
- Una regla de corte basada en el CPA de equilibrio es más útil que obsesionarse con salir del aprendizaje.

### Gaps
- No encontré documentación oficial de Meta de 2026 que confirme si el umbral sigue en 50/7 o ha bajado.
- No encontré hilos de Reddit (r/FacebookAds, r/dropship) en la búsqueda. Lo que hay es sobre todo de blogs y agencias.

## 4. Problemas de confianza en la página: prueba social con pinta de falsa, marca desconocida, comparación de precio con Amazon, AliExpress o Temu

### Takeaway
Es una de las causas más probables y además tiene implicaciones legales. Poner «+1500 opiniones verificadas 4,9» en una tienda que acaba de empezar es prueba social inverosímil y, si no es real, una práctica prohibida. Un «-50 %» sin precio anterior real incumple la regla Ómnibus. Además, en Amazon.es hay masajeadores de cuello con calor por 33–45 €, frente a los 49,90 € más envío de la tienda.

### Cited Findings
- La probabilidad de compra es máxima con valoraciones de 4,0–4,7 (4,2–4,5 en el estudio de 2015) y baja al acercarse a 5,0 porque «parece demasiado bueno para ser verdad» y el comprador sospecha manipulación. A partir de unas 5 reseñas, cada reseña adicional aporta cada vez menos — [Spiegel Research Center, Northwestern](https://spiegel.medill.northwestern.edu/How-Online-Reviews-Influence-Sales); [PowerReviews/Northwestern](https://www.powerreviews.com/powerreviews-partners-with-northwestern/)
- Baymard: el abandono medio del carrito ronda el 70 %. Alrededor del 19 % de quienes abandonan dicen que no se fían de dar la tarjeta a la web. Los costes extra, como el envío, son el primer motivo (~40 % en la lista de 2025, cifra de segunda mano). El reconocimiento de marca pesa más que los sellos — [Baymard checkout research](https://baymard.com/research/ecommerce-checkout-usability); [Amazon Pay/Baymard](https://pay.amazon.com/blog/the-baymard-report-series-first-build-trust); [TheSSLStore sobre Baymard](https://www.thesslstore.com/blog/new-baymard-study-how-to-improve-ecommerce-checkout-rates-with-site-seals-checkout-design/)
- Reseñas falsas: publicarlas o encargarlas está en la lista negra de prácticas desleales de la UE (Directiva Ómnibus, en vigor en España desde el 28-may-2022). También lo está mostrar solo las positivas — [Guía Adigital Ómnibus](https://espacio.adigital.org/media/guia-sobre-la-transposicion-de-la-directiva-omnibus.pdf); [CEC Consumo](https://portal-cec.consumo.gob.es/en/comunicacion/noticias/2022/en-vigor-el-decreto-que-persigue-las-resenas-falsas-en-internet); [EUR-Lex](https://eur-lex.europa.eu/ES/legal-content/summary/unfair-commercial-practices.html)
- Descuentos: el «precio anterior» tiene que ser el más bajo aplicado en los 30 días anteriores — [Letslaw](https://letslaw.es/en/omnibus-directive-and-discounts-on-prices/); [Consumer.es](https://www.consumer.es/economia-domestica/directiva-omnibus-mas-proteccion-consumidores-online)
- Una fuente divulgativa cita sanciones de 150–10.000 € (leves) y de hasta 100.000 € o 4–6 veces el beneficio ilícito (graves). Hay que verificarlo en el BOE — [Emprendedores](https://emprendedores.es/gestion/ley-resenas-empresas/)
- Precios en Amazon.es según publicaciones de chollos de 2026, que pueden haber cambiado: masajeador de cuello y cervical con calor inalámbrico a 44,39 € (referencia 59,99 €, Prime); de hombros y cuello con calor a 33,55–38,51 €; COMFIER Shiatsu 4D con calor a 40,37 €; K5-3 Pro con luz roja a 74,64 € — [Chollometro 1](https://www.chollometro.com/ofertas/masajeador-cuello-y-cervical-con-calor-inalambrico-2079360); [Chollometro 2](https://www.chollometro.com/ofertas/masajeador-de-hombros-y-cuello-con-calor-2080167); [Chollometro 3](https://www.chollometro.com/ofertas/masajeador-cervical-comfier-shiatsu-4d-inalambrico-con-calor-para-cuello-hombros-y-espalda-1943299); [Chollometro 4](https://www.chollometro.com/ofertas/masajeador-de-cuello-con-calor-luz-roja-y-vibracion-k5-3-pro-2080171)
- MediaMarkt y PcComponentes venden modelos de marca conocida (Medisana NM 990, Klack, Bodylife) — [MediaMarkt Medisana NM 990](https://www.mediamarkt.es/es/product/_masajeador-medisana-nm-990-inalambrico-funcion-de-calor-gris-1666452.html); [PcComponentes](https://www.pccomponentes.com/categorias/masajeadores/masajeador-termico)

### Inferences
- Un comprador de más de 40 años que ve una marca desconocida, «+1500 opiniones» y un «-50 %» puede leerlo como una tienda de humo. Si además encuentra el mismo producto o uno parecido en Amazon por 35–45 € con Prime, devolución fácil y reseñas creíbles, se va. El contra reembolso reduce el miedo a pagar, pero no el de «¿por qué pagar más aquí?».
- Qué hacer: quitar el contador de opiniones y el «-50 %» falsos, mostrar solo reseñas reales aunque sean pocas, y poner bien visibles la política de devolución, el plazo de envío y el contacto. Justificar la diferencia con Amazon (pack, regalo, envío en fecha para Navidad) o ajustar el precio.

### Gaps
- No pude abrir Amazon.es directamente. Los precios vienen de publicaciones de chollos y no confirman que el modelo sea idéntico al de la tienda.
- No encontré estudios que midan cuánto compara precios en Amazon el comprador español que llega desde Meta.

## 5. Precio frente a compra impulsiva y encaje producto-mercado para el público de 40 años en adelante

### Takeaway
49,90 € + 4,95 € de envío (54,85 €) o 69,90 € el pack está por encima del rango de compra impulsiva para un producto que en marketplaces cuesta 33–45 €. Con el CPC del caso, la tasa de conversión necesaria para cubrir el coste es muy alta.

### Cited Findings
- Los costes extra, como el envío, son el primer motivo de abandono en Baymard — [Baymard](https://baymard.com/research/ecommerce-checkout-usability); [PayPal resumen](https://www.paypal.com/uk/brc/article/shopping-cart-abandonment)
- Con márgenes ajustados, lo que decide si una campaña funciona es el beneficio por pedido — [Entreresource](https://entreresource.com/facebook-ads-dropshipping/)

### Inferences
- Cálculo con los datos del caso: CPC medio de unos 1,09 € (92,6 € / 85 clics). Si el beneficio antes de anuncios fuera de unos 25 € por pedido (cifra supuesta, hay que poner el margen real), harían falta 25 / 1,09 ≈ 23 clics por venta, es decir, una conversión de ~4,4 %. Eso es más del triple de la mediana de Shopify.
- El envío de 4,95 € aparte, en la compra individual, es una fricción conocida. Valorar incluirlo en el precio.
- Para personas de más de 40, el masajeador con calor encaja como regalo navideño (ángulo regalo, fecha límite real del 16-dic) más que como compra impulsiva para uno mismo. Hay que evitar los claims de salud.

### Gaps
- No se conoce el margen real (coste en Dropi más envío MRW más comisión del contra reembolso). Sin él no se puede calcular el CPA de equilibrio.
- No hay datos de la tasa de rechazo del contra reembolso en este producto.

## 6. Significación estadística: cuántos clics hacen falta antes de juzgar

### Takeaway
Con los benchmarks actuales, 85 clics y 1 venta es estadísticamente normal, no un fracaso demostrado. 235 visitas con 0 ventas en la almohada es mala señal, pero no concluyente. El problema real es que, aun convirtiendo «en la media», la economía no sale con ese CPC y ese margen.

### Cited Findings
- Mediana de conversión en Shopify: 1,4% (top 20 % por encima del 3,2 %, top 10 % por encima del 4,7 %, según Littledata citado por terceros). En móvil se cita un 1,2 % frente al 1,9 % en escritorio, con atribución dudosa — [Nudgify](https://www.nudgify.com/shopify-conversion-rate-benchmarks/); [Red Stag](https://redstagfulfillment.com/average-conversion-rate-for-shopify-stores/)
- El tráfico social de pago en frío convierte al 0,5–1,5 % (fuente sin datos propios). Contentsquare da un 0,70 % para el social orgánico en 2025 — [Fudge.ai](https://www.fudge.ai/blog/shopify-conversion-rate-benchmarks/)
- Regla práctica de foro: si no hay ninguna actividad de carrito tras más de 100 clics, hay un problema de página o de precio. Por debajo del 1 % conviene auditar la claridad de la oferta y del envío. Es opinión, no un estándar — [Shopify Community](https://community.shopify.com/t/what-metrics-matter-most-in-the-first-72-hours-of-a-test/415436)
- Para comparar un 2 % con mejoras del 20 % hacen falta unas 3.800 visitas por variante, y se recomiendan más de 200 conversiones para conclusiones fiables — [Growth Suite](https://www.growthsuite.net/questions/what-sample-size-do-i-need-for-statistically-significant-results)

### Inferences
- Masajeador: con 85 clics y una conversión del 0,5–1,5 %, lo esperable son 0,4–1,3 pedidos. Una venta está dentro de lo normal y 85 clics no bastan para saber si el producto «funciona».
- Almohada: con 235 visitas y una conversión real del 1 %, lo esperable son 2,35 ventas. La probabilidad de 0 ventas por azar (Poisson) es de ~9,5 %. Con un 0,5 % de conversión real, sería de ~31 %. Por eso no es concluyente, aunque el 91 % sin interacción indica un problema de página y no de azar.
- Regla de corte práctica, más útil que la significación: decidir por gasto frente al CPA de equilibrio. Por ejemplo, cortar si se han gastado 2–3× el CPA de equilibrio sin ventas. Y mirar métricas intermedias (LPV, scroll, añadir al carrito, iniciar pago) a partir de 100–150 clics.

### Gaps
- No hay un estándar publicado de «clics mínimos para validar un producto». Los umbrales que circulan son de foros y profesionales.

## Ranking de causas probables (síntesis para el redactor)
1. **Primera pantalla del móvil y confianza** (scroll del 11–16 %, el 91 % sin interacción en la almohada): falta de continuidad con el anuncio, precio sin contexto y prueba social o descuento inverosímiles. La evidencia es la más fuerte: datos propios de Clarity más Spiegel y Baymard.
2. **Oferta y precio frente a Amazon** (33–45 € con Prime): la marca desconocida no compite con un precio más alto sin una razón clara.
3. **Creatividad que atrae curiosos** (CTR alto, conversión nula) que, en Andromeda, entrena al algoritmo hacia quien hace clic.
4. **Señal insuficiente para el algoritmo** (1 compra con 30 €/día, aprendizaje limitado): amplifica los puntos 1–3, pero no es la causa raíz.
5. **Ubicaciones o clics accidentales y carga lenta**: hay que verificarlo con LPV/clics y el desglose por ubicación. Es poco probable que sea la causa principal con optimización de compra.
6. **Muestra pequeña**: con 85 clics, 1 venta es normal. El error es de economía (CPC frente a margen), no necesariamente del producto.
