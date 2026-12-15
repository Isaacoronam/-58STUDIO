# Audio de los videos — +58Studio

**Estado:** pipeline instalado y verificado. La primera semana (7 piezas, 16–22 dic 2026) tiene efectos de sonido licenciados, mezcla y medición; falta la revisión auditiva y la aprobación humana antes de publicar.
**Objetivo:** dar a los videos de +58Studio efectos de sonido reales, sincronizados, con licencia documentada y medidos; sin música de terceros dentro del archivo.

## 1. Herramientas

| Herramienta | Versión / ruta | Uso |
|---|---|---|
| FFmpeg + ffprobe | 9.1-full_build (winget, Gyan.FFmpeg) | Render, mux, medición y conversión |
| Earshot | 1.0.0, `C:\Users\nexxus\.local\bin\earshot.exe` | Fabricar SFX, medir, `timeline`, `critique`, `realness` |
| Real SFX | `C:\Users\nexxus\.agents\skills\real-sfx` | Colocar sonidos reales en el fotograma exacto y mezclar |
| uisfx | `real-sfx\vendor\node_modules\uisfx` (78 cues CC0) | Sonidos de interfaz (pop, click, tick, chime) |
| Python | 3.12 para Real SFX; 3.14 para utilidades | Ejecución de scripts |
| Openverse | `https://api.openverse.org/v1/audio/` + helper local | Biblioteca local CC0 de whooshes, impactos, cámara, papel y riser |
| Navegador / Playwright | Edge + `playwright-core` | Render de escenas |

Instalación verificada:

- `earshot doctor --fetch` → modelos descargados; `problems: []`.
- `python scripts/setup.py init --uisfx` → uisfx instalado.
- `setup.py check` → ffmpeg/ffprobe/node/npm/python OK; biblioteca `openverse` con 14 audios CC0 indexados (whooshes, impactos, cámara, papel y riser).
- Los archivos de audio de `social/audio/library/` no se versionan (son CC0 de terceros). Sí se versionan sus `manifest.json`, los cues, los créditos y los videos finales. Para reconstruir la biblioteca, usa `openverse_audio.py` con las URLs de los manifiestos.

## 2. Flujo de trabajo

1. **Guion visual:** cada video se define en `social/videos/scenes/videos-data.js` con escenas, animaciones `data-anim`/`data-delay`, Chamibot y subtítulos.
2. **Render:** `node social/tools/render_videos.js` genera los cuadros con Playwright/Edge y codifica un `video-silent.mp4` + portada por pieza.
3. **Cues:** `node social/tools/build_audio_cues.js` lee las escenas y crea `social/audio/cues/<slug>.json` (whoosh/impacto de hook, wipes en cortes, camera/paper/pop/tick en elementos, chime en CTA).
4. **Real SFX:** `from_cues.py` elige sonidos reales (uisfx para interfaz; biblioteca Openverse para whoosh, impactos, cámara, papel) y genera `cues-real.json`.
5. **Mezcla:** `mix.py` coloca los SFX en el tiempo, normaliza por rol, limita a pico ≤ −1 dBTP y escribe el MP4 final con audio AAC 48 kHz estéreo. `social/tools/build_audio.py` automatiza 4 y 5 y copia a `social/exports/`.
6. **QA:** medir loudness/picos (FFmpeg `ebur128` o `earshot measure`), revisar `timeline`/`critique` y documentar en `QA-15-12-2026.md`.
7. **Revisión humana:** el usuario escucha y aprueba. El agente no publica.

Comandos locales:

```powershell
$ff = "C:\Users\nexxus\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
$env:Path = "$ff;$env:USERPROFILE\.local\bin;$env:Path"

# Pipeline completo (con el servidor 8099 activo)
node social/tools/render_videos.js
node social/tools/build_audio_cues.js
& "C:\Users\nexxus\.local\bin\python3.12.exe" social/tools/build_audio.py

# Medición de una pieza
earshot measure social/exports/2026-12-16-vendes-por-instagram.mp4
earshot timeline social/exports/2026-12-16-vendes-por-instagram.mp4 --cues social/audio/cues/2026-12-16-vendes-por-instagram.json --detail low
```

## 3. Reglas de licencia

- **Permitido:** CC0 1.0, Public Domain Mark, CC BY 4.0/3.0/2.5/2.0, Mixkit Free License, Pixabay Content License.
- **Prohibido:** CC BY-NC, CC BY-ND, CC BY-SA, Sampling+, licencias personalizadas o dudosas.
- **Preferencia:** CC0/dominio público; si se usa CC BY, crédito obligatorio.
- **uisfx:** código MIT, sonidos CC0. Se acredita cortesía.
- **Earshot:** MIT. Los sonidos renderizados son de uso libre; se acredita cortesía.
- **Música:** no se incluye en el archivo final. Si el usuario añade música al publicar, debe ser de la biblioteca oficial de la plataforma. No usar YouTube, TikTok trends ni canciones comerciales.
- **Voz:** no se usó voz sintética ni clonada en la semana 1.

## 4. Créditos y trazabilidad

Cada audio de terceros se registra en `social/audio/CREDITS.md` con: video, cue/tiempo, archivo local, título, autor, fuente, licencia y edición. Los sonidos de interfaz uisfx y los sonidos de la biblioteca Openverse se acreditan por fuente; los créditos individuales por pieza se generan desde `cues-real.json`.

## 5. QA mínimo

- Duración de video y audio coincide (±1 fotograma).
- Pico real ≤ −1 dBTP; sin clipping ni clics.
- Cada sonido audible coincide con un evento visual (cambio de escena, entrada de tarjeta, CTA).
- En piezas solo-SFX no se fuerza −14 LUFS si la dinámica se destruye; se documenta el valor medido y se prioriza pico/sincronía.
- El usuario escuchó y aprobó la versión final.

## 6. Medición de la primera semana

Ver `social/audio/QA-15-12-2026.md` para la tabla completa de duración, formato, LUFS, pico real, cues y revisión humana. Los archivos finales están en `social/exports/` con nombres `YYYY-MM-DD-slug.mp4` y portada `YYYY-MM-DD-slug-portada.jpg`.
