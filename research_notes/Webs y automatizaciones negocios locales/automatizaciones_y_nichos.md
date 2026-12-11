# Webs y automatizaciones para negocios locales en España (2026): qué se vende y qué nichos pagan

Nota general: casi todas las cifras de ROI vienen de proveedores (Treatwell, Klinikare, CloudTalk, Vendasta…) o de blogs que venden el servicio. Datos independientes y de España: pocos. Se marca cada caso.

## 1. ¿Qué automatizaciones se venden y cuáles tienen ROI medible?

### Takeaway
Lo que más se vende y mejor se mide es **recordatorio y confirmación de cita por WhatsApp** (en clínicas, contra el no-show) y la **respuesta rápida a leads o llamadas perdidas**. La recepcionista de IA por voz existe, pero ya se vende como SaaS a 50–200 €/mes. No hay ningún dato español independiente que dé un % de reducción de ausencias por WhatsApp.

### Cited Findings
- **No-show en clínicas privadas de España:** se pierde entre el 12 y el 19 % de las citas, a 50–150 € la consulta, con un coste de 2.500–7.500 €/mes por clínica. Las pérdidas del sector superarían los 300 M€/año, según la extrapolación de Klinikare (proveedor). El artículo menciona «Elsevier y otros medios» sin dar el estudio concreto — [El Independiente, sep-2025](https://www.elindependiente.com/sociedad/2025/09/29/las-ausencias-a-citas-medicas-cuestan-hasta-7-500-euros-al-mes-a-las-clinicas-privadas/)
- En el mismo artículo, a los asistentes de IA (recordatorios por WhatsApp, llamada y SMS, y relleno de huecos con lista de espera) se les atribuye **hasta un 50 % menos de ausencias en menos de 6 meses**. No cita ningún estudio: es una afirmación de proveedor — [El Independiente](https://www.elindependiente.com/sociedad/2025/09/29/las-ausencias-a-citas-medicas-cuestan-hasta-7-500-euros-al-mes-a-las-clinicas-privadas/)
- Dato con estudio, pero de Chile: la inasistencia bajó del 20,3 % al 12,5 % con una llamada, y WhatsApp + SMS restaron 5,4 puntos más (Universidad de Chile, citado por un blog comercial) — [AgendaPro](https://agendapro.com/blog/recordatorios-para-citas-medicas/)
- En consultas externas, el absentismo suele estar entre el 10 y el 40 % (dato académico antiguo) — [Universidad de Granada](https://digibug.ugr.es/bitstream/handle/10481/33323/GonzalezCabrera_Smarthphones.pdf?sequence=1)
- **Caso real en España, HealthMate** (asistente de WhatsApp para clínicas): unos 100 centros en menos de 2 años (psicología, fisio, medicina general, podología), más de 800.000 mensajes, unos 30.000 pacientes y 8 empleados. No publica precio ni % de reducción; solo dice que el no-show puede ocupar «hasta el 20 % de la agenda» — [Merca2, ago-2026](https://www.merca2.es/2026/08/02/healthmate-ia-para-clinicas-2428788/)
- Treatwell afirma que la reserva online reduce el riesgo de no-show un 97 %. Es una afirmación de marketing sin fuente — [Treatwell blog](https://www.treatwell.es/partners/recursos/blog/reserva-online-5-razones-para-tenerla-en-tu-salon-de-belleza/)
- **Recepcionista de IA por voz:** la mayoría de las pequeñas empresas paga unos 50–200 €/mes en 2026 (dato de proveedor). En una comparativa, CloudTalk va desde 95 $/mes, frente a una recepcionista humana — [CloudTalk](https://www.cloudtalk.io/es/blog/cuanto-cuesta-el-servicio-de-respuesta-con-ia/); [Que.es](https://www.que.es/2026/06/30/10-mejores-recepcionistas-virtuales-con-ia-para-empresas-2026-probadas-clasificadas/)
- La pila técnica habitual en España es la API de WhatsApp Business, Twilio o Vapi para la voz y n8n para orquestar. Según la misma fuente, los bloques con más retorno son la atención, las reservas y el seguimiento de pedidos — [Javadex](https://www.javadex.es/blog/agente-ia-whatsapp-business-empresa-precio-2026)
- **Llamada perdida → SMS o WhatsApp automático (*missed-call text-back*):** es la oferta de entrada más típica de las «agencias de IA» anglosajonas. Se cobra a 300–500 $/mes con herramientas de menos de 50 $/mes. Las cifras de llamadas no atendidas (62 %, o del 20 al 40 % en horas punta) son anecdóticas — [DEV/Vendasta y otros, resumen](https://dev.to/talon8575/the-4-ai-automations-that-local-businesses-will-pay-500month-for-3j09); [Vendasta](https://www.vendasta.com/blog/how-to-sell-ai-to-local-businesses/)
- **Reseñas:** el 97 % de los consumidores lee reseñas de negocios locales y el 41 % siempre (BrightLocal 2026, dato internacional, no de España). Responder a todas las reseñas hace que el 80 % esté más dispuesto a comprar — [Que.es, estadísticas de reseñas 2026](https://www.que.es/2026/06/17/estadisticas-resenas-online-2026-negocios/)
- El 64 % de las pymes españolas tiene ficha de Google Business Profile (BeeDIGITAL), y «una de cada dos no controla su información en Google» — [Law&Trends](https://www.lawandtrends.com/noticias/derecho-de-las-tics/una-de-cada-dos-pymes-espanolas-no-controla-su-informacion-en-google-1.html)
- Google ha borrado en silencio miles de reseñas de negocios locales. Pedir reseñas de forma agresiva o falsa conlleva riesgo — [Marketing4ecommerce](https://marketing4ecommerce.net/purga-resenas-negocios-locales-google/)

### Inferences
- El servicio más fácil de justificar con cuentas es «recordatorio + confirmación + relleno de huecos» para clínicas: con 12–19 % de no-show y 50–150 € por consulta, recuperar 5–10 citas al mes ya paga una cuota de 100–200 €.
- *Missed-call text-back* es una oferta de EE. UU. En España, la gente escribe por WhatsApp más que llama, así que lo equivalente sería «responder al WhatsApp o al formulario en menos de 5 minutos y agendar».
- La petición automática de reseñas tras la visita se vende bien como complemento. Se debe pedir a todos los clientes, sin filtrar antes a los satisfechos (*review gating*), por las normas de Google y la vigilancia de las reseñas falsas.

### Gaps
- No encontré ningún estudio español independiente con el % de reducción de no-show por WhatsApp. El TFG de ICADE, [Comillas](https://repositorio.comillas.edu/jspui/bitstream/11531/105515/1/TFG-Cuervo-Arango%20Sala%2c%20Sergio.pdf), podría tenerlo, pero no lo leí.
- No hay datos de ROI en España para la recepcionista de IA por voz, el seguimiento de presupuestos ni la reactivación de pacientes.

## 2. ¿Qué nichos pagan más y tienen más dolor? (atención a Almería / El Ejido)

### Takeaway
Pagan más los de ticket alto con cita: dental (implantes, ortodoncia), medicina estética y fisio o podología. El sector dental crece casi al doble que el PIB. En El Ejido hay clínicas pequeñas (2 empleados) junto a cadenas (Asisa Dental, Dentix). El agro de Almería sí se digitaliza, pero con software de gestión grande (Hispatec, NORA) y proyectos de COEXPHAL, no con chatbots de freelancer.

### Cited Findings
- **Dental:** según un informe de Expodental 2026, el sector creció casi al doble del PIB, con más peso de implantología, ortodoncia y estética dental — [El Español, mar-2026](https://www.elespanol.com/invertia/observatorios/sanidad/20260311/gasto-espanoles-tratamientos-dentales-supera-cifras-record-millones-euros/1003744165900_0.html)
- Asisa Dental abrió en el bulevar de El Ejido una clínica con 3 gabinetes, la segunda de la provincia — [Redacción Médica](https://www.redaccionmedica.com/secciones/privada/asisa-dental-amplia-su-red-andaluza-con-la-apertura-de-2-nuevas-clinicas-2554). Dentix también tiene sede en El Ejido — [Páginas Amarillas](https://www.paginasamarillas.es/f/el-ejido/dentix-el-ejido_196998272_000000242.html)
- Hay unos 55 centros o clínicas listados en El Ejido, y una clínica dental local declara 2 empleados (2025) — [Páginas Amarillas](https://www.paginasamarillas.es/a/clinicas/almeria/el-ejido/); [eInforma](https://www.einforma.com/informacion-empresa/clinica-dental-martinez-caba-slp)
- **Estética:** solo el 3,7 % de los adultos en España ha usado medicina estética (Stanpa/Key-Stone, muestra de 480 centros) — [Interempresas](https://www.interempresas.net/Peluqueria/621621-Como-sera-la-estetica-profesional-el-2026.html). La perfumería y la estética facturaron 11.800 M€ en 2025 (DBK, mercado agregado) — [Emprendedores](https://emprendedores.es/franquicias/franquicias-actualidad/franquicias-de-perfumeria-y-estetica-oportunidades-en-un-mercado-que-factura-11-800-millones-de-euros/)
- **Agro de Almería:** COEXPHAL lanzó una comunidad IT en septiembre de 2025 que abarca sensores, trazabilidad, análisis predictivo y gestión de almacenes de manipulado — [Infoagro](https://www.infoagro.com/noticias/2025/digitalizacion_en_el_campo__nace_la_comunidad_it_de_coexphal.asp). Además, el proyecto InverConec (COEXPHAL + Proexport) conecta la app del invernadero con la trazabilidad del almacén — [EU CAP Network](https://eu-cap-network.ec.europa.eu/projects/go-inverconec-connected-greenhouse-culture-final-consumer_fr). Hispatec y NORA cubren pesaje, entradas y cooperativas — [Interempresas](https://www.interempresas.net/Grandes-cultivos/659124-NORA-y-Scout-llevan-la-IA-generativa-al-corazon-de-la-gestion-agroalimentaria.html). En el foro HortiDATA de Níjar (octubre de 2025) se habló de 5G, visión artificial y formación — [Que.es](https://www.que.es/2025/10/17/hortidata-muestra-el-avance-de-la-digitalizacion-horticola-en-nijar/)
- El Gobierno afirma que más de la mitad de la industria agroalimentaria usa IA (declaración política, jul-2026) — [La Moncloa](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/transformacion-digital-y-funcion-publica/paginas/2026/010726-lopez-industria-agrolimentaria-ia.aspx)
- **Microempresas en general (INE, primer trimestre de 2026, menos de 10 empleados):** el 36,2 % tiene web, el 32,1 % usa redes sociales y el 21,4 % usa IA (13,4 % en 2025), frente al 33,6 % de las de 10 o más empleados. El 11,8 % vende online — [INE ETICCE 2025-2026](https://www.ine.es/dyngs/Prensa/es/ETICCE20251T2026.htm); [España Digital (2025)](https://espanadigital.gob.es/actualidad/el-uso-de-inteligencia-artificial-y-cloud-computing-aumenta-entre-las-empresas-espanolas)

### Inferences
- Dos de cada tres microempresas no tienen web (INE). El hueco de «web + ficha de Google + WhatsApp» sigue siendo enorme en pueblos como El Ejido, aunque son negocios con poco presupuesto.
- Los mejores candidatos locales son las clínicas dentales independientes pequeñas (las cadenas tienen su propio sistema), la estética, la fisio o podología y las veterinarias. Tienen ticket alto, cita y muchos mensajes por WhatsApp.
- Los almacenes y cooperativas del agro compran ERP o trazabilidad a proveedores grandes y por concurso. No son un cliente natural para un freelancer de automatizaciones. Las tiendas de suministros o fitosanitarios y los talleres son posibles clientes de web + WhatsApp, pero de ticket bajo.

### Gaps
- No hay datos de no-show ni de ticket por nicho en España (fisio, veterinaria, talleres, gimnasios, peluquerías). Tampoco de Almería en concreto: ni número de clínicas estéticas, ni facturación, ni crecimiento.
- No encontré datos sobre cómo captan pacientes hoy las clínicas de El Ejido. Habría que mirar Google Maps, Doctoralia o la Biblioteca de Anuncios.
- La población inmigrante de El Ejido (multilingüe) podría ser un argumento para el chatbot, pero no lo investigué.

## 3. Nichos saturados de software y huecos para un freelancer

### Takeaway
Dental, clínicas y belleza ya tienen software de agenda con recordatorios (Gesden, Clinic Cloud, Doctoralia, Booksy, Treatwell, Flowww). El hueco no está en vender otra agenda. Está en **configurar e integrar lo que ya tienen**: WhatsApp oficial, flujos de presupuesto no aceptado, reactivación y reseñas. Además, startups españolas como HealthMate y Klinikare ya venden asistentes de WhatsApp a clínicas.

### Cited Findings
- **Gesden ONE (Infomed)** cuesta desde 75 €/mes. Con el pack premium y el mínimo de WhatsApp, una clínica pequeña rondaría los 130 €/mes. La fuente es un blog de la competencia (Pabau) — [Pabau](https://pabau.com/es/blog/precios-de-infomed/)
- **Clinic Cloud** va desde 29–49 €/mes + IVA, según la fuente (contradicción entre [Pabau](https://pabau.com/es/blog/clinic-cloud-precio/) y [Clientify](https://clientify.com/blog/crm/mejores-crm-clinicas-esteticas))
- **Booksy** cuesta unos 34,99 €/mes. **Treatwell** cobra cuota más comisión: una fuente habla del 25 % y Treatwell indica el 56 % en las reservas repetidas (contradicción). Treatwell tendría más de 5 M de usuarios en España — [La Voz de Ibiza](https://lavozdeibiza.com/negocios/3-softwares-de-gestion-de-citas-online-para-negocios-de-belleza-ranking-2026/); [Treatwell](https://www.treatwell.es/empresa/inscripcion/)
- Treatwell trabaja con más de 150.000 salones en Europa y Booksy con más de 200.000 profesionales en todo el mundo — [Treatwell](https://www.treatwell.es/partners/pride-campaign/)
- Kommo, Wati y Clientify venden CRM de WhatsApp para clínicas con plantillas y recordatorios ya hechos — [Kommo](https://www.kommo.com/es/industrias/salud/); [Clientify](https://clientify.com/crm/salud-belleza-y-bienestar)
- Doctoralia dice que «no envía pacientes directamente» (respuesta a una reclamación en la OCU) — [OCU](https://www.ocu.org/reclamar/empresas/doctoralia/c171c484f900cca285). Según Doctoralia Health Trends 2025, muchas clínicas no analizan sus finanzas de forma periódica — [Doctoralia ebook](https://pro.doctoralia.es/hubfs/ES-LG-CONTENT/eBooks/FAC/ES%20LG%20FAC%20-%20Ebook%20-%20Gu%C3%ADa%20pr%C3%A1ctica_%20Haz%20que%20tu%20cl%C3%ADnica%20sea%20m%C3%A1s%20rentable.pdf)

### Inferences
- Vender a una clínica dental «recordatorios por WhatsApp» choca con lo que ya incluye su software. El argumento tiene que ser lo que no hace: seguir los presupuestos de implantes u ortodoncia no aceptados, reactivar a pacientes sin revisión en 12 meses, contestar a los WhatsApp e Instagram fuera de horario y pedir reseñas. Todo integrado con su agenda.
- Los clientes de cadenas (Dentix, Asisa, franquicias) quedan fuera: compran a nivel central.
- Los mensajes de recordatorio y seguimiento a pacientes con relación previa están permitidos. Las campañas comerciales en frío por WhatsApp chocan con la LSSI art. 21 y el RGPD (datos de salud). Es un riesgo que hay que explicar al cliente.

### Gaps
- No hay datos de qué % de clínicas de Almería usa Gesden, Clinic Cloud o Doctoralia.
- No encontré datos de Flowww (estética): ni informe ni casos con números.

## 4. Lo que compran de verdad los negocios españoles frente a lo que prometen los gurús

### Takeaway
La pyme española compra sobre todo **web (800–2.500 €) + mantenimiento (50–150 €/mes)**, y durante años lo pagó el Kit Digital. Lo de la «agencia de IA a 500 $/mes por cliente» es una narrativa de EE. UU. con mucha rotación de clientes y guerra de precios. La recepcionista de IA ya es un producto SaaS barato.

### Cited Findings
- **Precio de una web en España:** una landing cuesta 500–1.200 €, una web corporativa de 4 a 8 páginas 800–2.500 € y una de 8 a 15 páginas 2.000–5.000 €. El mantenimiento va de 50 a 300 €/mes — [Cronoshare](https://cronoshare.com/cuanto-cuesta/pagina-web). GoDaddy da 800–2.500 € y 50–150 €/mes de mantenimiento — [GoDaddy](https://www.godaddy.com/resources/es/crearweb/cuanto-cuesta-mantenimiento-pagina-web)
- **Kit Digital:** el plazo de justificación de los agentes digitalizadores se amplió hasta el 30-jun-2026 — [BOE-A-2025-18735](https://boe.es/boe/dias/2025/09/22/pdfs/BOE-A-2025-18735.pdf). Una posible vuelta podría llegar por remanentes o por una nueva convocatoria, pero no está confirmada — [Law&Trends](https://www.lawandtrends.com/noticias/tic/nueva-convocatoria-o-reasignacion-de-remanentes-la-diferencia-que-debe-conocer-una-pyme-1.html). Que el Kit Digital dé 6.000–12.000 € para IA (afirmación de Javadex) no está verificado con una fuente oficial — [Javadex](https://www.javadex.es/blog/automatizacion-ia-pymes-espanolas-guia-practica-2026)
- **Escepticismo:** en hilos de Reddit citados se dice que «las agencias de automatización con IA están cerrando» y que hay una guerra de precios. Para un negocio local, el servicio de IA supone una parte grande de su presupuesto y cuesta más cerrar la venta — [Lilys (resumen de vídeo)](https://lilys.ai/en/notes/sell-ai-agents-20260115/why-dont-sell-ai-local-business)
- **Rotación de clientes:** según Vendasta (200.000 clientes), el 62 % de los clientes a los que no se vende algo más en 3 meses se va en 2 años (dato de proveedor) — [Vendasta](https://www.vendasta.com/blog/how-to-sell-ai-services/)
- **Consejo repetido:** no vender «IA», sino resultados (citas recuperadas, dinero), y empezar a mano, midiendo antes de automatizar — [Vendasta](https://www.vendasta.com/blog/how-to-sell-ai-to-local-businesses/); [Carson Reed](https://carsonreed.substack.com/p/stop-selling-ai-automations-sell)
- Las microempresas que usan IA pasaron del 13,4 % (2025) al 21,4 % (2026): crece, pero es minoría — [INE](https://www.ine.es/dyngs/Prensa/es/ETICCE20251T2026.htm)

### Inferences
- Para un principiante en Almería, la oferta realista es web sencilla + ficha de Google + WhatsApp con recordatorios y reseñas, en un paquete de unos 800–1.500 € de alta + 50–150 €/mes. Cobrar 500 €/mes por «agentes de IA» es poco realista en un pueblo.
- La cuota mensual solo se mantiene si se enseña un número cada mes (citas recordadas o confirmadas, reseñas nuevas, leads contestados).
- Si el Kit Digital ha terminado, desaparece el «gratis para el cliente» que movió el mercado de webs de 2022 a 2025. Toca vender con dinero del propio negocio.

### Gaps
- No encontré hilos de Reddit en directo: los resúmenes vienen de terceros.
- No hay precios publicados de agencias españolas de automatización (solo SaaS y webs). No pude verificar el estado oficial del Kit Digital a diciembre de 2026.
