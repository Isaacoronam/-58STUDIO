#!/usr/bin/env python3
"""Construye el audio final de cada video: voz sintética + cama musical CC0 + SFX.

Pipeline por pieza:
  1. `build_voice_plan.js` exporta la narración de videos-data.js (si falta el plan).
  2. `build_voice.py` sintetiza la voz con Piper TTS local (si falta la pista o con --refresh-voice).
  3. `prepare_music.py` recorta y normaliza la cama musical CC0 (si falta o con --refresh-music).
  4. Real SFX `from_cues.py` elige y coloca los SFX reales sobre los cues de la pieza.
  5. Real SFX `mix.py --base-audio voice-track.wav music-bed.wav --duck-music --target-lufs -14`
     mezcla voz + música (con ducking bajo la voz) + SFX, masteriza y muxa el video.
  6. FFmpeg normaliza el video a yuv420p/bt709 y escribe social/exports/videos/<slug>.mp4.
  7. FFmpeg extrae el audio final a MP3 192 kb/s, 48 kHz estéreo en social/exports/audios/<slug>.mp3.
  8. Las portadas JPG se renderizan en social/exports/imagenes/<slug>-portada.jpg.

Uso (Python 3.12 recomendado; FFmpeg en PATH o FFMPEG_BIN):
    python social/tools/build_audio.py [slug ...] [--refresh-voice] [--refresh-music]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REAL_SFX = Path.home() / ".agents" / "skills" / "real-sfx" / "scripts"
WORK = ROOT / "social" / "audio" / "work"
CUES = ROOT / "social" / "audio" / "cues"
VIDEOS_DIR = ROOT / "social" / "exports" / "videos"
AUDIOS_DIR = ROOT / "social" / "exports" / "audios"
PLAN = ROOT / "social" / "audio" / "voice" / "plan.json"
TARGET_LUFS = -14
CEILING_DB = -1.0


def find_ffmpeg_bin() -> Path:
    env = os.environ.get("FFMPEG_BIN")
    if env and (Path(env) / "ffmpeg.exe").exists():
        return Path(env)
    cands = glob.glob(
        str(
            Path(os.environ["LOCALAPPDATA"])
            / "Microsoft"
            / "WinGet"
            / "Packages"
            / "*FFmpeg*"
            / "**"
            / "ffmpeg.exe"
        ),
        recursive=True,
    )
    if cands:
        return Path(cands[0]).parent
    which = shutil.which("ffmpeg")
    if which:
        return Path(which).parent
    raise SystemExit("No se encontró ffmpeg. Define FFMPEG_BIN con la carpeta que contiene ffmpeg.exe")


def run_logged(cmd: list[str], log_path: Path, env: dict, label: str) -> None:
    r = subprocess.run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    log_path.write_text(r.stdout + "\n---STDERR---\n" + r.stderr, encoding="utf-8")
    lines = [ln for ln in r.stdout.strip().splitlines() if ln.strip()]
    if lines:
        print("\n".join(lines[-8:]))
    if r.returncode != 0:
        print(r.stderr[-1800:])
        raise SystemExit(f"{label} falló (código {r.returncode})")


def ensure_voice_and_music(slugs: list[str], refresh_voice: bool, refresh_music: bool, env: dict) -> None:
    if not PLAN.exists():
        print("Plan de voz ausente: generando plan.json...")
        r = subprocess.run(["node", str(ROOT / "social/tools/build_voice_plan.js")], cwd=str(ROOT), env=env)
        if r.returncode != 0:
            raise SystemExit("Falló build_voice_plan.js")
    missing_voice = refresh_voice or any(not (WORK / s / "voice-track.wav").exists() for s in slugs)
    if missing_voice:
        cmd = [sys.executable, str(ROOT / "social/tools/build_voice.py"), *slugs]
        r = subprocess.run(cmd, cwd=str(ROOT), env=env)
        if r.returncode != 0:
            raise SystemExit("Falló build_voice.py")
    missing_music = refresh_music or any(not (WORK / s / "music-bed.wav").exists() for s in slugs)
    if missing_music:
        cmd = [sys.executable, str(ROOT / "social/tools/prepare_music.py"), *slugs]
        r = subprocess.run(cmd, cwd=str(ROOT), env=env)
        if r.returncode != 0:
            raise SystemExit("Falló prepare_music.py")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--refresh-voice", action="store_true", help="Regenera la voz aunque exista")
    ap.add_argument("--refresh-music", action="store_true", help="Regenera las camas musicales aunque existan")
    args = ap.parse_args()

    ffbin = find_ffmpeg_bin()
    env = os.environ.copy()
    env["PATH"] = str(ffbin) + os.pathsep + str(Path.home() / ".local" / "bin") + os.pathsep + env.get("PATH", "")
    py = sys.executable
    slugs = args.slugs or sorted(p.stem for p in CUES.glob("*.json"))
    if not slugs:
        raise SystemExit("No hay cues en social/audio/cues/")
    ensure_voice_and_music(slugs, args.refresh_voice, args.refresh_music, env)

    for slug in slugs:
        cues_in = CUES / f"{slug}.json"
        work = WORK / slug
        silent = work / "video-silent.mp4"
        voice = work / "voice-track.wav"
        music = work / "music-bed.wav"
        missing = [str(p.relative_to(ROOT)) for p in (cues_in, silent, voice, music) if not p.exists()]
        if missing:
            raise SystemExit(f"[{slug}] faltan insumos: {', '.join(missing)}. Renderiza primero con render_videos.js.")
        resolved = work / "cues-real.json"
        mix_out = work / "mix.mp4"

        print(f"\n[{slug}] 1/4 Real SFX from_cues (elige y coloca SFX)...")
        run_logged(
            [
                py,
                str(REAL_SFX / "from_cues.py"),
                str(cues_in),
                "--video",
                str(silent),
                "--out",
                str(resolved),
                "--ui",
                "auto",
                "--no-stems",
            ],
            work / "from_cues.log",
            env,
            f"from_cues ({slug})",
        )

        print(f"[{slug}] 2/4 Real SFX mix (voz + música con ducking + SFX → {TARGET_LUFS} LUFS / {CEILING_DB} dBTP)...")
        run_logged(
            [
                py,
                str(REAL_SFX / "mix.py"),
                str(resolved),
                "--out",
                str(mix_out),
                "--base-audio",
                str(voice),
                str(music),
                "--duck-music",
                "--target-lufs",
                str(TARGET_LUFS),
                "--ceiling-db",
                str(CEILING_DB),
                "--stems",
            ],
            work / "mix.log",
            env,
            f"mix ({slug})",
        )

        print(f"[{slug}] 3/4 normalizando video a yuv420p/bt709...")
        VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
        final = VIDEOS_DIR / f"{slug}.mp4"
        r = subprocess.run(
            [
                str(ffbin / "ffmpeg.exe"),
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(mix_out),
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "18",
                "-vf",
                "scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p",
                "-color_range",
                "tv",
                "-colorspace",
                "bt709",
                "-color_primaries",
                "bt709",
                "-color_trc",
                "bt709",
                "-c:a",
                "copy",
                "-movflags",
                "+faststart",
                str(final),
            ],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r.returncode != 0:
            print(r.stderr[-1200:])
            raise SystemExit(f"normalización falló para {slug}")

        print(f"[{slug}] 4/4 exportando audio MP3 separado...")
        AUDIOS_DIR.mkdir(parents=True, exist_ok=True)
        audio_final = AUDIOS_DIR / f"{slug}.mp3"
        r = subprocess.run(
            [
                str(ffbin / "ffmpeg.exe"),
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(final),
                "-vn",
                "-c:a",
                "libmp3lame",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                "-ac",
                "2",
                "-metadata",
                "artist=+58Studio",
                "-metadata",
                f"title={slug}",
                str(audio_final),
            ],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r.returncode != 0:
            print(r.stderr[-1200:])
            raise SystemExit(f"exportación MP3 falló para {slug}")
        print(f"[{slug}] exportado: {final} + {audio_final}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
