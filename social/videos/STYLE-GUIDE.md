# Estilo de video de +58Studio — «Chamibot cinético»

**Fecha:** 15 de diciembre de 2026.
**Referencias analizadas:** video de TikTok aportado por el usuario (`WhatsApp Video 2026-12-15 at 8.53.02 AM.mp4`, 57,5 s, 576×1024, 30 fps, H.264/AAC) y benchmark de `creator-top-content.md`.
**Uso:** guía obligatoria para los videos de Instagram Reels y TikTok de `@more58studio`. No copiar guiones, assets, marca, personaje ni audio de los referentes.

## 1. Lectura del video de referencia

El video aportado es una pieza vertical de 57,5 s, con fondo casi negro y un solo acento verde lima. Su estructura visual:

- **Hook arriba a la izquierda:** titular corto y concreto (“Así conecto tres modelos para que hablen entre sí”), acompañado de una tarjeta de interfaz tipo TikTok y tres mascotas pequeñas que reaccionan.
- **Centro:** tarjetas de interfaz, código/consola y diagramas que se van sustituyendo cada 1–3 s; el texto explica una idea por escena.
- **Subtítulos:** frase corta centrada en la zona baja, en tipografía gruesa y clara; la palabra clave aparece dentro de una caja de color vivo. El texto cambia por palabra/frase y guía el ritmo.
- **Mascotas:** tres personajes pequeños y expresivos que acompañan la explicación, señalan y reaccionan.
- **Cierre:** titular de resumen (“Un hilo. Tres modelos y cero copiar y pegar.”), logo de la plataforma, llamada a guardar y pregunta para comentarios.
- **Audio:** medición de referencia −15,6 LUFS integrados, pico real 0,0 dBTP, LRA 4,6 LU; ritmo denso y constante.
- **Ritmo:** cambios visuales frecuentes; no hay planos largos estáticos.

**Qué tomamos:** la claridad del hook, el contraste oscuro + acento vivo, los subtítulos con palabra clave resaltada, las tarjetas de interfaz, el anfitrión que reacciona y el cierre con pregunta/CTA.
**Qué NO tomamos:** el verde lima, las mascotas ajenas, los textos literales, la interfaz de TikTok dentro del video ni el formato de 57 s.

## 2. Identidad visual de +58Studio para video

- **Formato:** vertical 1080×1920, 30 fps, H.264/yuv420p, AAC 48 kHz estéreo.
- **Duración objetivo:** 20–30 s. Una sola idea por pieza. Series y piezas de lista pueden llegar a 35 s.
- **Paleta:**
  - Fondo principal: carbón `#171412` (variante `#0E0C0B` para escenas de tensión).
  - Texto principal: crema `#F4EBDD`.
  - Acento principal: naranja `#F28C22` (cajas de palabra clave, botones, foco).
  - Tensión/negativo: rojo `#A8202B` y rojo profundo `#71131D`.
  - Tarjetas: papel `#FAF5ED` con texto carbón `#171412`; en escenas claras se invierte la paleta.
- **Tipografía:**
  - Titulares y texto cinético: **Archivo** (peso alto, caja baja, interlineado apretado).
  - Énfasis editorial o cita: **Fraunces** itálica (solo palabras concretas).
  - Etiquetas, series, tiempos y datos: **IBM Plex Mono** en mayúsculas pequeñas.
  - Fuentes autoalojadas en `web/assets/fonts/`; no enlazar fuentes externas.
- **Grano gráfico:** retícula tenue, marcas de esquina, líneas de compás, numeración de serie (`SEÑAL 01`, `DÍA 1/7`) y bloques de color. Sin degradados genéricos ni brillos.

## 3. Estructura narrativa obligatoria

| Tramo | Tiempo | Función | Recursos |
|---|---|---|---|
| **Hook** | 0,00–3,00 s | Interrumpir + prometer + abrir curiosidad | Titular gigante, caja de color que entra con golpe, Chamibot que aparece/señala, whoosh + pop |
| **Tensión** | 3,00–8,00 s | Nombrar la creencia, el error o la escena incómoda | Escena de contraste, rojo como acento, subtítulo con palabra clave |
| **Desarrollo** | 8,00–20,00 s | Entregar valor: demo, pasos, comparación o prueba real | Captura real o tarjeta UI propia, lista que aparece escalonada, Chamibot señala |
| **Remate** | 20,00–26,00 s | Resolver la curiosidad y dejar una sola acción | Frase de cierre, CTA a `more58studio@gmail.com`, logo transparente, Chamibot saluda |
| **Cierre visual** | últimos 2–3 s | Marca y siguiente paso | Logotipo +58Studio transparente, correo, pregunta/CTA de la serie |

**Regla de los 3 segundos:** en el primer fotograma ya deben ser legibles el tema y la promesa; el movimiento empieza en el frame 0, sin logo de intro ni cortinilla.

## 4. Subtítulos cinéticos

- Una frase corta por vez; máximo 2 líneas; 4–9 palabras por frase.
- Tamaño base 54–62 px, Archivo 700/800, centrado abajo, dentro de la zona segura (`y` entre 1480 y 1710 px).
- La palabra clave se envuelve en una caja naranja `#F28C22` con texto carbón; en tensión puede ser rojo con texto crema.
- Entrada por palabra o por bloque cada 90–140 ms; la caja de énfasis aparece con un pequeño “snap” (sin rebote exagerado).
- Debe entenderse con el sonido apagado. No tapar la captura ni a Chamibot.

## 5. Movimiento y ritmo

- Corte duro o barrido rápido cada 1,5–3 s; nunca dejar una escena fija más de 3,5 s sin cambio visual.
- Entradas: `translateY(18–30px)` + `opacity` en 150–220 ms; escalado de titular 0.92→1; cajas de énfasis 0.86→1 en 120 ms.
- Salidas: corte directo; evitar fundidos lentos.
- Fondo: retícula tenue desplazándose muy lento o líneas de compás que avanzan con la escena; sin partículas decorativas.
- Movimiento siempre justificado por la lectura; respetar `prefers-reduced-motion` en la web del generador, no en el render.

## 6. Chamibot

- **Rol:** anfitrión y guía. Señala lo importante, reacciona a la tensión y acompaña el CTA. No es un avatar humano ni finge ser el CEO.
- **Diseño:** robot de línea original, cuerpo crema, contorno carbón, antenas, ojos circulares, ruedas y pinzas; isotipo **+58** en el pecho; detalles naranja/rojo.
- **Tamaño:** 120–260 px de ancho como acompañante; hasta 360–480 px en el hook o cierre.
- **Poses:** `saluda`, `señala`, `piensa`, `alerta`, `celebra`, `guino`. Cambia de pose con el beat de la escena.
- **Animación:** flotación suave, parpadeo cada 2–4 s, ruedas girando al desplazarse, antena con pequeño rebote; sin exagerar.
- **Prohibido:** redibujar logos oficiales dentro del personaje, cambiar el texto `+58`, usar la mascota para prometer resultados o presentarla como empleado/equipo real.

## 7. Audio

- Sin voz clonada ni voz sintética no autorizada. El fundador puede grabar su voz y sumarla en una versión posterior.
- Sin música de terceros dentro del archivo. Si el usuario añade música al publicar, debe ser de la biblioteca oficial de la plataforma.
- **Diseño solo-SFX:** whoosh en cada cambio de escena, pop/tick en aparición de palabra clave, impacto suave en el titular y en el cierre, tono breve en el logo. Sonidos reales de la biblioteca local/uisfx o fabricados con Earshot; nunca síntesis en el render.
- Objetivo de loudness: si se añade voz o música, ~−14 LUFS y pico ≤ −1 dBTP. En piezas solo-SFX se prioriza dinámica y sincronía; documentar el valor medido.
- Créditos y licencias en `social/audio/CREDITS.md`.

## 8. Portada y publicación

- **Portada:** frame del hook o composición 1080×1920 con el titular principal legible en miniatura, Chamibot y acento naranja; sin texto menor a 42 px.
- **Caption:** distinta para Instagram y TikTok; una idea, CTA único (correo `more58studio@gmail.com`), pocos hashtags pertinentes, sin promesas de ingresos ni cifras inventadas.
- **Publicación:** manual. El usuario revisa, sube como borrador y publica.

## 9. Checklist antes de renderizar

- [ ] El hook se entiende en el primer fotograma y en los primeros 3 s.
- [ ] Una sola idea; una sola CTA.
- [ ] Datos y afirmaciones verificados contra `company-profile.md`.
- [ ] Capturas propias autorizadas o tarjetas ilustrativas propias; sin datos privados.
- [ ] Chamibot presente y sin tapar texto.
- [ ] Subtítulos revisados ortográficamente y dentro de zona segura.
- [ ] Créditos de audio y licencias registrados.
- [ ] Video, portada, guion, captions y checklist listos para borrador manual.
