# Kit de redes sociales — +58Studio

Cuentas oficiales creadas por el usuario el 14-12-2026 con el correo `more58studio@gmail.com`:

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`

El usuario conserva el control de accesos, MFA, borradores y publicación. Este kit no guarda contraseñas, códigos OTP ni cookies de sesión. Nada se publica ni se programa automáticamente: cada pieza requiere revisión humana y subida manual.

## Contenido del kit

- `setup-cuentas.md`: checklist para completar ambos perfiles (avatar, nombre visible, bio, categoría, contacto, MFA y enlaces). Bios finales: Instagram 104/150 y TikTok 71/80.
- `content-plan-30d.md`: pilares, cadencia diaria (lunes a domingo), primera semana 16–22 dic 2026, backlog y registro de aprobaciones.
- `neuroventas-hooks.md`: guía de hooks de 3 segundos, disparadores psicológicos éticos, estructura de guion de 26 s, CTA y 10 plantillas rellenables.
- `herramientas/generador-hooks.html`: herramienta local (sin servidor ni conexión) que convierte tus ideas en 10 hooks y guiones de 26 s. Ábrela desde la raíz con `python -m http.server 8099` o directamente en el navegador.
- `drafts/semana-1.md`: hoja única para copiar/pegar captions de Instagram y TikTok, rutas de video/portada y checklist de borrador manual.
- `videos/STYLE-GUIDE.md`: estilo visual «Chamibot cinético» basado en el video de referencia aportado y en el benchmark de referentes.
- `videos/semana-1/`: guiones individuales de las 7 piezas del primer ciclo.
- `videos/scenes/`: motor de escenas HTML/CSS/JS.
  - `scene.html`: reproductor de una pieza (`scene.html?v=<slug>`).
  - `videos-data.js`: textos, escenas, animaciones y captions de las 7 piezas.
  - `player.js`: motor determinista (`window.renderFrame(t)` y `window.DURATION`).
  - `video.css`: sistema visual, tipografía, tarjetas, Chamibot y subtítulos cinéticos.
- `assets/avatar-58studio-cream-1080.png` y `assets/avatar-58studio-charcoal-1080.png`: avatares derivados del isotipo.
- `assets/captures/`: capturas reales autorizadas de Ross Pastry y COMARDICA usadas en las piezas de demo.
- `assets/screens/web-home-desktop.webp` y `web-home-mobile.webp`: capturas de la web local de +58Studio para la pieza «Construir en público».
- `audio/README.md`: pipeline Earshot + Real SFX + Openverse, comandos, licencias y comandos de mezcla.
- `audio/CREDITS.md`: créditos de los audios de terceros usados en la semana 1.
- `audio/QA-15-12-2026.md`: medición técnica, hallazgos y checklist de revisión humana.
- `audio/cues/`: listas de eventos de sonido por pieza (entrada para Real SFX).
- `audio/library/`: manifiestos de los audios Openverse (los MP3 no se versionan por ser CC0 de terceros).
- `exports/`: videos finales 1080×1920, H.264/yuv420p, 30 fps, AAC 48 kHz y portadas JPG.

## Primera semana (16–22 dic 2026)

| Fecha | Pilar | Pieza | Video | Portada |
|---|---|---|---|---|
| 16-12 | Resolver | Vendes por Instagram y en Google no apareces | `exports/2026-12-16-vendes-por-instagram.mp4` | `exports/2026-12-16-vendes-por-instagram-portada.jpg` |
| 17-12 | Construir en público | De PDF corporativo a web local | `exports/2026-12-17-de-pdf-a-web.mp4` | `exports/2026-12-17-de-pdf-a-web-portada.jpg` |
| 18-12 | Desmitificar | ¿Tu negocio necesita IA? Quizá primero ordenar un formulario | `exports/2026-12-18-ia-o-formulario.mp4` | `exports/2026-12-18-ia-o-formulario-portada.jpg` |
| 19-12 | Demo | Ross Pastry: pedir sin mil mensajes | `exports/2026-12-19-ross-pastry-demo.mp4` | `exports/2026-12-19-ross-pastry-demo-portada.jpg` |
| 20-12 | Mito / error + CTA | Una web bonita que no explica qué vendes es solo un adorno | `exports/2026-12-20-web-bonita.mp4` | `exports/2026-12-20-web-bonita-portada.jpg` |
| 21-12 | Demostrar | COMARDICA: dos caminos claros en una web | `exports/2026-12-21-comardica-demo.mp4` | `exports/2026-12-21-comardica-demo-portada.jpg` |
| 22-12 | Educar | ¿Qué es una API y cómo sirve a tu negocio? | `exports/2026-12-22-que-es-una-api.mp4` | `exports/2026-12-22-que-es-una-api-portada.jpg` |

Las 7 piezas están renderizadas como borradores manuales. Su estado, mediciones y créditos se documentan en `audio/QA-15-12-2026.md` y `audio/CREDITS.md`. **No se publicaron.**

## Cómo se regenera una pieza

Requisitos locales: Python para servir el repositorio, Edge, `playwright-core` (instalado en el entorno de trabajo), FFmpeg 9.1 y Real SFX con Python 3.12.

```powershell
# 1. Servir la raíz del repositorio en 8099 (dejar corriendo)
python -m http.server 8099 --bind 127.0.0.1

# 2. Renderizar cuadros, video silencioso y portada
$env:NODE_PATH = "C:\Users\nexxus\MisProyectos\FalconSYNC\projects\frontend\node_modules"
$env:FFMPEG = "C:\Users\nexxus\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
node social/tools/render_videos.js

# 3. Generar cues de audio
node social/tools/build_audio_cues.js

# 4. Mezclar audio con Real SFX y exportar a social/exports/
& "C:\Users\nexxus\.local\bin\python3.12.exe" social/tools/build_audio.py

# 5. Regenerar guiones, hoja de borradores, créditos y QA
node social/tools/build_drafts.js
python social/tools/build_credits_qa.py
```

Para regenerar solo una pieza, añade su slug al final de `render_videos.js` o `build_audio.py`. El render completo tarda varios minutos.

## Reglas editoriales

- Tema cerrado: sistemas y tecnología aplicados a negocios (desarrollo web, software, automatización, UX, rendimiento, seguridad básica, mantenimiento y educación digital). Nada de lifestyle genérico ni promesas de ingresos.
- Veracidad: no inventar clientes, métricas, testimonios, precios, plazos, resultados ni certificaciones. COMARDICA y Ross Pastry son proyectos web entregados; FalconSync es académico colaborativo y no se usa en la semana 1.
- Marcas: +58Studio es la empresa, +58CODE la división activa y +58VISUAL una línea futura marcada “Próximamente”.
- Chamibot es la mascota original aprobada el 15-12-2026; no sustituye al CEO ni promete resultados. Ver `brand-guidelines.md`.
- Referentes: usar patrones de `creator-benchmark.md` y `creator-top-content.md`; no copiar guiones, edición, branding, voz, prompts, precios, métricas ni funnels.
- Derechos: usar capturas propias autorizadas, recursos propios o material con licencia. No usar música de terceros dentro del video; la música opcional se añade al publicar desde la biblioteca oficial de la plataforma.
- Audio de terceros: solo CC0, dominio público o CC BY; nunca NC, ND o SA. Registrar en `audio/CREDITS.md`.
- CTA único por pieza: principalmente “Hablemos de tu proyecto” → `more58studio@gmail.com`. No hay WhatsApp empresarial ni web publicada todavía; no inventar enlaces.
- Publicación manual: el usuario sube el video como borrador, elige portada, añade caption y publica tras aprobar. No conectar APIs ni pedir credenciales en esta etapa.
