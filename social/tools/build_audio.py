#!/usr/bin/env python3
"""Coloca SFX reales con Real SFX y mezcla el audio de cada video.

Uso (con Python 3.12 y ffmpeg disponibles):
    C:\\Users\\nexxus\\.local\\bin\\python3.12.exe social/tools/build_audio.py [slug ...]

Entrada:
  - social/audio/cues/<slug>.json
  - social/audio/work/<slug>/video-silent.mp4 (generado por render_videos.js)
Salida:
  - social/audio/work/<slug>/cues-real.json
  - social/audio/work/<slug>/mix.mp4
  - social/exports/<slug>.mp4
"""
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REAL_SFX = Path.home() / ".agents" / "skills" / "real-sfx" / "scripts"
WORK = ROOT / "social" / "audio" / "work"
CUES = ROOT / "social" / "audio" / "cues"
EXPORTS = ROOT / "social" / "exports"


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
    raise SystemExit("No se encontró ffmpeg. Define FFMPEG_BIN con la carpeta que contiene ffmpeg.exe")


def main():
    ffbin = find_ffmpeg_bin()
    env = os.environ.copy()
    env["PATH"] = ffbin + os.pathsep + str(Path.home() / ".local" / "bin") + os.pathsep + env.get("PATH", "")
    py = sys.executable
    slugs = sys.argv[1:]
    if not slugs:
        slugs = sorted(p.stem for p in CUES.glob("*.json"))
    for slug in slugs:
        cues_in = CUES / f"{slug}.json"
        work = WORK / slug
        silent = work / "video-silent.mp4"
        if not cues_in.exists():
            print(f"[{slug}] sin cues; se omite")
            continue
        if not silent.exists():
            print(f"[{slug}] sin video-silent.mp4; renderiza primero")
            continue
        resolved = work / "cues-real.json"
        mix_out = work / "mix.mp4"
        log1 = work / "from_cues.log"
        log2 = work / "mix.log"
        cmd1 = [py, str(REAL_SFX / "from_cues.py"), str(cues_in), "--video", str(silent), "--out", str(resolved), "--ui", "auto", "--no-stems"]
        print(f"\n[{slug}] from_cues...")
        r1 = subprocess.run(cmd1, cwd=str(ROOT), env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        log1.write_text(r1.stdout + "\n---STDERR---\n" + r1.stderr, encoding="utf-8")
        print("\n".join(r1.stdout.strip().splitlines()[-8:]))
        if r1.returncode != 0:
            print(r1.stderr[-1500:])
            raise SystemExit(f"from_cues falló para {slug}")
        cmd2 = [py, str(REAL_SFX / "mix.py"), str(resolved), "--out", str(mix_out), "--target-lufs", "-14", "--stems"]
        print(f"[{slug}] mix...")
        r2 = subprocess.run(cmd2, cwd=str(ROOT), env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        log2.write_text(r2.stdout + "\n---STDERR---\n" + r2.stderr, encoding="utf-8")
        print("\n".join(r2.stdout.strip().splitlines()[-10:]))
        if r2.returncode != 0:
            print(r2.stderr[-1500:])
            raise SystemExit(f"mix falló para {slug}")
        EXPORTS.mkdir(parents=True, exist_ok=True)
        final = EXPORTS / f"{slug}.mp4"
        # Normalizar el video a yuv420p limitado (los cuadros JPEG de origen son full-range)
        # conservando el audio AAC ya mezclado.
        cmd3 = [
            str(Path(ffbin) / "ffmpeg.exe"), "-y", "-loglevel", "error", "-i", str(mix_out),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-vf", "scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p",
            "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "copy", "-movflags", "+faststart", str(final),
        ]
        print(f"[{slug}] normalizando video a yuv420p...")
        r3 = subprocess.run(cmd3, cwd=str(ROOT), env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r3.returncode != 0:
            print(r3.stderr[-1000:])
            raise SystemExit(f"normalización falló para {slug}")
        print(f"[{slug}] exportado: {final}")


if __name__ == "__main__":
    main()
