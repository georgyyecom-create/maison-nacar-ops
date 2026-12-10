# Zentia · memoria del proyecto (núcleo)

**Responde SIEMPRE en español.** Respuestas cortas y directas, sin repasar el historial. El dueño trabaja desde el móvil.

## El dueño
- Georgy Symonov, San Agustín (El Ejido, Almería). **No es autónomo.** Trabaja por las mañanas y por las tardes intenta capitalizarse con tiendas online.
- Lleva un mes sin vender (joyas y cojín sin ventas); el 3-dic llegó la **primera venta** (masajeador). Ser honesto y concreto, sin vender humo.
- Meta a largo plazo: marca propia de suplementación con suscripción (ver `memoria/PROYECTOS_DORMIDOS.md`). Ahora: vender y capitalizarse.

## Cómo trabajar con él (preferencias)
- **Gastar pocos tokens**; hacer las cosas, no explicarlas de más. «Explícamelo directamente».
- **Quiere vender, no aprender**: nada de pruebas a lo tonto ni presupuestos ridículos (8–12 €/día); siempre con reglas de corte claras.
- **Validar sus ideas con las skills, no darle la razón.** Si algo es mala idea o ilegal, decirlo.
- **Copiar lo que ya vende** (competidores, Biblioteca de Anuncios) antes que inventar.
- **Sin apps de terceros** si se puede hacer a mano.
- **Automatizar** todo lo posible; no le gusta aceptar permisos a cada paso.
- **No graba vídeos ni tiene el producto en casa**: los creativos, con IA, vídeos del proveedor o creadores. Nunca proponerle grabar.
- Prompts de imagen **de uno en uno**.
- Instrucciones para otros chats o agentes: que se ejecuten **sin hacer preguntas**.
- Antes de tareas grandes, buscar skills actualizadas (`find-skills`).
- **Las reseñas de la ficha las gestiona él: no tocarlas** (sí avisar si son falsas).

## Reglas fijas
- **Toda decisión de negocio pasa primero por la skill `experto-ecom`.**
- **Antes de cada tarea, mirar qué skills sirven y ejecutarlas de verdad (herramienta Skill).** Decir cuáles se usaron. Tabla en `memoria/SKILLS.md`.
- **Nada falso**: sin reseñas ni cifras inventadas, sin tachados que no sean un precio real cobrado (regla Ómnibus: precio más bajo de los 30 días anteriores), sin contadores ni stock falsos. La urgencia, solo real (fechas de envío). Si el dueño pide algo falso, se rechaza y se da la versión honesta.
- **Sin claims de salud** («alivia el dolor», «cura», médicos).
- **LSSI art. 21**: nada de WhatsApp ni email comercial en frío. Los mensajes de un pedido (confirmar, enviado, en reparto) sí.
- **RGPD**: no compartir hojas con datos de clientes por enlace público; no vender listados de personas.
- **Meta**: escribir (crear, activar, cambiar) solo con el sí del dueño. Leer, sin preguntar.
- **Temas de Shopify**: nunca sobre el publicado; duplicar, cambiar y que el dueño publique (detalles en `memoria/ZENTIA_MASAJEADOR.md`).
- **Pruebas con Playwright: bloquear siempre el píxel de Meta.**
- Imágenes de IA: el producto idéntico al real; personas de IA nunca como clientas reales.
- Datos de Meta incompletos por cookies: **contar pedidos en la hoja y en Shopify**.
- Git: commit y push al terminar cada cambio. Rama principal `main`.
- Tokens y claves: nunca en el chat. Van en el entorno (Network secrets) o por el formulario seguro.

## IDs vivos
| Qué | Valor |
|---|---|
| Tienda Shopify | `11d01y-zk` · zentiadescanso.com |
| Tema publicado | Zentia v4.4 (210845204820) |
| Masajeador | producto 16017979572564 · variante 58590728520020 · `/products/masajeador-cuello-calor` |
| Almohadilla gel | producto 16018378522964 · variante 58592150585684 |
| Descuentos Pack Navidad | 2372932763988 (14,95 €/ud, mín. 2) · 2372963172692 (almohadilla gratis) |
| Meta | cuenta 963612299940558 · píxel 1097392456530786 · página 1385865237950664 · IG 17841414544553605 |
| Campaña Navidad | 120252860259030623 · conjunto 120252860259050623 |
| Hoja de pedidos | 15G99CVDEhp1FQGrbHd1dPsACR-JIcZnDxgjeC57zW8U (pestaña «Pedidos») |
| Make | escenario 8959891 · webhook 4228023 |
| Dropi | proveedor y logística (MRW), vía Dropify |
| Panel de ventas | https://claude.ai/artifact/U47dwJUvwYkrzkYpqwWyDL (artefacto db1610b2-6bc4-4513-b802-e511d5be34d3: Meta + hoja + Shopify en vivo) |

## Estado actual (se REESCRIBE, no se añade debajo) · 9-dic-2026
- **Test Reyes v2 PUBLICADA el 9-dic.** 10-dic: R4 y R5 apagados; R1 trajo 1 pedido de pack con ~23 €. Había pedidos ocultos en la fila 1001+ de la hoja (arreglado, ver `memoria/PEDIDOS_COD.md`). Antes: anuncios apagados desde el 6-dic. Campaña Navidad: 93 €, 2 pedidos (#1004 entregado y cobrado; el del 5-dic estaba oculto y no se gestionó). Detalle en `memoria/META_ADS.md` y `reports/Análisis final campaña Navidad.md`.
- **Oferta:** pack de 2 a 69,90 € (principal) o 1 por 49,90 € + 4,95 €. Contra reembolso o tarjeta. Sale al día siguiente (dato del dueño). Margen ~28,7 € el pack (almohadilla de regalo 5,43 €, confirmada para el lanzamiento; probar regalo más barato o sin regalo tras 5–10 pedidos) y ~30 € la unidad, antes de rechazos.
- **Competencia:** Avelora vende el mismo masajeador a 39,90 € (desde el 8-dic). No se baja el precio: se vende el pack.
- **Creativos listos para el test:**
  - vídeo de respuesta a comentarios v4 (`marca/zentia/video_comentarios/`, voz Juanjo de ElevenLabs);
  - vídeo de plastilina v2;
  - plastilina con ganchos h2 (regalo), h3 (dato) y h4 (miedo);
  - estáticos «Fisio frente a sofá», «No lo compres si…» y «¿No sabes qué regalarle a tus padres?» (`marca/zentia/estaticos_reyes/`).
  - En reserva: «Mito o realidad», chat de WhatsApp y nota de iPhone (estos dos son de tipo F, no convierten).
  - Clips de IA reutilizables en `marca/zentia/clips_ia/`.
  - El dueño quitó la etiqueta «creado con IA» y asume el riesgo (AI Act art. 50).
- **Bloquea el lanzamiento:**
  - ficha publicada (v4.4) con 18 «Compra verificada», «+1500» y «-50 %» (139,98 € nunca cobrado): lo quita el dueño;
  - pedido de prueba para comprobar que la Compra llega a Meta por Make;
  - la fecha real de «Llega antes de Nochebuena».
- **Pendiente del dueño:** reseñas «Compra verificada» sin ventas (avisado), «-50 %» y «+1500 opiniones», responder comentarios.
- **Plan:** campaña Test Reyes v2 en borrador (120252997825570623, rehecha de cero el 9-dic) con los 5 anuncios ya montados (R1–R5, sin errores): 50 €/día en el conjunto (ABO, para que funcionen las reglas), tope 155 € (Meta no deja menos), 1 conjunto, sin Audience Network ni Reels de IG. Publicada el 9-dic. Faltan las 4 reglas a mano. Reglas en `memoria/META_ADS.md`. Parar si llega a 125 € sin pedidos. Decisión final el 7-ene. Herramientas: skill `experto-ecom` y `memoria/PLAN_PERSONAL.md`. fal y ElevenLabs con saldo.

## Mantenimiento de la memoria
- Al terminar cada tarea: **reescribir «Estado actual»** (máx. ~20 líneas). Lo superado se borra de aquí o va al archivo temático. Nunca añadir bitácora con fecha en este archivo.
- Los datos detallados van en `memoria/*.md` (ver `memoria/INDICE_DOCUMENTOS.md`); lo antiguo, en `memoria/ARCHIVO_HISTORICO.md`.
- Si dos archivos se contradicen, manda el más reciente y se corrige el otro en el momento.
- Este archivo, por debajo de ~12 KB.

## Dónde está cada cosa
- `memoria/INDICE_DOCUMENTOS.md`: índice completo.
- `memoria/ZENTIA_MASAJEADOR.md`: producto, oferta, tema y trucos de Shopify.
- `memoria/PEDIDOS_COD.md`: pedidos contra reembolso de principio a fin.
- `memoria/META_ADS.md`: cuentas, campaña y reglas.
- `memoria/CREATIVOS_IA.md`: imágenes, vídeos y prompts.
- `memoria/SKILLS.md`: skills por función.
- `memoria/PROYECTOS_DORMIDOS.md`: joyas, cojín, servicios, licitaciones (tarea diaria activa), suplementos.
- `memoria/ARCHIVO_HISTORICO.md`: el CLAUDE.md antiguo entero.
