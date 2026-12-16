# 6DOSE · Análisis financiero (CFO) · dic-2026

Leyenda: **[F]** = dato con fuente (URL al final) · **[E]** = estimación propia · **[C]** = dato del contexto del fundador.
Todos los importes de margen van **sin IVA**. No incluyen sueldo de los socios ni impuesto de sociedades/IRPF. Modelo reproducible: `modelo.py` en esta misma carpeta.

---

## 1. Supuestos clave

| Supuesto | Bajo | Base | Alto | Tipo |
|---|---|---|---|---|
| Coste por sobre (6 gominolas + flowpack) | 0,35 € | 0,50 € | 0,75 € | [E] (objetivo del fundador 0,30–0,40 [C]; con 6 fórmulas distintas y lotes pequeños sube) |
| Caja Drop (cartón impreso + inserto) | 0,70 € | 1,00 € | 1,50 € | [E] |
| Carta coleccionable | 0,10 € | 0,15 € | 0,20 € | [E] |
| Dispensador Club (solo 1.er mes) | 3 € | 4 € | 6 € | [E] |
| Envío paquete pequeño península | 3,50 € | 4,50 € | 6,00 € | [F] Packlink: Correos 1 kg 4,55 € (2024), Correos Express 1 kg 5,74 € sin IVA; tarifas negociadas más bajas a partir de volumen [E] |
| Embalaje de envío | | 0,40 € | | [E] |
| Pasarela de pago (Shopify Payments, tarjeta UE) | | 1,5 % + 0,25 € | | [F] tercero (copyfy); Shopify no publica la cifra en su ayuda → confirmar |
| App de suscripción | | 0,30 €/pedido | | [E] (Shopify Subscriptions gratis; Recharge/Appstle de pago) |
| IVA | | **10 %** | 21 % | [F]/[E] ver nota |
| Comisión afiliado Drop | | 3 €/caja en el 30 % de ventas | | [C] |
| Comisión afiliado Club | | 9 € tras la 2.ª caja, en el 40 % de altas | | [C] |

**Nota IVA.** El art. 91.Uno.1.1.º de la Ley del IVA aplica el 10 % a «sustancias o productos utilizados para la nutrición humana» (manual AEAT 2026 [F]). Los complementos alimenticios son legalmente *alimentos* (RD 1487/2009) y en el mercado se venden al 10 %. **No encontré una consulta vinculante específica**: confirmarlo con la gestoría (o pedir consulta vinculante, gratis). Si fuera 21 %, el Club de 39 € pierde 3,22 €/mes de margen (13,4 → 10,2 €).

---

## 2. Economía unitaria

### Drop 001 · caja de 7 sobres a 19,90 €
| Concepto | Bajo coste | Base | Alto coste |
|---|---|---|---|
| Precio neto (19,90 / 1,10) | 18,09 | 18,09 | 18,09 |
| Producto (7 sobres + caja + carta) | −3,30 | −4,65 | −6,90 |
| **Margen bruto** | 14,79 (82 %) | 13,44 (74 %) | 11,19 (62 %) |
| Envío + embalaje + pago + afiliado medio | −6,35 | −6,35 | −6,35 |
| **Margen de contribución (antes de publicidad)** | **8,44** | **7,09** | **4,84** |

Coincide con la estimación previa del fundador (6–8 €). **Problema:** si cada caja Drop se vende con anuncios a un CPA de 12–20 € [E], **cada venta pagada pierde dinero**. El Drop solo cuadra con venta orgánica/comunidad o como gancho para el Club.

### 6DOSE Club · 30 sobres
| Concepto | Mes 1 (29 €) | Mes 2+ (39 €) |
|---|---|---|
| Precio neto | 26,36 | 35,45 |
| Producto (30 sobres + recambio 1 €) | −16,00 | −16,00 |
| Dispensador | −4,00 | — |
| **Margen bruto** | 6,36 | **19,45 (55 %)** |
| Envío, embalaje, pago, app | −5,88 | −6,04 |
| **Contribución** | **≈ 0,5 €** | **13,4 €** |

Por coste de sobre: contribución mes 2+ = **17,9 €** (0,35 €/sobre) · **13,4 €** (0,50) · **5,9 €** (0,75). El primer mes a 29 € sale a 0 € (o −7 € con sobre caro): la oferta de entrada no da margen, solo sirve si el cliente renueva.

### Benchmarks de churn [F]
- Suscripciones de suplementos DTC: **5–8 % mensual** típico; <5 % fuerte; >10 % problema (Eightx). Health & wellness: 8–12 %.
- B2C bienes de consumo ≈ 6,5 % (Recurly vía Eightx); panel DTC de Recharge ≈ 7,1 %.
- **El churn se concentra al principio:** ~61 % de las bajas en las 2 primeras renovaciones; health & wellness con ~26,5 % de churn en la 1.ª renovación (Recharge).
- **No hay datos públicos para España.** Por la menor cultura de suscripción, el escenario base usa un churn **peor** que el de EE. UU. [E].

### LTV del Club (contribución acumulada, sin descontar, sobre 0,50 €)
| Escenario de churn | 1.ª renovación | Mensual después | 3 meses | 6 meses | 12 meses | **24 meses** |
|---|---|---|---|---|---|---|
| Bueno | 22 % | 7 % | 21 € | 46 € | 83 € | **122 €** |
| Base (España) | 30 % | 10 % | 18 € | 39 € | 65 € | **86 €** |
| Malo | 40 % | 15 % | 15 € | 30 € | 45 € | **53 €** |

LTV a 24 meses según coste del sobre (bueno/base/malo): 0,35 € → 167/119/75 € · 0,50 € → 122/86/53 € · **0,75 € → 47/31/16 €**.

### CAC máximo tolerable (base: sobre 0,50 € y churn 30 %/10 %)
- Punto muerto (LTV a 24 m): **86 €**. Nunca superarlo.
- Regla LTV:CAC 3:1 [F, mhigrowthengine]: **≈ 29 €**.
- Recuperación en 6 meses: **≈ 39 €**. En 3 meses: ≈ 18 €.
- **Objetivo práctico: CAC combinado (anuncios + afiliados + muestras) ≤ 30 €.**
- Referencia de mercado [F]: mediana de coste por compra en Meta para vitaminas y suplementos **45,62 $** (Varos, abr-2025); otra muestra de 9 marcas da **80,50 $** de CPA; DTC general 30–38 $. En España los CPM son más baratos (en Maison Nácar el CPC fue ~0,6 € [C]), pero un CAC de 30 € **solo sale con mucho orgánico y afiliados**. Pagando 45 € por cliente, el negocio no funciona.

### Punto de equilibrio
- Costes fijos sin sueldos: ~350 €/mes el año 1 (Shopify + apps, gestoría, cuota de autónomo, seguro de RC, herramientas) y ~700 €/mes el año 2 [E].
- En régimen estable, cada suscriptor aporta 13,4 € − (churn × CAC) = 13,4 − 0,10 × 32 ≈ **10,2 €/mes neto de reposición**.
- **Sin sueldos: ~35–70 suscriptores activos.**
- **Con 1.500 €/mes para cada socio (3.000 € + fijos): ~360 suscriptores.** Ese es el número que importa.
- Con sobre a 0,75 € (contribución 5,9 €): unos 1.000 suscriptores para pagar los mismos sueldos. Inviable al principio.

---

## 3. Drop 001 · inversión y resultados

### Inversión necesaria (500 cajas = 3.500 sobres = 21.000 gominolas)
| Partida | Mín. | **Base** | Máx. | Notas |
|---|---|---|---|---|
| Producción de los sobres (incluye la puesta en marcha) | 2.000 | **3.000** | 6.000 | [E] Lote pequeño = sobre caro (~0,60 € + puesta en marcha). **Riesgo de MOQ:** los fabricantes piden de 1.000 a más de 15.000 unidades por referencia [F wonnda/usetorg]; con 6 fórmulas el mínimo puede ser 10.000+ sobres (5.000–7.500 €) |
| Cajas impresas + cartas | 500 | **850** | 1.300 | [E] tirada corta |
| Muestras, prototipos y análisis de laboratorio (nutricional, micro, estabilidad) | 500 | **1.000** | 2.000 | [E] |
| Notificación sanitaria + revisión regulatoria del etiquetado | 250 | **700** | 1.200 | [C] 103,42 € de tasa + consultor [E] |
| Marca OEPM (EUIPO más adelante, ~850 € [C]) | 130 | **150** | 220 | [E] |
| Diseño de marca y packaging | 0 | **500** | 1.500 | [E] lo hace él con IA + un retoque profesional |
| Web (Shopify 3 meses + apps + tema) | 150 | **300** | 600 | [E] |
| Alta y gestoría (autónomo con tarifa plana ~88 €/mes + gestor, 6 meses) | 500 | **800** | 1.200 | [E] |
| Seguro de responsabilidad civil de producto | 250 | **400** | 600 | [E] imprescindible en suplementos |
| Muestras a microinfluencers (50 cajas + envío) | 300 | **500** | 800 | [E] |
| Contenido (viaje a Madrid, atrezo) | 100 | **300** | 600 | [E] |
| Anuncios de lanzamiento | 500 | **1.500** | 3.000 | [E] |
| Imprevistos (~10 %) | 400 | **1.000** | 1.500 | [E] |
| **TOTAL** | **≈ 5.600** | **≈ 11.000** | **≈ 20.500** | |

### Resultado del Drop solo (cada caja vendida deja 11,74 € después de envío, pago y afiliado; el producto ya está pagado)
| Vende | Cajas | Ingresos netos | Contribución | **Resultado frente a 11.000 €** | Stock sobrante |
|---|---|---|---|---|---|
| 100 % | 500 | 9.045 € | 5.870 € | **−5.130 €** | 0 |
| 50 % | 250 | 4.523 € | 2.935 € | **−8.065 €** | 250 cajas (~1.160 € a coste) |
| 20 % | 100 | 1.809 € | 1.174 € | **−9.826 €** | 400 cajas (~1.860 € a coste) |

**Conclusión:** el Drop 001 **nunca recupera la inversión por sí solo**, ni vendiéndolo todo. Es un **coste de validación** (unos 5.000 € netos en el mejor caso). Su valor está en: (a) cuántos compradores pasan al Club y (b) la prueba de producto y de comunidad. Para no perder:
1. **Preventa**: no fabricar hasta tener ≥250 cajas pagadas.
2. Subir el Drop a 24,90 € o cobrar el envío a 2,95 €: +4,5 €/caja, unos +2.250 € si se vende todo.
3. Reutilizar la puesta en marcha y la notificación para el Club: se amortizan en los dos productos.

---

## 4. Escenarios a 24 meses

| Parámetro | Pesimista | Base | Optimista |
|---|---|---|---|
| Drop vendido | 100 cajas (20 %) | 500 en 4 meses | 500 en 2 meses |
| Conversión Drop → Club | 10 % | 20 % | 30 % |
| Altas nuevas al mes (anuncios + afiliados + orgánico) | 12 → 58 | 33 → 220 (tope) | 60 → 550 (tope) |
| Churn 1.ª renovación / mensual | 40 % / 15 % | 30 % / 10 % | 22 % / 7 % |
| CAC combinado | 45 € | 32 € | 24 € |
| Coste por sobre | 0,50 € | 0,50 € | 0,50 € |
| Canal físico (expositor, 1,50 € neto por sobre) | no | 600 sobres/mes desde el mes 10 | 300 → 6.000 sobres/mes desde el mes 7 |
| Logística externa (3PL, 2 €/pedido) | a partir de 400 pedidos | a partir de 300 | a partir de 300 |
| Stock mínimo por lote | 5.000 sobres | 10.000 | 20.000 |
| Fijos/mes (sin sueldos) | 350 € | 350 → 700 € | 400 → 900 → 1.800 € |

### Resumen por trimestres (medias mensuales; caja = posición acumulada al cierre, incluida la inversión inicial y el stock)

**Pesimista**
| T | Suscriptores (fin) | Facturación/mes | Contribución/mes | Publicidad/mes | Resultado/mes | Caja acumulada |
|---|---|---|---|---|---|---|
| T1 | 37 | 1.404 € | 511 € | 630 € | −469 € | −16.406 € |
| T2 | 63 | 1.721 € | 431 € | 900 € | −819 € | −18.862 € |
| T3 | 90 | 2.634 € | 711 € | 1.170 € | −809 € | −21.288 € |
| T4 | 119 | 3.585 € | 1.004 € | 1.440 € | −786 € | −23.646 € |
| T6 | 178 | 5.544 € | 1.613 € | 1.980 € | −717 € | −28.224 € |
| T8 | 237 | 7.541 € | 2.235 € | 2.520 € | −635 € | −33.054 € |
→ **No llega nunca al equilibrio**: a CAC de 45 € con churn del 15 %, cada cliente cuesta más de lo que deja (LTV 53 €). **Hay que cerrar en el mes 6**, con una pérdida de **~17–19 k€** (parte es stock).

**Base**
| T | Suscriptores (fin) | Facturación/mes | Contribución/mes | Publicidad/mes | Resultado/mes | Caja acumulada |
|---|---|---|---|---|---|---|
| T1 | 165 | 6.320 € | 2.331 € | 1.312 € | +669 € | −13.993 € |
| T2 | 270 | 7.999 € | 2.291 € | 2.080 € | −139 € | −14.409 € |
| T3 | 395 | 11.659 € | 2.660 € | 2.848 € | −538 € | −16.949 € |
| T4 | 539 | 17.230 € | 4.374 € | 3.616 € | +408 € | −18.178 € |
| T5 | 695 | 22.420 € | 5.745 € | 4.384 € | +661 € | **−18.546 €** (fondo) |
| T6 | 861 | 27.990 € | 7.238 € | 5.152 € | +1.386 € | −16.882 € |
| T7 | 1.035 | 33.836 € | 8.820 € | 5.920 € | +2.200 € | −12.881 € |
| T8 | 1.213 | 39.883 € | 10.467 € | 6.688 € | +3.079 € | −6.319 € |
→ **Equilibrio en la cuenta de resultados (sin sueldos): mes 10.** Caja máxima necesaria: **~18,6 k€**. La caja se recupera hacia el **mes 27–28**. Facturación total en 24 meses ≈ 502 k€; resultado acumulado ≈ +23 k€. **Hasta el mes ~20 no hay dinero para sueldos.**

**Optimista**
| T | Suscriptores (fin) | Facturación/mes | Contribución/mes | Publicidad/mes | Resultado/mes | Caja acumulada |
|---|---|---|---|---|---|---|
| T1 | 316 | 10.659 € | 3.065 € | 1.920 € | +745 € | −17.765 € |
| T2 | 598 | 16.339 € | 3.440 € | 3.360 € | −320 € | **−18.726 €** (fondo) |
| T3 | 967 | 28.788 € | 6.858 € | 4.800 € | +1.658 € | −18.701 € |
| T4 | 1.406 | 44.374 € | 11.397 € | 6.240 € | +4.257 € | −12.968 € |
| T5 | 1.902 | 62.122 € | 16.632 € | 7.680 € | +8.052 € | +3.301 € |
| T6 | 2.443 | 81.609 € | 22.428 € | 9.120 € | +12.408 € | +31.953 € |
| T8 | 3.629 | 124.505 € | 35.282 € | 12.000 € | +21.482 € | +126.656 € |
→ **Equilibrio estable desde el mes 6**; la caja vuelve a positivo en el **mes ~13**. Facturación total en 24 meses ≈ 1,41 M€ (ritmo de ~1,5 M€/año al final, parecido a la trayectoria de B3TTER [C]). Exige stock de 10–20 k€ y probablemente financiación de circulante (ENISA, préstamo o socio).

**Lectura del CFO:** con los 10–15 k€ objetivo **no basta ni el escenario base**: el fondo de caja está en 18–19 k€ en base y optimista (el stock y la publicidad crecen antes que los ingresos). Plan realista: **15 k€ propios + preventa + línea de 5–10 k€** (microcrédito/ENISA jóvenes emprendedores) o crecer más despacio, con la publicidad limitada por la caja.

---

## 5. Sensibilidad (escenario base, cambiando una variable cada vez)

| Variable | Valor | Caja en el mes 24 | Caja mínima | Equilibrio |
|---|---|---|---|---|
| — (base) | — | −6.319 € | −18.631 € | mes 10 |
| **Coste por sobre** | 0,35 € | **+65.011 €** | −13.194 € | inmediato |
| | 0,75 € | **−125.202 €** | −125.202 € | **nunca** |
| **Precio del Club** | 35 €/mes | **−46.439 €** | −46.439 € | **nunca** |
| | 45 €/mes | **+53.862 €** | −15.023 € | inmediato |
| **CAC** | 22 € | +23.681 € | −14.693 € | inmediato |
| | 45 € | −45.319 € | −45.319 € | mes 22 |
| **Churn** | 22 %/7 % | +24.024 € | −15.493 € | mes 8 |
| | 40 %/15 % | −38.435 € | −38.435 € | nunca |
| Envío | 3,50 € | +8.500 € | −14.750 € | mes 10 |
| | 6,00 € | −28.546 € | −29.976 € | mes 16 |
| Conversión Drop → Club | 10 % / 30 % | −9.426 € / −2.639 € | ≈ −21 k / −16 k € | mes 10 |

**Ranking de sensibilidad (de mayor a menor impacto):**
1. **Coste por sobre**: el supuesto más crítico y **el que aún no tiene confirmación**. Cada +0,10 €/sobre son −3 €/mes por suscriptor (−22 % de contribución). Por encima de ~0,65 € el modelo deja de funcionar. **Es la primera cifra que hay que cerrar con Jugavi, Gumio o Fabricantes de Complementos**, incluido el sobrecoste de mezclar 6 fórmulas en un sobre.
2. **Precio**: 39 € es el mínimo. Bajar a 35 € lo hunde; 45 € lo arregla. Hay que probar si el mercado acepta 39–45 € (unos 1,30–1,50 €/día frente a «6 botes»).
3. **CAC**: por encima de 40 € no funciona. Depende del orgánico y de los afiliados, no de Meta.
4. **Churn** (sobre todo en la 1.ª renovación): no hay datos de España; medir la cohorte del Drop.
5. **Envío**: negociar tarifa (GLS/Correos con contrato) o un formato que quepa en un buzón (sobre acolchado de menos de 3 cm → tarifa más barata).
6. La conversión del Drop pesa poco en 24 meses: el Drop es validación, no motor.

---

## 6. Recomendaciones financieras
1. **Antes de gastar nada**: presupuesto por escrito del sobre de 6 gominolas (precio por sobre, MOQ por fórmula, sobrecoste de mezclar en el mismo sobre, caducidad). Si sale >0,60 €, rediseñar (4 gominolas, o 2 sobres) o subir el precio.
2. **Drop 001 en preventa** (fabricar a partir de 250 cajas pagadas) y a 24,90 € o con envío cobrado.
3. **Club a 39 € como mínimo**; el primer mes a 29 € solo con compromiso de 2 meses, o dar el dispensador solo a partir del 2.º pago.
4. **Límite de CAC combinado: 30 €.** Medir el churn de la 1.ª renovación en la cohorte del Drop antes de escalar la publicidad.
5. **Caja: 15 k€ + plan B de financiación de 5–10 k€.** Con solo 10 k€, crecer al ritmo que permita la contribución.
6. Criterio de cierre (pesimista): si en el mes 4 el CAC es >40 € **y** el churn de la 1.ª renovación es >40 %, parar. Pérdida limitada a ~15 k€.

---

## Fuentes
- Churn de suscripciones de suplementos: https://eightx.co/blog/supplement-subscription-churn-rate-benchmark · https://eightx.co/blog/average-subscription-churn-rate-by-category · https://www.darkroomagency.com/observatory/subscription-churn
- Retención y churn al principio (Recharge): https://getrecharge.com/?p=27176 · https://getrecharge.com/?p=27190 · https://ecommercefastlane.com/supplement-subscriptions-have-the-leakiest-first-reorder-but-investors-dont-seem-to-mind/
- CAC/CPA en Meta para suplementos: https://foundrycro.com/blog/dtc-supplements-marketing-benchmarks-2026/ · https://mhigrowthengine.com/blog/meta-ads-supplements-benchmarks-2026/ · https://triplewhale.com/blog/facebook-ads-benchmarks · https://eightx.co/blog/average-cac-by-marketing-channel
- Comisiones de Shopify: https://shopify.com/es-es/precios · https://www.copyfy.io/es/tools/calculadora-suscripcion-shopify · https://help.shopify.com/es/manual/international/pricing/fees
- Envíos: https://www.packlink.com/gl-ES/correos/ · https://www.packlink.com/gl-ES/correos-express/ · https://www.shippypro.com/blog/es/precios-de-envíos-de-paquetes-en-2026
- Fabricación de gominolas a marca blanca y MOQ: https://wonnda.com/product-types/private-label-gummy-manufacturers/ · https://usetorg.com/wholesale/gummies · https://pharmasource.global/directory/gumio/
- IVA del 10 % (alimentos): https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-iva-2026/capitulo-04-sujetos-pasivos-repercusion-impositivo/tipo-impositivo/tipo-impositivo-reducido-10-ciento.html
