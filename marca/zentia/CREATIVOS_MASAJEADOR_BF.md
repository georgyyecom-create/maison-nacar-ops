# Masajeador · estáticos Black Friday (27–30 nov 2026)

Skills: `creativos`, `ad-creative` (plantillas estáticas por nivel), `competencia` (Biblioteca de Anuncios, 26-nov).

## Lo que hay en el mercado ahora mismo (Biblioteca de Anuncios ES, 26-nov, activos)
| Quién | Qué repite | Señal |
|---|---|---|
| Teravo | «Alivia las molestias hoy · 52 % de descuento», testimonio en 1.ª persona | 10+ copias nuevas el 25-nov: sigue escalando. Usa testimonio y claim médico: NO copiar |
| Podaris | Historias de síntomas («No son nervios. Es tu cuello», «Empieza en la nuca»), −50 % + regalo, pagas al recibir | Lleva desde el 10-nov y sigue sacando copias. Ángulo médico: NO copiar |
| **Domus España** | Título: **«Envío 24h GRATIS y pago contrarrembolso por BLACK FRIDAY»** | **10 copias** del mismo mensaje: la confianza (pagar al recibir) ES la oferta |
| Carmen Muñoz | «Alivia tu dolor o te devolvemos el dinero»; «Los mejores y peores productos para el dolor de cuello de 2026» | Garantía como titular y comparativa de productos |
| Pievia | Mismo masajeador, «49,90 €», tono de usted, sobrio | Formato producto + precio |
| Velluto / Belvua | «¿Mamá siempre con…?», «uno para ti y otro para tu madre», pack + regalo Black Week | Regalo a padres |
| Bellverity / Glowfitia | «Tus 15 minutos para soltar la nuca», «Termina tu jornada con un masaje» | Ritual de fin de día |
| Nuestro dato | Pizarra = CTR 5,3 % (cojín); Stories de IG = mejor ubicación; Reels de IG = toques sin querer | |

**Hueco que nadie cubre:** quitar el miedo de comprar a una tienda nueva con cosas concretas y verdaderas (quién está detrás, pagas al cartero, te llamamos antes) y comparar 6 cabezales con el de 2 almohadillas que todo el mundo ha visto.

## Los 5 estáticos (por orden de prioridad para 150 €)

### 1 · ZN_postit_regalo (plantilla «Post-it», especialista en rebajas)
Post-it amarillo escrito a mano pegado sobre la caja del kit. Se ve hecho a mano, urgente y de verdad: justo lo que funciona en Black Friday. Mezcla regalo a padres (Velluto/Belvua) + pagar al recibir (Domus).

### 2 · ZN_miedos_preguntas (plantilla «FAQ / tranquilidad»)
Las 4 dudas de una persona de 60 años, con respuestas cortas y ciertas. Va directo a lo que frena a los mayores con la contrarreembolso. Grounding: Domus escala justo este mensaje; Pievia ofrece «¿Prefiere pedir por teléfono?».

### 3 · ZN_6vs2_comparativa (plantilla «Nosotros vs. ellos», solo hechos físicos)
Izquierda: el masajeador fino de 2 almohadillas que sale en todos lados. Derecha: el nuestro, 6 cabezales en dos filas. Solo se comparan cosas que se ven (número de puntos, calor, mando), nada de «alivia más».

### 4 · ZN_carta_georgy (plantilla «Carta del fundador», nivel S en frío)
Nota a mano firmada: quién eres, desde dónde envías, y que llamas a cada cliente. Es el formato que mejor abre público frío y mata el miedo de «tienda fantasma». Solo papel y producto, sin cara de IA (no se puede presentar una persona inventada como tú). **Solo si te parece bien firmar con tu nombre.**

### 5 · ZN_pizarra_nuca (nuestro mejor formato)
La pizarra de siempre adaptada a la nuca + oferta abajo.

---

## Cómo generarlos en Gemini
- Adjunta SIEMPRE 2 fotos reales del masajeador: la de frente (cabezales visibles) y la de detrás que hiciste tú. Si sale con otro número de cabezales o la rama al revés, repite.
- Pide primero 4:5 (1080×1350). Luego: «Same image, 9:16 (1080×1920), keep top 14 % and bottom 20 % free of text».

**Bloque de producto (va dentro de cada prompt):**
> The product must be IDENTICAL to the attached reference photos: a U-shaped neck massager, glossy white outside, dark grey inside, about 15 cm wide. On the inner side it has exactly 6 massage heads arranged in two rows of 3 (6 total, never 2, never 4). The upper arms rest over the shoulders and the second, lower branch points DOWN towards the base of the neck. Small control buttons on the outside. Do not add pads, wires, screens or logos that are not in the reference.

### Prompt 1 · ZN_postit_regalo
```
Photorealistic close-up photo, 4:5. A kitchen wooden table in warm evening light in a Spanish home. On the table: two identical neck massagers (see product block) next to a small blue gel neck pad and a plain white shipping box. A bright yellow square sticky note is stuck on the box, written by hand with a black marker in casual handwriting, perfectly legible, in Spanish, exactly these 4 lines:
"Mamá: uno para ti
y otro para papá.
2 por 69,90 €
Se paga al cartero"
Below the sticky note, on the table, a second smaller pink sticky note in the same handwriting: "Oferta hasta el lunes 30". No other text, no logos, no price tags. Natural phone-photo look, slight grain, not a studio render.
[PRODUCT BLOCK]
```
Texto: «Este año, el regalo de tus padres se paga al cartero. Kit de 2 masajeadores de cuello con calor + almohadilla de gel: 69,90 € con envío gratis desde España. Nada por adelantado. Hasta el lunes 30.»
Alt.: «¿Qué le regalas a quien dice que no quiere nada? 15 minutos de calor en la nuca al llegar a casa. 2 por 69,90 €, pagas al recibirlo.»
Títulos: «2 por 69,90 € · Pagas al recibir» / «El regalo para tus padres»
Descripción: «Envío gratis desde España»

### Prompt 2 · ZN_miedos_preguntas
```
Clean graphic ad, 4:5, off-white background (#F7F7F4), navy text (#16244A). Top: the title in a large bold rounded sans-serif, Spanish, exactly: "¿Te da miedo comprar por internet?". Middle: 4 rows, each with a large navy check circle on the left and big readable text (min 44 px), exactly:
"Pagas al cartero, en efectivo. Nada por adelantado."
"Te llamamos antes de enviarlo para confirmar."
"Sale desde España: llega en 2 a 4 días."
"30 días para probarlo en casa."
Right side, overlapping the rows slightly: a photo of the neck massager (see product block) resting on a light linen surface, soft shadow. Bottom band in navy with white text: "Kit de 2 · 69,90 € · Envío gratis". Large letters, high contrast, made for people over 55 reading on a phone. No logos, no stars, no reviews.
[PRODUCT BLOCK]
```
Texto: «Si es tu primera vez comprando por internet, así de fácil: rellenas nombre, teléfono y dirección, te llamamos para confirmar y pagas al cartero cuando lo tienes en la mano. Masajeador de cuello con calor: 2 por 69,90 € hasta el lunes.»
Alt.: «Sin tarjeta y sin adelantar nada. Lo pagas cuando llega a casa. 2 masajeadores de cuello con calor por 69,90 €.»
Títulos: «Pagas al cartero, sin adelantar» / «Te llamamos antes de enviarlo»
Descripción: «Envío desde España 2–4 días»

### Prompt 3 · ZN_6vs2_comparativa
```
Split comparison ad, 4:5, two halves. LEFT half, light grey background, small grey title in Spanish: "El de siempre". Photo of a generic slim U-shaped neck band massager with only 2 round flat pads at the inner tips (the common pulse model), no brand. Under it, 3 lines with grey dots: "2 almohadillas" · "Solo impulsos" · "Toca 2 puntos". RIGHT half, white background, navy bold title: "Zentia". Photo of OUR massager (see product block) showing clearly the 6 heads in two rows of 3. Under it, 3 lines with navy check marks: "6 cabezales en dos filas" · "Calor suave" · "Nuca y base del cuello". Thin vertical divider line in the middle. Bottom navy band, white text: "Kit de 2 · 69,90 € · Pagas al recibirlo". Large, high-contrast Spanish text, no other words.
[PRODUCT BLOCK] (applies only to the right-hand product)
```
Texto: «¿Has visto el masajeador fino de 2 almohadillas? Este es otra cosa: 6 cabezales en dos filas que cubren nuca y base del cuello, con calor suave. 2 por 69,90 €, pagas al recibirlo.»
Alt.: «Cuenta los cabezales antes de comprar. 6 en este, 2 en el de siempre. Kit de 2 por 69,90 € con envío gratis.»
Títulos: «6 cabezales, no 2» / «Cuenta los cabezales»
Descripción: «Pagas al recibirlo»

### Prompt 4 · ZN_carta_georgy
```
Photorealistic top-down photo, 4:5. A sheet of cream notepaper on a wooden table, handwritten in blue ballpoint, natural Spanish handwriting, perfectly legible, exactly:
"Hola, soy Georgy.
Envío cada masajeador desde España
y llamo a cada cliente antes de enviarlo.
Si no te convence, tienes 30 días.
Y no pagas nada hasta que lo tengas en casa.
— Georgy, Zentia"
Next to the paper: the neck massager (see product block) and a cup of tea. Soft morning light, real phone-photo look. No faces, no hands, no logos, no other text.
[PRODUCT BLOCK]
```
Texto: «Somos una tienda pequeña y lo sabemos. Por eso: te llamo antes de enviar, pagas al cartero y tienes 30 días. Masajeador de cuello con calor, 2 por 69,90 € este Black Friday.»
Títulos: «Te llamo antes de enviarlo» / «Pagas cuando lo tengas»
Descripción: «Kit de 2 · 69,90 €»

### Prompt 5 · ZN_pizarra_nuca
```
Photorealistic photo, 4:5, of a classic green school chalkboard in a classroom, handwritten in white chalk, Spanish, large and legible, exactly:
"¿Por qué llegas a casa con la nuca cargada?"
"1. Muchas horas mirando hacia abajo"
"2. Hombros subidos sin darte cuenta"
"3. La nuca no se mueve en todo el día"
"15 minutos de calor suave y masaje"
On the chalk tray at the bottom: the neck massager (see product block). Bottom right corner, a yellow sticky note on the board: "2 por 69,90 € · pagas al recibirlo". No other text.
[PRODUCT BLOCK]
```
Texto: «Si al final del día la nuca pesa, no eres el único. 15 minutos de calor suave y 6 cabezales, en el sofá. Kit de 2 por 69,90 € con envío gratis. Pagas al recibirlo.»
Títulos: «¿La nuca cargada cada noche?» / «15 minutos en el sofá»
Descripción: «2 por 69,90 € · Hasta el 30»

## Qué no poner (aunque lo haga la competencia)
«Alivia el dolor», mareos, médicos, «52 % de descuento» o tachados que nunca se cobraron, reseñas o testimonios inventados, «stock limitado» falso. Meta rechaza los de salud y con contra reembolso un anuncio que promete de más se convierte en paquetes rechazados.

## Montaje en Meta
- 1 conjunto, 30 €/día, tope 120–150 €, 35–65, solo móvil. Ubicaciones: feed de FB e IG, Stories de IG y FB, Explorar. Sin Reels de IG.
- Lanzar 1, 2, 3 y 4 (o 5 si no quieres la carta). Con 30 €/día, más de 4 anuncios reparte demasiado poco.
- Corte duro: 50 € sin ningún pedido en la hoja → parar. Anuncio con CTR < 0,8 % tras 2.000 impresiones → fuera.
- Hipótesis: el 2 (miedos) tendrá más pedidos por clic que el 3 (comparativa) aunque menos CTR; el 1 (post-it) el CTR más alto en Stories.

## Estado (26-nov, noche)
- Hechos (en `marca/zentia/ads/masajeador/`, 4:5 y 9:16): **post-it regalo**, **6 vs 2**, **pizarra**, **3D «Así trabaja en tu nuca»** (sustituye a «miedos», decisión del dueño; «miedos» queda guardado de reserva). Carta del fundador: descartada.
- 3D: vista de perfil, el masajeador puesto bien, 6 cabezales en la nuca con brillo de calor; sin antes/después, sin rojo ni dolor (el dueño pidió un antes/después «para que Meta no se entere»: rechazado, riesgo para la cuenta).
- Textos del 3D: «Así se coloca: las puntas sobre los hombros y los 6 cabezales en la nuca. Calor suave y masaje 15 minutos, en el sofá. 2 por 69,90 € con envío gratis, pagas al recibirlo.» · Títulos: «Así trabaja en tu nuca» / «6 cabezales, calor suave» · Descripción: «Pagas al recibirlo».

---

## Navidad (2-dic): vídeo A + 2 estáticos 9:16
**De dónde sale cada uno (sin inventar):**
- **Vídeo A «POV madre»** (`video-v1/ZN_video_A_pov-madre.mp4`).
- **ZN_postit_navidad:** el post-it fue el anuncio con el **clic más barato** de la campaña BF (1,32 €, 15 de 30 clics).
- **ZN_oferta_navidad:** formato «oferta delante», el que más gasto acumula en el informe de Motion 2026. El precio va en el anuncio (Confect: +10 % de conversión, −16 % de CTR: filtra curiosos). «Paga al recibirlo» en el titular, como Rogue. Usa la misma foto de cierre que el vídeo.

### ZN_postit_navidad_9x16 (Gemini: adjuntar `hoja-masajeador.png`)
```
Photorealistic close-up phone photo, vertical 9:16. A wooden kitchen table in a Spanish home on a winter evening, warm light, a small Christmas tree with warm lights softly out of focus in the background. On the table: two identical white neck massagers lying next to an open navy-blue gift box with a white ribbon. The neck massagers must match the attached product reference sheet EXACTLY: white U-shaped shell, dark grey inside, 6 round metal heads in two rows of 3, the lower arm pointing down. Same shape and size in both; do not change the number of heads.
A bright yellow square sticky note is stuck on the lid of the box, written by hand with a black marker in casual handwriting, perfectly legible, in Spanish, exactly these 4 lines:
"Mamá: uno para ti
y otro para mí.
2 por 69,90 €
Se paga al cartero"
Next to it, a smaller pink sticky note in the same handwriting: "Llega antes de Nochebuena".
Keep the top 14% and the bottom 20% of the image free of any text (only table and background there). No other text, no logos, no price tags, no stars. Natural phone-photo look, slight grain, not a studio render.
```
- Texto 1: «Este año, el regalo de tu madre se paga al cartero. 2 masajeadores de cuello con calor: uno para ella y otro para ti, por 69,90 € con envío gratis desde España. Llega antes de Nochebuena si lo pides antes del 16.»
- Texto 2: «¿Qué le regalas a quien dice que no quiere nada? 15 minutos de calor en la nuca cada noche. 2 por 69,90 €, pagas al recibirlo.»
- Títulos: «2 por 69,90 € · Pagas al recibir» / «El regalo para tu madre»
- Descripción: «Envío gratis desde España»

### ZN_oferta_navidad_9x16 (Gemini: adjuntar la foto de cierre de las dos con los masajeadores + `hoja-masajeador.png`)
```
Edit the FIRST attached image. Keep EVERYTHING in the photo exactly the same: the same two women, faces, smiles, clothes, the two neck massagers in their hands, the sofa, the Christmas tree, the mugs and the lighting. Do not change or add anything in the photo. The neck massagers must match the SECOND attached product reference sheet (6 metal heads in two rows of 3).
Only add text, as a clean bold sans-serif in white with a soft dark shadow, perfectly spelled, in Spanish, centred:
- Upper part (on the wall above their heads, below the top 14%): "Pack Navidad" (medium), then very large: "2 por 69,90 €", then medium: "Uno para tu madre, otro para ti".
- Lower part (over the coffee table, above the bottom 20%): a navy rounded box with white text: "Pagas al recibirlo · Envío gratis", and below it, smaller: "Llega antes de Nochebuena".
Keep the top 14% and the bottom 20% of the image free of text. Vertical 9:16. No other text, no logos, no stars, no reviews.
```
- Texto 1: «Pack Navidad: 2 masajeadores de cuello con calor por 69,90 €. Uno para tu madre y otro para ti. Envío gratis desde España, pagas al cartero cuando lo tienes en la mano. Pide antes del 16 y llega antes de Nochebuena.»
- Texto 2: «Sin tarjeta y sin adelantar nada: lo pagas cuando llega. 2 por 69,90 €, envío gratis.»
- Títulos: «2 por 69,90 € · Paga al recibirlo» / «Pack Navidad para tu madre»
- Descripción: «Llega antes de Nochebuena»

## Recambio Navidad (3-dic): 3 estáticos 9:16
Base: N2 post-it (CTR 5 %, clic 0,52 €) y N3 6 vs 2 (1.ª venta). Mismo formato, otro destinatario o fondo. Adjuntar siempre `hoja-masajeador.png`.

### ZN_postit_papa_9x16
```
Photorealistic close-up phone photo, vertical 9:16. A wooden kitchen table in a Spanish home on a winter evening, warm light, a small Christmas tree with warm lights softly out of focus in the background, a cup of coffee and a newspaper on the table. On the table: two identical white neck massagers lying next to an open navy-blue gift box with a white ribbon. The neck massagers must match the attached product reference sheet EXACTLY: white U-shaped shell, dark grey inside, 6 round metal heads in two rows of 3, the lower arm pointing down. Same shape and size in both; do not change the number of heads.
A bright yellow square sticky note is stuck on the lid of the box, written by hand with a black marker in casual handwriting, perfectly legible, in Spanish, exactly these 4 lines:
"Papá: uno para ti
y otro para mamá.
2 por 69,90 €
Se paga al cartero"
Next to it, a smaller pink sticky note in the same handwriting: "Llega antes de Nochebuena".
Keep the top 14% and the bottom 20% of the image free of any text (only table and background there). No other text, no logos, no price tags, no stars. Natural phone-photo look, slight grain, not a studio render.
```
- Texto 1: «Este año, el regalo de tu padre se paga al cartero. 2 masajeadores de cuello con calor: uno para él y otro para tu madre, por 69,90 € con envío gratis. Llega antes de Nochebuena si lo pides antes del 16.»
- Texto 2: «Tu padre dice que no quiere nada. Tú sabes que la nuca le pide calor cada noche. 2 por 69,90 €, pagas al recibirlo.»
- Títulos: «2 por 69,90 € · Pagas al recibir» / «El regalo para tu padre»
- Descripción: «Envío gratis desde España»

### ZN_postit_pareja_9x16
```
Photorealistic close-up phone photo, vertical 9:16. A sofa armrest and a small side table in a cosy Spanish living room on a winter evening, warm lamp light, Christmas lights softly out of focus in the background, two mugs of hot chocolate on the side table. On the side table: two identical white neck massagers lying next to an open navy-blue gift box with a white ribbon. The neck massagers must match the attached product reference sheet EXACTLY: white U-shaped shell, dark grey inside, 6 round metal heads in two rows of 3, the lower arm pointing down. Same shape and size in both; do not change the number of heads.
A bright yellow square sticky note is stuck on the lid of the box, written by hand with a black marker in casual handwriting, perfectly legible, in Spanish, exactly these 4 lines:
"Cariño: uno para ti
y otro para mí.
2 por 69,90 €
Se paga al cartero"
Next to it, a smaller pink sticky note in the same handwriting: "15 minutos al llegar a casa".
Keep the top 14% and the bottom 20% of the image free of any text. No other text, no logos, no price tags, no stars. Natural phone-photo look, slight grain, not a studio render.
```
- Texto 1: «Un regalo que también es para ti: 2 masajeadores de cuello con calor, uno para cada uno. 15 minutos en el sofá al llegar a casa. 69,90 € los dos, envío gratis y pagas al cartero.»
- Texto 2: «¿Quién se queda con el masajeador esta noche? Con dos, nadie discute. 2 por 69,90 €, pagas al recibirlo.»
- Títulos: «Uno para cada uno · 69,90 €» / «2 por 69,90 € · Pagas al recibir»
- Descripción: «Llega antes de Nochebuena»

### ZN_6vs2_navidad_9x16
```
Vertical 9:16 split comparison ad on a soft Christmas background (blurred warm Christmas lights, very subtle). Two stacked cards in the middle area. UPPER card, light grey, small grey title in Spanish: "El de siempre". Photo of a generic slim U-shaped neck band massager with only 2 round flat pads at the inner tips (the common pulse model), no brand. Next to it, 3 short lines with grey dots: "2 almohadillas" · "Solo impulsos" · "Toca 2 puntos". LOWER card, white, navy bold title: "Zentia". Photo of OUR massager, matching the attached product reference sheet EXACTLY: white U-shaped shell, dark grey inside, 6 round metal heads in two rows of 3 clearly visible, the lower arm pointing down. Next to it, 3 short lines with navy check marks: "6 cabezales en dos filas" · "Calor suave" · "Nuca y base del cuello". Below the cards, a navy rounded band with white bold text: "Pack Navidad · 2 por 69,90 €" and below it, smaller: "Pagas al recibirlo · Llega antes de Nochebuena".
Keep the top 14% and the bottom 20% of the image free of any text. Large, high-contrast Spanish text, perfectly spelled, no other words, no logos, no stars.
```
- Texto 1: «Cuenta los cabezales antes de regalar. 6 en este, en dos filas que cubren nuca y base del cuello, con calor suave. Pack Navidad: 2 por 69,90 €, pagas al recibirlo.»
- Texto 2: «¿Has visto el masajeador fino de 2 almohadillas? Este es otra cosa. 2 por 69,90 € con envío gratis. Pide antes del 16 y llega antes de Nochebuena.»
- Títulos: «6 cabezales, no 2» / «Pack Navidad · 69,90 €»
- Descripción: «Pagas al recibirlo»
