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
- Prompts de imagen **de uno en uno**.
- Instrucciones para otros chats o agentes: que se ejecuten **sin hacer preguntas**.
- Antes de tareas grandes, buscar skills actualizadas (`find-skills`).
- **Las reseñas de la ficha las gestiona él: no tocarlas** (sí avisar si son falsas).

## Reglas fijas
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

## Estado actual (se REESCRIBE, no se añade debajo) · 3-dic-2026
- **Producto activo:** masajeador de cuello con calor. Pack Navidad 69,90 € (2 + almohadilla + guía + envío gratis) o 1 por 49,90 € + 4,95 €. Pago contra reembolso (formulario propio) o tarjeta.
- **Campaña de Navidad** activa desde el 3-dic, 30 €/día, anuncios N1, N2 y N3. Día 1 (cerrado): 30,19 €, 56 clics, CTR 4,2 %, CPC 0,54 €, 1 pedido real (#1004, de N3; Meta cuenta 2). N2 se llevó el 86 % del gasto sin pedidos; N1 casi no se entregó (2 €). **4-dic: N2 pausado** (38,82 € sin pedidos, más de 2 veces el coste por pedido de equilibrio, y con el «-50 %» engañoso). Siguen N1 y N3. Próxima revisión: **5-dic por la noche** (reglas en `memoria/META_ADS.md`).
- **Flujo de pedidos** funcionando: formulario → hoja → Make (borrador en Shopify) → WhatsApp → «Marcar como pendiente» → Dropi Contrareembolso (`memoria/PEDIDOS_COD.md`). Apps Script v2 pegado (confirmado 3-dic).
- **Compras en Meta**: solo las manda Shopify al completar un pedido. Make ya no manda nada.
- **Fecha clave:** pedidos para Nochebuena hasta el 16-dic 23:59. Reyes 6-ene.
- **Pendiente del dueño:**
  - responder a Raimundo (el «-50 %» se fue con N2 pausado; no reutilizar ese titular);
  - portada nueva con su medalla en Gemini;
  - pasarme los creativos de recambio nuevos para revisarlos; posts de `marca/zentia/SOCIAL_NAVIDAD.md`;
  - decidir si Clarity pasa a «Optimizado»;
  - pedir revisión de la cuenta de IG (enlaces restringidos hasta el 19-dic);
  - cancelar en Dropi el pedido de prueba #1003 si sigue abierto.
- **Pendiente mío:** revisar la campaña el 5-dic (con Clarity); buscar los errores de JavaScript de la ficha (26 % de sesiones de Meta).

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
