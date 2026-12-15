# +58Studio — Guía de marca y uso de logos

**Última revisión:** 15 de diciembre de 2026.
**Fuente:** logotipo e isotipo originales entregados por el fundador y PDF corporativo.
**Estado:** guía operativa provisional. No sustituye un manual de marca oficial ni un registro de marca.

## 1. Arquitectura de marcas

| Marca | Rol | Estado | Color de apoyo |
|---|---|---|---|
| **+58Studio** | Empresa principal. Dirección, estrategia, estándares y relación con el cliente. | Activa | Crema, carbón, naranja y rojo |
| **+58CODE** | División de tecnología y sistemas: web, software, automatización y soporte. | Activa | Negro `#0A0D14` y azul `#1F6BFF` |
| **+58VISUAL** | División prevista de marketing, artes audiovisuales y fotografía. | Próximamente; no es oferta activa | Verde `#0E9F6E` y blanco |

La web principal es de **+58Studio**. +58CODE es la división comercial activa. +58VISUAL debe aparecer siempre marcada como “Próximamente” y no debe presentarse como servicio disponible, equipo existente ni línea facturable.

## 2. Archivos oficiales y derivados

Originales intocables:

- `shared/58studio-growth/assets/brand/logotipo-58studio-original.png` (fondo negro incorporado).
- `shared/58studio-growth/assets/brand/isotipo-58-original.png` (transparente).

Derivados de uso digital:

- `web/assets/brand/logotipo-58studio.png` / `.webp`: logotipo recortado y con transparencia, sin redibujar el lettering ni cambiar sus proporciones.
- `web/assets/brand/isotipo-58.png` / `.webp`: isotipo recortado y optimizado.
- `web/assets/brand/favicon-32.png`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`: iconos transparentes derivados del isotipo.
- `web/assets/brand/logotipo-58code.png` / `.webp`: wordmark **+58CODE**, con el texto exacto y la paleta negro/azul.
- `web/assets/brand/logotipo-58visual.png` / `.webp`: wordmark **+58VISUAL**, con el texto exacto y la paleta verde/blanco.
- Copias fuente de los wordmarks de división en `shared/58studio-growth/assets/brand/`.

Reglas:

1. No deformar, rotar, recolorear de forma arbitraria, recortar letras ni reconstruir el logotipo original con IA.
2. Mantener el margen de seguridad: como mínimo, la altura de la letra “5” alrededor del conjunto.
3. No colocar el logotipo transparente sobre fondos con poco contraste. Sobre crema, carbón, rojo profundo o fotografías oscuras funciona; sobre blanco puro puede perder el contorno claro.
4. No usar cajas negras alrededor del logo en la web, el pie de página ni los videos. El fondo debe ser transparente.
5. Los wordmarks +58CODE y +58VISUAL son derivados tipográficos de la familia visual del estudio; no son una recreación del logotipo original ni una marca registrada.
6. No afirmar que existe un manual oficial, registro de marca o derechos exclusivos que no se hayan tramitado.

## 3. Paleta

### +58Studio

- Carbón `#171412` — fondo principal oscuro y texto.
- Crema `#F4EBDD` — fondo principal claro.
- Papel `#FAF5ED` — superficies y tarjetas.
- Crema profunda `#E8DCC8` — contraste suave y tarjetas secundarias.
- Naranja `#F28C22` — acento principal y CTA.
- Rojo `#A8202B` — énfasis editorial y enlaces.
- Rojo profundo `#71131D` — bandas de cierre y contraste.

### +58CODE

- Negro `#0A0D14` — fondo y contorno.
- Azul `#1F6BFF` — trazo y acento gráfico.
- Azul de texto accesible `#0B4FD1` — solo para etiquetas pequeñas sobre fondos claros; el azul de marca no alcanza AA a tamaños pequeños.

### +58VISUAL

- Verde `#0E9F6E` — color principal.
- Blanco `#FFFFFF` — contorno y contraste.
- Verde claro de texto `#7EE0BD` — texto pequeño sobre fondos oscuros.
- No usar la marca como si la división ya estuviera operativa.

## 4. Tipografía

- **Fraunces** — titulares, énfasis en itálica y firma editorial. Licencia OFL, autoalojada.
- **Archivo** — texto, navegación y UI. Licencia OFL, autoalojada.
- **IBM Plex Mono** — etiquetas, numeración y datos técnicos. Licencia OFL, autoalojada.

No introducir fuentes comerciales ni enlazar Google Fonts en producción. Los archivos y licencias están en `web/assets/fonts/`.

## 5. Aplicación web

- Cabecera y pie: logotipo transparente, altura de 38 px en escritorio y 32 px en móvil; sin caja negra.
- Favicons: isotipo transparente, con margen interno; no usar fondos negros.
- Open Graph: `web/assets/og-58studio.jpg` (1200×630), sin capturas de portafolio.
- Portafolio: COMARDICA y Ross Pastry solo en `web/portafolio.html`, con capturas autorizadas. La portada no muestra proyectos.
- Arquitectura de marcas: la home presenta +58Studio, +58CODE y +58VISUAL con roles y estados correctos.
- CEO: foto de Isaac Martínez optimizada a WebP, sin EXIF, con texto alternativo descriptivo; no publicar teléfono, dirección, correo personal ni métricas académicas no verificadas.
- Contraste: texto normal ≥ 4.5:1; texto grande ≥ 3:1. Verificar con navegador, no solo a ojo.

## 6. Aplicación en video y redes

- Los borradores verticales usan el logotipo transparente; eliminar el fondo negro de `.brand-logo`.
- No añadir música de terceros sin licencia. Si se usa música, debe ser de la biblioteca oficial de la plataforma o de una fuente licenciada y documentada.
- Los efectos de sonido deben estar registrados en `social/audio/CREDITS.md` cuando provengan de Openverse, Freesound, uisfx u otra fuente externa.
- El avatar de redes se deriva del isotipo; no inventar un personaje, mascota o testimonio.

## 7. Prohibiciones editoriales

- No usar “mini empresa en etapa inicial” ni “desarrollo web inteligente” en materiales públicos.
- No inventar clientes, testimonios, métricas, certificaciones, precios, plazos, dominios, WhatsApp, RIF ni datos legales.
- No presentar +58VISUAL como activa.
- No atribuir a COMARDICA, Ross Pastry o FalconSync resultados, tecnologías o testimonios no verificados.
