# Avisos de terceros — herramientas sociales adaptadas

Este repositorio adapta ideas y código de dos proyectos publicados bajo licencia MIT. Las adaptaciones son para OpenCode y +58Studio; no se instalaron plugins, MCP de pago ni automatización de mensajes/comentarios.

## 1. Jakeschincariol/instagram-agent-skill

- Fuente: https://github.com/Jakeschincariol/instagram-agent-skill
- Licencia: MIT
- Archivos adaptados (reescritos o traducidos al español, con vocabulario y reglas de +58Studio):
  - `social/tools/hookscore_es.py` ← `skills/ig-reel/hookscore.py`
  - `social/tools/beats_es.py` ← `skills/ig-reel/beats.py`
  - `social/tools/caption_lint_es.py` ← `skills/ig-caption/caption.py`
  - `social/tools/estilo_es.py` ← concepto de `skills/ig-human` (código y catálogo nuevos en español)
  - `social/tools/hooks_es.json` ← `skills/ig-reel/hooks.json` (12 fórmulas traducidas/adaptadas)
- No se instalaron las skills de DM, comentarios, respuestas, historias ni publicación automática.
- El scorer conserva la advertencia del original: detecta hooks débiles, no predice qué video será exitoso (AUC 0.56 en el estudio original).

```text
MIT License

Copyright (c) 2026 Jake Schincariol

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 2. aronhy/tiktok-agent-skills

- Fuente: https://github.com/aronhy/tiktok-agent-skills
- Licencia: MIT
- Uso: metodología adaptada en `social/tiktok-audit-guide.md` y en la skill `.opencode/skills/social-growth-review/SKILL.md` (niveles de evidencia A/B/C, límites de muestra, plan de 30 días, una sola CTA y embudo de leads). No se copió código ni se instaló KSS MCP, TikTok Shop ni Ads.
- El repo original está orientado a TikTok Shop/Ads y depende de un MCP de pago; aquí se usa solo la parte de auditoría orgánica y planificación, sin costes ni credenciales.

```text
MIT License

Copyright (c) 2026 kss-tiktok-agent-skills contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 3. Otras herramientas locales (no se redistribuyen aquí)

- **Piper TTS** (`OHF-Voice/piper1-gpl`, MIT), **FFmpeg** (LGPL/GPL según build), **Earshot** (MIT), **Real SFX** (`Clipwing/skills`, MIT), **uisfx** (MIT/CC0), **Openverse** (API pública). Las instalaciones viven fuera del repositorio; las licencias de cada audio se documentan en `social/audio/CREDITS.md`.
