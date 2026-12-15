# Web corporativa de +58Studio

Sitio estático local (HTML5, CSS y JavaScript mínimo, sin framework ni paso de build). Todavía **no está publicado**.

## Vista previa

Desde la raíz del repositorio:

```powershell
python -m http.server 8098 --directory web
```

Abre `http://127.0.0.1:8098/`.

## Estructura

- `index.html`: portada de +58Studio con hero, enfoque, misión/visión/valores, sección del CEO (Isaac Martínez, carta y foto), arquitectura de marcas (+58Studio, +58CODE y +58VISUAL “Próximamente”), oferta web, señales de necesidad, servicios +58CODE, diferenciales, proceso, FAQ y CTA. Sin showcase de portafolio.
- `servicios.html`: oferta de entrada “Web profesional para tu negocio”, módulos de software, automatización y mantenimiento, y preguntas frecuentes.
- `portafolio.html`: COMARDICA y Ross Pastry (proyectos web entregados, capturas reales) y FalconSync (proyecto académico colaborativo, sin captura). Único lugar del sitio con el portafolio.
- `contacto.html`: correo `more58studio@gmail.com` como único canal, `mailto:` con asunto, botón para copiar correo y enlace al portafolio técnico en GitHub. Sin formulario ni WhatsApp.
- `404.html`: página de error con marca y rutas útiles.
- `css/styles.css`: sistema visual completo y responsive.
- `js/main.js`: menú móvil accesible, copiar correo y revelado discreto.
- `assets/brand/`: logotipos transparentes de +58Studio, +58CODE y +58VISUAL; isotipo; favicons e iconos transparentes.
- `assets/team/isaac-martinez.webp`: retrato del CEO, 860×1169, WebP sin EXIF.
- `assets/portfolio/`: capturas reales en WebP de los sitios publicados de COMARDICA y Ross Pastry, tomadas el 14-12-2026 con Edge/Playwright.
- `assets/fonts/`: Fraunces, Archivo e IBM Plex Mono (WOFF2, subconjunto latino, autoalojadas) con sus licencias OFL.
- `assets/og-58studio.jpg`: imagen Open Graph 1200×630 generada con la marca, sin captura de portafolio.
- `robots.txt`: permite indexación; la línea `Sitemap:` se añade cuando exista dominio confirmado.

## Dirección de diseño

Inspiración de patrones editoriales de `ona.com` (ritmo, tipografía serif + sans + mono, bento con bordes finos, superficies cálidas y bloques oscuros, movimiento discreto) y de `protostech.com/ve/` (problema → solución, oferta clara, servicios, proceso y FAQ). No se copiaron assets, fuentes comerciales, textos, código ni claims.

Identidad propia de +58Studio:

- Paleta: crema `#F4EBDD` / papel `#FAF5ED`, carbón `#171412`, naranja `#F28C22`, rojo `#A8202B` y rojo profundo `#71131D`.
- +58CODE: negro `#0A0D14` y azul `#1F6BFF` (azul de texto accesible `#0B4FD1`).
- +58VISUAL: verde `#0E9F6E`, blanco y verde claro de texto `#7EE0BD`.
- Tipografía: Fraunces (display, con itálica para énfasis), Archivo (texto/UI) e IBM Plex Mono (etiquetas).
- Geometría retro-deportiva contenida: numeración, etiquetas mono, retícula sutil, logotipo transparente y el “58” tipográfico de las cabeceras internas.
- Logos sin cajas negras; tamaño de 38 px en escritorio y 32 px en móvil.
- Portafolio fuera de la portada; el hero no precarga capturas de proyectos.

## Verificación local (15-12-2026)

| Comprobación | Estado | Evidencia |
|---|---|---|
| Enlaces internos, anclas y assets locales | PASS | Recorrido de las 5 páginas en 6 viewports (320, 360, 390, 768, 1024, 1440 px): sin enlaces ni assets faltantes |
| URLs externas de portafolio y redes | PASS | `comardicaweb.vercel.app`, `rosspastry.vercel.app`, FalconSync, Instagram, TikTok y GitHub revisados el 14–15-12-2026 |
| Consola y errores de página | PASS | 30 combinaciones página/viewport en Edge headless: sin errores de consola ni peticiones fallidas |
| HTML semántico, `lang="es"`, un H1 por página, títulos y descripciones | PASS | Inspección con parser HTML y Playwright |
| JSON-LD `Organization` | PASS (JSON válido) | Datos confirmados: empresa, CEO, +58CODE, correo y redes; falta `url` hasta tener dominio |
| Menú móvil | PASS | Abre/cierra con botón, `aria-expanded`, Escape cierra y devuelve foco |
| Skip link y foco visible | PASS | Tab muestra “Saltar al contenido” y Enter mueve el foco a `#contenido` |
| Copiar correo | PASS | Botón copia `more58studio@gmail.com` y anuncia estado con `role="status"` |
| Contraste WCAG AA | PASS | 0 fallos en texto normal/grande; el azul de marca se oscurece a `#0B4FD1` para etiquetas pequeñas |
| Responsive 320–1440 px sin scroll horizontal | PASS | 30 combinaciones sin desbordes |
| `prefers-reduced-motion` | PASS | Revelados desactivados y contenido visible con movimiento reducido |
| Imágenes | PASS | WebP/PNG optimizados, `width`/`height`, `alt`, lazy fuera del primer viewport; capturas y foto cargan al hacer scroll |
| Logos transparentes | PASS | +58Studio, +58CODE, +58VISUAL y favicons con alpha; sin cajas negras en cabecera, pie ni tarjetas |
| Portafolio solo en su página | PASS | La portada no contiene “COMARDICA”, “Ross Pastry” ni rutas `assets/portfolio` |
| Fuentes autoalojadas y licencias | PASS | 4 WOFF2 + `OFL-Fraunces.txt`, `OFL-Archivo.txt`, `OFL-IBMPlexMono.txt` |
| Formularios / WhatsApp | N/A | No existen por decisión actual: sin backend verificado y sin número confirmado |
| HTTPS, HSTS y redirección de producción | PENDING | Requiere despliegue |
| Canonical, `og:url`, `og:image` absoluto, `sitemap.xml` y línea `Sitemap:` en `robots.txt` | PENDING | Requiere dominio definitivo |
| Estado HTTP 404 real en producción | PENDING | Verificar en Vercel tras desplegar `404.html` |
| Lighthouse / PageSpeed / Core Web Vitals | PENDING | No se ejecutó Lighthouse local; medir tras publicar en staging/dominio |
| Navegadores reales distintos de Edge/Chromium | PENDING | Solo se probó Edge headless (escritorio y emulación móvil) |
| Analítica y consentimiento | PENDING | Sin analítica instalada; decidir proveedor e ID real antes de activar |
| Páginas legales (aviso legal, privacidad, cookies) | PENDING — bloqueo de lanzamiento | El usuario indicó que por ahora no se harán; no publicar sin resolverlo y revisarlo legalmente |

## Pendientes antes de publicar (Vercel)

1. **Legal:** crear y revisar aviso legal, política de privacidad y política/aviso de cookies con datos reales (titular, RIF/razón social si aplica, jurisdicción, proveedores). No copiar textos de terceros.
2. **Dominio:** confirmar dominio y actualizar `canonical`, `og:url`, `og:image` absoluto, JSON-LD (`url`), `sitemap.xml` y `Sitemap:` en `robots.txt`. Añadir `site.webmanifest` si se desea.
3. **Analítica:** si se instala, usar ID real aprobado, eventos sin PII y consentimiento/aviso de cookies conforme a la jurisdicción aplicable.
4. **Vercel:** importar el repositorio, configurar Root Directory `web`, framework “Other” y sin build command; asignar dominio; forzar HTTPS y revisar HSTS después de validar subdominios; comprobar HTTP 404 real de `404.html`.
5. **QA final:** Lighthouse/PageSpeed móvil y escritorio, enlaces externos, prueba en navegador real adicional y actualizar esta tabla PASS/FAIL/PENDING.
6. **Opcional:** botón de WhatsApp solo cuando exista número empresarial confirmado y enlace `wa.me` probado.

No se ha creado `vercel.json` ni configuración de despliegue porque todavía no se autoriza publicar.

## Archivos de marca

Los originales están en `shared/58studio-growth/assets/brand/`. Las reglas de uso, paletas, tamaños mínimos y límites están en `shared/58studio-growth/references/brand-guidelines.md`. Los derivados de `web/assets/brand/` son los que usa el sitio; no se editan los originales.
