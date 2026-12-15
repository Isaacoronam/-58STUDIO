# Audio de los videos — +58Studio

**Estado:** pipeline verificado. La semana 1 (7 piezas, 16–22 dic 2026) tiene **voz sintética local + cama musical CC0 + SFX reales**, masterizada a ~−14 LUFS / pico ≤ −1 dBTP. Falta la revisión auditiva y la aprobación humana antes de publicar.
**Objetivo:** que cada video se escuche completo y claro en el celular: narración en español, música continua de fondo con licencia y efectos sincronizados, sin silencios largos.

## 1. Herramientas y licencias

| Herramienta | Versión / ruta | Licencia | Uso |
|---|---|---|---|
| FFmpeg + ffprobe | 9.1-full_build (winget, Gyan.FFmpeg) | LGPL/GPL según build | Render, mux, medición y conversión |
| Piper TTS | 1.9.1 en `C:\Users\nexxus\.local\piper-tts` (fuera del repo) | MIT | Voz sintética offline en español |
| Voces Piper | `es_ES-davefx-medium` (defecto y usada siempre), `es_MX-ald-medium`, `es_MX-ald-x_low` | MIT / Unlicense / CC0 | Muestras y narración |
| Real SFX | `C:\Users\nexxus\.agents\skills\real-sfx` | MIT | Coloca SFX reales, mezcla con ducking y masteriza |
| uisfx | `real-sfx\vendor\node_modules\uisfx` | MIT / CC0 | Sonidos de interfaz (pop, click, tick, chime) |
| Earshot | 1.0.0, `C:\Users\nexxus\.local\bin\earshot.exe` | MIT | Disponible para auditoría/medición |
| Openverse | `https://api.openverse.org/v1/audio/` + helper local | API pública | Búsqueda de SFX y música CC0/PD/CC BY |
| Música | `social/audio/library/music/` | CC0 1.0 | Cama instrumental de fondo |

Comprobaciones locales:

- Piper: `venv` con Python 3.12 + `piper-tts==1.9.1`; ~308 MB en disco con 3 voces; ~300–500 MB de RAM mientras sintetiza. Los archivos de voz no entran al repo.
- `setup.py check` → ffmpeg/ffprobe/node/npm/python OK; biblioteca Openverse con 14 audios CC0 indexados.
- La biblioteca de audio (`social/audio/library/**/*.mp3`) y `social/audio/work/` no se versionan; sí sus manifiestos, planes, créditos y videos finales.

## 2. Flujo de trabajo

1. **Guion visual y narración:** cada video se define en `social/videos/scenes/videos-data.js` con escenas, animaciones, `window.VOICE_CONFIG` y `voice.segments` (texto hablado + subtítulos por escena). Los subtítulos se derivan de `voice.segments` en `player.js`.
2. **Render:** `node social/tools/render_videos.js` genera cuadros con Playwright/Edge, `video-silent.mp4` y portada por pieza.
3. **Cues de SFX:** `node social/tools/build_audio_cues.js` lee las escenas y crea `social/audio/cues/<slug>.json`.
4. **Voz:** `node social/tools/build_voice_plan.js` exporta `social/audio/voice/plan.json`; `python social/tools/build_voice.py` sintetiza cada escena con Piper, valida que quepa antes del corte y arma `social/audio/work/<slug>/voice-track.wav` + `voice-report.json`.
5. **Música:** `python social/tools/prepare_music.py` descarga la pista CC0 si falta (según manifiesto), recorta con fades y normaliza la cama a −22 LUFS (`music-bed.wav`).
6. **SFX + mezcla + máster:** `python social/tools/build_audio.py` ejecuta Real SFX `from_cues.py`, luego `mix.py --base-audio voice-track.wav music-bed.wav --duck-music --target-lufs -14 --ceiling-db -1 --stems` y normaliza el video a H.264 yuv420p/bt709 en `social/exports/videos/<slug>.mp4`; además exporta el mismo audio final a MP3 192 kb/s 48 kHz estéreo en `social/exports/audios/<slug>.mp3`.
7. **QA:** `python social/tools/build_credits_qa.py` regenera `CREDITS.md` y `QA-15-12-2026.md` con loudness, picos, duración, cues, márgenes de voz y silencio máximo. `node social/tools/build_drafts.js` actualiza guiones, borradores y cola del publicador (no sobrescribe aprobaciones existentes).
8. **Revisión humana:** el usuario escucha, revisa y aprueba. Sin aprobación no se publica.

Comandos locales:

```powershell
$ff = "C:\Users\nexxus\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
$env:Path = "$ff;$env:USERPROFILE\.local\bin;$env:Path"
$env:NODE_PATH = "C:\Users\nexxus\MisProyectos\FalconSYNC\projects\frontend\node_modules"
$env:FFMPEG = "$ff\ffmpeg.exe"

# Pipeline completo (servidor local en 8099 activo)
node social/tools/render_videos.js
node social/tools/build_audio_cues.js
node social/tools/build_voice_plan.js
python social/tools/build_voice.py
python social/tools/prepare_music.py
python social/tools/build_audio.py
python social/tools/build_credits_qa.py
node social/tools/build_drafts.js

# Medición de una pieza
earshot measure social/exports/videos/2026-12-16-vendes-por-instagram.mp4
ffmpeg -hide_banner -i social/exports/videos/2026-12-16-vendes-por-instagram.mp4 -af ebur128=peak=true -f null -
```

La voz fija usada en la semana 1 es `es_ES-davefx-medium` (`lengthScale 0.92`, `sentenceSilence 0.08`). Para cambiarla: edita `window.VOICE_CONFIG.model` en `videos-data.js` (o pasa `--model` a `build_voice.py`), vuelve a generar voz y audio, y renderiza de nuevo si cambian los subtítulos. Ver `social/audio/voice/README.md`.

## 3. Reglas de licencia

- **Permitido:** CC0 1.0, Public Domain Mark, CC BY 4.0/3.0/2.5/2.0, Mixkit Free License, Pixabay Content License.
- **Prohibido:** CC BY-NC, CC BY-ND, CC BY-SA, Sampling+, licencias personalizadas o dudosas.
- **Preferencia:** CC0/dominio público; si se usa CC BY, crédito obligatorio.
- **Voz:** solo sintética local autorizada o voz propia del usuario; nunca clonar voces ajenas. Semana 1: Piper `es_ES-davefx-medium` (MIT/CC0).
- **Música:** solo pistas con licencia permitida dentro del archivo. Semana 1: «Unpretentious Reveal (no drums)» de Drakensson (CC0 1.0). Nunca YouTube, TikTok trends ni canciones comerciales.
- **uisfx:** código MIT, sonidos CC0. Se acredita cortesía.
- **Earshot / Real SFX:** MIT. Se acredita cortesía.

## 4. Créditos y trazabilidad

Cada audio de terceros se registra en `social/audio/CREDITS.md` con: pieza, cue/tiempo, archivo local, título, autor, fuente, licencia y uso. La voz y la música se acreditan por fuente y modelo; los créditos individuales por pieza se generan desde `cues-real.json` y `mix_resolved_cues.json`.

## 5. QA mínimo

- Duración de video y audio coincide (±1 fotograma).
- Loudness integrado ~−14 LUFS y pico real ≤ −1 dBTP (medido con `ebur128=peak=true`).
- Sin silencios largos (semana 1: ninguno > 0,8 s con `silencedetect` a −45 dB).
- Voz audible y sin cortes; música continua con ducking; SFX sincronizados sin tapar la voz.
- Subtítulos coinciden con la narración y caben en zona segura.
- El usuario escuchó y aprobó la versión final.

## 6. Medición de la primera semana

Ver `social/audio/QA-15-12-2026.md` para la tabla completa de duración, formato, LUFS, pico real, LRA, silencio máximo, cues, voz y revisión humana. Los archivos finales están en `social/exports/videos/` con nombres `YYYY-MM-DD-slug.mp4`, el audio separado en `social/exports/audios/` como `YYYY-MM-DD-slug.mp3` y las portadas en `social/exports/imagenes/` como `YYYY-MM-DD-slug-portada.jpg`.
