# Créditos de audio — Semana 1 (+58Studio)

**Fecha:** 15 de diciembre de 2026.

**Alcance:** 7 piezas verticales de +58Studio (16–22 dic 2026) con voz sintética local + cama musical CC0 + efectos de sonido.

**Decisión:** narración con voz sintética (Piper TTS, `es_MX-ald-medium`), música instrumental CC0 de fondo con ducking bajo la voz y SFX reales CC0/uisfx. No se clonó ninguna voz real. No se usó música comercial ni de YouTube/TikTok.

## 1. Fuentes y licencias

- **Piper TTS 1.9.1 (`OHF-Voice/piper1-gpl`, MIT):** instalado fuera del repo en `C:\Users\nexxus\.local\piper-tts` (~308 MB con 3 voces). Se usó el modelo `es_MX-ald-medium` (español de México; Piper voices MIT; dataset `Ald_Mexican_Spanish_speech_dataset`, Unlicense) con `length_scale 0.95` y `sentence_silence 0.08`. Voz 100 % sintética y local, sin clonación. Muestras y notas en `social/audio/voice/README.md`.
- **Música de fondo:** «Unpretentious Reveal (no drums)» de Drakensson (`CC0 1.0`), fuente freesound: https://freesound.org/people/Drakensson/sounds/529381. Archivo local `social/audio/library/music/unpretentious-reveal-no-drums.mp3` (MP3 no versionado). Se usa como cama instrumental, recortada con fades y normalizada a −22 LUFS antes del ducking. No exige atribución por ser CC0; se acredita cortesía.
- **Openverse / Freesound (biblioteca local `social/audio/library/openverse/`):** grabaciones **CC0 1.0**. Se usaron para whooshes/transiciones, impactos, cámara y papel. Los MP3 no se versionan; sí los manifiestos y estos créditos.
- **uisfx (`studio` pack):** 78 cues de interfaz CC0; código MIT. Se usaron `select`, `press`, `progress-step` y `notification` para pops, clics, ticks y chime.
- **Real SFX (`Clipwing/skills`, MIT):** elige y coloca los SFX en el fotograma exacto, mezcla voz + música (con `--duck-music`), aplica máster a −14 LUFS / pico ≤ −1 dBTP y escribe reportes.
- **Earshot 1.0.0 (MIT) y FFmpeg 9.1:** disponibles para medición/auditoría; la medición final se hizo con FFmpeg `ebur128=peak=true` y `silencedetect`.
- No se usaron licencias NC, ND ni SA. No se usó YouTube, TikTok trends ni música comercial.

## 2. Música usada

| Pista | Autor | Licencia | Fuente | Duración | Uso |
|---|---|---|---|---|---|
| Unpretentious Reveal (no drums) | Drakensson | CC0 1.0 | https://freesound.org/people/Drakensson/sounds/529381 | 59.416 s | Cama instrumental en las 7 piezas; recorte con fades, −22 LUFS pre-ducking, ducking bajo la voz |

## 3. Audios Openverse usados por pieza

| Pieza | Archivo local | Título | Autor | Licencia | Fuente | Usos |
|---|---|---|---|---|---|---|
| `2026-12-16-vendes-por-instagram` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-16-vendes-por-instagram` | `Camera-Shutter.mp3` | Camera Shutter | roachpowder | CC0 1.0 | https://freesound.org/people/roachpowder/sounds/170229 | 1 (17.56s) |
| `2026-12-16-vendes-por-instagram` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (22.58s) |
| `2026-12-16-vendes-por-instagram` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (17.28s) |
| `2026-12-16-vendes-por-instagram` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (3.58s) |
| `2026-12-16-vendes-por-instagram` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (22.48s) |
| `2026-12-16-vendes-por-instagram` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (9.08s) |
| `2026-12-16-vendes-por-instagram` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-17-de-pdf-a-web` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-17-de-pdf-a-web` | `Camera-Shutter.mp3` | Camera Shutter | roachpowder | CC0 1.0 | https://freesound.org/people/roachpowder/sounds/170229 | 1 (10.36s) |
| `2026-12-17-de-pdf-a-web` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (23.18s) |
| `2026-12-17-de-pdf-a-web` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (16.38s) |
| `2026-12-17-de-pdf-a-web` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (5.18s) |
| `2026-12-17-de-pdf-a-web` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (23.08s) |
| `2026-12-17-de-pdf-a-web` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (10.08s) |
| `2026-12-17-de-pdf-a-web` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-18-ia-o-formulario` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-18-ia-o-formulario` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (24.28s) |
| `2026-12-18-ia-o-formulario` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (16.28s) |
| `2026-12-18-ia-o-formulario` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (5.28s) |
| `2026-12-18-ia-o-formulario` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (24.18s) |
| `2026-12-18-ia-o-formulario` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (9.38s) |
| `2026-12-18-ia-o-formulario` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-19-ross-pastry-demo` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-19-ross-pastry-demo` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (23.18s) |
| `2026-12-19-ross-pastry-demo` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (17.38s) |
| `2026-12-19-ross-pastry-demo` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (3.58s) |
| `2026-12-19-ross-pastry-demo` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (23.08s) |
| `2026-12-19-ross-pastry-demo` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (10.78s) |
| `2026-12-19-ross-pastry-demo` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-20-web-bonita` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-20-web-bonita` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (21.38s) |
| `2026-12-20-web-bonita` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (17.68s) |
| `2026-12-20-web-bonita` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (4.38s) |
| `2026-12-20-web-bonita` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (21.28s) |
| `2026-12-20-web-bonita` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (10.98s) |
| `2026-12-20-web-bonita` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-21-comardica-demo` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-21-comardica-demo` | `Camera-Shutter.mp3` | Camera Shutter | roachpowder | CC0 1.0 | https://freesound.org/people/roachpowder/sounds/170229 | 1 (18.04s) |
| `2026-12-21-comardica-demo` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (24.18s) |
| `2026-12-21-comardica-demo` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (17.78s) |
| `2026-12-21-comardica-demo` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (4.08s) |
| `2026-12-21-comardica-demo` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (24.08s) |
| `2026-12-21-comardica-demo` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (12.18s) |
| `2026-12-21-comardica-demo` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |
| `2026-12-22-que-es-una-api` | `ANI-Big-Pipe-Hit.mp3` | ANI Big Pipe Hit | ani_music | CC0 1.0 | https://freesound.org/people/ani_music/sounds/244983 | 1 (0.42s) |
| `2026-12-22-que-es-una-api` | `Glass-Hit.mp3` | Glass Hit | Ryanz-Official | CC0 1.0 | https://freesound.org/people/Ryanz-Official/sounds/639745 | 1 (21.78s) |
| `2026-12-22-que-es-una-api` | `Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60007 | 1 (16.08s) |
| `2026-12-22-que-es-una-api` | `Swosh-swoosh-whoosh-air-sound-free-high-quality.mp3` | Swosh swoosh whoosh air sound, free, high quality | qubodup | CC0 1.0 | https://freesound.org/people/qubodup/sounds/60026 | 1 (5.08s) |
| `2026-12-22-que-es-una-api` | `Transition-Swoosh.mp3` | Transition Swoosh | adh.dreaming | CC0 1.0 | https://freesound.org/people/adh.dreaming/sounds/632763 | 1 (21.68s) |
| `2026-12-22-que-es-una-api` | `Whoosh-1.mp3` | Whoosh #1 | Kinoton | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/427823 | 1 (9.98s) |
| `2026-12-22-que-es-una-api` | `hi-speed-electronic-whoosh-1.wav.mp3` | hi speed electronic whoosh 1.wav | martian | CC0 1.0 | https://freesound.org/people/martian/sounds/19307 | 1 (0.06s) |

## 4. Sonidos de interfaz uisfx usados por pieza

| Pieza | Cues uisfx (pack `studio`, CC0) |
|---|---|
| `2026-12-16-vendes-por-instagram` | `notification.mp3` ×1, `press.mp3` ×1, `progress-step.mp3` ×3, `select.mp3` ×3 |
| `2026-12-17-de-pdf-a-web` | `notification.mp3` ×1, `progress-step.mp3` ×3, `select.mp3` ×2 |
| `2026-12-18-ia-o-formulario` | `notification.mp3` ×1, `progress-step.mp3` ×5, `select.mp3` ×5 |
| `2026-12-19-ross-pastry-demo` | `notification.mp3` ×1, `progress-step.mp3` ×3, `select.mp3` ×1 |
| `2026-12-20-web-bonita` | `notification.mp3` ×1, `progress-step.mp3` ×4, `select.mp3` ×4 |
| `2026-12-21-comardica-demo` | `notification.mp3` ×1, `progress-step.mp3` ×3, `select.mp3` ×3 |
| `2026-12-22-que-es-una-api` | `notification.mp3` ×1, `progress-step.mp3` ×5, `select.mp3` ×4 |

## 5. Voz sintética y guiones

- Modelo: `es_MX-ald-medium` (Piper TTS 1.9.1 local, fuera del repo). Reporte de duración y márgenes: `social/audio/voice/report.json`.
- Guiones hablados y subtítulos: `social/videos/scenes/videos-data.js` (`voice.segments`), exportados a `social/audio/voice/plan.json`.
- Carácter sintético declarado: no imita la voz de una persona real; el usuario autorizó voz sintética al no poder grabar la suya.

## 6. Trazabilidad

- Lista declarada de eventos: `social/audio/cues/<slug>.json`.
- Resolución y mezcla (no versionados, en `social/audio/work/<slug>/`): `cues-real.json`, `mix_resolved_cues.json`, `mix.mp4`, `voice-track.wav`, `music-bed.wav`, `mix_base.wav`, stems y logs.
- Metadatos de origen: `social/audio/library/openverse/*/manifest.json` y `social/audio/library/music/manifest.json`.
- Medición técnica y checklist humano: `social/audio/QA-15-12-2026.md`.

## 7. Créditos sugeridos (cortesía; no obligatorios)

«Voz sintética: Piper TTS (es_MX-ald-medium). Música: «Unpretentious Reveal (no drums)» de Drakensson (CC0 1.0). SFX CC0 de Freesound/Openverse, uisfx CC0 y mezcla Real SFX.»
