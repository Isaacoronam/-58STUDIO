#!/usr/bin/env python3
"""Prepara las camas musicales por pieza a partir de la biblioteca local.

Lee social/audio/library/music/manifest.json (solo CC0 / dominio público / CC BY),
descarga el audio si falta (los MP3 no se versionan) y genera para cada video:
  social/audio/work/<slug>/music-bed.wav  (48 kHz estéreo, recortada, con fades,
  normalizada a un nivel de cama bajo para que la voz lidere).

Uso: python social/tools/prepare_music.py [slug ...]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN_FILE = ROOT / "social" / "audio" / "voice" / "plan.json"
MUSIC_DIR = ROOT / "social" / "audio" / "library" / "music"
MANIFEST = MUSIC_DIR / "manifest.json"
WORK = ROOT / "social" / "audio" / "work"
ALLOWED = {"cc0", "pdm", "by"}
UA = {"User-Agent": "58Studio-audio/1.0 (contact: more58studio@gmail.com)"}
BED_LUFS = -22.0
BED_TP = -4.0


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
    raise SystemExit("No se encontró ffmpeg. Define FFMPEG_BIN.")


def load_track() -> dict:
    if not MANIFEST.exists():
        raise SystemExit(f"Falta {MANIFEST}")
    rows = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if isinstance(rows, dict):
        rows = [rows]
    active = [r for r in rows if r.get("active", True)]
    if not active:
        raise SystemExit("El manifiesto de música no tiene pistas activas")
    track = active[0]
    if (track.get("license") or "").lower() not in ALLOWED:
        raise SystemExit(f"Licencia no permitida para música: {track.get('license')}")
    local = ROOT / track["local_file"]
    if not local.exists():
        print(f"Descargando cama musical CC0: {track['title']} — {track['creator']}...")
        local.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(track["url"], headers=UA)
        with urllib.request.urlopen(req, timeout=120) as resp, local.open("wb") as fh:
            fh.write(resp.read())
    return track


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit("FFmpeg falló:\n" + "\n".join(cmd) + "\n" + r.stderr[-1200:])
    return r


def build_bed(ffmpeg: Path, src: Path, duration: float, out: Path) -> None:
    # 1) Recorte con loop si la pista fuera más corta, fades de entrada/salida,
    #    y medición de loudness para normalizar la cama a BED_LUFS.
    tmp = out.with_suffix(".raw.wav")
    out.parent.mkdir(parents=True, exist_ok=True)
    fade_out = max(0.4, duration - 1.4)
    run(
        [
            str(ffmpeg),
            "-y",
            "-loglevel",
            "error",
            "-stream_loop",
            "-1",
            "-i",
            str(src),
            "-t",
            f"{duration:.3f}",
            "-af",
            f"aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo,"
            f"afade=t=in:st=0:d=1.0,afade=t=out:st={fade_out:.3f}:d=1.4",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(tmp),
        ]
    )
    # 2) Normalización de loudness de la cama (medida y aplicada en un paso).
    run(
        [
            str(ffmpeg),
            "-y",
            "-loglevel",
            "error",
            "-i",
            str(tmp),
            "-af",
            f"loudnorm=I={BED_LUFS}:TP={BED_TP}:LRA=7:linear=true",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(out),
        ]
    )
    tmp.unlink(missing_ok=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slugs", nargs="*")
    args = ap.parse_args()
    if not PLAN_FILE.exists():
        raise SystemExit("Falta social/audio/voice/plan.json. Ejecuta antes build_voice_plan.js")
    plan = json.loads(PLAN_FILE.read_text(encoding="utf-8"))
    track = load_track()
    src = ROOT / track["local_file"]
    ffmpeg = find_ffmpeg_bin() / "ffmpeg.exe"
    slugs = args.slugs or sorted(plan["videos"].keys())
    for slug in slugs:
        if slug not in plan["videos"]:
            raise SystemExit(f"Slug no encontrado: {slug}")
        duration = float(plan["videos"][slug]["duration"])
        out = WORK / slug / "music-bed.wav"
        build_bed(ffmpeg, src, duration, out)
        print(f"[{slug}] cama musical {duration:.1f}s → {out}")
    print(f"Cama base: {track['title']} — {track['creator']} ({track['license'].upper()} {track['license_version']}), {BED_LUFS} LUFS.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
