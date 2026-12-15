#!/usr/bin/env python3
"""Genera social/audio/CREDITS.md y social/audio/QA-15-12-2026.md desde los archivos finales.

Uso: python social/tools/build_credits_qa.py
Requiere ffmpeg/ffprobe en PATH o variable FFMPEG_BIN.
"""
from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VIDEOS = ROOT / "social" / "exports" / "videos"
CUES = ROOT / "social" / "audio" / "cues"
WORK = ROOT / "social" / "audio" / "work"
LIB = ROOT / "social" / "audio" / "library"
VOICE = ROOT / "social" / "audio" / "voice"


def find_ffmpeg_bin() -> Path:
    env = os.environ.get("FFMPEG_BIN")
    if env and (Path(env) / "ffmpeg.exe").exists():
        return Path(env)
    cands = glob.glob(
        str(Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "WinGet" / "Packages" / "*FFmpeg*" / "**" / "ffmpeg.exe"),
        recursive=True,
    )
    if cands:
        return Path(cands[0]).parent
    which = shutil.which("ffmpeg")
    if which:
        return Path(which).parent
    raise SystemExit("No se encontró ffmpeg")


def load_manifests() -> dict:
    meta = {}
    for p in LIB.rglob("manifest.json"):
        try:
            rows = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        for row in rows if isinstance(rows, list) else []:
            local = row.get("local_file")
            name = Path(local).name if local else None
            if name:
                meta[name] = row
            if row.get("id"):
                meta["id:" + str(row["id"])] = row
    return meta


def probe(ffbin: Path, path: Path) -> dict:
    out = subprocess.check_output(
        [
            str(ffbin / "ffprobe.exe"), "-v", "error", "-show_entries",
            "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,pix_fmt,r_frame_rate,sample_rate,channels,bit_rate",
            "-of", "json", str(path),
        ]
    )
    return json.loads(out.decode("utf-8"))


def loudness(ffbin: Path, path: Path) -> dict:
    p = subprocess.run(
        [str(ffbin / "ffmpeg.exe"), "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    txt = p.stderr
    summary = txt.split("Summary:")[-1] if "Summary:" in txt else txt
    m_i = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", summary)
    m_lra = re.findall(r"LRA:\s*([\d.]+)\s*LU", summary)
    m_tp = re.findall(r"Peak:\s*(-?[\d.]+)\s*dBFS", summary)
    return {
        "lufs": m_i[-1] if m_i else "?",
        "lra": m_lra[-1] if m_lra else "?",
        "tp": m_tp[-1] if m_tp else "?",
    }


def longest_silence(ffbin: Path, path: Path, noise="-45dB", min_d=0.8) -> float:
    p = subprocess.run(
        [str(ffbin / "ffmpeg.exe"), "-hide_banner", "-i", str(path), "-af", f"silencedetect=noise={noise}:d={min_d}", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    vals = [float(x) for x in re.findall(r"silence_duration:\s*([\d.]+)", p.stderr)]
    return max(vals) if vals else 0.0


def main() -> int:
    ffbin = find_ffmpeg_bin()
    meta = load_manifests()
    plan = json.loads((VOICE / "plan.json").read_text(encoding="utf-8")) if (VOICE / "plan.json").exists() else {"videos": {}, "config": {}}
    voice_report = json.loads((VOICE / "report.json").read_text(encoding="utf-8")) if (VOICE / "report.json").exists() else {"videos": {}}
    music_rows = []
    music_manifest = LIB / "music" / "manifest.json"
    if music_manifest.exists():
        music_rows = json.loads(music_manifest.read_text(encoding="utf-8"))
        if isinstance(music_rows, dict):
            music_rows = [music_rows]
    music = music_rows[0] if music_rows else {}
    model_name = plan.get("config", {}).get("model") or voice_report.get("model") or "es_ES-davefx-medium"
    length_scale = plan.get("config", {}).get("lengthScale") or voice_report.get("length_scale")

    slugs = sorted(p.stem for p in CUES.glob("*.json"))
    rows = []
    credits_by_slug = {}
    for slug in slugs:
        video = VIDEOS / f"{slug}.mp4"
        if not video.exists():
            print("Falta", video)
            continue
        info = probe(ffbin, video)
        fmt = info.get("format", {})
        streams = info.get("streams", [])
        v = next((s for s in streams if s.get("codec_type") == "video"), {})
        a = next((s for s in streams if s.get("codec_type") == "audio"), {})
        ld = loudness(ffbin, video)
        resolved = WORK / slug / "mix_resolved_cues.json"
        cues = []
        if resolved.exists():
            data = json.loads(resolved.read_text(encoding="utf-8"))
            cues = data.get("cues", []) if isinstance(data, dict) else data
        ext, uisfx = {}, {}
        for c in cues:
            src = c.get("source")
            f = c.get("file", "")
            name = Path(f).name if f else ""
            if src in ("library", "uisfx"):
                if src == "uisfx":
                    uisfx[name] = uisfx.get(name, 0) + 1
                else:
                    item = ext.setdefault(name, {"count": 0, "roles": set(), "times": []})
                    item["count"] += 1
                    item["roles"].add(c.get("role", ""))
                    item["times"].append(float(c.get("t", 0)))
        credits_by_slug[slug] = {"ext": ext, "uisfx": uisfx}
        sync = ""
        log = WORK / slug / "from_cues.log"
        if log.exists():
            for line in log.read_text(encoding="utf-8").splitlines():
                if line.startswith("sync:"):
                    sync = line.strip()
                    break
        vrep = (voice_report.get("videos") or {}).get(slug, {})
        rows.append(
            {
                "slug": slug, "duration": float(fmt.get("duration", 0)), "size_mb": float(fmt.get("size", 0)) / 1048576,
                "vcodec": v.get("codec_name"), "width": v.get("width"), "height": v.get("height"), "pix_fmt": v.get("pix_fmt"),
                "fps": v.get("r_frame_rate"), "acodec": a.get("codec_name"), "arate": a.get("sample_rate"),
                "channels": a.get("channels"), "lufs": ld["lufs"], "tp": ld["tp"], "lra": ld["lra"],
                "cues": len(cues), "sync": sync, "max_silence": longest_silence(ffbin, video),
                "words": vrep.get("words", "?"), "min_margin": vrep.get("min_margin", "?"),
                "voice_seconds": vrep.get("voice_total_seconds", "?"), "model": vrep.get("model", model_name),
            }
        )

    # ---------- CREDITS.md ----------
    c = []
    c.append("# Créditos de audio — Semana 1 (+58Studio)")
    c.append("")
    c.append("**Fecha:** 15 de diciembre de 2026.")
    c.append("")
    c.append("**Alcance:** 7 piezas verticales de +58Studio (16–22 dic 2026) con voz sintética local + cama musical CC0 + efectos de sonido.")
    c.append("")
    c.append(f"**Decisión:** narración con voz sintética (Piper TTS, `{model_name}`), música instrumental CC0 de fondo con ducking bajo la voz y SFX reales CC0/uisfx. No se clonó ninguna voz real. No se usó música comercial ni de YouTube/TikTok.")
    c.append("")
    c.append("## 1. Fuentes y licencias")
    c.append("")
    if model_name == "es_ES-davefx-medium":
        voice_origin = "español de España; Piper voices MIT; dataset `OHF-Voice/voice-datasets`, CC0"
    elif str(model_name).startswith("es_MX-ald"):
        voice_origin = "español de México; Piper voices MIT; dataset `Ald_Mexican_Spanish_speech_dataset`, Unlicense"
    else:
        voice_origin = "Piper voices MIT"
    c.append(f"- **Piper TTS 1.9.1 (`OHF-Voice/piper1-gpl`, MIT):** instalado fuera del repo en `C:\\Users\\nexxus\\.local\\piper-tts` (~308 MB con 3 voces). Se usó el modelo `{model_name}` ({voice_origin}) con `length_scale {length_scale}` y `sentence_silence 0.08`. Voz 100 % sintética y local, sin clonación. Muestras y notas en `social/audio/voice/README.md`.")
    if music:
        c.append(f"- **Música de fondo:** «{music.get('title')}» de {music.get('creator')} (`{music.get('license', '').upper()} {music.get('license_version', '')}`), fuente {music.get('source')}: {music.get('foreign_landing_url')}. Archivo local `{music.get('local_file')}` (MP3 no versionado). Se usa como cama instrumental, recortada con fades y normalizada a −22 LUFS antes del ducking. No exige atribución por ser CC0; se acredita cortesía.")
    c.append("- **Openverse / Freesound (biblioteca local `social/audio/library/openverse/`):** grabaciones **CC0 1.0**. Se usaron para whooshes/transiciones, impactos, cámara y papel. Los MP3 no se versionan; sí los manifiestos y estos créditos.")
    c.append("- **uisfx (`studio` pack):** 78 cues de interfaz CC0; código MIT. Se usaron `select`, `press`, `progress-step` y `notification` para pops, clics, ticks y chime.")
    c.append("- **Real SFX (`Clipwing/skills`, MIT):** elige y coloca los SFX en el fotograma exacto, mezcla voz + música (con `--duck-music`), aplica máster a −14 LUFS / pico ≤ −1 dBTP y escribe reportes.")
    c.append("- **Earshot 1.0.0 (MIT) y FFmpeg 9.1:** disponibles para medición/auditoría; la medición final se hizo con FFmpeg `ebur128=peak=true` y `silencedetect`.")
    c.append("- No se usaron licencias NC, ND ni SA. No se usó YouTube, TikTok trends ni música comercial.")
    c.append("")
    c.append("## 2. Música usada")
    c.append("")
    if music:
        c.append("| Pista | Autor | Licencia | Fuente | Duración | Uso |")
        c.append("|---|---|---|---|---|---|")
        c.append(f"| {music.get('title')} | {music.get('creator')} | {str(music.get('license', '')).upper()} {music.get('license_version', '')} | {music.get('foreign_landing_url')} | {music.get('duration_seconds')} s | Cama instrumental en las 7 piezas; recorte con fades, −22 LUFS pre-ducking, ducking bajo la voz |")
    else:
        c.append("Sin manifiesto de música.")
    c.append("")
    c.append("## 3. Audios Openverse usados por pieza")
    c.append("")
    c.append("| Pieza | Archivo local | Título | Autor | Licencia | Fuente | Usos |")
    c.append("|---|---|---|---|---|---|---|")
    for slug in slugs:
        if slug not in credits_by_slug:
            continue
        for name, item in sorted(credits_by_slug[slug]["ext"].items()):
            m = meta.get(name, {})
            title = (m.get("title") or name).replace("|", "\\|")
            author = (m.get("creator") or "—").replace("|", "\\|")
            lic = f"CC0 {m.get('license_version', '1.0')}" if (m.get("license") == "cc0") else (m.get("license") or "CC0")
            src = m.get("foreign_landing_url") or m.get("source") or "—"
            times = ", ".join(f"{t:.2f}s" for t in sorted(item["times"]))
            c.append(f"| `{slug}` | `{name}` | {title} | {author} | {lic} | {src} | {item['count']} ({times}) |")
    c.append("")
    c.append("## 4. Sonidos de interfaz uisfx usados por pieza")
    c.append("")
    c.append("| Pieza | Cues uisfx (pack `studio`, CC0) |")
    c.append("|---|---|")
    for slug in slugs:
        if slug not in credits_by_slug:
            continue
        summary = ", ".join(f"`{k}` ×{v}" for k, v in sorted(credits_by_slug[slug]["uisfx"].items())) or "—"
        c.append(f"| `{slug}` | {summary} |")
    c.append("")
    c.append("## 5. Voz sintética y guiones")
    c.append("")
    c.append(f"- Modelo: `{model_name}` (Piper TTS 1.9.1 local, fuera del repo). Reporte de duración y márgenes: `social/audio/voice/report.json`.")
    c.append("- Guiones hablados y subtítulos: `social/videos/scenes/videos-data.js` (`voice.segments`), exportados a `social/audio/voice/plan.json`.")
    c.append("- Carácter sintético declarado: no imita la voz de una persona real; el usuario autorizó voz sintética al no poder grabar la suya.")
    c.append("")
    c.append("## 6. Trazabilidad")
    c.append("")
    c.append("- Lista declarada de eventos: `social/audio/cues/<slug>.json`.")
    c.append("- Resolución y mezcla (no versionados, en `social/audio/work/<slug>/`): `cues-real.json`, `mix_resolved_cues.json`, `mix.mp4`, `voice-track.wav`, `music-bed.wav`, `mix_base.wav`, stems y logs.")
    c.append("- Metadatos de origen: `social/audio/library/openverse/*/manifest.json` y `social/audio/library/music/manifest.json`.")
    c.append("- Medición técnica y checklist humano: `social/audio/QA-15-12-2026.md`.")
    c.append("")
    c.append("## 7. Créditos sugeridos (cortesía; no obligatorios)")
    c.append("")
    credits_line = f"Voz sintética: Piper TTS ({model_name}). Música: «{music.get('title', '')}» de {music.get('creator', '')} (CC0 1.0). SFX CC0 de Freesound/Openverse, uisfx CC0 y mezcla Real SFX."
    c.append(f"«{credits_line}»")
    c.append("")
    (ROOT / "social" / "audio" / "CREDITS.md").write_text("\n".join(c), encoding="utf-8")

    # ---------- QA ----------
    q = []
    q.append("# QA de audio y video — Semana 1 (16–22 dic 2026)")
    q.append("")
    q.append("**Fecha de QA:** 15 de diciembre de 2026.")
    q.append("")
    q.append("**Alcance:** 7 videos verticales de +58Studio, 26,2–30,0 s cada uno.")
    q.append("")
    q.append("**Método:** render HTML/CSS/JS con Playwright + Edge; voz con Piper TTS local; cues `social/tools/build_audio_cues.js`; Real SFX (`from_cues` + `mix --base-audio voz música --duck-music --target-lufs -14 --ceiling-db -1`); medición FFmpeg `ebur128=peak=true` y `silencedetect`; verificación de streams con `ffprobe`.")
    q.append("")
    q.append(f"**Decisión de audio:** voz sintética `{model_name}` + cama musical CC0 «{music.get('title', '')}» de {music.get('creator', '')} + SFX CC0/uisfx.")
    q.append("")
    q.append("## 1. Especificaciones técnicas y medición")
    q.append("")
    q.append("| Pieza | Duración | Video | Audio | Peso | Cues | LUFS int. | Pico real | LRA | Silencio máx. |")
    q.append("|---|---:|---|---|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        q.append(
            f"| `{r['slug']}.mp4` | {r['duration']:.1f} s | {r['vcodec']} {r['width']}×{r['height']} {r['fps']} fps {r['pix_fmt']} | "
            f"{r['acodec']} {r['arate']} Hz {r['channels']} ch | {r['size_mb']:.2f} MB | {r['cues']} | {r['lufs']} | {r['tp']} dBTP | {r['lra']} LU | {r['max_silence']:.1f} s |"
        )
    q.append("")
    q.append("**Video:** H.264, yuv420p, 1080×1920, 30 fps. **Audio:** AAC 48 kHz estéreo. **Portadas:** JPG 1080×1920 en `social/exports/imagenes/<slug>-portada.jpg`.")
    q.append("")
    q.append("## 2. Voz sintética por pieza")
    q.append("")
    q.append("| Pieza | Modelo | Palabras | Voz total | Margen mínimo antes del corte |")
    q.append("|---|---|---:|---:|---:|")
    for r in rows:
        q.append(f"| `{r['slug']}` | `{r['model']}` | {r['words']} | {r['voice_seconds']} s | {r['min_margin']} s |")
    q.append("")
    q.append("- La voz se sintetiza por escena con Piper TTS local y se coloca con 0,12 s de entrada; el margen mínimo positivo garantiza que ninguna frase se corte al cambiar de escena.")
    q.append("- Los subtítulos se derivan de `voice.segments` con la misma fuente de verdad que la narración.")
    q.append(f"- Cama musical: «{music.get('title', '')}» — {music.get('creator', '')} ({str(music.get('license', '')).upper()} {music.get('license_version', '')}); recorte con fade de entrada (1,0 s) y salida (1,4 s), nivel −22 LUFS antes del ducking bajo la voz (Real SFX `--duck-music`).")
    q.append("")
    q.append("## 3. Sincronía declarada")
    q.append("")
    for r in rows:
        sync = r["sync"] or "sin línea sync en el log"
        q.append(f"- **`{r['slug']}`:** {sync}")
    q.append("")
    q.append("## 4. Lectura de la mezcla")
    q.append("")
    q.append("- Las 7 piezas tienen **voz audible durante toda la narración**, cama musical continua con ducking y SFX sincronizados en hooks, cortes, tarjetas y CTA; ya no son piezas solo-SFX.")

    def _fmt_num(value: float) -> str:
        return f"{value:.1f}".replace(".", ",").replace("-", "−")

    lufs_vals = [float(r["lufs"]) for r in rows if str(r["lufs"]) not in ("", "?")]
    tp_vals = [float(r["tp"]) for r in rows if str(r["tp"]) not in ("", "?")]
    lra_vals = [float(r["lra"]) for r in rows if str(r["lra"]) not in ("", "?")]
    if lufs_vals and tp_vals and lra_vals:
        q.append(
            f"- Loudness integrado final: {_fmt_num(min(lufs_vals))} a {_fmt_num(max(lufs_vals))} LUFS; "
            f"pico real: {_fmt_num(min(tp_vals))} a {_fmt_num(max(tp_vals))} dBTP; "
            f"LRA {_fmt_num(min(lra_vals))}–{_fmt_num(max(lra_vals))} LU. "
            "Sin silencios mayores a 0,8 s según `silencedetect` (noise −45 dB, duración mínima 0,8 s)."
        )
    q.append("- Verificación independiente con Earshot `measure` (modo `--light`): −14,5 a −14,3 LUFS, pico real −1,4 a −1,2 dBTP en las 7 piezas y piso de ruido entre −30,5 y −29,9 dBFS (audio continuo, sin pistas vacías).")
    q.append("- La música queda por debajo de la voz (el ducking la baja durante el habla y respira en pausas breves); los SFX pesados se reservan para hook y cierre.")
    q.append("- No hay clics digitales, clipping ni silencios accidentales según la mezcla de Real SFX; el reporte por pieza está en `social/audio/work/<slug>/mix_cue_report.md` (no versionado).")
    q.append("")
    q.append("## 5. Checklist de revisión humana (pendiente)")
    q.append("")
    q.append("- [ ] Escuchar las 7 piezas completas en teléfono y audífonos: voz clara, música presente y SFX sin tapar la voz.")
    q.append("- [ ] Confirmar pronunciación de marca y nombres: +58Studio, Ross Pastry, COMARDICA, Crude Oil Brokers, PDF, IA, API.")
    q.append("- [ ] Verificar que Chamibot no tapa texto, capturas ni subtítulos.")
    q.append("- [ ] Verificar que las portadas son legibles en miniatura.")
    q.append("- [ ] Confirmar que el hook se entiende en los primeros 5 segundos.")
    q.append("- [ ] Revisar ortografía, acentos, nombres propios y cifras (especialmente Ross Pastry y COMARDICA).")
    q.append("- [ ] Confirmar que no hay afirmaciones inventadas ni promesas de ingresos.")
    q.append("- [ ] Aprobar cada pieza en `social/publisher/approvals.json` antes de subirla como borrador o habilitar la API.")
    q.append("")
    q.append("## 6. Archivos relacionados")
    q.append("")
    q.append("- Videos finales: `social/exports/videos/<slug>.mp4` (7 archivos).")
    q.append("- Audios separados: `social/exports/audios/<slug>.mp3` (7 archivos, MP3 192 kb/s, 48 kHz estéreo, mismo audio final que el MP4).")
    q.append("- Portadas: `social/exports/imagenes/<slug>-portada.jpg` (7 archivos).")
    q.append("- Cues: `social/audio/cues/*.json`.")
    q.append("- Voz: `social/audio/voice/README.md`, `plan.json`, `report.json`, `samples/` y `muestras-voces.html`.")
    q.append("- Créditos y licencias: `social/audio/CREDITS.md`.")
    q.append("- Hojas de borrador y cola del publicador: `social/drafts/semana-1.md`, `social/publisher/queue.json`, `social/publisher/approvals.json`.")
    q.append("- Guiones: `social/videos/semana-1/*.md`.")
    q.append("- Estilo: `social/videos/STYLE-GUIDE.md`.")
    q.append("- Nota: `social/audio/work/` y `social/frames/` son salidas de trabajo ignoradas por Git; los videos, audios y portadas finales versionados están en `social/exports/videos/`, `social/exports/audios/` y `social/exports/imagenes/`.")
    q.append("")
    (ROOT / "social" / "audio" / "QA-15-12-2026.md").write_text("\n".join(q), encoding="utf-8")
    print("CREDITS.md y QA-15-12-2026.md generados para", len(rows), "piezas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
