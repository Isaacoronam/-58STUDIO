# +58Studio

Repositorio de trabajo de **+58Studio** para desarrollar su presencia digital y mejorar su propuesta empresarial con **OpenCode**.

Incluye la web corporativa local (todavía sin publicar), la skill `58studio-business-suite`, el subagente `unidad-02-diseno`, las fuentes de contexto de la empresa y el kit inicial de redes sociales.

## Estructura

- `web/`: sitio corporativo estático (HTML5, CSS y JavaScript mínimo, sin framework ni build). Ver `web/README.md` para vista previa, verificación y pendientes de lanzamiento.
- `social/`: kit de redes para `@more58studio` (guía de configuración de perfiles, avatares, calendario de 30 días y guiones de los primeros videos). Ver `social/README.md`.
- `.opencode/skills/58studio-business-suite/SKILL.md`: skill de negocio, web y crecimiento para OpenCode.
- `.opencode/agents/unidad-02-diseno.md`: subagente de diseño y auditoría UX/UI.
- `shared/58studio-growth/references/`: contexto de empresa, estrategia de negocio, principios UX, checklist web/SEO, marketing y benchmark de referentes.
- `shared/58studio-growth/assets/source-documents/Presentacion_Corporativa_58Studio.pdf`: PDF corporativo, fuente principal.
- `shared/58studio-growth/assets/brand/`: logotipo e isotipo originales.
- `install-to-project.ps1`: instalador del kit OpenCode en otro proyecto.
- `kit-manifest.json`: inventario del kit.

## Web local

Vista previa desde la raíz del repositorio:

```powershell
python -m http.server 8098 --directory web
```

Abre `http://127.0.0.1:8098/`. Páginas: `index.html`, `servicios.html`, `portafolio.html`, `contacto.html` y `404.html`.

- **Estado:** solo local, no publicada. El despliegue previsto es en Vercel cuando lo autorices; no hay credenciales ni configuración de despliegue en el repo.
- **Contacto:** `more58studio@gmail.com` como único canal público, con CTA “Hablemos de tu proyecto”. Sin WhatsApp ni formulario.
- **Contenido:** oferta de entrada “Web profesional para tu negocio”; COMARDICA y Ross Pastry como proyectos web entregados con capturas reales tomadas el 14-12-2026; FalconSync como proyecto académico colaborativo.
- **Bloqueos antes de publicar:** páginas legales (aviso legal, privacidad y cookies; el usuario indicó que por ahora no se harán), dominio definitivo para canonical/`og:url`/`og:image`/`sitemap.xml`, decisión de analítica y autorización de despliegue. Ver `web/README.md`.

## Redes sociales

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`

El usuario creó las cuentas y conserva el control de accesos, MFA y publicación. En `social/` están el avatar derivado del isotipo original, la guía de configuración de perfil, los borradores de bio, el plan de contenido de 30 días, los guiones de los tres primeros videos, las escenas reproducibles y los borradores MP4 en `social/exports/` (1080×1920, 30 fps, sin voz ni música) con sus portadas. Nada se publica ni se programa automáticamente; cada pieza requiere aprobación y publicación manual.

## Uso en OpenCode

Abre OpenCode en esta carpeta. La skill se descubre en `.opencode/skills/58studio-business-suite/SKILL.md` (ID `58studio-business-suite`) y el subagente en `.opencode/agents/unidad-02-diseno.md`.

Si la sesión no los detecta, recarga o reinicia OpenCode. Ejemplos de invocación:

- “Usa la skill 58studio-business-suite en modo web y actualiza la web de +58Studio.”
- “Usa la skill 58studio-business-suite en modo social-plan y prepara el calendario de contenido.”
- “Usa la skill 58studio-business-suite en modo content y redacta el próximo video.”
- “Delega la auditoría visual en unidad-02-diseno.”

Modos disponibles: `business-review`, `web`, `ux-review`, `seo-launch`, `social-plan`, `content` y `video`.

La skill lee sus fuentes con rutas relativas a `shared/`; mantén esa carpeta en la raíz del repositorio.

## Instalación en otro proyecto

Desde la raíz de este repo:

```powershell
.\install-to-project.ps1 -ProjectRoot "C:\ruta\del\proyecto"
```

Si PowerShell bloquea la ejecución de scripts por su política de ejecución, ejecútalo solo para esa sesión con:

```powershell
powershell -ExecutionPolicy Bypass -File .\install-to-project.ps1 -ProjectRoot "C:\ruta\del\proyecto"
```

El instalador copia `.opencode/` y `shared/` a la raíz del proyecto destino. Si un archivo ya existe, crea una copia `.58studio-backup` antes de sobrescribirlo. No instala nada globalmente.

Para usar `unidad-02-diseno` en todos los proyectos, copia `.opencode/agents/unidad-02-diseno.md` a `~/.config/opencode/agents/unidad-02-diseno.md`. En proyectos distintos a +58Studio, el agente debe aplicar la biblioteca UX de forma general y no imponer la marca +58Studio.

## Repositorio remoto

- `origin`: `https://github.com/Isaacoronam/-58STUDIO` (público, rama `main`).
- No subir secretos, `.env`, capturas privadas ni datos personales. Las capturas de portafolio corresponden a sitios públicos y fueron autorizadas por el usuario.

## Fuentes y límites

- El PDF y los PNG se adjuntan como contexto; no se sube ningún repositorio de terceros ni se incorporan sus assets.
- Los repos de Instagram/TikTok/MoneyPrinterTurbo se citan para inspección y patrones de flujo. Revisa licencias, cambios y versiones antes de instalar o reutilizar código.
- `more58studio@gmail.com` es el contacto público confirmado y el correo de alta de redes; no se publicó ningún otro correo.
- No se añadió número de WhatsApp, dominio, teléfono, RIF, razón social, Google Analytics ID, cookies no esenciales ni datos legales inventados.
- Los textos legales requieren datos reales y revisión jurídica en las jurisdicciones aplicables; no se crearon todavía y son bloqueo de lanzamiento.
- La skill prepara y verifica. No crea cuentas ni publica contenido automáticamente; el titular mantiene control de accesos y aprueba publicaciones.

## Actualización

- Referentes y canales verificados el 14-12-2026 en `shared/58studio-growth/references/creator-benchmark.md`.
- La skill contiene una revisión inicial de los recursos enlazados a fecha 14-12-2026. Revalidar periódicamente documentación oficial, perfiles de referencia y versiones antes de tomar decisiones técnicas o de marketing.
