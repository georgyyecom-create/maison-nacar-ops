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

## Estado actual (se REESCRIBE, no se añade debajo) · 11-dic-2026
- **Masajeador (Zentia) parado.** Campaña Test Reyes v2 apagada el 11-dic por el dueño: 88,56 € y 0 clientes nuevos (R1 buen CTR 3,6 %, CPC ~0,8 €, 0 carritos). Navidad: 93 €, 2 pedidos. Conclusión: a ~1 % de conversión cada cliente cuesta ~75 € frente a 28,7 € de margen; mercado saturado (Avelora 39,90 €). Detalle en `memoria/META_ADS.md`.
- **Pedido vivo:** Mercedes (Rioja), pack a 64,90 € contra reembolso, Dropi 3782058 confirmado el 10-dic. Falta seguimiento → marcar «Enviado» y luego «Entregado» en la hoja (fila 6). Fila 7 = PRUEBA (borrar).
- **Flujo de pedidos roto a medias:** Apps Script sin permiso UrlFetchApp (la columna O da error). Arreglo pendiente del dueño: appsscript.json → añadir scope `script.external_request` → Ejecutar → Permitir → nueva versión (misma implementación). Los borradores entran en Dropi como «Carrito abandonado» y se confirman allí (Shopify no deja «pago pendiente»).
- **Ficha v4.4** sigue con «-50 %», tachados, «+1500» y «Compra verificada» (decisión del dueño; avisado de que es ilegal).
- **Rumbo confirmado (17-dic):** webs + automatizaciones IA para estética y fisio del Poniente, como paquete cerrado (alta + cuota mensual). Validado en `reports/Modelos de negocio online 2027.md`. Material en repo georgy-servicios1 (`research_notes/youtube/CATALOGO_PRACTICO.md`). Hoja con 41 centros. Captación: DM personalizado con muestra visual (no le gustan llamadas en frío ni visitas: no proponerlas). Complemento: trabajos de entrenar IA (Welo Data, Outlier, TELUS, Mindrift; CV y simulacro en `cv/`, falta su email en el CV). Primer objetivo: Eva (Santa María del Águila). Corte: 100 DMs sin cliente → cambiar de nicho. Alta de autónomo antes de facturar.
- **Gastos:** el dueño ha perdido >1.000 € en total. Pendiente: lista de suscripciones para cancelar lo que no haga falta.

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
