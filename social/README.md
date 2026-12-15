# Kit de redes sociales — +58Studio

Cuentas oficiales creadas por el usuario el 14-12-2026 con el correo `more58studio@gmail.com`:

- Instagram: `https://www.instagram.com/more58studio/`
- TikTok: `https://www.tiktok.com/@more58studio`

El usuario conserva el control de accesos, MFA y publicación. Este kit no guarda contraseñas, códigos OTP ni cookies de sesión. Nada se publica ni se programa automáticamente: cada pieza requiere revisión y aprobación humana.

## Contenido del kit

- `setup-cuentas.md`: checklist paso a paso para completar ambos perfiles (avatar, nombre, bio, categoría, contacto, MFA y highlights).
- `content-plan-30d.md`: pilares, cadencia sostenible, calendario de 30 días, tabla de métricas y registro de aprobaciones.
- `videos/01-ross-pastry.md`: guion completo del primer video (demostración real de Ross Pastry).
- `videos/02-comardica.md`: guion del segundo video (demostración real de COMARDICA).
- `videos/03-tres-senales-web.md`: guion del tercer video (pieza educativa).
- `assets/avatar-58studio-cream-1080.png`: avatar principal 1080×1080, derivado del isotipo original sin redibujarlo, sobre crema.
- `assets/avatar-58studio-charcoal-1080.png`: variante sobre carbón para fondos oscuros.
- `videos/scenes/`: escenas HTML/CSS reproducibles que generan los borradores (1080×1920, 30 fps). Usan fuentes y capturas del propio repositorio; no requieren servicios externos.
- `exports/`: borradores renderizados en vertical 1080×1920, H.264/MP4, 30 fps y **sin voz ni música** (texto en pantalla y subtítulos visuales):
  - `01-ross-pastry-borrador.mp4` (31 s) + `01-ross-pastry-portada.jpg`.
  - `02-comardica-borrador.mp4` (31,2 s) + `02-comardica-portada.jpg`.
  - `03-tres-senales-web-borrador.mp4` (34 s) + `03-tres-senales-web-portada.jpg`.

Para regenerar un borrador: servir la raíz del repositorio por HTTP y capturar la escena con Playwright cuadro a cuadro (`window.renderFrame(t)`), luego codificar la secuencia JPEG con ffmpeg/libx264. El guion con voz en off queda en `videos/` por si el fundador decide grabar su voz y sumarla en edición.

## Reglas editoriales

- Tema cerrado: sistemas y tecnología aplicados a negocios (desarrollo web, software, automatización, UX, rendimiento, seguridad básica, mantenimiento y educación digital). Nada de lifestyle genérico ni promesas de ingresos.
- Veracidad: no inventar clientes, métricas, testimonios, precios, plazos, resultados ni certificaciones. COMARDICA y Ross Pastry son proyectos web entregados; FalconSync es académico colaborativo.
- Referentes: usar patrones de los canales verificados en `shared/58studio-growth/references/creator-benchmark.md` (revisión 14-12-2026). No copiar guiones, edición, branding, voz, prompts, precios, métricas ni funnels.
- Derechos: usar capturas propias autorizadas, recursos propios o material con licencia. No usar música de YouTube ni audio sin licencia dentro del video; el usuario puede añadir audio de la biblioteca oficial de la plataforma al publicar.
- Voz: recomendada la voz real del fundador con consentimiento propio. No clonar voces ajenas.
- CTA único por pieza: principalmente “Hablemos de tu proyecto” → `more58studio@gmail.com`. No hay WhatsApp ni web publicada todavía; no inventar enlaces.
- Publicación manual: el usuario sube el video, elige portada, añade caption y responde comentarios. Si añade audio en la app, verificar que sea de la biblioteca licenciada de la plataforma.
