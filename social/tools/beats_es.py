#!/usr/bin/env python3
"""beats_es.py — convierte un guion en hoja de tiempos estimada antes de grabar.

Adaptado a español y a +58Studio a partir de `beats.py` de
Jakeschincariol/instagram-agent-skill (MIT).
Ver licencia y cambios en social/tools/THIRD-PARTY-NOTICES.md.

Los tiempos son una estimación por número de palabras a una velocidad dada
(por defecto 150 palabras/min para español). Sirven para planear el montaje;
la duración real de la voz Piper se mide con `build_voice.py`.

Uso:
  python social/tools/beats_es.py guion.txt --target 28
  python social/tools/beats_es.py guion.txt --wpm 150 --hook-window 5
  python social/tools/beats_es.py guion.txt --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys

WORD_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9$%'’+-]+", re.UNICODE)
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(
    r"(?:\$|€)\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b", re.MULTILINE
)
STOPWORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "y", "o", "pero", "si",
    "de", "del", "a", "al", "en", "con", "por", "para", "que", "qué", "como", "cómo",
    "se", "su", "sus", "lo", "le", "les", "es", "son", "fue", "ser", "estar", "está",
    "tu", "tus", "te", "ti", "tú", "yo", "mi", "mis", "me", "nosotros", "nuestro",
    "nuestra", "ellos", "ellas", "él", "ella", "no", "sí", "ya", "más", "muy", "sin",
    "sobre", "entre", "hasta", "desde", "también", "cuando", "donde", "porque", "esto",
    "esta", "este", "estos", "estas", "ese", "esa", "eso", "hay", "han", "ha", "he",
}

HOOK_WINDOW = 5.0     # segundos; el hook visual entra en 0 y la voz lo resuelve ≤5 s
MAX_BEAT = 6.0        # segundos máximos por idea sin cambio visual
ABSTRACT_RUN = 3      # líneas seguidas sin nada comprobable


def words(text: str) -> list[str]:
    return WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", text))


def tc(seconds: float) -> str:
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw: str, wps: float, max_beat: float) -> list[str]:
    beats = []
    for line in [ln.strip() for ln in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= max_beat * 1.5:
            beats.append(line)
            continue
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > max_beat:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw: str, wpm: float = 150, target: float | None = None, hook_window: float = HOOK_WINDOW, max_beat: float = MAX_BEAT):
    wps = wpm / 60.0
    beats = split_beats(raw, wps, max_beat)
    if not beats:
        return None
    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append(
            {
                "n": i + 1,
                "start": round(clock, 2),
                "dur": round(dur, 2),
                "words": n,
                "text": text,
                "concrete": len(CONCRETE_RE.findall(text)),
                "label": "",
                "flags": [],
            }
        )
        clock += dur
    total = clock

    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= hook_window:
            r["label"] = "HOOK"
    rows[-1]["label"] = "CTA" if rows[-1]["label"] != "HOOK" else "HOOK/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MEDIO"

    notes = []
    if rows[0]["dur"] > hook_window:
        rows[0]["flags"].append(f"el hook dura {rows[0]['dur']:.1f}s, pasa de {hook_window:.0f}s")
        notes.append(
            f"El beat 1 tarda {rows[0]['dur']:.1f}s. Recórtalo a {int(hook_window * wps)} palabras o menos, "
            "o el hook llega después de la decisión del espectador."
        )
    if rows[0]["concrete"] == 0:
        notes.append("El beat 1 no tiene número ni nombre comprobable. Los hooks sin algo verificable se saltan más.")

    for r in rows:
        if r["dur"] > max_beat:
            r["flags"].append(f"{r['dur']:.1f}s en un solo beat")
    long_beats = [r["n"] for r in rows if r["dur"] > max_beat]
    if long_beats:
        notes.append(
            f"Beat(s) {', '.join(map(str, long_beats))} pasan de {max_beat:.0f}s. Divide la línea o cambia lo que se ve en pantalla dentro de ella."
        )

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(
                    f"Los beats {start}–{r['n']} no tienen nada comprobable. Mete un número, un nombre o un dato real en uno."
                )
        else:
            run, start = 0, None

    first = {w.lower() for w in words(rows[0]["text"]) if w.lower() not in STOPWORDS}
    last = {w.lower() for w in words(rows[-1]["text"]) if w.lower() not in STOPWORDS}
    loop = sorted(first & last)
    if loop:
        notes.append(f"Bucle: el último beat repite «{', '.join(loop[:3])}» del hook. Repeticiones gratis.")
    else:
        notes.append("Sin bucle: el último beat no comparte ninguna palabra con el hook. Retoma una palabra del inicio si suena natural.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Duración en objetivo ({total:.1f}s frente a {target}s).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s por encima. Recorta unas {int(delta * wps)} palabras.")
        else:
            notes.append(f"{-delta:.1f}s por debajo. Añade {int(-delta * wps)} palabras o déjalo corto; corto suele estar bien.")

    return {
        "wpm": wpm,
        "target": target,
        "hook_window": hook_window,
        "max_beat": max_beat,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = f"HOJA DE TIEMPOS  ·  {a['total_words']} palabras  ·  ~{a['total_seconds']:.1f}s a {a['wpm']:.0f} ppm"
    if a.get("target"):
        head += f"  ·  objetivo {a['target']}s"
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<8}" if r["label"] else " " * 8
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<8}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Convierte un guion en hoja de tiempos estimada.")
    ap.add_argument("input", nargs="?", default="-", help="archivo de guion, o - para stdin")
    ap.add_argument("--wpm", type=float, default=150, help="palabras por minuto (por defecto 150)")
    ap.add_argument("--target", type=float, help="duración objetivo en segundos")
    ap.add_argument("--hook-window", type=float, default=HOOK_WINDOW, help="ventana máxima del hook en segundos")
    ap.add_argument("--max-beat", type=float, default=MAX_BEAT, help="duración máxima por beat en segundos")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target, hook_window=args.hook_window, max_beat=args.max_beat)
    if not a:
        print("guion vacío", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
