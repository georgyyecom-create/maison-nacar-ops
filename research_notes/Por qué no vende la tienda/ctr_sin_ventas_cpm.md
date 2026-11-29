# CTR bueno y cero ventas en tiendas nuevas con Meta Ads · CPM/CPC en España (Black Friday vs diciembre y enero)

Contexto interno (no es fuente externa, viene de CLAUDE.md del proyecto): campaña del masajeador 27-28 nov 2026: 48,30 €, 30 clics en el enlace (1,61 €/clic), CPM 27-58 €, CTR 2-3,5 %, 24 visitas en Clarity, 0 pedidos; los mayores de 55 se llevaron el 57 % del gasto. Campañas anteriores (cojín): ~280 visitas reales, 1 carrito, 0 compras; Clarity: 91 % de sesiones sin ningún toque.

Nota de método: casi todas las cifras sobre CPM vienen de agregadores comerciales (Superads, Lebesgue, Supermetrics), no de Meta. Las causas de «CTR alto sin ventas» vienen sobre todo de foros y blogs de practicantes (OPINIÓN), salvo Baymard, INE e IAB Spain (DATOS). Se marca cada caso.

## (a) Por qué un CTR del 2–3 % trae visitas reales pero nadie añade al carrito, y cómo se diagnostica

### Takeaway
La explicación documentada más repetida es que el problema está después del clic: desconfianza ante una tienda desconocida, desajuste entre anuncio y página, oferta o precio que no convence, y fotos que restan credibilidad (las fotos IA tienen datos en contra de 2025–2026). En España, el miedo a la seguridad del pago y a las devoluciones y la preferencia por la tienda física pesan mucho más entre los 55–74 años.

### Cited Findings
**Desconfianza y credibilidad (DATOS y marco de investigación)**
- DATO (Baymard): el 19 % de los usuarios dicen haber abandonado un checkout en los últimos 3 meses porque no confiaban en dar los datos de la tarjeta a la web (encuesta de 1.026 personas). Otras oleadas citadas por terceros dan un 17–18 %. Las dudas de seguridad aparecen sobre todo al llegar a los campos de tarjeta, no en los de dirección. — [Baymard: Perceived security of payment form](https://baymard.com/blog/perceived-security-of-payment-form); [Multichannel Merchant](https://multichannelmerchant.com/ecommerce/nearly-one-fifth-consumers-dont-trust-ecommerce-sites-cc-info)
- MARCO (NN/g, teoría de prominencia e interpretación): la gente juzga la credibilidad de una web por los elementos más visibles que les llaman la atención. Si no los ven o no saben interpretarlos, no pueden juzgarla. NN/g señala también que, para quien llega sin conocer la empresa, pedir la compra demasiado pronto causa mala impresión. — [NN/g: Prominence-Interpretation Theory](https://www.nngroup.com/articles/prominence-interpretation-theory/); informe de NN/g sobre confianza en ecommerce (174 páginas, 53 recomendaciones): [NN/g report](https://www.nngroup.com/reports/ecommerce-ux-trust-and-credibility/)
- DATO más antiguo (UXmatters, 2011, no es de NN/g): la primera impresión de credibilidad se forma en unos 50 ms. — [UXmatters](https://www.uxmatters.com/mt/archives/2011/07/building-trust-on-ecommerce-home-pages.php)

**España: confianza, edad y motivos para no comprar (DATOS)**
- INE (TIC-H, tabla «Motivos de no compra», personas de 16 a 74 años; el año no salía en el extracto leído, ver Gaps). Total: prefiere comprar en tienda física 32,1 %; dudas de privacidad o seguridad en el pago 18 %; desconfianza en devoluciones, reclamaciones o indemnizaciones 17,1 %; dificultad para hacer el pedido 10,4 %; gastos de envío 10 %. **55–64 años:** tienda física 46,2 %; seguridad del pago 26,6 %; devoluciones y reclamaciones 23,5 %; dificultad para pedir 17,1 %. **65–74 años:** tienda física 45,8 %; seguridad del pago 22 %; dificultad para pedir 21,5 %; devoluciones 17,9 %. — [INE, tabla 50132 (CSV)](https://www.ine.es/jaxi/files/tpx/csv_bdsc/50132.csv)
- INE TIC-H 2025: el 59,6 % de las personas de 16 a 74 años compró por internet en los últimos 3 meses (+2,9 puntos frente a 2024). La nota de prensa no da el desglose por edad de las compras. — [INE nota TICH2025](https://www.ine.es/dyngs/Prensa/TICH2025.htm)
- Comunidad de Madrid (boletín sobre la TIC-H 2025, no es el INE): el grupo con más compras es el de 16 a 35 años (77,3 %); entre los mayores de 74 que usaron internet, el 30,9 % compró en 3 meses (20,3 % en 2024). — [Boletín de la Comunidad de Madrid](https://web.comunidad.madrid/iestadis/gazeta/region/descarga/tich25not.pdf)
- IAB Spain, Estudio eCommerce 2025 (16–75 años, 1.023 usuarios): compra online el 77 % de los internautas; por generación, Millennials 86 %, Gen Z 78 %, Gen X (45–60) 76 %, Boomers (61–75) 68 %. La confianza la cita como motivo de compra el 62 % (71 % de los Millennials). La publicidad online motiva al 24 % (33 % de la Gen Z). Casi 9 de cada 10 han abandonado un carrito alguna vez, sobre todo para pensárselo (75 %). Los Boomers tienen el ticket medio más alto: 81 € por compra. — [marketing4ecommerce sobre IAB Spain 2025](https://marketing4ecommerce.net/estudio-ecommerce-iab-spain-2025/); [resultados de búsqueda que citan el ticket de 81 €](https://www.puromarketing.com/76/213932/millones-espanoles-compran-online-veces-promedio-gasto-euros)
- ONTSI (edición 2023, datos de 2022): quienes usan internet pero no compran online son sobre todo de más edad, con menos estudios e ingresos más bajos. — [ONTSI Compras online (PDF)](https://www.ontsi.es/sites/ontsi/files/2024-03/Estudios_Comprasonline_v3_b.pdf); la edición 2025 (datos de 2024) existe: [España Digital](https://espanadigital.gob.es/en/actualidad/el-ontsi-publica-la-edicion-2025-del-estudio-sobre-compras-online-en-espana-que-confirma)

**Fotos generadas con IA (DATOS, en su mayoría de encuestas de empresas del sector)**
- Baymard (junio de 2026, 2.273 compradores de EE. UU.): ~60 % comprarían con menos confianza si supieran que las fotos de producto son IA; un 17 % no se fiaría lo bastante para comprar. Recomienda fotos reales en las vistas principales y la IA solo como apoyo. — [PetaPixel sobre Baymard](https://petapixel.com/2026/11/03/ai-generated-product-photos-are-putting-off-online-shoppers-study-finds/)
- Clutch (sept. 2025): solo el 14 % dice que es muy probable que compre un producto mostrado con imágenes IA; el 66 % cree saber detectarlas, pero el 57 % falló en la prueba; el 84 % quiere que la marca avise. — [Clutch](https://clutch.co/press-releases/ai-imagery-survey-2025)
- Photoroom (Reino Unido, 2026): solo al 33 % le parecen bien las fotos retocadas con IA aunque estén etiquetadas; al 41 % no. — [IT Brief UK](https://itbrief.co.uk/story/uk-shoppers-wary-of-ai-product-images-survey-finds)
- En contra (OPINIÓN de una empresa que vende tecnología de imagen): según imgix, la desconfianza declarada no siempre se nota en lo que la gente hace, y las imágenes IA rinden igual o mejor. — [imgix](https://www.imgix.com/blog/consumers-are-wary-of-ai-imagery-but-it-still-works)

**Diagnóstico de practicantes (OPINIÓN, foros y blogs)**
- Diagnóstico repetido: con CTR alto y casi ningún carrito, el fallo está en la página o la oferta, no en el anuncio. Las causas que más se citan son: desajuste entre lo que promete el anuncio y lo que ofrece la página, llamadas a la acción débiles, lentitud, falta de reseñas, garantías y sellos de pago, público que no está listo para comprar y píxel mal configurado. Regla orientativa: CTR alto con menos del 5 % de carritos apunta a la página o la oferta; muchos carritos y pocos pagos iniciados apuntan al coste de envío y a la confianza. — [Shopify Community: High Traffic and CTR, but 0 sales](https://community.shopify.com/t/high-traffic-and-ctr-but-0-sales/395883); [Shopify Community: Lots of clicks… zero add to carts](https://community.shopify.com/t/lots-of-clicks-good-cpc-but-zero-conversions-or-add-to-carts/256150); [letstalkshop](https://www.letstalkshop.com/blog/why-are-my-shopify-ads-not-converting); [Clispot: curious clicks](https://clispot-com.pages.dev/insights/conversion-sales/from-curious-clicks-to-confident-buyers-solving-the-high-ctr-low-conversion-riddle/)
- Comprobación de medición (OPINIÓN): antes de gastar más, comprobar en el Administrador de eventos que llegan PageView, AddToCart y Purchase. — [letstalkshop](https://www.letstalkshop.com/blog/why-are-my-shopify-ads-not-converting)

### Inferences
- Con 0 reseñas, fotos IA, una marca desconocida y un público de 55+ (que según el INE desconfía el doble que la media del pago y de las devoluciones, y prefiere la tienda física en casi la mitad de los casos), la falta de confianza es la explicación que más encaja con los datos. El pago contra reembolso responde justo a la duda del pago, pero no a la de las devoluciones ni a la de «¿esto existe de verdad?».
- Los Boomers compran menos online (68 % frente a 77 %), pero gastan más por compra (81 €). No es un público perdido; es un público que pide más pruebas antes de comprar.
- Que el 91 % de las sesiones de Clarity no tuvieran ningún toque (dato interno) cuadra con el patrón «el clic es real, la página no convence en los primeros segundos» del marco de NN/g. Es una inferencia, no algo medido.

### Gaps
- No encontré datos con cifras sobre la comparación de precios con Amazon u otros marketplaces antes de comprar en una tienda desconocida (ni de España ni de la UE).
- No encontré datos de Trustpilot ni del Edelman Trust Barometer sobre marcas desconocidas en el tiempo disponible.
- No encontré estudios que midan los «clics por curiosidad» de los públicos mayores en Meta: solo hay opiniones.
- El año exacto de la tabla 50132 del INE (motivos de no compra por edad) no aparecía en el extracto: hay que confirmarlo en ine.es antes de citarla con fecha.
- No encontré umbrales de profundidad de scroll con base (por ejemplo, «si menos del X % llega al precio…»), ni guía oficial de Microsoft Clarity sobre umbrales. No es información sólida.

## (b) Optimizar por Compra con un píxel sin historial

### Takeaway
La guía de Meta (citada por terceros, la página oficial no se pudo leer) dice que hacen falta unos 50 eventos de optimización en los 7 días siguientes al último cambio importante para salir del aprendizaje. Si no se llega, el conjunto queda en «Aprendizaje limitado», y Meta propone un evento más frecuente. Con 40 €/día y un coste por compra de ~30 €, eso es imposible. Entre practicantes no hay acuerdo sobre empezar optimizando por Compra o por un evento intermedio.

### Cited Findings
- Guía de Meta, citada por terceros: un conjunto sale del aprendizaje tras «unos 50 resultados en la semana siguiente a su último cambio importante». Los cambios importantes (presupuesto, creativos nuevos, público) reinician el contador. — [Madgicx glossary](https://madgicx.com/glossary/learning-phase); [PPC Land](https://ppc.land/learning-phase/); [echai.ventures](https://echai.ventures/d2c/r/about-the-learning-phase--r-about-the-learning-phase). Página oficial (no se pudo leer el contenido): [Meta Business Help Center 112167992830700](https://www.facebook.com/business/help/112167992830700)
- Jon Loomer vio por poco tiempo un umbral de 10 eventos en 3 días, pero la documentación oficial seguía con 50 en 7 días (resumen del buscador: la página dio 403). — [Jon Loomer](https://www.jonloomer.com/learning-phase/)
- «Aprendizaje limitado» = el conjunto no consigue los ~50 eventos semanales. Remedios que se citan: agrupar conjuntos, ampliar el público, subir el presupuesto o cambiar a un evento más frecuente (esto cuenta como cambio importante y vuelve a meter el conjunto en aprendizaje). — [theadspend](https://theadspend.com/blog/learning-limited); [agrowth](https://agrowth.io/blogs/facebook-ads/facebook-ads-learning-limited); [groas](https://groas.com/post/how-meta-spends-a-modest-budget-why-50-conversions-a-week)
- Fórmula de practicantes (OPINIÓN): presupuesto diario ≈ coste por resultado × 50 ÷ 7. — [Madgicx](https://madgicx.com/glossary/learning-phase)
- Debate entre practicantes (OPINIÓN, un hilo de foro): unos dicen que hay que optimizar por Compra desde el primer día, porque optimizar por carrito o por pago iniciado busca gente que hace eso sin comprar; otros no recomiendan quedarse mucho en Visitas a la página de destino, porque enseña a Meta a buscar gente que hace clic, no compradores; y otros proponen una sola campaña limpia por Compra y juzgar la página tras unos cientos de sesiones reales. — [Shopify Community: New Meta pixel with no purchase data](https://community.shopify.com/t/new-meta-pixel-with-no-purchase-data-best-optimization-strategy-for-a-new-store/650420)
- Meta puede modelar las visitas a la página de destino cuando faltan datos, y la calidad del tráfico es parecida optimizando por clic en el enlace o por visita a la página. — [Jon Loomer: Landing Page Views No Longer Require a Pixel](https://www.jonloomer.com/qvt/landing-page-views-no-longer-require-a-pixel/)

### Inferences
- Con un tope de 50–150 € y un CPA objetivo de ~30 €, ningún conjunto de esta cuenta puede acercarse a 50 compras por semana. Toda prueba que se haga queda en «Aprendizaje limitado», y esos resultados dicen más de la página y de la oferta que de la «optimización» de Meta.
- Si la tienda no consigue carritos ni con cientos de visitas reales, cambiar el evento de optimización no arregla nada: el cuello de botella está en la página (apartado a).

### Gaps
- No pude leer el texto oficial de Meta (la página del Help Center salió sin contenido). No hay cita literal oficial sobre «elegir un evento más frecuente».
- No encontré pruebas controladas ni estudios de caso con datos que comparen optimizar por Compra y por carrito en píxeles nuevos.

## (c) CPM y CPC de Meta en España (o la UE): Black Friday frente a diciembre y enero

### Takeaway
Todas las fuentes coinciden en que el CPM sube con fuerza a mediados de noviembre, toca techo en Black Friday y Cyber Monday y baja rápido después. Hay desacuerdo sobre si diciembre sigue alto (Superads EE. UU. y Canadá) o va bajando poco a poco (Brainlabs, Lebesgue). Enero («Q5») es más barato según Meta y otros, pero no encontré una serie de España para diciembre ni enero.

### Cited Findings
- DATO de un agregador (Superads, España, todos los sectores, mediana, €): CPM de 5,77 € en jul. 2025, 3,62 € en ago., ~3,6–3,8 € en sept., ~6,4–6,7 € en oct. y nov. de 2025; la página no da diciembre ni enero; mediana del periodo ~7,6 €. La página tiene rangos de fechas incoherentes. — [Superads: CPM España](https://www.superads.ai/facebook-ads-costs/cpm-cost-per-mille/spain)
- DATO de un agregador (Superads, EE. UU.): techo en noviembre, bajada en diciembre (aun así ~17 % sobre la base) y más bajada en enero. En Canadá, el pico fue en diciembre de 2025 (17,00 $), con caída en enero. En bienes de consumo, pico en nov. 2025 (25,34 $) y mínimo en ene. 2026 (17,47 $). — [Superads EE. UU.](https://www.superads.ai/facebook-ads-costs/cpm-cost-per-mille/united-states); [Superads Canadá](https://www.superads.ai/facebook-ads-costs/cpm-cost-per-mille/canada); [Superads bienes de consumo](https://www.superads.ai/facebook-ads-costs/cpm-cost-per-mille/consumer-goods)
- DATO (Lebesgue, 22,6 M$ de gasto en Meta de los mayores anunciantes, sept.–nov. 2025): CPM mediano frente a septiembre: +13 % el 10-nov, +27 % el 20-nov, +53 % en Acción de Gracias, **+84 % en Black Friday** (la mitad central de las marcas, de +59 % a +116 %), +71 % en Cyber Monday, +48 % el 2-dic y +20 % el 3-dic. En la semana de Black Friday, el coste por compra bajó un 20 % y la conversión por clic subió un 48 % en esas marcas (que ya tenían clientes y ofertas fuertes). — [Lebesgue](https://lebesgue.io/facebook-ads/are-meta-ads-worth-it-black-friday)
- DATO (Supermetrics, minoristas, 2025): el CPM de Black Friday, entre un 22 % y un 57 % sobre septiembre según el sector (ropa, +22 %). — citado en el resumen del buscador; fuente: [Supermetrics Black Friday retail playbook](https://supermetrics.com/ebook/black-friday-retail-playbook) (no verificado directamente)
- DATO de una agencia española (Growzz Media, citada por Emprendedores; el artículo dio 403, cifra sacada del resumen del buscador): en sus campañas de Meta, el CPM sube ~50 % en noviembre frente a octubre y el CPC llega a duplicarse (+100 %). — [Emprendedores](https://emprendedores.es/uncategorized/growzz-media-alerta-del-riesgo-de-vender-a-perdidas-en-black-friday-por-la-presion-sobre-los-margenes/)
- OPINIÓN de una agencia (Brainlabs, comercio minorista): el CPM es máximo en Black Friday y baja poco a poco durante diciembre. — [Brainlabs](https://brainlabsdigital.com/?p=9137)
- Meta (guía para anunciantes de apps y juegos): el «Q5», de finales de diciembre a mediados de enero, tiene CPA y CPM por debajo de los niveles previos a las fiestas, porque las grandes marcas recortan gasto. — [Mobile Marketing Reads](https://mobilemarketingreads.com/?p=49306)
- OPINIÓN de un vendedor: el CPM del cuarto trimestre es, de media, un 26 % más alto que el del primero. — [Flighted](https://www.flighted.co/blog/how-to-reduce-meta-ads-cpm-2026-tactics)
- Contrapunto (prensa del sector): compradores de medios notan CPM más altos en Meta y algunos clientes pasan gasto al «Q5». — [Marketing Brew](https://marketingbrew.com/stories/media-buyers-navigating-higher-ad-prices-on-meta)
- Coste añadido en 2026: desde el 1-jul-2026, Meta repercute a los anunciantes de España (también Francia e Italia) un 3 % por el impuesto de servicios digitales (resumen del buscador, sin abrir la fuente primaria). — ver los resultados de [influee ES](https://influee.co/es/blog/how-much-do-facebook-ads-cost) (pendiente de confirmar)
- Referencia general para España (OPINIÓN de un blog, sin metodología): CPC de 0,50–3 € y CPM de 2–5 €. — [winninghunter](https://winninghunter.com/es/blog/how-much-do-facebook-ads-cost)

### Inferences
- El CPM interno de 27–58 € del 27–28 nov 2026 es varias veces la mediana de Superads para España (~6–8 €). Parte se explica por el pico de Black Friday (+50–84 % según Growzz y Lebesgue), pero el salto es mayor. Probables causas añadidas: público de 35–65 años solo en móvil, presupuesto pequeño en aprendizaje, ubicaciones limitadas y la subida general del CPM de Meta. Es una inferencia, no algo medido.
- Si el patrón de 2025 se repite, el CPM debería bajar con fuerza a partir del 2–3 de diciembre, pero seguir algo alto hasta Navidad. En el Q5 (del 26-dic a mediados de enero) sería más barato, aunque la demanda de regalos ya habrá pasado.
- En las marcas con historial, el coste por compra baja en Black Friday aunque suba el CPM (Lebesgue), porque convierten más. Para una tienda sin confianza ni historial, ese efecto no tiene por qué darse.

### Gaps
- No encontré una serie de CPM ni de CPC de Meta específica de España para diciembre de 2025 ni enero de 2026 (Superads España no da esos meses).
- No encontré datos de Bïrch/Revealbot, Varos, Madgicx ni AdAmigo sobre estacionalidad en España en el tiempo disponible.
- Los datos de 2026 (Black Friday del 27-nov-2026) todavía no están publicados por terceros.
