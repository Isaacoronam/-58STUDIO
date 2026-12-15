# Audio de los videos — +58Studio

**Estado:** pipeline instalado y verificado el 15-12-2026. Los tres videos tienen efectos de sonido, mezcla medida y créditos; falta la revisión auditiva y la aprobación humana antes de publicar.
**Objetivo:** que los videos de +58Studio tengan efectos de sonido reales, sincronizados, con licencia documentada y medidos; sin música de terceros.

## 1. Herramientas

| Herramienta | Versión / ruta | Uso |
|---|---|---|
| FFmpeg + ffprobe | 9.1-full_build (winget, Gyan.FFmpeg) | Render, mux, medición y conversión |
| Earshot | 1.0.0, `C:\Users\nexxus\.local\bin\earshot.exe` | Fabricar SFX, medir, escuchar, `timeline`, `critique`, `realness` |
| Modelos de Earshot | CLAP + AudioSet descargados en `C:\Users\nexxus\.cache\earshot` | Escucha y análisis semántico |
| Real SFX | `C:\Users\nexxus\.agents\skills\real-sfx` | Colocar sonidos reales en el fotograma exacto |
| uisfx | `real-sfx\vendor\node_modules\uisfx` (78 cues CC0) | Sonidos de interfaz |
| Python | 3.14 para Earshot; 3.12 para scripts de Real SFX | Ejecución de herramientas |
| Openverse | `https://api.openverse.org/v1/audio/` + helper local | Buscar audios CC0/PD/CC BY |

Instalación verificada:

- `earshot doctor --fetch` → modelos descargados; `problems: []`.
- `python scripts/setup.py init --uisfx` → uisfx instalado.
- `python scripts/setup.py check` → ffmpeg, ffprobe, node, npm y python OK; biblioteca `openverse` con 10 audios indexados.
- Los archivos de audio de `social/audio/library/` no se versionan (son CC0 de terceros). Sí se versionan sus `manifest.json`, los cues, los créditos y los videos finales. Para reconstruir la biblioteca, usa `openverse_audio.py` con las URLs de los manifiestos.

No se instalaron IT Reelsmaker, Remotion, HyperFrames, Media Use ni Watch: no son necesarios para el pipeline HTML + Playwright actual y añaden peso o dependencias que el proyecto no justifica. `Embedded Captions` no tiene una fuente oficial verificable con ese nombre; si hay voz, se generará un `.srt` y se incrustarán subtítulos con FFmpeg.

## 2. Flujo de trabajo

1. **Cues desde la escena:** leer `window.DURATION` y los tiempos de `WINDOWS` en `social/videos/scenes/*.html`. Cada cue debe tener tiempo, tipo, duración y nivel.
2. **Real SFX:** colocar sonidos reales de uisfx o de una biblioteca local en el fotograma exacto. Los sonidos de interfaz usan uisfx; los golpes, whooshes, risers y foley salen de grabaciones reales.
3. **Earshot:** fabricar los SFX que falten (por ejemplo, un tono de cierre o un impacto de logo), medir loudness, revisar `timeline`, `critique` y `realness`.
4. **Openverse:** buscar y descargar audios con licencia `cc0`, `pdm` o `by`; verificar la licencia en la ficha original, descargar y registrar créditos. Prohibido NC, ND y SA.
5. **Mezcla:** ~−14 LUFS integrados, pico real ≤ −1 dBTP; sin clics, sin clipping, sin duplicar sonidos. La música es opcional y solo de la biblioteca oficial de la plataforma al publicar.
6. **Revisión humana:** el usuario escucha y aprueba. El agente no publica.

## 3. Reglas de licencia

- **Permitido:** CC0 1.0, Public Domain Mark, CC BY 4.0/3.0/2.5/2.0, Mixkit Free License, Pixabay Content License.
- **Prohibido:** CC BY-NC, CC BY-ND, CC BY-SA, Sampling+, licencias personalizadas o dudosas.
- **Preferencia:** CC0/dominio público; si se usa CC BY, crédito obligatorio con título, autor, enlace a la fuente, enlace a la licencia y mención de que fue editado.
- **uisfx:** código MIT, sonidos CC0. Se puede usar en los videos; acreditar cortesía.
- **Earshot:** MIT. Los sonidos renderizados son de uso libre; no requiere atribución, pero se acredita cortesía.
- **Música:** no se incluye en el archivo final salvo que sea de la biblioteca oficial de la plataforma o tenga licencia comercial documentada. No usar YouTube, TikTok trends ni canciones comerciales.

## 4. Créditos y trazabilidad

Cada audio de terceros se registra en `social/audio/CREDITS.md` con:

| Campo | Contenido |
|---|---|
| Video | 01, 02 o 03 |
| Cue | Nombre y tiempo |
| Archivo | Ruta local |
| Título | Título original |
| Autor | Creador |
| Fuente | URL de la ficha |
| Licencia | CC0 / PD / CC BY + versión |
| Edición | Recorte, fade, pitch, etc. |
| Crédito | Texto que se publica, si aplica |

## 5. Comandos de referencia

```powershell
$ff = "C:\Users\nexxus\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
$env:Path = "$ff;$env:Path"

# Estado de Earshot
earshot doctor

# Fabricar un SFX
earshot make "a soft UI confirmation when the logo appears" -o social/audio/sfx/logo-confirm.wav

# Medir y escuchar un audio
earshot measure social/audio/sfx/logo-tone.wav
earshot timeline social/exports/01-ross-pastry.mp4 --cues social/audio/cues/01-ross-pastry.json --detail low
earshot critique social/exports/01-ross-pastry.mp4 --fast

# Herramientas de Real SFX
$py = "C:\Users\nexxus\.local\bin\python3.12.exe"
& $py "$env:USERPROFILE\.agents\skills\real-sfx\scripts\setup.py" check
& $py "$env:USERPROFILE\.agents\skills\real-sfx\scripts\from_cues.py" social/audio/cues/01-ross-pastry.json --video social/audio/work/01-ross-pastry-visual-tv.mp4 --out social/audio/work/01-ross-pastry-cues.json --ui auto --no-stems --kind paper=role:paper --map social/audio/maps/hit-glass.json
& $py "$env:USERPROFILE\.agents\skills\real-sfx\scripts\mix.py" social/audio/work/01-ross-pastry-cues.json --out social/audio/mix/01-ross-pastry-final.mp4 --target-lufs -14 --stems
```

Los comandos exactos de cada pieza se guardan junto a sus cues en `social/audio/cues/` y en el registro de producción.

## 6. QA mínimo

- Duración del video y del audio coinciden (±1 fotograma).
- Sin picos por encima de −1 dBTP; loudness integrado cercano a −14 LUFS.
- Sin clics, clipping ni silencios accidentales.
- Cada sonido audible coincide con un evento visual.
- Los SFX no tapan el texto ni la locución (si existe).
- Los créditos de CC BY están completos.
- El usuario escuchó y aprobó la versión final.

## 7. Resultado medido (15-12-2026)

- **01 Ross Pastry:** 31,0 s, 12 cues, −24,5 LUFS integrados, −1,2 dBTP, LRA 14,3 LU. Earshot `timeline`: 100% de los cues con onset dentro de 40 ms.
- **02 COMARDICA:** 31,2 s, 12 cues, −24,4 LUFS integrados, −1,2 dBTP, LRA 11,9 LU. Earshot `timeline`: 100% de los cues con onset dentro de 40 ms.
- **03 Tres señales:** 34,0 s, 14 cues, −24,8 LUFS integrados, −1,3 dBTP, LRA 13,0 LU. Earshot `timeline`: 100% de los cues con onset dentro de 40 ms.
- **Nota de loudness:** las piezas son solo SFX y tienen silencios largos; forzar −14 LUFS exigiría limitación agresiva y destruiría la dinámica. Se priorizó pico ≤ −1 dBTP y claridad. Si el usuario añade música o voz en la app, normalizar a ~−14 LUFS.
- **Video:** 1080×1920, H.264, yuv420p, 30 fps, AAC 48 kHz estéreo; el logo de cierre es transparente.

## 8. Estado de los tres videos

| Pieza | Duración | Cues | Audio | Estado |
|---|---:|---|---|---|
| 01 Ross Pastry | 31,0 s | 12 cues | Listo, −24,5 LUFS / −1,2 dBTP | `exports/01-ross-pastry.mp4`; pendiente revisión humana |
| 02 COMARDICA | 31,2 s | 12 cues | Listo, −24,4 LUFS / −1,2 dBTP | `exports/02-comardica.mp4`; pendiente revisión humana |
| 03 Tres señales | 34,0 s | 14 cues | Listo, −24,8 LUFS / −1,3 dBTP | `exports/03-tres-senales-web.mp4`; pendiente revisión humana |
