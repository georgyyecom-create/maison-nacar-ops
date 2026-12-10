# Pedidos contra reembolso (COD) · flujo vigente (3-dic-2026)

## Recorrido de un pedido
1. **Formulario propio en la ficha** (tema v4.2, snippet `zn-cod`): botón «Pedir y pagar al recibirlo» → hoja con pack, nombre, teléfono, dirección, CP (solo península y Baleares), población, provincia, correo opcional y notas. Envía por `fetch` (JSON, text/plain) al Apps Script del dueño (URL en el ajuste de sección `cod_endpoint`; sin URL abre WhatsApp). Manda también event_id, fbc, fbp, navegador y URL.
2. **Google Apps Script v2** (`marca/zentia/PEDIDOS_GOOGLE_SHEETS_V2.md`): escribe la fila en la hoja, manda un correo al dueño y avisa al webhook de Make. La provincia va como `provinceCode` (tabla PROVINCIAS).
3. **Make**, escenario «Flujo Contrarembolso» (8959891, equipo 3857611, eu1, ACTIVO e instantáneo): webhook 4228023 (`https://hook.eu1.make.com/5syp9kqreckoldptel8t4au18fff6lkl`) → `shopify:makeAnApiCall` draftOrderCreate (conexión 13623219; si falla, se ignora). **Ya no manda nada a Meta** (se quitó el 3-dic porque duplicaba la compra).
4. **El dueño confirma por WhatsApp** con el botón de la hoja (columna N).
5. **Completar el borrador en el panel de Shopify con «Marcar como pendiente»**. Nunca `draftOrderComplete` por API sin pasarela: deja el pedido «Pagado» y Dropi lo importa como pago anticipado.
6. **Dropi** (vía Dropify) recibe el pedido: comprobar que la forma de pago es **Contrareembolso** y confirmarlo. Dropi cobra del monedero la logística al confirmar (~6,74 € = MRW 5,74 € + 1 € de contra reembolso).
7. Seguimiento: el dueño pega el número de MRW en la columna U; botones de WhatsApp «Enviado» (V) y «En reparto» (W).

## Hoja «Pedidos Zentia»
- Id 15G99CVDEhp1FQGrbHd1dPsACR-JIcZnDxgjeC57zW8U, pestaña «Pedidos». Locale es_ES: fórmulas con «;».
- Columnas: N = «Confirmar por WhatsApp» (mensaje con importe, dirección y PDF de la guía), O Make, P ID evento, Q fbc, R fbp, S navegador, T URL, U «Seguimiento MRW» (a mano), V «Enviado» y W «En reparto» (ARRAYFORMULA en V1/W1: no tocar V/W a mano).
- Precio en fórmulas: `SUBSTITUTE(TEXT(C;"0.00");".";",")` (con `TEXT(C;"0,00")` salía «055 €»).
- Filas 2 y 3 son pruebas del dueño; fila 4, María (primer pedido real).
- No compartir la hoja «con cualquiera con el enlace» (datos personales, RGPD).

## Meta y medición
- La **Compra** la manda SOLO Shopify (integración Facebook & Instagram, datos «Optimizado») al completar un pedido confirmado. Llega aunque el cliente rechace las cookies si viene de un anuncio.
- No hay píxel personalizado del formulario (nunca se creó). Si se crea, el envío debe ser **Lead**, no Purchase (`marca/zentia/PIXEL_LEAD_COD.md`).
- Compras = pedidos confirmados, no entregados: habrá rechazos (~20–30 %).
- Dropi no tiene API ni aviso de «en reparto»; Dropify sincroniza el seguimiento con Shopify al despachar.

## Pedidos hasta hoy
- #1004 María (Almendralejo), 3-dic, 1 masajeador 54,85 €, anuncio N3 «6 vs 2» (app de Facebook). Dropi 3755880, Contrareembolso, confirmado. Meta lo contó dos veces (CAPI de Make + Shopify): no se puede borrar.
- #1003 (24-nov, cojín, prueba de Releasit): cancelar en Dropi si sigue abierto.

## Pago con tarjeta
- Checkout normal de Shopify. `inventoryPolicy: CONTINUE` en el masajeador (58590728520020) y la almohadilla (58592150585684) porque Dropi PRO no gestiona inventario: vigilar el stock en Dropi.

- Panel de ventas (9-dic): el envío sale de la columna «Estado» (M) de la hoja, porque Shopify no se entera de los envíos de Dropi (#1004 sigue «sin preparar» en Shopify). Escribir ahí: Confirmado → Enviado → Entregado / Rechazado. Meta: el panel lee solo campañas y anuncios activos o en revisión.
- 10-dic: el Apps Script del formulario (no Make) escribía los pedidos por debajo de la fila 1000 por 996 filas vacías con formato. Se borraron las filas 5–1000: ahora los pedidos entran seguidos. Pedidos ocultos encontrados: 5-dic (pack, campaña Navidad, nunca gestionado) y 10-dic (pack, R1 Reyes), misma clienta. Revisar la hoja si vuelven a «desaparecer» pedidos.
- 10-dic: el Apps Script NO avisa a Make desde el 5-dic: «No tienes permiso para llamar a UrlFetchApp.fetch» (columna O). Falta autorizar el permiso de servicios externos y volver a implementar. Borrador #D2 (Mercedes, 64,90 €) creado a mano por API.

## Flujo arreglado (10-dic)
- Error confirmado en la columna O: «No tienes permiso para llamar a UrlFetchApp.fetch». Solo lo arregla el dueño autorizando el script (Extensiones → Apps Script → Ejecutar → Permitir).
- Make (8959891) está bien: crea el borrador. Dropify lo importa a Dropi como «Carrito abandonado» → se confirma en Dropi. No completar el borrador en Shopify (no deja «pago pendiente»).
