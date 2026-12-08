# Análisis final · Campaña de Navidad del masajeador Zentia (3–6 dic 2026)

*Skills usadas: `diagnostico-anuncios`, `cro-ficha` y `ads-math` (ejecutadas con la herramienta Skill).*
*Fuentes: Meta Ads (lecturas diarias del 3 al 6-dic; el 6-dic, hasta la pausa), Shopify (pedidos y sesiones), Clarity (API, ventanas de 24–72 h) y la hoja de pedidos.*
*Datos de Meta cerrados el 8-dic (con «maximum»): 93,44 € de gasto, 5.011 impresiones y 118 clics. En las tablas por día, el 6-dic está cortado en la última lectura.*

## 1. Veredicto en una frase
Los anuncios conseguían clics baratos, pero la ficha y la oferta no convertían lo suficiente para cubrir el margen: **93,44 € por 1 pedido, cuando el coste por pedido que se puede pagar es de 19–27 €**. Hay pocos datos, pero bastan para decir que esto, tal como estaba, no salía a cuenta.

## 2. Números globales

| Indicador | Valor |
|---|---|
| Gasto | **93,44 €** (4 días) |
| Impresiones | 5.011 |
| Clics en el enlace | 118 |
| CTR de enlace | **2,35 %** (lo bueno empieza en ≥ 1,5 %) |
| CPC medio | **0,79 €** (la media en España ronda los 0,46–0,71 €) |
| CPM | 18,6 € (la media en España ronda los 10 €; en noviembre-diciembre sube a ~15 €) |
| Pedidos reales (hoja y Shopify) | **1** (#1004, 54,85 €, contra reembolso) |
| Conversión (pedidos / clics) | **0,85 %** (1 de 118) |
| Coste por pedido (CPA) | **93,44 €** |
| Ingresos | 54,85 € con IVA (45,33 € sin IVA) |
| Resultado después de anuncios | **unos −74 €** (19 € de margen del pedido − 93,44 €) |

Meta contó 2 compras porque duplicó la de Make. Para estas cifras solo vale la hoja de pedidos.

## 3. Por anuncio

| Anuncio | Gasto | Impr. | Clics | CTR | CPC | Pedidos | Calidad de la visita (Clarity) |
|---|---|---|---|---|---|---|---|
| N2 «Post-it mamá» (con «-50 %») | 40,09 € | 2.505 | 54 | 2,2 % | 0,74 € | 0 | **la peor**: scroll ~8 %, ~10 s de atención |
| N3 «6 vs 2 cabezales» | 28,28 € | 1.369 | 31 | 2,3 % | 0,91 € | **1** | **la mejor**: scroll 22–39 %, 23–137 s de atención |
| N1 «Vídeo POV madre» | 25,07 € | 1.137 | 33 | 2,9 % | 0,76 € | 0 | regular: scroll ~14 %, ~14 s de atención |

- **N2 se llevó el 43 % del gasto el primer día** y trajo curiosos. El «-50 %» atraía clics, pero de gente que no tenía intención de comprar.
- **N3 era el anuncio honesto:** enseñaba el producto real y el precio claro. Trajo menos visitas, pero de gente que leía, y de ahí salió la venta.
- **N1 no se probó de verdad hasta el día 5.** Cuando tuvo todo el presupuesto, sacó el CTR más alto (3,7 % el día 5), pero las visitas eran flojas.

**Evolución día a día:**

| Día | Gasto | Clics | Pedidos | Qué pasó |
|---|---|---|---|---|
| 3-dic | 30,27 € | 56 | 1 | N2 se queda con casi todo el gasto; la venta llega de N3 |
| 4-dic | 26,28 € | 21 | 0 | se pausa N2 y el CTR de N3 baja del 4,6 % al 3,0 % |
| 5-dic | 24,56 € | 30 | 0 | N3 baja al 2,2 % y se pausa; N1 se queda solo |
| 6-dic | 11,53 € | 10 | 0 | se apaga la campaña |

## 4. Embudo: dónde se rompe

| Paso | Resultado | Lo bueno sería | ¿Falla? |
|---|---|---|---|
| Impresión → clic | 2,35 % | ≥ 1,5 % | No |
| Clic → visita que carga | Clarity registra casi tantas sesiones como clics; 0 clics de rabia o muertos | ≥ 70 % | No (sin el desglose de Meta no se puede confirmar del todo) |
| Visita → lee la ficha | **scroll medio del 11–16 %**; 85–90 % no pasa de la primera pantalla | > 40 % | **Sí: aquí se rompe** |
| Lee → pide | 1 pedido | 3–4 % para cubrir gastos | Sí |
| Pedido → cobrado | #1004 sale como **no enviado** en Shopify | — | **Pendiente de comprobar en Dropi** |

**El primer paso que falla es la primera pantalla de la ficha.** No es el anuncio.

## 5. Lo que dice Clarity con más detalle
- **Por app y sistema** (5–8 dic):

| App y sistema | Sesiones | Scroll medio |
|---|---|---|
| Facebook en Android | 12 | 24 % |
| Instagram en iPhone | 6 | 24 % |
| Facebook en iPhone | 5 | 14 % |
| **Instagram en Android** | **10** | **7 %** (casi nadie lee) |

- **Errores de JavaScript:** aparecen en el 18–26 % de las sesiones, pero hay 0 clics con error y 0 clics de rabia. No estaban bloqueando a nadie.
- **Lo que veía la gente nada más entrar** (captura del 5-dic): la barra decía «Pack Navidad **-50 %**», la foto del pack ocupaba toda la pantalla y debajo salía «4,9 · **+1500 opiniones verificadas**». **El precio y el botón de pedir no se veían sin bajar.**

## 6. Lo que dice Shopify
- **Pedidos:** solo **#1004** (3-dic, 54,85 €, «manual», es decir, contra reembolso, aunque Shopify lo marque como «pagado»). **Sigue sin enviar en Shopify:** hay que comprobar en Dropi que ha salido o que se ha entregado.
- **Sesiones:** Shopify solo ve **22 sesiones de redes sociales** entre el 3 y el 6-dic, frente a los 117 clics. No cuenta a quien no acepta las cookies, así que para el tráfico sirven Clarity y Meta.
- **Las 58 sesiones «directas» desde ordenador del 3-dic** son, casi seguro, pruebas y robots, no clientes.
- **Carritos abandonados:** ninguno. Con el formulario de contra reembolso, Shopify no registra el abandono, así que no se sabe cuántos empezaron el formulario y no lo terminaron.

## 7. Números del negocio
**Fórmulas:**
- Coste por pedido que puedes pagar = margen antes de anuncios.
- Conversión necesaria para no perder = CPC ÷ coste por pedido que puedes pagar.

| Caso | Margen por pedido | Conversión necesaria con CPC de 0,79 € |
|---|---|---|
| 1 unidad | ~19 € | **4,2 %** |
| Pack | ~27 € | **2,9 %** |
| Pack con un 20 % de rechazos | ~21 € | **3,8 %** |
| **Real** | — | **0,85 %** (1 de 117) |

**¿Es mala suerte o es real?** Con 1 pedido en 117 clics, la conversión real está, con un 95 % de seguridad, entre el **0,02 % y el 4,7 %**. Pero si la ficha hubiera convertido lo justo para no perder dinero (4,2 %), sacar 1 pedido o menos solo pasa el **4 %** de las veces. Si hubiera convertido el 2,9 % del pack, pasa el **14 %**. **No fue mala suerte: no llegaba a cubrir gastos.** Con un pedido medio más alto (más packs), quizá habría estado cerca.

**Margen de un pedido de 1 unidad:** 45,33 € sin IVA − 8,46 € del producto − 6,74 € de MRW y contra reembolso − otros costes = **~19 €**, según la memoria. Falta confirmarlo con la factura de Dropi.

## 8. Causas, de más a menos peso
1. **La oferta no aguanta el coste del clic.** Con 19–27 € de margen hace falta convertir del 3 al 4 %, y la media de España en móvil con tráfico de redes está en el 0,5–1,2 %.
2. **La primera pantalla no vende y despierta desconfianza.** Ni precio ni botón a la vista, y con dos afirmaciones falsas («-50 %» y «+1500 opiniones»). Una tienda nueva, que nadie conoce, no puede permitirse eso.
3. **El precio frente a Amazon.** El mismo tipo de masajeador está a 33–45 € con Prime, y otra tienda lo anunciaba a 34,99 €. Tú cobrabas 49,90 € más 4,95 € de envío.
4. **Creativos que atraían curiosos.** N2, con el «-50 %», se llevó el 43 % del gasto sin ventas.
5. **Muy poca señal para Meta.** Con 30 €/día y 1 compra, el algoritmo no tenía de dónde aprender a quién enseñar el anuncio.

## 9. Lo que se hizo bien
- **Cortes rápidos y con reglas:** N2 a los 38 €, N3 cuando dejó de rendir, y la campaña a los 92 €. No se tiraron 300 €.
- **CTR y CPC competitivos:** sabes hacer anuncios que consiguen clics.
- **Un flujo de pedidos que funciona:** del formulario a la hoja, de ahí a Make, a Shopify y a Dropi.
- **Medición montada:** Clarity, Meta y la hoja.

## 10. Lecciones para la próxima
1. **Calcular el CPA de equilibrio antes de gastar nada.** Si el margen es menor de 35–40 €, Meta en frío no sale a cuenta para una tienda nueva.
2. **Que en la primera pantalla del móvil se vean, sin bajar, el precio total, lo que incluye, el botón y cómo se paga.**
3. **Nada falso en la ficha.** Además del riesgo legal, en una tienda nueva quita confianza.
4. **Mirar el precio en Amazon antes de elegir producto.** Si allí está más barato y con Prime, el producto no sirve para una tienda desconocida.
5. **Anuncios que enseñen el producto real y el precio,** como N3, no ganchos de curiosidad como N2.
6. **Dar a cada anuncio su propio presupuesto (conjunto aparte)** si de verdad quieres probarlo. Si no, Meta se lo da todo a uno.

## 11. Desglose de Meta (añadido el 8-dic)

**Por ubicación:**

| Ubicación | Gasto | Clics | CTR | CPC | Visitas a la página* | Compras (Meta) |
|---|---|---|---|---|---|---|
| **Facebook feed** | 30,29 € | 38 | **4,9 %** | **0,35 €** | 7 | **2** (es 1 real) |
| Instagram feed | 28,41 € | 29 | 2,4 % | **0,95 €** | 3 | 0 |
| Instagram Stories | 21,55 € | 28 | 2,6 % | 0,74 € | 4 | 0 |
| Facebook Reels | 11,87 € | 20 | 3,3 % | 0,44 € | 4 | 0 |
| Facebook Stories | 1,32 € | 3 | 6,8 % | 0,44 € | 0 | 0 |

- **El Facebook feed fue lo mejor:** el clic más barato, el mejor CTR y la única venta.
- **Instagram (feed y Stories) se llevó el 53 % del gasto** con el clic más caro y 0 ventas. Además, en Clarity las visitas desde **Instagram en Android casi no leían nada** (7 % de scroll).

**Por edad y sexo:**

| Edad | Gasto | Clics | CTR |
|---|---|---|---|
| 18–34 | 9,0 € | 15 | 2,3 % |
| 35–44 | 10,9 € | 16 | 2,5 % (aquí está la venta: mujer de 35–44) |
| 45–54 | **30,8 €** | 26 | 2,9 % |
| 55–64 | **25,7 €** | 31 | 3,6 % (mujeres: **4,6 %**) |
| 65+ | 17,0 € | 30 | **5,6–6,4 %** (el clic más barato) |

- **El 60 % del gasto fue a mayores de 45.** Hicieron mucho clic pero no compraron. A partir de 65 años es justo el público que menos se fía de pagar en una tienda online que no conoce.
- **La única compradora tenía entre 35 y 44 años**, una franja que solo se llevó el 12 % del gasto. Con 1 venta no da para sacar conclusiones, pero sería por donde empezar a probar.

**El vídeo (N1):** de 1.137 impresiones, 334 personas vieron al menos el 25 % (29 %) y 76 lo vieron entero o 15 s (6,7 %). **El gancho funcionaba bien.** Luego las visitas leían poco la ficha.

**\* El dato más importante del desglose: Meta solo «vio» 18 visitas a la página de los 118 clics (15 %).** Clarity, que no depende del banner de cookies, registra casi todas. **La gente sí llegaba**, pero el píxel de Meta solo se activa si el visitante acepta las cookies. Resultado: **Meta aprendía con 1 de cada 6–7 visitas y con casi ninguna compra.** Con tan poca información, el algoritmo no podía encontrar compradores, y por eso repartía el dinero por clics baratos (Instagram, mayores de 65). Es un problema de fondo para cualquier campaña futura con optimización a compra en una tienda que tenga banner de cookies.

## 12. Dropi (captura del 8-dic)
- En los últimos 30 días: **4 pedidos entrados, 1 confirmado (#1004), 0 entregados y 1 en tránsito.**
- **#1004 sigue en tránsito** desde el 3-dic (54,85 € «en tránsito»). Si en 2–3 días no se ha entregado, hay que reclamarlo a Dropi o a MRW.
- Saldo: 293,26 € con un **préstamo de 300 €**, así que para retirar hay 0 €.

## Pendiente
- **#1004 en tránsito desde el 3-dic:** si no se entrega en 2–3 días, reclamar. Cuando se entregue, apuntar lo cobrado de verdad.
