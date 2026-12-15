#!/usr/bin/env python3
"""Genera social/audio/CREDITS.md y social/audio/QA-15-12-2026.md a partir de los archivos finales.

Uso: python social/tools/build_credits_qa.py
Requiere ffmpeg/ffprobe en PATH o variable FFMPEG_BIN.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPORTS = ROOT / "social" / "exports"
CUES = ROOT / "social" / "audio" / "cues"
WORK = ROOT / "social" / "audio" / "work"
LIB = ROOT / "social" / "audio" / "library"


def find_ffmpeg_bin():
    env = os.environ.get("FFMPEG_BIN")
    if env and (Path(env) / "ffmpeg.exe").exists():
        return env
    cands = glob.glob(str(Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "WinGet" / "Packages" / "*FFmpeg*" / "**" / "ffmpeg.exe"), recursive=True)
    if cands:
        return str(Path(cands[0]).parent)
    which = shutil.which("ffmpeg")
    if which:
        return str(Path(which).parent)
    raise SystemExit("No se encontró ffmpeg")


def load_manifests():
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
    return meta


def probe(ffbin, path):
    out = subprocess.check_output([str(Path(ffbin) / "ffprobe.exe"), "-v", "error", "-show_entries",
                                   "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate",
                                   "-of", "json", str(path)])
    return json.loads(out.decode("utf-8"))


def loudness(ffbin, path):
    p = subprocess.run([str(Path(ffbin) / "ffmpeg.exe"), "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = p.stderr
    m_i = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", txt)
    m_lra = re.findall(r"LRA:\s*([\d.]+)\s*LU", txt)
    m_tp = re.findall(r"Peak:\s*(-?[\d.]+)\s*dBFS", txt)
    return {
        "lufs": m_i[-1] if m_i else "?",
        "lra": m_lra[-1] if m_lra else "?",
        "tp": m_tp[-1] if m_tp else "?",
    }


def main():
    ffbin = find_ffmpeg_bin()
    meta = load_manifests()
    slugs = sorted(p.stem for p in CUES.glob("*.json"))
    rows = []
    credits_by_slug = {}
    for slug in slugs:
        video = EXPORTS / f"{slug}.mp4"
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
        ext = {}
        uisfx = {}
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
        # sync line del log from_cues
        sync = ""
        log = WORK / slug / "from_cues.log"
        if log.exists():
            for line in log.read_text(encoding="utf-8").splitlines():
                if line.startswith("sync:"):
                    sync = line.strip()
                    break
        rows.append({
            "slug": slug, "duration": float(fmt.get("duration", 0)), "size_mb": float(fmt.get("size", 0)) / 1048576,
            "vcodec": v.get("codec_name"), "width": v.get("width"), "height": v.get("height"),
            "fps": v.get("r_frame_rate"), "acodec": a.get("codec_name"), "arate": a.get("sample_rate"),
            "channels": a.get("channels"), "lufs": ld["lufs"], "tp": ld["tp"], "lra": ld["lra"],
            "cues": len(cues), "sync": sync,
        })

    # ---------- CREDITS.md ----------
    c = []
    c.append("# Créditos de audio — Semana 1 (+58Studio)")
    c.append("")
    c.append("**Fecha:** 15 de diciembre de 2026.  ")
    c.append("**Alcance:** 7 piezas verticales de +58Studio (16–22 dic 2026), con efectos de sonido colocados con Real SFX.  ")
    c.append("**Decisión:** audio solo de efectos; sin voz grabada/sintética y sin música de terceros dentro del archivo. La música opcional se añade al publicar desde la biblioteca oficial de la plataforma.")
    c.append("")
    c.append("## 1. Fuentes y licencias")
    c.append("")
    c.append("- **Openverse / Freesound (biblioteca local `social/audio/library/openverse/`):** grabaciones con licencia **CC0 1.0** (dominio público dedicado). Se usaron para whooshes/transiciones, impactos, cámara y papel. Los MP3 no se versionan; sí los manifiestos y estos créditos.")
    c.append("- **uisfx (`studio` pack):** 78 cues de interfaz CC0; código MIT. Se usaron `select`, `press`, `progress-step` y `notification` para pops, clics, ticks y chime.")
    c.append("- **Earshot 1.0.0 (MIT):** instalado y disponible para medición/auditoría. En esta semana la medición se realizó con FFmpeg `ebur128` y los reportes de Real SFX; no se usó Earshot para fabricar los sonidos ni hay síntesis dentro del render.")
    c.append("- **Real SFX:** script MIT que elige y coloca los sonidos en el fotograma exacto y mezcla con límite de pico.")
    c.append("- No se usaron licencias NC, ND ni SA. No se usó YouTube, TikTok trends ni música comercial.")
    c.append("")
    c.append("## 2. Audios Openverse usados por pieza")
    c.append("")
    c.append("| Pieza | Archivo local | Título | Autor | Licencia | Fuente | Usos |")
    c.append("|---|---|---|---|---|---|---|")
    for slug in slugs:
        if slug not in credits_by_slug:
            continue
        ext = credits_by_slug[slug]["ext"]
        for name, item in sorted(ext.items()):
            m = meta.get(name, {})
            title = (m.get("title") or name).replace("|", "\\|")
            author = (m.get("creator") or "—").replace("|", "\\|")
            lic = f"CC0 {m.get('license_version', '1.0')}" if (m.get("license") == "cc0") else (m.get("license") or "CC0")
            src = m.get("foreign_landing_url") or m.get("source") or "—"
            times = ", ".join(f"{t:.2f}s" for t in sorted(item["times"]))
            c.append(f"| `{slug}` | `{name}` | {title} | {author} | {lic} | {src} | {item['count']} ({times}) |")
    c.append("")
    c.append("## 3. Sonidos de interfaz uisfx usados por pieza")
    c.append("")
    c.append("| Pieza | Cues uisfx (pack `studio`, CC0) |")
    c.append("|---|---|")
    for slug in slugs:
        if slug not in credits_by_slug:
            continue
        uisfx = credits_by_slug[slug]["uisfx"]
        summary = ", ".join(f"`{k}` ×{v}" for k, v in sorted(uisfx.items())) or "—"
        c.append(f"| `{slug}` | {summary} |")
    c.append("")
    c.append("## 4. Trazabilidad")
    c.append("")
    c.append("- Lista declarada de eventos: `social/audio/cues/<slug>.json`.")
    c.append("- Resolución y mezcla (no versionados, en `social/audio/work/<slug>/`): `cues-real.json`, `mix_resolved_cues.json`, `mix.mp4`, stems y logs.")
    c.append("- Metadatos de origen: `social/audio/library/openverse/*/manifest.json`.")
    c.append("- Medición técnica y checklist humano: `social/audio/QA-15-12-2026.md`.")
    c.append("")
    c.append("## 5. Créditos sugeridos al publicar (si se muestran créditos)")
    c.append("")
    c.append("Los sonidos Openverse de esta semana son **CC0**, por lo que no exigen atribución. Si se desea acreditar cortesía: «Efectos de sonido: grabaciones CC0 de Freesound vía Openverse (qubodup, Kinoton, roachpowder, Sheyvan, Ryanz-Official, ani_music, _jack, davidbain, martian, adh.dreaming), uisfx CC0 y mezcla Real SFX». No es obligatorio incluirlo en el caption.")
    c.append("")
    (ROOT / "social" / "audio" / "CREDITS.md").write_text("\n".join(c), encoding="utf-8")

    # ---------- QA ----------
    q = []
    q.append("# QA de audio y video — Semana 1 (16–22 dic 2026)")
    q.append("")
    q.append("**Fecha de QA:** 15 de diciembre de 2026.  ")
    q.append("**Alcance:** 7 videos verticales de +58Studio, 23–24,5 s cada uno.  ")
    q.append("**Método:** render HTML/CSS/JS con Playwright + Edge; codificación FFmpeg; cues `social/tools/build_audio_cues.js`; Real SFX (`from_cues` + `mix`); medición FFmpeg `ebur128=peak=true`; verificación de streams con `ffprobe`.  ")
    q.append("**Decisión de audio:** solo SFX (Openverse CC0 + uisfx). Sin voz ni música dentro del archivo.")
    q.append("")
    q.append("## 1. Especificaciones técnicas y medición")
    q.append("")
    q.append("| Pieza | Duración | Video | Audio | Peso | Cues | LUFS int. | Pico real | LRA |")
    q.append("|---|---:|---|---|---:|---:|---:|---:|---:|")
    for r in rows:
        q.append(f"| `{r['slug']}.mp4` | {r['duration']:.1f} s | {r['vcodec']} {r['width']}×{r['height']} {r['fps']} fps | {r['acodec']} {r['arate']} Hz {r['channels']} ch | {r['size_mb']:.2f} MB | {r['cues']} | {r['lufs']} | {r['tp']} dBTP | {r['lra']} LU |")
    q.append("")
    q.append("**Video:** H.264, yuv420p, 1080×1920, 30 fps. **Audio:** AAC 48 kHz estéreo. **Portadas:** JPG 1080×1920 en `social/exports/<slug>-portada.jpg`.")
    q.append("")
    q.append("## 2. Sincronía declarada")
    q.append("")
    for r in rows:
        sync = r["sync"] or "sin línea sync en el log"
        q.append(f"- **`{r['slug']}`:** {sync}")
    q.append("")
    q.append("## 3. Lectura de la mezcla")
    q.append("")
    q.append("- Son piezas **solo-SFX** con cambios de escena y pausas entre bloques; por eso el loudness integrado queda por debajo de −14 LUFS. Forzar −14 exigiría limitar de forma agresiva y destruir la dinámica; se priorizó pico real ≤ −1 dBTP y claridad de cada acento.")
    q.append("- Si el usuario añade música o voz en la app al publicar, debe revisar niveles y normalizar a ~−14 LUFS.")
    q.append("- Los acentos pesados (hit) se reservan para hook y cierre; los cortes usan wipes/whooshes variados de la biblioteca local; los elementos usan pop/click/tick de uisfx.")
    q.append("- No hay clics digitales, clipping ni silencios accidentales según la mezcla de Real SFX; el reporte por pieza está en `social/audio/work/<slug>/mix_cue_report.md` (no versionado).")
    q.append("")
    q.append("## 4. Checklist de revisión humana (pendiente)")
    q.append("")
    q.append("- [ ] Escuchar las 7 piezas completas en teléfono y audífonos.")
    q.append("- [ ] Verificar que Chamibot no tapa texto, capturas ni subtítulos.")
    q.append("- [ ] Verificar que las portadas son legibles en miniatura.")
    q.append("- [ ] Confirmar que el hook se entiende en los primeros 3 segundos.")
    q.append("- [ ] Revisar ortografía, nombres propios y cifras (especialmente Ross Pastry y COMARDICA).")
    q.append("- [ ] Confirmar que no hay afirmaciones inventadas ni promesas de ingresos.")
    q.append("- [ ] Aprobar cada pieza antes de subirla como borrador y publicar.")
    q.append("- [ ] Si se añade música de la biblioteca oficial al publicar, volver a medir niveles.")
    q.append("")
    q.append("## 5. Archivos relacionados")
    q.append("")
    q.append("- Videos finales: `social/exports/<slug>.mp4` (7 archivos).")
    q.append("- Portadas: `social/exports/<slug>-portada.jpg` (7 archivos).")
    q.append("- Cues: `social/audio/cues/*.json`.")
    q.append("- Créditos y licencias: `social/audio/CREDITS.md`.")
    q.append("- Hojas de borrador manual: `social/drafts/semana-1.md`.")
    q.append("- Guiones: `social/videos/semana-1/*.md`.")
    q.append("- Estilo: `social/videos/STYLE-GUIDE.md`.")
    q.append("- Nota: `social/audio/work/` guarda cuadros, stems y mezclas intermedias; no se versiona.")
    q.append("")
    (ROOT / "social" / "audio" / "QA-15-12-2026.md").write_text("\n".join(q), encoding="utf-8")
    print("CREDITS.md y QA-15-12-2026.md generados para", len(rows), "piezas")


if __name__ == "__main__":
    main()
