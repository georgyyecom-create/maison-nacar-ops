# Pedidos contra reembolso v2 → Google Sheets + Make (3-dic-2026)

Flujo: formulario de la ficha (tema v4.2) → este Apps Script → fila en «Pedidos» + correo + aviso a Make.
Make (escenario «Flujo Contrarembolso», webhook `https://hook.eu1.make.com/5syp9kqreckoldptel8t4au18fff6lkl`):
1. crea el **pedido en borrador** en Shopify (no pasa a Dropi hasta que tú lo completes);
2. manda la **Compra** a Meta por la API de Conversiones (mismo ID de evento que el píxel del navegador: Meta no la cuenta dos veces).

Columnas nuevas de la hoja: N WhatsApp (botón con el mensaje de confirmación), O Make (OK/error), P ID evento, Q fbc, R fbp, S Navegador, T URL.

## Cambiar el código (una vez)
1. Abre la hoja «Pedidos Zentia» → **Extensiones → Apps Script**.
2. Borra todo y pega el código de abajo → **Guardar**.
3. **Implementar → Gestionar implementaciones** → lápiz → Versión: **Nueva versión** → **Implementar**. (La URL no cambia: no hay que tocar el tema.)
4. Si pide permisos nuevos (conectar con servicios externos), acéptalos: es para avisar a Make.

## Código

```js
const HOJA = 'Pedidos';
const MAKE_URL = 'https://hook.eu1.make.com/5syp9kqreckoldptel8t4au18fff6lkl';
const CABECERA = ['Fecha', 'Pedido', 'Total', 'Nombre', 'Teléfono', 'Dirección', 'CP', 'Población', 'Provincia', 'Email', 'Notas', 'Origen', 'Estado',
  'WhatsApp', 'Make', 'ID evento', 'fbc', 'fbp', 'Navegador', 'URL'];
const VAR_MASAJEADOR = 'gid://shopify/ProductVariant/58590728520020';
const VAR_ALMOHADILLA = 'gid://shopify/ProductVariant/58592150585684';
const PROVINCIAS = { 'Álava': 'VI', 'Albacete': 'AB', 'Alicante': 'A', 'Almería': 'AL', 'Asturias': 'O', 'Ávila': 'AV', 'Badajoz': 'BA',
  'Baleares': 'PM', 'Barcelona': 'B', 'Burgos': 'BU', 'Cáceres': 'CC', 'Cádiz': 'CA', 'Cantabria': 'S', 'Castellón': 'CS',
  'Ciudad Real': 'CR', 'Córdoba': 'CO', 'A Coruña': 'C', 'Cuenca': 'CU', 'Girona': 'GI', 'Granada': 'GR', 'Guadalajara': 'GU',
  'Gipuzkoa': 'SS', 'Huelva': 'H', 'Huesca': 'HU', 'Jaén': 'J', 'León': 'LE', 'Lleida': 'L', 'Lugo': 'LU', 'Madrid': 'M',
  'Málaga': 'MA', 'Murcia': 'MU', 'Navarra': 'NA', 'Ourense': 'OR', 'Palencia': 'P', 'Pontevedra': 'PO', 'La Rioja': 'LO',
  'Salamanca': 'SA', 'Segovia': 'SG', 'Sevilla': 'SE', 'Soria': 'SO', 'Tarragona': 'T', 'Teruel': 'TE', 'Toledo': 'TO',
  'Valencia': 'V', 'Valladolid': 'VA', 'Bizkaia': 'BI', 'Zamora': 'ZA', 'Zaragoza': 'Z' };

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  let hoja, fila;
  let d = {};
  try {
    d = JSON.parse(e.postData.contents || '{}');
    if (!d.nombre || !d.telefono || !d.direccion) return salida({ ok: false });
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    hoja = ss.getSheetByName(HOJA);
    if (!hoja) {
      hoja = ss.insertSheet(HOJA);
      hoja.appendRow(CABECERA);
      hoja.setFrozenRows(1);
    }
    const limpio = (v, n) => {
      v = String(v || '').slice(0, n || 300);
      return /^[=+\-@]/.test(v) ? "'" + v : v; // evita fórmulas inyectadas
    };
    if (!d.event_id) d.event_id = 'cod-' + Date.now();
    if (!d.fbc) {
      const m = String(d.url || d.origen || '').match(/[?&]fbclid=([^&#]+)/);
      if (m) d.fbc = 'fb.1.' + Date.now() + '.' + m[1];
    }
    hoja.appendRow([
      new Date(), limpio(d.pedido), limpio(d.total), limpio(d.nombre),
      limpio(d.telefono), limpio(d.direccion), "'" + limpio(d.cp),
      limpio(d.poblacion), limpio(d.provincia), limpio(d.email), limpio(d.notas),
      limpio(d.origen, 1000), 'Nuevo',
      '', '', limpio(d.event_id), limpio(d.fbc, 500), limpio(d.fbp), limpio(d.ua, 400), limpio(d.url, 1000)
    ]);
    fila = hoja.getLastRow();
    if (fila > 2) hoja.getRange(fila - 1, 14).copyTo(hoja.getRange(fila, 14)); // botón de WhatsApp
    MailApp.sendEmail(
      Session.getEffectiveUser().getEmail(),
      'Pedido contra reembolso: ' + d.total + ' · ' + d.nombre,
      [
        'Pedido: ' + d.pedido,
        'Total a cobrar: ' + d.total,
        '',
        'Nombre: ' + d.nombre,
        'Teléfono: ' + d.telefono,
        'Dirección: ' + d.direccion,
        'CP y población: ' + d.cp + ' ' + d.poblacion + ' (' + d.provincia + ')',
        'Email: ' + (d.email || '-'),
        'Notas: ' + (d.notas || '-'),
        '',
        'Confirma por WhatsApp (botón en la hoja), revisa el borrador en Shopify → Pedidos → Borradores',
        'y créalo con «Pago pendiente» para que pase a Dropi.',
        'Hoja: ' + ss.getUrl()
      ].join('\n')
    );
  } catch (err) {
    return salida({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
  // Aviso a Make (fuera del bloqueo; si falla, el pedido ya está guardado)
  try {
    const r = UrlFetchApp.fetch(MAKE_URL, {
      method: 'post', contentType: 'application/json', muteHttpExceptions: true,
      payload: JSON.stringify(paraMake(d))
    });
    hoja.getRange(fila, 15).setValue(r.getResponseCode() < 300 ? 'OK' : 'Error ' + r.getResponseCode());
  } catch (err) {
    hoja.getRange(fila, 15).setValue('Error: ' + String(err).slice(0, 100));
  }
  return salida({ ok: true });
}

function paraMake(d) {
  const pack = Number(d.pack) === 1 ? 1 : 2;
  const valor = Number(d.valor) || (pack === 2 ? 69.90 : 54.85);
  let tel = String(d.telefono || '').replace(/\D/g, '');
  if (tel.length === 9) tel = '34' + tel;
  const partes = String(d.nombre || '').trim().split(/\s+/);
  const nombre = partes.shift() || '';
  const apellidos = partes.join(' ');
  const email = String(d.email || '').trim().toLowerCase();
  const lineas = [{ variantId: VAR_MASAJEADOR, quantity: pack }];
  if (pack === 2) lineas.push({ variantId: VAR_ALMOHADILLA, quantity: 1 });
  const input = {
    email: email || null,
    phone: tel ? '+' + tel : null,
    note: 'CONTRA REEMBOLSO · cobrar ' + d.total + '\n' + (d.pedido || '') + (d.notas ? '\nNotas: ' + d.notas : '') + '\nID: ' + d.event_id,
    tags: ['contra-reembolso', 'formulario-web'],
    lineItems: lineas,
    shippingAddress: {
      firstName: nombre, lastName: apellidos || '-', address1: d.direccion, zip: String(d.cp || ''),
      city: d.poblacion, provinceCode: PROVINCIAS[d.provincia] || null, countryCode: 'ES', phone: tel ? '+' + tel : null
    },
    shippingLine: { title: pack === 2 ? 'Envío gratis' : 'Envío', priceWithCurrency: { amount: pack === 2 ? '0.00' : '4.95', currencyCode: 'EUR' } }
  };
  if (pack === 2) input.appliedDiscount = { title: 'Pack Navidad', valueType: 'FIXED_AMOUNT', value: 42.80 }; // 2×49,90 + 12,90 − 42,80 = 69,90
  return {
    event_id: d.event_id,
    event_time: Math.floor(Date.now() / 1000),
    valor: valor,
    pack: pack,
    pedido: d.pedido,
    telefono: tel,
    email: email,
    nombre: nombre.toLowerCase(),
    apellidos: apellidos.toLowerCase(),
    cp: String(d.cp || ''),
    poblacion: String(d.poblacion || '').toLowerCase().normalize('NFD').replace(/[^a-z]/g, ''),
    fbc: d.fbc || '',
    fbp: d.fbp || '',
    ua: d.ua || '',
    url: d.url || 'https://zentiadescanso.com/products/masajeador-cuello-calor',
    shopify_vars: JSON.stringify({ input: input })
  };
}

function salida(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
```

## Día a día
1. Llega el correo y la fila. Toca **«Confirmar por WhatsApp»** en la hoja: abre el chat con el mensaje escrito.
2. Si confirma: en **Dropi** el pedido entra como «Carrito abandonado» (Dropify importa el borrador) → abrirlo → **Confirmar**. El borrador de Shopify se deja como está (la tienda no permite «pago pendiente»; no pulsar «Cobrar pago»). Probado el 10-dic con el pedido de Mercedes (Dropi 3782058).
3. Si no contesta o cancela: borra el borrador y pon Estado «Rechazado».
