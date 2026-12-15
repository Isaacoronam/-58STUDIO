# Kit de redes sociales — +58Studio

Cuentas oficiales creadas por el usuario el 14-12-2026 con el correo `more58studio@gmail.com`:

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`

El usuario conserva el control de accesos, MFA y publicación. Este kit no guarda contraseñas, códigos OTP ni cookies de sesión. Nada se publica ni se programa automáticamente: cada pieza requiere revisión y aprobación humana.

## Contenido del kit

- `setup-cuentas.md`: checklist paso a paso para completar ambos perfiles (avatar, nombre, bio, categoría, contacto, MFA y highlights), con las bios finales de 104/150 y 71/80 caracteres.
- `content-plan-30d.md`: pilares, cadencia sostenible, calendario, tabla de métricas y registro de aprobaciones.
- `videos/01-ross-pastry.md`: guion completo del primer video (demostración real de Ross Pastry).
- `videos/02-comardica.md`: guion del segundo video (demostración real de COMARDICA).
- `videos/03-tres-senales-web.md`: guion del tercer video (pieza educativa).
- `assets/avatar-58studio-cream-1080.png`: avatar principal 1080×1080, derivado del isotipo original sin redibujarlo, sobre crema.
- `assets/avatar-58studio-charcoal-1080.png`: variante sobre carbón para fondos oscuros.
- `videos/scenes/`: escenas HTML/CSS reproducibles que generan los borradores (1080×1920, 30 fps). Usan fuentes y capturas del propio repositorio; no requieren servicios externos.
- `audio/README.md`: pipeline Earshot + Real SFX + Openverse, licencias, comandos y QA.
- `audio/CREDITS.md`: registro de audios de terceros y licencias.
- `audio/QA-15-12-2026.md`: medición técnica, hallazgos de Earshot y checklist de revisión humana.
- `exports/`: videos verticales 1080×1920, H.264/MP4, 30 fps:
  - `01-ross-pastry.mp4` (31 s, con audio) + `01-ross-pastry-portada.jpg`.
  - `02-comardica.mp4` (31,2 s, con audio) + `02-comardica-portada.jpg`.
  - `03-tres-senales-web.mp4` (34 s, con audio) + `03-tres-senales-web-portada.jpg`.
  - `*-borrador.mp4`: versión visual sin audio, conservada como respaldo de montaje.

Los MP4 con audio están mezclados y medidos; falta la revisión auditiva y la aprobación humana antes de publicar. Los créditos están en `audio/CREDITS.md`.

## Cómo se regenera un borrador

1. Servir la raíz del repositorio por HTTP.
2. Capturar la escena con Playwright cuadro a cuadro usando `window.renderFrame(t)` y `window.DURATION`.
3. Codificar la secuencia con FFmpeg/libx264 en 1080×1920, 30 fps, yuv420p.
4. Diseñar el audio con los cues de las escenas: Real SFX coloca sonidos reales; Earshot fabrica o mide lo que falte; Openverse aporta audios CC0/PD/CC BY.
5. Muxear el audio, medir loudness (referencia ~−14 LUFS si hay música/voz; pico ≤ −1 dBTP) y revisar sincronía, clics y niveles. En piezas solo SFX se prioriza la dinámica y no se fuerza −14 LUFS.
6. Documentar créditos y estado en `audio/CREDITS.md` y `content-plan-30d.md`.

El guion con voz en off queda en `videos/` por si el fundador decide grabar su voz y sumarla en edición.

## Reglas editoriales

- Tema cerrado: sistemas y tecnología aplicados a negocios (desarrollo web, software, automatización, UX, rendimiento, seguridad básica, mantenimiento y educación digital). Nada de lifestyle genérico ni promesas de ingresos.
- Veracidad: no inventar clientes, métricas, testimonios, precios, plazos, resultados ni certificaciones. COMARDICA y Ross Pastry son proyectos web entregados; FalconSync es académico colaborativo.
- Marcas: +58Studio es la empresa, +58CODE la división activa y +58VISUAL una línea futura marcada “Próximamente”.
- Referentes: usar patrones de los canales verificados en `shared/58studio-growth/references/creator-benchmark.md` (revisión 14-12-2026). No copiar guiones, edición, branding, voz, prompts, precios, métricas ni funnels.
- Derechos: usar capturas propias autorizadas, recursos propios o material con licencia. No usar música de YouTube ni audio sin licencia dentro del video; el usuario puede añadir audio de la biblioteca oficial de la plataforma al publicar.
- Audio de terceros: solo CC0, dominio público o CC BY; nunca NC, ND o SA. Registrar título, autor, enlace y licencia.
- Voz: recomendada la voz real del fundador con consentimiento propio. No clonar voces ajenas.
- CTA único por pieza: principalmente “Hablemos de tu proyecto” → `more58studio@gmail.com`. No hay WhatsApp ni web publicada todavía; no inventar enlaces.
- Publicación manual: el usuario sube el video, elige portada, añade caption, créditos si aplican y responde comentarios. Si añade audio en la app, verificar que sea de la biblioteca licenciada de la plataforma.
