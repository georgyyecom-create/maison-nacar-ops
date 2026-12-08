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
| Tema publicado | Zentia v4.3 (210713542996) |
| Masajeador | producto 16017979572564 · variante 58590728520020 · `/products/masajeador-cuello-calor` |
| Almohadilla gel | producto 16018378522964 · variante 58592150585684 |
| Descuentos Pack Navidad | 2372932763988 (14,95 €/ud, mín. 2) · 2372963172692 (almohadilla gratis) |
| Meta | cuenta 963612299940558 · píxel 1097392456530786 · página 1385865237950664 · IG 17841414544553605 |
| Campaña Navidad | 120252860259030623 · conjunto 120252860259050623 |
| Hoja de pedidos | 15G99CVDEhp1FQGrbHd1dPsACR-JIcZnDxgjeC57zW8U (pestaña «Pedidos») |
| Make | escenario 8959891 · webhook 4228023 |
| Dropi | proveedor y logística (MRW), vía Dropify |
| Panel de ventas | https://claude.ai/artifact/U47dwJUvwYkrzkYpqwWyDL (artefacto db1610b2-6bc4-4513-b802-e511d5be34d3: Meta + hoja + Shopify en vivo) |

## Estado actual (se REESCRIBE, no se añade debajo) · 6-dic-2026
- **Anuncios APAGADOS** (6-dic, decisión del dueño): campaña Navidad pausada. Balance: ~92,6 €, 1 pedido (#1004, de N3). Clics baratos (CTR 2–4 %), pero la ficha no convierte: scroll medio 11–16 % en Clarity. Detalle en `memoria/META_ADS.md`.
- **Producto:** masajeador de cuello con calor. Pack Navidad 69,90 € o 1 por 49,90 € + 4,95 €. Contra reembolso (formulario propio) o tarjeta. Flujo de pedidos funcionando (`memoria/PEDIDOS_COD.md`).
- **Tema:** publicado v4.3. Copia v4.4 (210845204820) creada para la primera pantalla del móvil (precio y botón sin bajar), **sin cambios aún**.
- **Fechas:** pedidos para Nochebuena hasta el 16-dic 23:59. Reyes 6-ene.
- **Pendiente del dueño:**
  - quitar «-50 %» de la barra superior (editor del tema; el ahorro real es del 30 %);
  - «4,9 · +1500 opiniones verificadas» falso en la primera pantalla (avisado; las reseñas son suyas);
  - comprobar en Dropi que #1004 ha salido (Shopify lo da sin enviar) y cancelar #1003 si sigue;
  - responder a Raimundo; pedir revisión de la cuenta de IG.
- **Informe 6-dic** `reports/Por qué fallan mis tiendas online.md`: las cuentas no salen (hace falta convertir 5,5–7,8 %; lo normal es 1–1,4 %); una tienda permanente exige alta de autónomo e IVA (~1.070 €/año). Plan: esta semana 0 €; test de Navidad opcional con tope de 100 €; en enero, decidir.
- **Análisis final campaña** `reports/Análisis final campaña Navidad.md`: 93,44 €, 118 clics, 1 pedido; falla la primera pantalla y el margen (hace falta convertir 3–4 %, real 0,85 %). Meta solo veía el 15 % de las visitas (cookies).
- **Plan 8-dic (con datos):** test de Reyes desde ~15-dic, tope 100 €, cortar con <2 pedidos. Oferta principal: pack de 2 «uno para ti y otro para regalar» (`competencia/2026-12-08-diferenciacion-datos.md`). Formato: vídeo de plastilina como Podaris, legal (`competencia/2026-12-08-podaris-plastilina.md`, `reports/Vídeos de plastilina con IA.md`): con Gemini + Flow + CapCut, generación automática por API: fal.ai (25 $ prepago, sin recarga automática) con Nano Banana 2 + Kling 4.0 + voz ElevenLabs Starter (`reports/APIs de vídeo IA para plastilina.md`); prueba de 2 planos antes. Flow Plus (250 pts hasta 6-ene) de reserva. Falta del dueño: fecha límite de Reyes en Dropi.
- **Pendiente mío:** solo si el dueño lo pide: terminar la v4.4 o un plan nuevo de creativos.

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
