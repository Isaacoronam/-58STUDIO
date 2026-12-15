# Plan de contenido — 30 días

**Marca:** +58Studio / +58CODE
**Canales:** Instagram `@more58studio` y TikTok `@more58studio`
**Preparación:** 15 de diciembre de 2026.
**Estado:** primera semana producida como borradores con voz sintética + música CC0 + SFX; cada pieza requiere revisión humana, aprobación y publicación (manual o vía API oficial cuando se configure `social/publisher/`).

## 1. Objetivo y público

- **Objetivo:** dar a conocer +58Studio como estudio de desarrollo web, software y automatización para negocios, y abrir conversaciones comerciales por correo (`more58studio@gmail.com`).
- **Público inicial:** dueños de pymes, comercios y emprendimientos hispanohablantes (Venezuela y LatAm) que ya venden o tienen una operación real y necesitan ordenar su presencia digital.
- **Oferta de entrada:** “Web profesional para tu negocio”; software, automatización y mantenimiento como módulos evaluados según alcance.
- **Regla:** Instagram y TikTok son canales de descubrimiento y educación; no sustituyen la web ni son fuente de verdad sobre la empresa.

## 2. Pilares editoriales y grilla semanal

| Día | Pilar | Enfoque |
|---|---|---|
| Lunes | Demostrar | Proyecto o pantalla real |
| Martes | Educar | Concepto técnico aplicado al negocio |
| Miércoles | Resolver | Problema concreto de una pyme |
| Jueves | Construir en público | Proceso o decisión real de +58Studio |
| Viernes | Desmitificar | Mito, error frecuente o límite real |
| Sábado | Demo corta / serie | Pieza de refuerzo con hook fuerte |
| Domingo | Mito o error + CTA | Cierre educativo con llamada a la acción |

## 3. Cadencia y formato

- **1 video por día, lunes a domingo** (7 piezas semanales). La producción se organiza por lotes semanales; se publica una pieza por día a las 19:00 America/Caracas (UTC-4), manualmente o con la API oficial tras aprobar.
- **Inicio:** miércoles 16-12-2026; el primer ciclo cubre miércoles 16 a martes 22.
- **Duración:** 26,2–30,0 s con voz sintética; una sola idea por pieza.
- **Formato:** vertical 1080×1920, H.264/yuv420p, 30 fps, AAC 48 kHz estéreo, con subtítulos cinéticos, Chamibot como anfitrión y narración con voz sintética local.
- **Estilo obligatorio:** `social/videos/STYLE-GUIDE.md`.
- **Audio:** voz sintética Piper TTS local (`es_ES-davefx-medium`) + cama musical CC0 («Unpretentious Reveal (no drums)» de Drakensson) con ducking + SFX CC0/uisfx; mezcla a ~−14 LUFS y pico ≤ −1 dBTP, sin silencios largos. Créditos en `social/audio/CREDITS.md`; QA en `social/audio/QA-15-12-2026.md`.
- **CTA único por pieza:** normalmente “Hablemos de tu proyecto” → `more58studio@gmail.com`; en piezas educativas puede usarse seguimiento, sin mezclar dos CTA.
- **Publicación:** manual mientras no se completen apps/OAuth; `social/publisher/` deja preparada la API oficial gratuita de TikTok e Instagram con aprobación humana en `approvals.json`. Captions y checklists en `social/drafts/semana-1.md`.

## 4. Primera semana (16–22 dic 2026)

| Fecha | Día | Pilar | Pieza | Hook | CTA | Archivo | Estado |
|---|---|---|---|---|---|---|---|
| 16-12-2026 | Miércoles | Resolver | Vendes por Instagram y en Google no apareces | “Vendes por Instagram. En Google no apareces.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-16-vendes-por-instagram.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 17-12-2026 | Jueves | Construir en público | De PDF corporativo a web local | “Teníamos un PDF corporativo. Lo convertimos en esta web.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-17-de-pdf-a-web.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 18-12-2026 | Viernes | Desmitificar | ¿Tu negocio necesita IA? Quizá primero ordenar un formulario | “La IA no arregla el desorden: lo acelera.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-18-ia-o-formulario.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 19-12-2026 | Sábado | Demo | Ross Pastry: pedir sin mil mensajes | “Así se ve una web pensada para pedir sin mil mensajes.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-19-ross-pastry-demo.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 20-12-2026 | Domingo | Mito / error + CTA | Una web bonita que no explica qué vendes es solo un adorno | “Un adorno no te consigue clientes.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-20-web-bonita.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 21-12-2026 | Lunes | Demostrar | COMARDICA: dos caminos claros en una web | “Dos negocios. Dos caminos claros en una sola web.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-21-comardica-demo.mp4` | Borrador manual listo; pendiente revisión humana y publicación |
| 22-12-2026 | Martes | Educar | ¿Qué es una API y cómo sirve a tu negocio? | “Piensa en el mesero entre tu web y tu negocio.” | `more58studio@gmail.com` | `social/exports/videos/2026-12-22-que-es-una-api.mp4` | Borrador manual listo; pendiente revisión humana y publicación |

**Guiones individuales:** `social/videos/semana-1/<slug>.md`.
**Portadas:** `social/exports/imagenes/<slug>-portada.jpg`.
**Hoja de captions y checklist:** `social/drafts/semana-1.md`.

## 5. Backlog propuesto para las semanas 2–4 (por producir)

Semana 2 (23–29 dic): qué incluye el mantenimiento web · 3 errores al pedir una web · cómo elegir entre web, sistema o automatización · cómo ordenamos un catálogo digital · una web rápida no es la que más pesa · detrás de una entrega real · mito: “necesito una app para empezar”.

Semana 3 (30 dic–5 ene): qué debe responder tu web antes de que te escriban · formulario vs. mensaje directo · cómo se conecta tu web con tu correo · qué es un dominio y por qué importa · construir en público: decisiones de portada · demo de una página de servicios · error: publicar sin revisar el celular.

Semana 4 (6–12 ene): cómo saber si tu web está trabajando para ti · automatizar sin perder el control · qué datos necesita una automatización · proceso real de pruebas antes de entregar · mito: “más botones = mejor web” · demo de sección de preguntas frecuentes · CTA: ordenar tu presencia digital antes de invertir en publicidad.

Cada semana se elige con el generador de hooks (`social/herramientas/generador-hooks.html`) y se produce por lotes siguiendo el estilo Chamibot.

## 6. Proceso de producción por pieza

1. Elegir tema, pilar, público y una oferta/beneficio real.
2. Generar 10 hooks con el generador y seleccionar el más claro y verificable.
3. Escribir guion visual, narración hablada, subtítulos y captions en `social/videos/scenes/videos-data.js`.
4. Renderizar con `social/tools/render_videos.js` (Playwright + Edge + FFmpeg).
5. Generar cues (`build_audio_cues.js`), voz (`build_voice_plan.js` + `build_voice.py`), cama musical (`prepare_music.py`) y mezclar con `build_audio.py` (Real SFX + voz + música con ducking).
6. Medir loudness, picos, silencios y sincronía; regenerar créditos y QA con `build_credits_qa.py`.
7. Revisar hooks, tiempos y captions con `hookscore_es.py`, `beats_es.py`, `caption_lint_es.py` y `estilo_es.py`; actualizar borradores y cola con `build_drafts.js`.
8. Revisión humana: escuchar con voz/música/SFX, ver con y sin sonido, revisar portada, ortografía, datos y CTA. Registrar aprobación en `social/publisher/approvals.json`.
9. Subida manual como borrador o publicación vía API oficial tras configurar apps/OAuth; revisar métricas con evidencia A/B/C (`social/tiktok-audit-guide.md`).

## 7. Métricas y aprendizaje

Registrar a las 48 horas y a los 7 días de publicar. Comparar contra la propia línea base, no contra cuentas de otros tamaños.

| Fecha | Pieza | Plataforma | Vistas | Retención | Finalización | Guardados | Compartidos | Comentarios | Visitas al perfil | Clics / correos | Aprendizaje |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | 16-12 | IG / TT | | | | | | | | | |
| | 17-12 | IG / TT | | | | | | | | | |
| | 18-12 | IG / TT | | | | | | | | | |
| | 19-12 | IG / TT | | | | | | | | | |
| | 20-12 | IG / TT | | | | | | | | | |
| | 21-12 | IG / TT | | | | | | | | | |
| | 22-12 | IG / TT | | | | | | | | | |

Preguntas de análisis: ¿qué hook retuvo más?, ¿qué pieza generó guardados o compartidos?, ¿llegaron correos?, ¿qué tema repetir con otro ángulo? No optimizar solo por seguidores.

## 8. Registro de aprobaciones

| Pieza | Versión | Guion | Video | Fecha | Observaciones |
|---|---|---|---|---|---|
| 16-12 · Resolver | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 17-12 · Construir | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 18-12 · Desmitificar | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 19-12 · Ross Pastry | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 20-12 · Mito/error | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 21-12 · COMARDICA | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |
| 22-12 · API | 1 | Pendiente | Borrador listo | | Revisión humana pendiente |

Publicación, programación, respuestas a comentarios y mensajes directos: solo con acción explícita del usuario. El publicador `social/publisher/` no publica nada sin aprobación marcada y OAuth oficial completado por el usuario.
