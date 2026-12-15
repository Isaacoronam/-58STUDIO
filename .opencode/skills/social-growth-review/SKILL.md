---
name: social-growth-review
description: >-
  Revisa hooks, guiones, captions y el plan semanal de Instagram y TikTok de
  +58Studio con herramientas locales en español (hookscore_es, beats_es,
  caption_lint_es, estilo_es) y auditoría orgánica sin APIs de pago. Úsala
  cuando haya que puntuar hooks, medir tiempos, revisar captions, planificar
  la semana o auditar una cuenta con evidencia A/B/C antes de publicar.
---

# Revisión de crecimiento social — +58Studio

Skill de OpenCode para controlar calidad editorial y planificar contenido orgánico de `@more58studio` en Instagram y TikTok. No publica, no programa, no envía DMs ni comentarios y no pide credenciales. La publicación requiere aprobación humana y, cuando exista API oficial, autorización OAuth del usuario.

## Cuándo usarla

- Antes de producir: elegir y puntuar hooks, armar la hoja de tiempos de un guion.
- Antes de publicar: revisar captions (125 caracteres visibles, hashtags, CTA, correo).
- Cada semana: plan de 7 piezas, checklist de aprobación y auditoría con evidencia A/B/C.
- Al revisar un texto: detectar muletillas de IA o claims vacíos.

## Reglas de +58Studio que no se negocian

- **Veracidad:** no inventes clientes, métricas, testimonios, precios, plazos, certificaciones ni resultados. Ross Pastry y COMARDICA son proyectos entregados; FalconSync es académico colaborativo; la web propia sigue en vista previa local.
- **Una sola CTA:** «Hablemos de tu proyecto» → `more58studio@gmail.com`. Sin WhatsApp empresarial ni enlaces inventados. La web no está publicada.
- **Una idea por pieza:** pilares de `social/content-plan-30d.md`; formato Chamibot cinético de 20–30 s (hasta 35 s en listas).
- **Voz y marca:** voz sintética Piper local ya integrada (`social/audio/voice/README.md`); no clonar voces ajenas. Chamibot no promete resultados ni sustituye al CEO.
- **Licencias:** audio solo CC0, dominio público o CC BY; nunca NC, ND ni SA. Registrar en `social/audio/CREDITS.md`.
- **Hechos vs hipótesis:** todo hallazgo de auditoría lleva evidencia **A** (dato propio/API/captura), **B** (indicio público) o **C** (hipótesis). Un dato faltante es «sin dato», nunca cero.
- **Aprobación humana:** el lote semanal queda como borrador hasta que el usuario lo apruebe. No publiques nada por iniciativa propia.

## Herramientas locales (OpenCode)

Todas viven en `social/tools/`, funcionan offline y están adaptadas a español y +58Studio con atribución MIT en `social/tools/THIRD-PARTY-NOTICES.md`.

1. **Puntuar hooks** — `hookscore_es.py`
   - Uso: `python social/tools/hookscore_es.py --hook "..."` o un archivo con un hook por línea; `--json` para lote.
   - Evalúa longitud, concreción, tensión, carga frontal y dirección al espectador; señala saludos, preámbulos, hashtags y emojis.
   - **Límite:** detecta hooks flojos; no predice vistas ni ganadores (AUC 0.56 en el estudio original). No conviertas el puntaje en promesa.
   - Catálogo de 12 fórmulas en `social/tools/hooks_es.json` y guía ética en `social/neuroventas-hooks.md`.

2. **Hoja de tiempos** — `beats_es.py`
   - Uso: `python social/tools/beats_es.py guion.txt --target 28 --wpm 150`.
   - Estima duración por palabras, marca hook largo (>5 s), beats sin nada concreto y bucles.
   - La duración real de la voz Piper se mide con `build_voice.py`; usa la hoja para planear y el reporte para confirmar.

3. **Revisar captions** — `caption_lint_es.py`
   - Uso: `python social/tools/caption_lint_es.py caption.txt --keywords "web,pymes"`.
   - Muestra los primeros 125 caracteres como en el feed y revisa: 2.200 máx., primera línea, concreción, ≤5 hashtags, hashtags fuera de la ventana, enlaces, **una sola CTA**, emoji, términos de búsqueda y correo confirmado.
   - Un caption con `FAIL` o `WARN` se corrige antes de darlo por listo; si el aviso es deliberado, justifícalo.

4. **Estilo en español** — `estilo_es.py`
   - Uso: `python social/tools/estilo_es.py caption.txt`.
   - Detecta clichés («en el mundo actual», «no es solo X, es Y», «llevar al siguiente nivel»), rayas largas y signos repetidos. Es un filtro, no un sustituto de releer.

## Flujo semanal recomendado

1. Lee `social/content-plan-30d.md`, `social/drafts/semana-1.md` y `social/neuroventas-hooks.md`.
2. Por pieza, propón 2–3 hooks; pásalos por `hookscore_es.py` y elige el más claro y honesto, no solo el de mayor puntaje.
3. Escribe el guion hablado; revisa tiempos con `beats_es.py --target 28`.
4. Redacta captions separados para Instagram y TikTok; pásalos por `caption_lint_es.py` y `estilo_es.py`. Máximo 5 hashtags, una CTA, correo `more58studio@gmail.com`.
5. Registra el lote como borrador y pide aprobación humana. Solo tras aprobar se produce/publica.
6. Al cierre de semana, audita con `social/tiktok-audit-guide.md`: evidencia A/B/C, límites de muestra, aprendizajes y un experimento para la siguiente semana.

## Referencias

- `social/tiktok-audit-guide.md` — auditoría orgánica, plan de 30 días y embudo de leads (adaptado de `aronhy/tiktok-agent-skills`, MIT).
- `social/neuroventas-hooks.md` — disparadores éticos, estructura y 10 plantillas.
- `social/tools/THIRD-PARTY-NOTICES.md` — licencias MIT y cambios.
- `social/drafts/semana-1.md` — captions y checklists del primer ciclo.
- `shared/58studio-growth/references/company-profile.md` — fuente de verdad del negocio.
- `social/videos/STYLE-GUIDE.md` — estilo visual y de audio obligatorio.
