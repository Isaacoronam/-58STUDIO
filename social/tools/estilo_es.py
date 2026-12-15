#!/usr/bin/env python3
"""estilo_es.py — detector ligero de muletillas y vicios de texto generado.

Inspirado en la idea de `ig-human` (Jakeschincariol/instagram-agent-skill, MIT),
reescrito desde cero para español y +58Studio: no copia su léxico inglés.
Ver social/tools/THIRD-PARTY-NOTICES.md.

Uso:
  python social/tools/estilo_es.py texto.txt
  python social/tools/estilo_es.py texto.txt --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys

PATTERNS = [
    (r"\ben el mundo actual\b|\ben la era digital\b|\bhoy en día\b", "cliché de apertura", "Sustitúyelo por el problema concreto."),
    (r"\bno es solo\b[^.!?]{0,60}\bes\b|\bmás que\b[^.!?]{0,50}\bes\b", "estructura 'no es solo X, es Y'", "Dilo directo, sin la muleta."),
    (r"\brevolucionari[oa]s?\b|\btransformador(?:a|as|es)?\b|\bdisruptiv[oa]s?\b", "adjetivo de folleto", "Muéstralo con un hecho, no con el adjetivo."),
    (r"\bsinergia\b|\bpotenciar\b|\bempoderar\b|\boptimizar al máximo\b", "jerga vacía", "Usa el verbo concreto: ordenar, conectar, guardar, avisar."),
    (r"\bllevar(?:lo|la|tu negocio)? al siguiente nivel\b|\bde la mano de\b", "frase de agencia genérica", "Explica el siguiente paso real."),
    (r"\brobust[oa]s?\b|\bescalab[le]\b|\bclave para el éxito\b", "palabra de folleto", "¿Qué hace exactamente? Dilo."),
    (r"\bcabe destacar\b|\bes importante (?:mencionar|señalar)\b|\ben resumen\b|\ben definitiva\b", "muletilla de cierre", "Entra directo al dato o al CTA."),
    (r"\bsolución(?:es)? integral(?:es)?\b|\bcalidad y compromiso\b|\blíderes en\b", "claim genérico", "No afirmes liderazgo sin evidencia."),
    (r"\bimagina\b|\bimagínate\b", "apertura de ensayo", "Abre con la escena o el dato, no con 'imagina'."),
    (r"[—–]{1}", "raya o guion largo", "En captions de +58Studio preferimos punto, coma o dos puntos."),
    (r"!{2,}|\?{2,}", "signos repetidos", "Un solo signo por frase."),
]

MAX_WORDS = {"caption_ig": 220, "caption_tiktok": 120, "hook": 14, "guion": 95}


def analyse(text: str) -> dict:
    findings = []
    for pattern, label, hint in PATTERNS:
        for m in re.finditer(pattern, text, re.IGNORECASE):
            snippet = text[max(0, m.start() - 24) : min(len(text), m.end() + 24)].replace("\n", " ")
            findings.append({"label": label, "match": m.group(0), "context": snippet.strip(), "hint": hint})
    words = len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", text))
    sentences = max(1, len(re.findall(r"[.!?…]+", text)))
    avg_sentence = round(words / sentences, 1) if words else 0
    return {"words": words, "sentences": sentences, "avg_sentence_words": avg_sentence, "findings": findings}


def main() -> int:
    ap = argparse.ArgumentParser(description="Detector ligero de muletillas en español.")
    ap.add_argument("input", nargs="?", default="-", help="archivo de texto, o -")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw)
    if args.json:
        print(json.dumps(a, ensure_ascii=False, indent=2))
    else:
        print(f"\nESTILO EN ESPAÑOL  ·  {a['words']} palabras  ·  {a['avg_sentence_words']} palabras/frase")
        print("=" * 62)
        if not a["findings"]:
            print("  Sin muletillas del catálogo. Revisión humana igualmente recomendada.\n")
        else:
            for f in a["findings"]:
                print(f"  - {f['label']}: «{f['match']}»  …{f['context']}…")
                print(f"    {f['hint']}")
            print("")
    return 0 if not a["findings"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
