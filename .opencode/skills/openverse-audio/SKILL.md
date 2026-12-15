---
name: openverse-audio
description: Busca, filtra, descarga y registra audio de Openverse con licencias abiertas (CC0, dominio público o CC BY) para los videos de +58Studio. Rechaza NC, ND y SA.
---

# Openverse Audio — +58Studio

Usa esta skill cuando un video, demo o pieza de +58Studio necesite un sonido real y haya que buscarlo en Openverse.

## Regla de licencias

Permitido:

- CC0 1.0.
- Public Domain Mark (`pdm`).
- CC BY 2.0–4.0 (`by`), con crédito obligatorio.

Prohibido:

- CC BY-NC.
- CC BY-ND.
- CC BY-SA.
- Sampling+, licencias personalizadas, “no comercial” o licencias dudosas.

Preferir CC0/PD. Si un resultado no declara licencia verificable, no se usa. La licencia debe comprobarse en la ficha original (`foreign_landing_url`) antes de publicar.

## Helper

`social/audio/openverse_audio.py` usa la API anónima de Openverse y filtra las licencias antes de descargar.

```powershell
python social/audio/openverse_audio.py search "whoosh" --limit 10
python social/audio/openverse_audio.py download "whoosh" --pick 3 --out social/audio/library/whoosh
```

Cada descarga escribe/actualiza `manifest.json` en la carpeta de destino con título, autor, licencia, versión, URL de la ficha, URL del audio, duración y fecha.

## Flujo

1. Definir el cue: qué ocurre en pantalla, tiempo, duración y carácter.
2. Buscar en inglés (la API funciona mejor): `whoosh`, `impact`, `riser`, `camera shutter`, `paper`, `keyboard`, `notification`.
3. Revisar los resultados: duración, licencia y fuente.
4. Descargar una copia local; no enlazar el audio remoto en el video final.
5. Escuchar/medir con Earshot o FFmpeg; recortar silencios y normalizar.
6. Registrar el crédito en `social/audio/CREDITS.md`.
7. Si es CC BY, incluir el crédito en la descripción del video o en el material de publicación.

## Límites

- Respetar la API: ~100 peticiones/minuto y ~1000/día para uso anónimo. No hacer bucles agresivos.
- No usar audio de Openverse como música de fondo comercial sin revisar la licencia de la grabación y de la composición.
- No descargar audio NC/ND/SA “para probar” ni incorporarlo al render.
- No publicar el archivo de audio crudo como recurso descargable.
- El usuario aprueba el audio final; el agente no publica.
