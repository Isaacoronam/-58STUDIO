# Kit de redes sociales — +58Studio

Cuentas oficiales creadas por el usuario el 14-12-2026 con el correo `more58studio@gmail.com`:

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`

El usuario conserva el control de accesos, MFA, borradores y publicación. Este kit no guarda contraseñas, códigos OTP ni cookies de sesión. **Nada se publica ni se programa automáticamente todavía**: cada pieza requiere revisión humana. El publicador oficial local (`social/publisher/`) está preparado y probado en seco; la app de TikTok ya está creada y el callback publicado en `https://isaacoronam.github.io/58studio-callback/`, pero faltan Client Secret/OAuth, la app de Meta y las aprobaciones.

## Contenido del kit

- `setup-cuentas.md`: checklist para completar ambos perfiles (avatar, nombre visible, bio, categoría, contacto, MFA y enlaces). Bios finales: Instagram 104/150 y TikTok 71/80.
- `content-plan-30d.md`: pilares, cadencia diaria (lunes a domingo), primera semana 16–22 dic 2026, backlog y registro de aprobaciones.
- `neuroventas-hooks.md`: guía de hooks de 3 segundos, disparadores psicológicos éticos, estructura de guion de 26 s, CTA y 10 plantillas rellenables.
- `herramientas/generador-hooks.html`: herramienta local (sin servidor ni conexión) que convierte tus ideas en 10 hooks y guiones de 26 s. Ábrela desde la raíz con `python -m http.server 8099` o directamente en el navegador.
- `drafts/semana-1.md`: hoja única para copiar/pegar captions de Instagram y TikTok, rutas de video/portada, horario objetivo y checklist; generada por `tools/build_drafts.js`.
- `publisher/`: publicador local para APIs oficiales gratuitas de TikTok e Instagram (`publisher.py`, `queue.json`, `approvals.json`, `setup_scheduler.ps1`, pruebas y `README.md`). Sin tokens conectados todavía.
- `tiktok-audit-guide.md`: auditoría orgánica con evidencia A/B/C, plan de 30 días y embudo de una sola CTA (adaptado de `aronhy/tiktok-agent-skills`, MIT, sin KSS MCP).
- `tools/THIRD-PARTY-NOTICES.md`: atribución MIT de las herramientas adaptadas de Instagram/TikTok.
- `videos/STYLE-GUIDE.md`: estilo visual y de audio «Chamibot cinético» (voz sintética + música CC0 + SFX).
- `videos/semana-1/`: guiones individuales de las 7 piezas con narración hablada, subtítulos y checklists.
- `videos/scenes/`: motor de escenas HTML/CSS/JS.
  - `scene.html`: reproductor de una pieza (`scene.html?v=<slug>`).
  - `videos-data.js`: textos, escenas, animaciones, `VOICE_CONFIG`, narración y captions de las 7 piezas.
  - `player.js`: motor determinista (`window.renderFrame(t)` y `window.DURATION`); deriva los subtítulos de `voice.segments`.
  - `video.css`: sistema visual, tipografía, tarjetas, Chamibot y subtítulos cinéticos.
- `assets/avatar-58studio-cream-1080.png` y `assets/avatar-58studio-charcoal-1080.png`: avatares derivados del isotipo.
- `assets/tiktok-app-icon-1024.png`: icono 1024×1024 para la app de TikTok for Developers (isotipo oficial sobre fondo crema `#F4EBDD`).
- `assets/captures/`: capturas reales autorizadas de Ross Pastry y COMARDICA usadas en las piezas de demo.
- `assets/screens/web-home-desktop.webp` y `web-home-mobile.webp`: capturas de la web local de +58Studio para la pieza «Construir en público».
- `audio/README.md`: pipeline Piper TTS + música CC0 + Real SFX/Openverse, comandos y licencias.
- `audio/voice/`: notas de instalación de Piper (fuera del repo), muestras de 3 voces (`muestras-voces.html`), `plan.json` y `report.json`.
- `audio/CREDITS.md`: créditos de voz, música y audios de terceros usados en la semana 1.
- `audio/QA-15-12-2026.md`: medición técnica (LUFS, pico real, LRA, silencios, voz) y checklist de revisión humana.
- `audio/cues/`: listas de eventos de sonido por pieza (entrada para Real SFX).
- `audio/library/`: manifiestos de audios Openverse y de la música CC0 (los MP3 no se versionan).
- `exports/videos/`: videos finales 1080×1920, H.264/yuv420p, 30 fps, AAC 48 kHz; `exports/audios/`: audio final separado en MP3 192 kb/s, 48 kHz estéreo; `exports/imagenes/`: portadas JPG 1080×1920.

## Primera semana (16–22 dic 2026)

| Fecha | Pilar | Pieza | Video | Portada |
|---|---|---|---|---|
| 16-12 | Resolver | Vendes por Instagram y en Google no apareces | `exports/videos/2026-12-16-vendes-por-instagram.mp4` | `exports/imagenes/2026-12-16-vendes-por-instagram-portada.jpg` |
| 17-12 | Construir en público | De PDF corporativo a web local | `exports/videos/2026-12-17-de-pdf-a-web.mp4` | `exports/imagenes/2026-12-17-de-pdf-a-web-portada.jpg` |
| 18-12 | Desmitificar | ¿Tu negocio necesita IA? Quizá primero ordenar un formulario | `exports/videos/2026-12-18-ia-o-formulario.mp4` | `exports/imagenes/2026-12-18-ia-o-formulario-portada.jpg` |
| 19-12 | Demo | Ross Pastry: pedir sin mil mensajes | `exports/videos/2026-12-19-ross-pastry-demo.mp4` | `exports/imagenes/2026-12-19-ross-pastry-demo-portada.jpg` |
| 20-12 | Mito / error + CTA | Una web bonita que no explica qué vendes es solo un adorno | `exports/videos/2026-12-20-web-bonita.mp4` | `exports/imagenes/2026-12-20-web-bonita-portada.jpg` |
| 21-12 | Demostrar | COMARDICA: dos caminos claros en una web | `exports/videos/2026-12-21-comardica-demo.mp4` | `exports/imagenes/2026-12-21-comardica-demo-portada.jpg` |
| 22-12 | Educar | ¿Qué es una API y cómo sirve a tu negocio? | `exports/videos/2026-12-22-que-es-una-api.mp4` | `exports/imagenes/2026-12-22-que-es-una-api-portada.jpg` |

Las 7 piezas están renderizadas como borradores con voz sintética local + música CC0 + SFX (26,2–30,0 s; ~−14 LUFS; pico ≤ −1 dBTP). Su estado, mediciones y créditos se documentan en `audio/QA-15-12-2026.md`, `audio/CREDITS.md` y `audio/voice/report.json`. **No se publicaron.**

## Cómo se regenera una pieza

Requisitos locales: Python, Piper TTS instalado fuera del repo (`~/.local/piper-tts`), Edge, `playwright-core`, FFmpeg 9.1 y Real SFX. El detalle está en `audio/README.md`.

```powershell
# 1. Servir la raíz del repositorio en 8099 (dejar corriendo)
python -m http.server 8099 --bind 127.0.0.1

# 2. Renderizar cuadros, video silencioso y portada
$env:NODE_PATH = "C:\Users\nexxus\MisProyectos\FalconSYNC\projects\frontend\node_modules"
$env:FFMPEG = "C:\Users\nexxus\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
node social/tools/render_videos.js

# 3. Cues, plan de voz, voz, música y mezcla (voz + música con ducking + SFX)
node social/tools/build_audio_cues.js
node social/tools/build_voice_plan.js
python social/tools/build_voice.py
python social/tools/prepare_music.py
python social/tools/build_audio.py

# 4. Regenerar guiones, borradores, cola, créditos y QA
python social/tools/build_credits_qa.py
node social/tools/build_drafts.js
```

Para regenerar solo una pieza, añade su slug al final de `render_videos.js`, `build_voice.py`, `prepare_music.py` o `build_audio.py`. El render completo tarda varios minutos.

## Revisión antes de publicar

```powershell
python social/tools/hookscore_es.py --hook "Vendes por Instagram. Pero en Google no apareces."
python social/tools/beats_es.py guion.txt --target 29
python social/tools/caption_lint_es.py caption.txt
python social/tools/estilo_es.py caption.txt
python social/publisher/publisher.py publish --due --dry-run --as-of "2026-12-16T23:05:00+00:00"
```

Los captions de la semana 1 pasan `caption_lint_es.py` en estado LISTO (máx. 5 hashtags, una CTA, correo `more58studio@gmail.com`, primera línea ≤125 caracteres). Las piezas siguen con aprobación humana en `false` hasta que el usuario las revise.

## Reglas editoriales

- Tema cerrado: sistemas y tecnología aplicados a negocios (desarrollo web, software, automatización, UX, rendimiento, seguridad básica, mantenimiento y educación digital). Nada de lifestyle genérico ni promesas de ingresos.
- Veracidad: no inventar clientes, métricas, testimonios, precios, plazos, resultados ni certificaciones. COMARDICA y Ross Pastry son proyectos web entregados; FalconSync es académico colaborativo y no se usa en la semana 1.
- Marcas: +58Studio es la empresa, +58CODE la división activa y +58VISUAL una línea futura marcada “Próximamente”.
- Chamibot es la mascota original aprobada el 15-12-2026; no sustituye al CEO ni promete resultados. Ver `brand-guidelines.md`.
- Referentes: usar patrones de `creator-benchmark.md` y `creator-top-content.md`; no copiar guiones, edición, branding, voz, prompts, precios, métricas ni funnels.
- Derechos: usar capturas propias autorizadas, recursos propios o material con licencia permitida. La música de fondo debe ser CC0/PD/CC BY y documentarse; nunca YouTube, tendencias de TikTok ni canciones comerciales.
- Audio de terceros: solo CC0, dominio público o CC BY; nunca NC, ND o SA. Registrar en `audio/CREDITS.md`.
- CTA único por pieza: principalmente “Hablemos de tu proyecto” → `more58studio@gmail.com`. No hay WhatsApp empresarial ni web publicada todavía; no inventar enlaces.
- Publicación: manual mientras no se completen apps/OAuth; el publicador oficial (`social/publisher/`) solo publica piezas aprobadas en `approvals.json`, nunca por iniciativa del agente y sin pedir contraseñas, OTP ni cookies.
