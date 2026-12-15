# Voz sintética local — Piper TTS

**Decisión:** +58Studio usa voz sintética en español para narrar sus piezas. No se clona la voz del CEO ni de terceros. El texto se sintetiza localmente con **Piper TTS 1.9.1** (MIT, `OHF-Voice/piper1-gpl`), fuera del repositorio.

## Instalación local (fuera del repo)

- Ruta: `C:\Users\nexxus\.local\piper-tts\`
- Entorno: `venv` con Python 3.12 + `piper-tts==1.9.1` (incluye ONNX Runtime).
- Peso actual: **~308 MB** en disco (≈168 MB del entorno + ≈141 MB de 3 voces). Durante la síntesis usa ~300–500 MB de RAM y CPU; no requiere GPU ni internet.
- Los videos exportados no aumentan de peso por instalar Piper: la voz se guarda como WAV temporal en `social/audio/work/` (ignorado por Git).

Voces descargadas de `rhasspy/piper-voices` (Hugging Face) en `C:\Users\nexxus\.local\piper-tts\voices\`:

| ID | Acento / calidad | Tamaño | Licencia del modelo / dataset | Uso |
|---|---|---:|---|---|
| `es_MX-ald-medium` | Español de México, media, 22,05 kHz | 60,3 MB | Piper voices (MIT); dataset `Ald_Mexican_Spanish_speech_dataset` (Unlicense) | Alternativa |
| `es_MX-ald-x_low` | Español de México, ligera, 16 kHz | 20,0 MB | Igual que la anterior | Alternativa liviana |
| `es_ES-davefx-medium` | Español de España, media, 22,05 kHz | 60,3 MB | Piper voices (MIT); dataset `OHF-Voice/voice-datasets` (CC0) | **Voz fija usada siempre en la semana 1** |

Todas las voces son de licencia permisiva (MIT/Unlicense/CC0), sin NC, ND ni SA. Los archivos de voz viven fuera del repositorio; aquí solo se versionan las muestras MP3, el plan y el reporte.

## Muestras para elegir

Abre `social/audio/voice/muestras-voces.html` en el navegador (o escucha los MP3 de `samples/`). Las tres leen el mismo texto de presentación:

- `samples/muestra-es_MX-ald-medium.mp3` — Voz A (México, alternativa).
- `samples/muestra-es_MX-ald-x_low.mp3` — Voz B (México, versión ligera).
- `samples/muestra-es_ES-davefx-medium.mp3` — Voz C (España, **voz fija elegida para las 7 piezas**).

La voz por defecto y usada siempre es `es_ES-davefx-medium` con `lengthScale 0.92`. Para cambiarla: edita `window.VOICE_CONFIG` en `social/videos/scenes/videos-data.js` (`model` y, si hace falta, `lengthScale`) y vuelve a generar voz y audio:

```powershell
node social/tools/build_voice_plan.js
python social/tools/build_voice.py
python social/tools/prepare_music.py
python social/tools/build_audio.py
```

> Si el modelo cambia de duración, `build_voice.py` avisa cuando un segmento no cabe en su escena; ajusta las escenas/captions en `videos-data.js` antes de renderizar.

## Cómo funciona la narración

- `social/videos/scenes/videos-data.js` guarda por video `voice.segments`: una entrada por escena con el texto hablado y los subtítulos (`captions`) que se muestran.
- `social/tools/build_voice_plan.js` exporta `social/audio/voice/plan.json`.
- `social/tools/build_voice.py` sintetiza cada escena con Piper (`--length-scale 0.92`, `--sentence-silence 0.08`), verifica que quepa antes del corte y arma `social/audio/work/<slug>/voice-track.wav` (48 kHz estéreo, alineada a las escenas).
- `social/videos/scenes/player.js` deriva los subtítulos de `voice.segments`, de modo que el texto en pantalla y la voz comparten fuente de verdad.
- `social/audio/voice/report.json` registra duración, palabras y margen mínimo por pieza. El texto se escribe para TTS: “+58Studio” se locuta como “más cincuenta y ocho Studio”, “IA” como “inteligencia artificial”, “PDF” como “pe-de-efe” y el correo queda en pantalla (no se deletrea para no alargar el cierre).

## Privacidad y límites

- Piper corre offline en la PC local; no envía guiones a servicios externos.
- La voz es sintética y autorizada por el usuario; no imita ni clona personas reales.
- El texto de los guiones no incluye datos privados, credenciales ni afirmaciones no verificadas.
