#!/usr/bin/env python3
"""Sintetiza la narración de cada video con Piper TTS local (fuera del repo).

Requisitos:
  - Piper TTS instalado fuera del repositorio. Por defecto en
    %USERPROFILE%\\.local\\piper-tts (venv + voices/<modelo>.onnx y .onnx.json).
  - Plan generado por `node social/tools/build_voice_plan.js`.
  - FFmpeg/ffprobe en PATH o variable FFMPEG_BIN.

Uso:
  python social/tools/build_voice.py [slug ...]
  python social/tools/build_voice.py --model es_ES-davefx-medium
  python social/tools/build_voice.py --only 2026-12-16-vendes-por-instagram

Salida por pieza (no versionada, en social/audio/work/<slug>/):
  - voice/seg-XX.wav      voz sintetizada por escena (22,05 kHz mono)
  - voice-track.wav       pista de voz completa 48 kHz estéreo, alineada a la escena
  - voice-report.json     duración real por segmento y margen frente a la escena
Resumen versionable: social/audio/voice/report.json
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN_FILE = ROOT / "social" / "audio" / "voice" / "plan.json"
REPORT_FILE = ROOT / "social" / "audio" / "voice" / "report.json"
WORK = ROOT / "social" / "audio" / "work"
SAMPLE_RATE = 48000
CHANNELS = 2
TAIL_MARGIN = 0.08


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


def piper_home() -> Path:
    env = os.environ.get("PIPER_HOME")
    if env:
        return Path(env).expanduser().resolve()
    return Path.home() / ".local" / "piper-tts"


def resolve_piper(home: Path) -> Path:
    candidates = [
        home / "venv" / "Scripts" / "piper.exe",
        home / "venv" / "Scripts" / "piper-tts.exe",
        home / "piper.exe",
    ]
    for c in candidates:
        if c.exists():
            return c
    raise SystemExit(
        "No se encontró Piper TTS. Instálalo fuera del repo en "
        f"{home} o define PIPER_HOME. Véase social/audio/voice/README.md."
    )


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / float(w.getframerate())


def convert_to_48k_stereo(ffmpeg: Path, src: Path, dst: Path) -> None:
    dur = wav_duration(src)
    fade_out_start = max(0.0, dur - 0.012)
    af = (
        "aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo,"
        f"afade=t=in:st=0:d=0.012,afade=t=out:st={fade_out_start:.3f}:d=0.012"
    )
    cmd = [
        str(ffmpeg),
        "-y",
        "-loglevel",
        "error",
        "-i",
        str(src),
        "-af",
        af,
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        str(CHANNELS),
        "-c:a",
        "pcm_s16le",
        str(dst),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit(f"FFmpeg falló convirtiendo {src.name}: {r.stderr[-800:]}")


def build_track(ffmpeg: Path, segments: list[dict], total_duration: float, out_wav: Path, tmpdir: Path) -> None:
    """Coloca cada segmento ya convertido a 48 kHz estéreo en su tiempo de escena."""
    frames_per_sec = SAMPLE_RATE
    total_frames = int(round(total_duration * frames_per_sec))
    frame_bytes = 2 * CHANNELS  # s16le estéreo
    buffer = bytearray(total_frames * frame_bytes)
    for i, seg in enumerate(segments):
        src = tmpdir / f"seg-{i:02d}-48k.wav"
        convert_to_48k_stereo(ffmpeg, Path(seg["raw_wav"]), src)
        with wave.open(str(src), "rb") as w:
            if w.getframerate() != SAMPLE_RATE or w.getnchannels() != CHANNELS or w.getsampwidth() != 2:
                raise SystemExit(f"Formato inesperado en {src}: {w.getparams()}")
            data = w.readframes(w.getnframes())
        start_frame = int(round(seg["start"] * frames_per_sec))
        max_bytes = len(buffer) - start_frame * frame_bytes
        if max_bytes <= 0:
            raise SystemExit(f"El segmento {i} empieza fuera de la pista")
        data = data[:max_bytes]
        buffer[start_frame * frame_bytes : start_frame * frame_bytes + len(data)] = data
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(CHANNELS)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(bytes(buffer))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slugs", nargs="*", help="Slugs concretos (por defecto todos los del plan)")
    ap.add_argument("--only", action="append", default=[], help="Slug concreto (equivale a pasarlo positional)")
    ap.add_argument("--model", help="Modelo de voz Piper (por defecto el de VOICE_CONFIG)")
    ap.add_argument("--length-scale", type=float, help="Velocidad (menor = más rápido); por defecto el del plan")
    args = ap.parse_args()

    if not PLAN_FILE.exists():
        raise SystemExit("Falta social/audio/voice/plan.json. Ejecuta antes: node social/tools/build_voice_plan.js")
    plan = json.loads(PLAN_FILE.read_text(encoding="utf-8"))
    cfg = plan["config"]
    home = piper_home()
    piper = resolve_piper(home)
    model_name = args.model or cfg["model"]
    length_scale = args.length_scale if args.length_scale is not None else float(cfg["lengthScale"])
    lead = float(cfg["lead"])
    sentence_silence = float(cfg.get("sentenceSilence", 0.22))
    model = home / "voices" / f"{model_name}.onnx"
    model_cfg = home / "voices" / f"{model_name}.onnx.json"
    if not model.exists() or not model_cfg.exists():
        raise SystemExit(f"No existe el modelo Piper {model}. Descárgalo en {home / 'voices'} o elige otro con --model.")
    ffmpeg = find_ffmpeg_bin() / "ffmpeg.exe"

    selected = args.slugs + args.only
    slugs = selected or sorted(plan["videos"].keys())
    unknown = [s for s in slugs if s not in plan["videos"]]
    if unknown:
        raise SystemExit(f"Slugs no encontrados en el plan: {', '.join(unknown)}")

    report_path = REPORT_FILE
    if report_path.exists() and selected:
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except Exception:
            report = {}
    else:
        report = {}
    report["model"] = model_name
    report["piper_executable"] = str(piper)
    report["length_scale"] = length_scale
    report["lead"] = lead
    report.setdefault("videos", {})

    for slug in slugs:
        video = plan["videos"][slug]
        work = WORK / slug
        voice_dir = work / "voice"
        voice_dir.mkdir(parents=True, exist_ok=True)
        for old in voice_dir.glob("seg-*.wav"):
            old.unlink()
        segments_out = []
        errors = []
        print(f"[{slug}] sintetizando {len(video['segments'])} segmentos con {model_name}...")
        for i, seg in enumerate(video["segments"]):
            txt = work / "voice" / f"seg-{i:02d}.txt"
            raw_wav = voice_dir / f"seg-{i:02d}.wav"
            txt.write_text(seg["text"].strip() + "\n", encoding="utf-8")
            cmd = [
                str(piper),
                "-m",
                str(model),
                "-c",
                str(model_cfg),
                "-i",
                str(txt),
                "-f",
                str(raw_wav),
                "--length-scale",
                str(length_scale),
                "--sentence-silence",
                str(sentence_silence),
            ]
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0 or not raw_wav.exists():
                raise SystemExit(f"[{slug}] Piper falló en el segmento {i}: {r.stderr[-800:]}")
            dur = wav_duration(raw_wav)
            start = float(seg["scene_start"]) + lead
            scene_end = float(seg["scene_end"])
            voice_end = start + dur
            margin = scene_end - voice_end
            if margin < TAIL_MARGIN:
                errors.append(
                    f"segmento {i} ({dur:.2f}s) termina en {voice_end:.2f}s y la escena acaba en {scene_end:.2f}s "
                    f"(margen {margin:.2f}s < {TAIL_MARGIN}s)"
                )
            segments_out.append(
                {
                    "scene": seg["scene"],
                    "text": seg["text"],
                    "captions": seg.get("captions", []),
                    "start": round(start, 3),
                    "voice_end": round(voice_end, 3),
                    "duration": round(dur, 3),
                    "scene_start": float(seg["scene_start"]),
                    "scene_end": scene_end,
                    "margin": round(margin, 3),
                    "raw_wav": str(raw_wav),
                }
            )
            print(f"  escena {seg['scene']}: {dur:.2f}s | inicia {start:.2f}s | fin {voice_end:.2f}s | margen {margin:.2f}s")
        if errors:
            raise SystemExit(f"[{slug}] la voz no cabe en las escenas:\n- " + "\n- ".join(errors))
        with tempfile.TemporaryDirectory(prefix=f"58voice-{slug}-") as tmp:
            build_track(ffmpeg, segments_out, float(video["duration"]), work / "voice-track.wav", Path(tmp))
        clean_segments = [{k: v for k, v in s.items() if k != "raw_wav"} for s in segments_out]
        rep = {
            "model": model_name,
            "length_scale": length_scale,
            "total_duration": float(video["duration"]),
            "voice_total_seconds": round(sum(s["duration"] for s in segments_out), 3),
            "words": sum(len(s["text"].split()) for s in segments_out),
            "segments": clean_segments,
        }
        (work / "voice-report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        report["videos"][slug] = {
            "model": model_name,
            "length_scale": length_scale,
            "voice_total_seconds": rep["voice_total_seconds"],
            "words": rep["words"],
            "min_margin": round(min(s["margin"] for s in segments_out), 3),
            "voice_track": f"social/audio/work/{slug}/voice-track.wav",
        }
        print(f"[{slug}] pista de voz: {work / 'voice-track.wav'}")
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Reporte de voz: {REPORT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
