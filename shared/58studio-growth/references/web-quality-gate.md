# Puerta de calidad web — lanzamiento +58Studio

Esta lista es una puerta de salida. Marca cada punto como `PASS`, `FAIL`, `N/A` o `PENDING`; adjunta evidencia o comando usado. No digas que una cosa está instalada o verificada si no se probó.

## 1. Inspección, estructura y calidad
- [ ] Leer README, árbol del proyecto, manifests, lockfiles, rutas y componentes antes de editar.
- [ ] Conservar el stack existente si es viable; no reescribir por preferencia personal.
- [ ] Semántica HTML, landmarks, headings jerárquicos, enlaces/botones correctos.
- [ ] Estados completos: loading, empty, error, success, disabled.
- [ ] Consola sin errores; build, lint y pruebas disponibles pasan.

## 2. HTTPS y seguridad de transporte
- [ ] En producción, HTTP redirige a HTTPS en el hosting/CDN/servidor. No basta con cambiar enlaces dentro del HTML.
- [ ] Recursos internos, API y assets usan HTTPS; no hay mixed content.
- [ ] Verificar certificado, cadena y dominio/alias.
- [ ] Activar HSTS solo después de confirmar HTTPS estable en todos los subdominios relevantes; no habilitar `includeSubDomains`/`preload` sin revisar la arquitectura.
- [ ] No almacenar secretos/API keys en frontend, repositorio, logs públicos o `localStorage` innecesariamente.
- [ ] Formularios y endpoints usan validación server-side, límites, controles de acceso y protección adecuada.

## 3. SEO on-page y metadatos
- [ ] `title` único, descriptivo y específico por página.
- [ ] `meta description` única, fiel al contenido y escrita para personas.
- [ ] Un H1 principal por vista como patrón de claridad (no regla de ranking absoluta); subtítulos ordenados.
- [ ] URL legibles, enlaces internos descriptivos y contenido indexable.
- [ ] Open Graph (`og:title`, `og:description`, `og:image`, `og:url`, `og:type`) y metadata social coherentes.
- [ ] Canonical absoluta solo después de confirmar el dominio definitivo.
- [ ] `lang` correcto; idioma alterno con `hreflang` solo si el sitio realmente mantiene versiones lingüísticas equivalentes.
- [ ] No publicar lorem ipsum, duplicados, textos invisibles ni keyword stuffing.
- [ ] No prometer primera posición de Google ni resultados SEO garantizados.

## 4. Datos estructurados
- [ ] JSON-LD válido, basado únicamente en datos comprobados.
- [ ] Usar tipos coherentes con la actividad real (por ejemplo `Organization` o `ProfessionalService` solo si corresponden); no declarar una dirección/local business inventada.
- [ ] No crear review/rating, premios, precios, áreas de servicio o datos legales ficticios.
- [ ] Validar JSON y probar con herramientas vigentes de Google/Rich Results cuando aplique.
- [ ] El marcado debe describir contenido visible y no contradecir la página.

## 5. Sitemap y robots
- [ ] Crear `sitemap.xml` con URLs públicas, canónicas y absolutas del dominio confirmado.
- [ ] Actualizar sitemap al añadir/eliminar rutas; no incluir 404, previews, query parameters no canónicos ni páginas privadas.
- [ ] Crear `robots.txt` accesible en raíz; permitir recursos necesarios de renderizado.
- [ ] Añadir `Sitemap: https://DOMINIO-CONFIRMADO/sitemap.xml` solo tras conocer dominio.
- [ ] No usar `robots.txt` para proteger información privada; eso requiere autenticación/control de acceso.
- [ ] Staging/previews protegidos y marcados `noindex` si corresponde; retirar bloqueo al lanzar.

## 6. Imágenes y texto alternativo
- [ ] Alt útil, breve y contextual para imágenes informativas; `alt=""` para imágenes puramente decorativas.
- [ ] No repetir keywords ni atribuir en alt una imagen a un proyecto si no se ha comprobado.
- [ ] Imágenes comprimidas; preferir AVIF/WebP con fallback compatible y tamaños responsive (`srcset`, `sizes`).
- [ ] Definir `width`/`height` o `aspect-ratio` para evitar CLS.
- [ ] `loading="lazy"` en imágenes fuera del primer viewport; no lazy-load de la imagen LCP/hero crítica.
- [ ] `decoding="async"` cuando corresponda.
- [ ] Logo con alt de marca apropiado; iconos decorativos con `aria-hidden`.

## 7. Rendimiento y carga
- [ ] Comprimir imágenes, limitar fuentes/pesos, CSS/JS no usado y dependencias pesadas.
- [ ] Evitar scripts de terceros innecesarios; diferir/no bloquear scripts no críticos.
- [ ] Cache headers/versionado de assets estáticos en hosting.
- [ ] Cargar primero contenido crítico; reservar espacio para imágenes, embeds y anuncios.
- [ ] Medir con Lighthouse/PageSpeed/DevTools en móvil y desktop; registrar la fecha y condiciones.
- [ ] Revisar Core Web Vitals disponibles (LCP, INP, CLS) sin optimizar solo una puntuación artificial.
- [ ] Probar red lenta/dispositivo de gama media si es posible.

## 8. Responsive, accesibilidad y color
- [ ] Revisar anchos pequeños (320–375 px), móvil común, tablet, laptop y desktop grande.
- [ ] Sin scroll horizontal involuntario, texto cortado ni controles superpuestos.
- [ ] Targets táctiles cómodos; navegación y formularios usables con teclado.
- [ ] Foco visible, labels asociados, errores identificados textualmente.
- [ ] Contraste de texto normal al menos WCAG AA (4.5:1); texto grande 3:1; componentes/foco también deben ser distinguibles.
- [ ] No depender solo de color, animación o posición para transmitir estado.
- [ ] Respeta `prefers-reduced-motion`; evitar parallax obligatorio.
- [ ] Prueba zoom/reflow y lector de pantalla en componentes críticos.

## 9. Página 404 y enlaces rotos
- [ ] Página 404 personalizada con marca, explicación simple y rutas útiles.
- [ ] El servidor devuelve estado HTTP `404` real; evitar soft-404.
- [ ] Revisar enlaces internos, externos, imágenes, anchors, assets, formularios y botones.
- [ ] Corregir enlaces muertos; si el destino desapareció, sustituir por un destino confirmado o retirar el enlace.
- [ ] No dejar `href="#"`, botones sin acción ni enlaces rotos encubiertos.

## 10. CTA, WhatsApp y formularios
- [ ] Una CTA primaria consistente: **“Hablemos de tu proyecto”**. Los demás enlaces son navegación o acciones secundarias necesarias.
- [ ] Botón de WhatsApp visible y accesible solo tras confirmar un número empresarial y probar el enlace `wa.me`.
- [ ] No inventar teléfono ni crear link vacío. Hasta tener número, ofrecer el canal de contacto confirmado o marcar el elemento pendiente.
- [ ] No mostrar el email de registro de redes como contacto público sin aprobación.
- [ ] Formulario con validación de cliente y servidor, límites de tasa y honeypot u otro antispam proporcionado.
- [ ] CSRF si hay sesión/cookies/arquitectura que lo requiera; CAPTCHA solo si la amenaza lo justifica y con alternativa accesible.
- [ ] Mensajes de éxito solo después de recibir confirmación del servidor/servicio.
- [ ] Informar qué datos se recopilan, finalidad y conservación según política aprobada.

## 11. Analítica y consentimiento
- [ ] Elegir plataforma de analítica junto al usuario (p. ej. GA4 u opción privacy-first).
- [ ] Instalar solo con ID/property real aprobado; nunca fabricar Measurement ID.
- [ ] Definir eventos útiles: click CTA, click WhatsApp, envío completado, visitas a servicio/portfolio. Evitar registrar PII.
- [ ] Documentar eventos, conversiones, propietario de la cuenta y permisos.
- [ ] Bloquear cookies/tecnologías no esenciales antes del consentimiento cuando así lo exijan las leyes aplicables.
- [ ] Ofrecer opciones de aceptar/rechazar/configurar con igual claridad; no usar consentimiento premarcado o dark patterns.
- [ ] Verificar que revocar consentimiento realmente detenga el tracking no esencial.
- [ ] No declarar “analítica instalada” si solo se dejó un placeholder.

## 12. Avisos legales, privacidad y cookies
- [ ] Aviso legal: titular real, forma jurídica si existe, datos de contacto y jurisdicción, solo tras confirmación.
- [ ] Política de privacidad: responsable, categorías de datos, finalidades, base legal, destinatarios/proveedores, transferencias, conservación, derechos y contacto, ajustados a la ley aplicable.
- [ ] Política de cookies: tecnologías concretas, finalidad, proveedor, duración y cómo cambiar/revocar preferencias.
- [ ] Banner de cookies si hay cookies/no esenciales que lo requieran; enlazar políticas y respetar elección.
- [ ] No copiar aviso legal de otra empresa ni asumir que un texto genérico vuelve el sitio legalmente conforme.
- [ ] Identificar jurisdicciones aplicables: operación en Venezuela y mercados a los que se dirige; pedir revisión legal local antes del lanzamiento.
- [ ] Plantillas con `[PENDIENTE DE CONFIRMAR]` se consideran no publicables hasta completar y revisar.

## 13. Prueba final
- [ ] Lighthouse/PageSpeed o equivalente registrado.
- [ ] Link checker o script de comprobación ejecutado.
- [ ] Sitemap/robots inspeccionados.
- [ ] Schema validado.
- [ ] Formulario, WhatsApp, CTA y analítica probados con valores reales.
- [ ] Desktop/móvil y teclado revisados.
- [ ] Policies revisadas y placeholders resueltos.
- [ ] Resumen final enumera PASS/FAIL/PENDING y limitaciones.
