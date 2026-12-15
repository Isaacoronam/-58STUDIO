# Créditos de audio — +58Studio

**Última actualización:** 15-12-2026.
**Política:** solo CC0, dominio público o CC BY. Los audios de estos tres videos son CC0 o generados por Earshot; no se usó música de terceros.

## 1. Audios usados en los videos

### Openverse / Freesound (CC0 1.0)

| Archivo local | Título | Autor | Fuente | Licencia | Uso |
|---|---|---|---|---|---|
| `library/openverse/whoosh/Swipe-Whoosh.mp3` | Swipe Whoosh | qubodup | https://freesound.org/people/qubodup/sounds/60007 | CC0 1.0 | Transiciones y entrada |
| `library/openverse/camera/Camera-Shutter.mp3` | Camera Shutter | roachpowder | https://freesound.org/people/roachpowder/sounds/170229 | CC0 1.0 | Aparición de captura de proyecto |
| `library/openverse/paper/Page-Turn.mp3` | Page Turn | davidbain | https://freesound.org/people/davidbain/sounds/136778 | CC0 1.0 | Pasos, páginas y columnas |
| `library/openverse/impact/Glass-Hit.mp3` | Glass Hit | Ryanz-Official | https://freesound.org/people/Ryanz-Official/sounds/639745 | CC0 1.0 | Golpe del cierre de marca |

### uisfx (CC0)

- Paquete `uisfx` (v0.4.0), sonidos CC0, código MIT: `select`, `progress-step`, `press`.
- Repositorio: https://github.com/romainsimon/uisfx
- Uso: aparición de textos, numeración y microinteracción de búsqueda.

### Earshot (MIT)

- `social/audio/sfx/logo-tone.wav`: “logo/bloom”, creado con Earshot 1.0.0 para el cierre de marca.
- Repositorio: https://github.com/Leonxlnx/earshot
- Licencia MIT; los sonidos renderizados son de uso libre. Se acredita cortesía.
- Earshot también se usó para medir y revisar `timeline`, loudness, picos y sincronía.

## 2. Crédito de cortesía para descripciones

Texto sugerido (no obligatorio por CC0, pero recomendado):

> Efectos de sonido: Freesound (CC0) — “Swipe Whoosh” por qubodup, “Camera Shutter” por roachpowder, “Page Turn” por davidbain y “Glass Hit” por Ryanz-Official. Interfaz: uisfx (CC0). Cierre de marca: Earshot (MIT).

No incluir enlaces de descarga directa a los archivos crudos.

## 3. Mapa por video

### 01 — Ross Pastry

- 0:00.12 whoosh — Swipe Whoosh (CC0)
- 0:00.55 pop — uisfx select
- 0:03.40 camera — Camera Shutter (CC0)
- 0:03.75 pop — uisfx select
- 0:08.23 wipe — Swipe Whoosh (CC0)
- 0:08.65 tick — uisfx progress-step
- 0:14.60 wipe — Swipe Whoosh (CC0)
- 0:14.93 paper — Page Turn (CC0)
- 0:19.63 wipe — Swipe Whoosh (CC0)
- 0:20.13 pop — uisfx select
- 0:25.28 hit — Glass Hit (CC0)
- 0:25.55 pop — uisfx select
- 0:25.28 cierre — Earshot logo/bloom

### 02 — COMARDICA

- 0:00.12 whoosh — Swipe Whoosh (CC0)
- 0:00.55 pop — uisfx select
- 0:03.53 camera — Camera Shutter (CC0)
- 0:03.85 pop — uisfx select
- 0:08.03 wipe — Swipe Whoosh (CC0)
- 0:08.55 tick — uisfx progress-step
- 0:14.05 wipe — Swipe Whoosh (CC0)
- 0:14.35 paper — Page Turn (CC0)
- 0:19.63 wipe — Swipe Whoosh (CC0)
- 0:20.15 pop — uisfx select
- 0:25.45 hit — Glass Hit (CC0)
- 0:25.72 pop — uisfx select
- 0:25.45 cierre — Earshot logo/bloom

### 03 — Tres señales

- 0:00.12 whoosh — Swipe Whoosh (CC0)
- 0:00.55 pop — uisfx select
- 0:03.43 wipe — Swipe Whoosh (CC0)
- 0:03.70 tick — uisfx progress-step
- 0:04.00 click — uisfx press
- 0:10.03 wipe — Swipe Whoosh (CC0)
- 0:10.35 tick — uisfx progress-step
- 0:11.25 pop — uisfx select
- 0:12.45 pop — uisfx select
- 0:18.13 wipe — Swipe Whoosh (CC0)
- 0:18.45 tick — uisfx progress-step
- 0:18.70 paper — Page Turn (CC0)
- 0:25.43 hit — Glass Hit (CC0)
- 0:25.72 pop — uisfx select
- 0:25.43 cierre — Earshot logo/bloom

## 4. Biblioteca disponible no usada

Estos audios están descargados para futuros videos y no se usaron en las tres piezas actuales:

- Deep Whoosh #1 — Kinoton — CC0.
- Impact: Hits on a Glass — Sheyvan — CC0.
- Wood impact Board Short — Sheyvan — CC0.
- Metallic hit — _jack — CC0.
- ANI Big Pipe Hit — ani_music — CC0.
- Percusive Noise Riser — Stereo Surgeon — CC0.

Los manifiestos con licencia y URLs están en cada carpeta de `social/audio/library/openverse/`.

## 5. Registro de verificación

- Las licencias se consultaron a través de la API de Openverse y se contrastaron con la ficha de Freesound el 15-12-2026.
- Todos los audios externos usados son CC0; no requieren atribución legal, pero se acreditan por transparencia.
- No se usó música, voz clonada, audio de YouTube ni canciones comerciales.
- La mezcla final se midió con FFmpeg/Earshot: −24,4 a −24,8 LUFS integrados, pico real −1,2 a −1,3 dBTP, sin clipping. La loudness es baja porque las piezas son solo SFX y tienen silencios; no se forzó −14 LUFS para no destruir la dinámica. Si se añade música o voz en la app, normalizar a −14 LUFS.
