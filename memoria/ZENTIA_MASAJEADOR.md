# Zentia · masajeador de cuello (producto, oferta y tienda) · 3-dic-2026

## Tienda
- Shopify `11d01y-zk`, nombre «Zentia Descanso», dominio **zentiadescanso.com**. Público: España peninsular y Baleares (Dropi no envía a Canarias, Ceuta ni Melilla).
- Proveedor: **Dropi** (importado con **Dropify**). Envío MRW 2–4 días laborables.
- Portada, colecciones y búsqueda redirigen a `/products/masajeador-cuello-calor`.
- WhatsApp de la tienda: 34621390548.

## Producto
- «Masajeador de Cuello con Calor Zentia»: producto 16017979572564, handle `masajeador-cuello-calor`, variante 58590728520020, SKU MASAJEADORCERVICAL6CABEZALES, coste Dropi 8,46 €. Plantilla `product.masajeador`.
- Real: blanco por fuera, gris oscuro por dentro, forma de U, 6 cabezales en dos filas de 3 (la segunda rama va hacia abajo), 15×15×6 cm, 168 g. Funciona por **electroestimulación (EMS)** + calor constante (descripción de Dropi, 8-dic): 4 modos que *simulan* presión, toque y amasado + automático, 15 niveles, 2 láminas de electrodos, batería USB (1 h de carga, 2–3 días a 30 min/día). La descripción NO dice que los 6 cabezales den calor: decir «calor constante». Nunca «amasa» a secas. **Dropi no da garantía**: la garantía legal (3 años) y las devoluciones las asume el dueño. Hoja de referencia: `marca/zentia/plastilina/producto_referencia_6vistas.jpg` (adjuntarla siempre).
- **8-dic: la página /cart sale con la cabecera de Maison Nácar** (logo y barra «Black Friday: elige 3 joyas, paga 2»), un botón «Pagar pedido» negro sin texto y «Devolución hasta el 15 de enero». **Arreglado el 9-dic en v4.4 (210845204820), sin publicar:** sección `zn-cart-page` con el layout `zentia` (`templates/cart.json`). En `zn.js`, la barra fija sale siempre en móvil (<960 px) mientras no se vea el botón de compra. La ficha publicada tiene reseñas con «Compra verificada» (Carmen Navarro, Manuel Jiménez) sin ventas que las respalden: avisado.
- Almohadilla de gel: producto 16018378522964, handle `almohadilla-gel-cuello`, variante 58592150585684, 12,90 € (se vende suelta: mantenerla a la venta). En la portada parece un antifaz negro: comprobar que coincide con la real.
- Guía PDF «Cuello relajado en 10 minutos»: https://cdn.shopify.com/s/files/1/1092/0358/7412/files/zentia-guia-cuello-relajado.pdf (se entrega por WhatsApp y en el correo de confirmación).
- Descripción con precauciones (marcapasos, embarazo, epilepsia; «no es producto sanitario»).

## Oferta vigente (Navidad)
- **Pack Navidad 69,90 €** = 2 masajeadores (34,95 € cada uno) + almohadilla de regalo + guía + envío gratis.
  - Descuento automático 2372932763988 «Pack Navidad: 2 masajeadores por 69,90 €»: 14,95 €/ud con mínimo 2, activo, sin fecha de fin.
  - Descuento automático 2372963172692 «Pack Navidad: almohadilla de gel de regalo»: activo, sin fecha de fin.
- 1 unidad: 49,90 € + 4,95 € de envío = 54,85 €. Perfil de envío Zentia: 4,95 € hasta 59,99 €, gratis desde 60 €.
- Plazo para Nochebuena: pedidos hasta el **16-dic 23:59** (cuenta atrás real en la ficha).
- Margen aprox.: pack ~27 € sin IVA; 1 ud ~19 € (antes de anuncios). Equilibrio de CPA ~20 €.
- Sin tachados salvo precio real previo (Ómnibus); el interruptor `show_compare` está apagado.

## Tema
- **v4.3 (210713542996)** = v4.2 + `zn-cod` sin casilla de privacidad (aviso informativo bajo el botón; base legal: ejecutar el contrato) y error junto al campo que falla. **Publicada el 3-dic.**
- Publicado: **«Zentia v4.3 (formulario sin casilla)»** (210713542996), comprobado el 3-dic. Anterior: v4.2 (210676384084).
- Sección `zn-cervical` (CSS `.zc-`, azul #2F5BEA, marino #16244A), snippets `zn-packs-m`, `zn-cod`, `zn-bar` (barra fina en carrusel, `bar_msgs`), `zn-cart`.
- Interruptores: `show_reviews` (reseñas y estrellas), `show_compare`, `show_stock` (solo si stock ≤ 30), `show_why`, `show_test`; vídeo «Así se pone y se usa» sale solo si se elige archivo.
- **Reseñas: las gestiona el dueño («las apago yo, no lo toques»).** Avisos dados: «4,9 · +1500» y los bloques «Reseña» de prueba son falsos con tan pocas ventas.
- La portada del producto aún dice «Kit Cervical Relax» (el pack se llama ahora «Pack Navidad"); el dueño la rehace en Gemini con su medalla.

## Cómo tocar el tema (trucos que costaron caros)
- El MCP no escribe en el tema publicado ni puede publicar temas que no creó: `themeDuplicate` del publicado → esperar a que `processing` sea false → `themeFilesUpsert` solo de lo cambiado → el dueño publica.
- Límite de 20 temas en Shopify: renombrar o reutilizar uno viejo.
- `themeFilesUpsert` rechaza en silencio algunas secciones (con ajustes `"type": "header"`, o `"default": ""` en texto): comprobar siempre `updatedAt` del archivo. Las secciones se pueden subir con `theme_bash` + `theme_commit` (sin «;»), pero la copia de `theme_bash` puede estar desfasada: no commitear archivos subidos por URL.
- En Liquid no usar `{` `}` dentro de strings.
- Antes de cambiar, mirar si el dueño editó el tema en el editor (`updatedAt`).
- Pruebas con Playwright: **bloquear siempre el píxel de Meta** (ya ensuciaron los datos dos veces).

## Competencia del masajeador
- Pievia (mismo producto, 49,90 € / 2 por 69,90 €), Velluto («El regalo que alivia el cuello»), Podaris (3 opciones, contrarreembolso grande; reseñas y «90 % vendido» dudosos: no copiar), Serenium (referencia de diseño), Teravo, Belvua.
- Análisis: `competencia/`, `marca/zentia/ESTRATEGIA_MASAJEADOR_BF.md`.
