# Web corporativa de +58Studio

Sitio estático local (HTML5, CSS y JavaScript mínimo, sin framework ni paso de build). Todavía **no está publicado**.

## Vista previa

Desde la raíz del repositorio:

```powershell
python -m http.server 8098 --directory web
```

Abre `http://127.0.0.1:8098/`.

## Estructura

- `index.html`: portada con hero, enfoque, oferta de entrada, servicios, proyectos destacados, diferenciales, proceso y CTA de contacto.
- `servicios.html`: oferta de entrada “Web profesional para tu negocio”, módulos de software/automatización/mantenimiento y preguntas frecuentes.
- `portafolio.html`: COMARDICA y Ross Pastry (proyectos web entregados, capturas reales) y FalconSync (proyecto académico colaborativo, sin captura).
- `contacto.html`: correo `more58studio@gmail.com` como único canal, `mailto:` con asunto, botón para copiar correo y enlace al portafolio técnico en GitHub. Sin formulario ni WhatsApp.
- `404.html`: página de error con marca y rutas útiles.
- `css/styles.css`: sistema visual completo y responsive.
- `js/main.js`: menú móvil accesible, copiar correo y revelado discreto.
- `assets/brand/`: logotipo e isotipo optimizados a partir de los originales de `shared/` (sin redibujar), favicons e iconos.
- `assets/portfolio/`: capturas reales en WebP de los sitios publicados de COMARDICA y Ross Pastry, tomadas el 14-12-2026 con Edge/Playwright.
- `assets/fonts/`: Fraunces, Archivo e IBM Plex Mono (WOFF2, subconjunto latino, autoalojadas) con sus licencias OFL.
- `assets/og-58studio.jpg`: imagen Open Graph 1200×630 generada con la marca y una captura real.
- `robots.txt`: permite indexación; la línea `Sitemap:` se añade cuando exista dominio confirmado.

## Dirección de diseño

Inspiración de patrones editoriales de `ona.com` (ritmo, tipografía serif + sans + mono, bento con bordes finos, superficies cálidas y bloques oscuros, movimiento discreto), sin copiar assets, fuentes comerciales, textos, código ni claims. La identidad propia de +58Studio se mantiene con:

- Paleta: crema `#F4EBDD` / papel `#FAF5ED`, carbón `#171412`, naranja `#F28C22`, rojo `#A8202B` y rojo profundo `#71131D`.
- Tipografía: Fraunces (display, con itálica para énfasis), Archivo (texto/UI) e IBM Plex Mono (etiquetas).
- Geometría retro-deportiva contenida: numeración 01–04, etiquetas mono, líneas de cancha en el hero y el “58” tipográfico de las cabeceras internas.

## Verificación local (15-12-2026)

| Comprobación | Estado | Evidencia |
|---|---|---|
| Enlaces internos, anclas y assets locales | PASS | Script Python sobre las 5 páginas: sin enlaces ni assets faltantes |
| URLs externas de portafolio | PASS | `comardicaweb.vercel.app`, `rosspastry.vercel.app` y FalconSync respondieron HTTP 200 (14-12-2026) |
| Consola y errores de página | PASS | Edge headless (Playwright) en escritorio y móvil: sin errores |
| HTML semántico, `lang="es"`, un H1 por página, títulos y descripciones | PASS | Inspección con parser HTML |
| JSON-LD `Organization` | PASS (JSON válido) | Datos confirmados únicamente; falta `url` hasta tener dominio; no se pasó por Rich Results Test |
| Menú móvil | PASS | Abre/cierra con botón, `aria-expanded`, Escape devuelve foco; probado con Playwright |
| Skip link y foco visible | PASS | Tab muestra “Saltar al contenido” y Enter mueve el foco a `#contenido` |
| Copiar correo | PASS | Botón copia `more58studio@gmail.com` y anuncia estado con `role="status"` |
| Contraste WCAG AA | PASS | Todos los pares de texto ≥ 5.1:1 (el más bajo es texto atenuado sobre rojo profundo) |
| Responsive 320–1440 px sin scroll horizontal | PASS | Playwright en 320, 360, 390, 768, 1024 y 1440 px sobre las 5 páginas |
| `prefers-reduced-motion` | PASS | Revelados desactivados y contenido visible con movimiento reducido |
| Imágenes | PASS | WebP optimizados, `width`/`height`, `alt`, lazy fuera del primer viewport y prioridad en la captura LCP |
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
