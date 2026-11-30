# Vídeos y anuncios con IA: síntesis de 18 vídeos de YouTube (30-nov-2026)

Transcripciones en `transcripciones/` (Apify, actor johnvc/YoutubeTranscripts, ~0,11 $). Sin subtítulos: NIgvMKteVso (Creativity With Pixel).
Casi todos venden algo (Higgsfield patrocina 3, cursos, agencias). Las cifras de facturación no son verificables. Descartados por ser motivacionales o generales: Leevi Eerola (×2) y Alex Hormozi.

## Lo nuevo frente a la síntesis del 17-nov
1. **Hoja de producto** (Parker Prompts, Duff): de 3 a 6 fotos reales del móvil, desde varios ángulos, se convierten en UNA imagen con todas las vistas. Esa imagen se adjunta en cada imagen y cada vídeo, y así el modelo no se inventa el producto.
2. **Primero el fotograma inicial, después el vídeo** (Mark, Parker, Duff): se crea y revisa la imagen de arranque, que es barata, y solo entonces se pasa de imagen a vídeo, que es caro. Cada frase del guion da 1–2 clips de 4–8 s.
3. **Referencias reales para que no parezca IA** (Duff): fondo y persona sacados de fotos reales nítidas (Pinterest, Instagram), no descritos con texto; en el prompt, «mantén las imperfecciones de la piel». Con la referencia borrosa, sale peor.
4. **Copiar el movimiento de un vídeo real** (Duff): Seedance 2.5 reproduce el movimiento de un clip de referencia con tus imágenes. Solo en Higgsfield o Seedance; Flow no lo tiene.
5. **Hoja de personaje** (Parker): la misma persona en varios anuncios, vista de frente, de espaldas y con primer plano de la cara, y cambiando solo la ropa.
6. **Claude como director** (Parker, Alejandro Arcocha): Claude con el MCP de Higgsfield y una skill que hace hoja de producto → avatar → 10 ideas → fotogramas → vídeos → montaje, y se para a pedir visto bueno en cada paso. Montaje automático:
   - quita los silencios;
   - pone zooms en las caras, pero no durante la demostración;
   - subtítulos blancos en negrita con borde negro;
   - música con el golpe fuerte coincidiendo con el cambio de escena;
   - lista de comprobación final (`validador.md`) y memoria de errores;
   - genera a 720p para gastar menos y, si se aprueba, lo sube a 1080p y 60 fps.
7. **Copiar y adaptar** (Mark): coger un anuncio ganador de OTRO nicho, pedir a Claude que explique por qué funciona y que lo reescriba para nuestro producto con la investigación del cliente. Primero con imágenes, para encontrar el mensaje que vende; después pasarlo a vídeo.
8. **Gancho** (Mark, Fraser Cottrell): el texto es el 70–80 % del gancho. Prueba del primer fotograma: si lo pones entre fotos de vacaciones, ¿destaca?
9. **Seis disparadores** (Fraser), por orden de fuerza:
   - romper el patrón, siempre ligado al producto;
   - identidad: alguien de la edad del cliente («una madre de 35 conecta con otras de 35»);
   - sensorial: sonido y textura del producto;
   - el problema muy visible en los 3 primeros segundos, que además filtra al público y baja el CPM;
   - prueba social real («no lo falsees: además de ilegal, ahuyenta»);
   - facilidad: una oferta y una sola razón para comprar.
10. **Estructura de prueba de anuncios nativos** (Charlie Dowick):
    - CBO de 50–100 $/día;
    - de 3 a 5 conjuntos, uno por tipo de cliente;
    - 3 ángulos en cada conjunto (miedo, revelación y «harto de probar»), todos con la MISMA imagen, para que la diferencia de CTR sea solo el gancho.
11. **Tiendas de un solo producto** (Ali Akbar):
    - packs del tipo 1+1, 2+2 y 3+3, regalo y garantía de 60 días;
    - landing que responde una por una a las dudas;
    - «al público mayor le vale una landing 100 % IA» (opinión).
12. **Nativos** (Jet Cho): páginas que no parecen de marca, anuncios largos tipo noticia, oferta 2x1. Confirma que en Black Friday el CPM se dispara.

## Aplicación a Zentia (masajeador)
- **Sin pagar Higgsfield:**
  - hoja de producto en Gemini con las fotos REALES de la muestra de Dropi;
  - fotogramas en Gemini (Nano Banana) con esa hoja adjunta;
  - vídeo en Flow (Veo 3.1 Lite u Omni Flash con «Frames to Video»; 1.000 créditos al mes por cuenta Pro);
  - montaje con ffmpeg en esta sesión: cortes, zooms, subtítulos y música. ffmpeg está instalado.
- **Personas:** de 55–65 años («identidad»), en un salón español real.
- **Primeros 3 s:** el problema (nuca cargada al final del día), sin decir «dolor».
- **Sensorial:** primer plano de los 6 cabezales moviéndose, con el sonido real.
- **Oferta:** una sola, «2 por 69,90 € · pagas al recibirlo».
- **Ley de IA (art. 50):** una persona realista generada con IA es un «deepfake»; hay que avisar en el anuncio. Mejor rodar a una persona real, aunque sea un familiar.
