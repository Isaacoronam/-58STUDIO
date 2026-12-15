# +58Studio

Repositorio de trabajo de **+58Studio** para desarrollar su presencia digital, su marca y su propuesta empresarial con **OpenCode**.

Incluye la web corporativa local (todavía sin publicar), la skill `58studio-business-suite`, la skill `social-growth-review`, diez subagentes de OpenCode, las fuentes de contexto de la empresa, el kit de redes y el pipeline de video con voz sintética local, música CC0 y SFX licenciados.

## Estructura

- `web/`: sitio corporativo estático (HTML5, CSS y JavaScript mínimo, sin framework ni build). Ver `web/README.md`.
- `social/`: kit de redes para `@more58studio` (perfiles, avatares, plan diario, guía de hooks, generador local, guiones, escenas Chamibot, borradores y videos). Ver `social/README.md`.
- `social/audio/`: pipeline de voz Piper TTS + música CC0 + SFX con Real SFX/Openverse, comandos, licencias, créditos y QA.
- `social/audio/voice/`: instalación local de Piper (fuera del repo), muestras de 3 voces, plan y reporte de narración.
- `social/publisher/`: publicador local para APIs oficiales gratuitas de TikTok e Instagram (app de TikTok creada y callback publicado; pendientes Client Secret/OAuth, app de Meta y aprobaciones), cola semanal, aprobaciones y programador de Windows.
- `social/tools/`: scripts reproducibles para generar Chamibot, renderizar escenas, voz, música, cues, mezcla, borradores, cola, QA y herramientas de revisión en español (`hookscore_es.py`, `beats_es.py`, `caption_lint_es.py`, `estilo_es.py`).
- `.opencode/skills/58studio-business-suite/SKILL.md`: skill de negocio, web, contenido y video para OpenCode.
- `.opencode/skills/social-growth-review/SKILL.md`: skill de revisión de hooks, guiones, captions y auditoría orgánica A/B/C.
- `.opencode/agents/`: diez subagentes adaptados a +58Studio (auditoría, análisis, arquitectura, diseño, modelado, desarrollo, pruebas, documentación, despliegue y soporte/seguridad).
- `shared/58studio-growth/references/`:
  - `company-profile.md`: fuente de verdad del negocio.
  - `brand-guidelines.md`: marcas, logos, paletas y reglas de uso.
  - `founder-profile.md`: carta, bio y límites de datos del CEO.
  - `business-strategy-advisor.md`, `ux-principles.md`, `web-quality-gate.md`, `social-marketing-playbook.md`, `creator-benchmark.md`, `creator-top-content.md` y `research-sources.md`.
- `shared/58studio-growth/assets/source-documents/Presentacion_Corporativa_58Studio.pdf`: PDF corporativo.
- `shared/58studio-growth/assets/brand/`: originales y wordmarks transparentes de +58Studio, +58CODE y +58VISUAL; carpeta `chamibot/` con la mascota original y sus poses.
- `install-to-project.ps1`: instalador del kit OpenCode en otro proyecto.
- `kit-manifest.json`: inventario del kit.

## Marcas

| Marca | Rol | Estado |
|---|---|---|
| **+58Studio** | Empresa principal; dirección, estrategia y estándares. | Activa |
| **+58CODE** | Tecnología y sistemas: web, software, automatización y soporte. | Activa |
| **+58VISUAL** | Marketing, artes audiovisuales y fotografía. | Próximamente; no es oferta activa |

Los wordmarks deben decir exactamente `+58CODE` y `+58VISUAL`, con sus paletas negro/azul y verde/blanco. Ver `brand-guidelines.md`.

## Web local

Vista previa desde la raíz del repositorio:

```powershell
python -m http.server 8098 --directory web
```

Abre `http://127.0.0.1:8098/`. Páginas: `index.html`, `servicios.html`, `portafolio.html`, `contacto.html` y `404.html`.

- **Estado:** solo local, no publicada. El despliegue previsto es en Vercel cuando lo autorices; no hay credenciales ni configuración de despliegue en el repo.
- **Portada:** +58Studio con misión, visión, valores, sección del CEO (Isaac Martínez, carta y foto), arquitectura de marcas, oferta web, señales, servicios +58CODE, diferenciales, proceso, FAQ y CTA. Sin showcase de portafolio.
- **Portafolio:** COMARDICA y Ross Pastry como proyectos web entregados con capturas reales tomadas el 14-12-2026; FalconSync como proyecto académico colaborativo y sin captura. Solo en `portafolio.html`.
- **Contacto:** `more58studio@gmail.com` como único canal público, con CTA “Hablemos de tu proyecto”. Sin WhatsApp ni formulario.
- **Bloqueos antes de publicar:** páginas legales (aviso legal, privacidad y cookies; el usuario indicó que por ahora no se harán), dominio definitivo para canonical/`og:url`/`og:image`/`sitemap.xml`, decisión de analítica y autorización de despliegue. Ver `web/README.md`.

## Redes sociales

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`
- Handle personal confirmado del CEO: `@isaacoronam__`

El usuario creó las cuentas y conserva el control de accesos, MFA, borradores y publicación. En `social/` están la guía de perfil con las bios finales, los avatares, el plan diario de contenido, la guía de neuroventas y hooks con su generador local, el estilo de video «Chamibot cinético», los guiones y videos de la semana 1 con voz sintética + música CC0 + SFX, la hoja de borradores y el publicador preparado. **Nada se publica ni se programa automáticamente todavía**: faltan las apps gratuitas, el OAuth del usuario y la aprobación humana.

- **Estilo de video:** `social/videos/STYLE-GUIDE.md` (basado en el video de referencia aportado y en `creator-top-content.md`).
- **Chamibot:** mascota original aprobada el 15-12-2026; ver `shared/58studio-growth/assets/brand/chamibot/` y `brand-guidelines.md`.
- **Generador de hooks:** `social/herramientas/generador-hooks.html` (local, sin servidor) + `social/neuroventas-hooks.md` + `social/tools/hooks_es.json`.
- **Borradores y aprobaciones:** `social/drafts/semana-1.md`, `social/publisher/queue.json` y `social/publisher/approvals.json`; videos en `social/exports/videos/`, audios separados en `social/exports/audios/` y portadas en `social/exports/imagenes/`.
- **Publicador oficial:** `social/publisher/README.md` (estado, pasos para TikTok/Meta, OAuth, pruebas en seco, Task Scheduler a las 19:00 America/Caracas).
- **Guía de auditoría TikTok:** `social/tiktok-audit-guide.md` (evidencia A/B/C, plan 30 días, una CTA, sin MCP de pago).

## Audio y video

Pipeline documentado en `social/audio/README.md`:

- **Piper TTS 1.9.1** (`OHF-Voice/piper1-gpl`, MIT): voz sintética offline en español; voz fija `es_ES-davefx-medium` usada siempre en las piezas, instalada fuera del repo (`C:\Users\nexxus\.local\piper-tts`, ~308 MB con 3 voces). Muestras de referencia en `social/audio/voice/muestras-voces.html`. No se clona ninguna voz real.
- **Música CC0:** «Unpretentious Reveal (no drums)» de Drakensson (CC0 1.0), cama instrumental continua con ducking bajo la voz; manifiesto en `social/audio/library/music/manifest.json`.
- **Real SFX** (`github.com/Clipwing/skills`): coloca sonidos reales en el fotograma exacto y mezcla voz + música + SFX; incluye uisfx CC0.
- **Openverse** (`openverse.org`): búsqueda de audios con licencia abierta; el helper local filtra CC0, dominio público y CC BY, y rechaza NC, ND y SA.
- **Earshot** (`github.com/Leonxlnx/earshot`, MIT): disponible para auditoría/medición.

Render 1080×1920, H.264/yuv420p, 30 fps, AAC 48 kHz estéreo. Las 7 piezas de la semana 1 (26,2–30,0 s) están en `social/exports/videos/`, su audio separado en `social/exports/audios/` (MP3 192 kb/s, 48 kHz estéreo) y sus portadas en `social/exports/imagenes/`; audio final **−14,3 a −14,5 LUFS, pico real −1,2 a −1,4 dBTP, sin silencios > 0,8 s**. Créditos en `social/audio/CREDITS.md`; QA en `social/audio/QA-15-12-2026.md`; guiones y reporte de voz en `social/audio/voice/report.json` y `social/videos/semana-1/`. No se usa música de YouTube ni audio sin licencia. La conexión a APIs oficiales está preparada en `social/publisher/`: **OAuth de TikTok Sandbox completado** con token cifrado; aún sin publicación ni cuenta de Instagram conectada (falta app de Meta, aprobación humana, prueba privada y revisión/auditoría de TikTok para publicación pública).

## Uso en OpenCode

Abre OpenCode en esta carpeta. Las skills se descubren en `.opencode/skills/58studio-business-suite/SKILL.md` (ID `58studio-business-suite`) y `.opencode/skills/social-growth-review/SKILL.md` (ID `social-growth-review`); los subagentes en `.opencode/agents/`.

Si la sesión no los detecta, recarga o reinicia OpenCode. Ejemplos:

- “Usa la skill 58studio-business-suite en modo web y actualiza la web de +58Studio.”
- “Usa la skill 58studio-business-suite en modo social-plan y prepara el calendario.”
- “Usa social-growth-review para puntuar estos hooks y revisar los captions de la semana 1.”
- “Delega la auditoría visual en unidad-02-diseno.”
- “Audita los cambios con el subagente auditor.”

Modos disponibles: `business-review`, `web`, `ux-review`, `seo-launch`, `social-plan`, `content` y `video`.

Los agentes leen `README.md`, los READMEs de área y `shared/58studio-growth/references/`. Mantén esas rutas en la raíz del repositorio.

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

Para usar los agentes en todos los proyectos, copia los archivos de `.opencode/agents/` a `~/.config/opencode/agents/`. En proyectos distintos a +58Studio, cada agente debe aplicar la metodología general sin imponer la marca +58Studio.

## Repositorio remoto

- `origin`: `https://github.com/Isaacoronam/-58STUDIO` (público, rama `main`).
- No subir secretos, `.env`, capturas privadas, CV, datos personales ni audio sin licencia documentada. Las capturas de portafolio corresponden a sitios públicos y fueron autorizadas por el usuario.

## Fuentes y límites

- El PDF y los PNG originales se conservan como contexto; no se sube ningún repositorio de terceros ni se incorporan sus assets.
- Los repos de Instagram/TikTok, Earshot, Real SFX, Remotion, HyperFrames e IT Reelsmaker se citan para inspección y patrones de flujo. Las adaptaciones MIT de `Jakeschincariol/instagram-agent-skill` y `aronhy/tiktok-agent-skills` están atribuidas en `social/tools/THIRD-PARTY-NOTICES.md`; revisa licencias, cambios y versiones antes de instalar o reutilizar código.
- `more58studio@gmail.com` es el contacto público confirmado y el correo de alta de redes.
- No se añadió número de WhatsApp, dominio, teléfono, RIF, razón social, Google Analytics ID, cookies no esenciales ni datos legales inventados.
- Los textos legales requieren datos reales y revisión jurídica en las jurisdicciones aplicables; no se crearon todavía y son bloqueo de lanzamiento.
- La skill y los agentes preparan y verifican. No crean cuentas, no publican contenido por iniciativa propia y no despliegan automáticamente. El publicador local solo actúa con aprobación humana explícita y OAuth oficial configurado por el usuario; no automatiza DMs, comentarios ni interacciones.

## Actualización

- Referentes y canales verificados el 14-12-2026 en `shared/58studio-growth/references/creator-benchmark.md`; videos de mayor señal pública localizados y analizados el 15-12-2026 en `creator-top-content.md` (Instagram sin métricas verificables sin sesión; pendiente).
- Chamibot fue aprobado por el usuario el 15-12-2026; guía de uso en `brand-guidelines.md`.
- El 15-12-2026 se corrigió el audio de la semana 1 con voz sintética Piper TTS + cama musical CC0 + SFX, masterizado a ~−14 LUFS / ≤−1 dBTP, y se preparó el publicador oficial local (`social/publisher/`) sin conectar cuentas todavía. Se adaptaron herramientas de revisión en español con atribución MIT (`social/tools/THIRD-PARTY-NOTICES.md`).
- Herramientas de audio y skills revisadas el 15-12-2026. Revalidar documentación oficial, licencias y versiones antes de tomar decisiones técnicas o de marketing.
