#!/usr/bin/env python3
"""caption_lint_es.py — revisa un caption como se verá en el feed y valida reglas.

Adaptado a español y a +58Studio a partir de `caption.py` de
Jakeschincariol/instagram-agent-skill (MIT).
Ver licencia y cambios en social/tools/THIRD-PARTY-NOTICES.md.

Muestra los primeros 125 caracteres visibles antes de «… más» y comprueba:
límite de 2.200, primera línea, concreción, hashtags (máx. 5), ubicación de
hashtags, enlaces, una sola llamada a la acción, emoji, términos de búsqueda
y el correo CTA confirmado de +58Studio.

Uso:
  python social/tools/caption_lint_es.py caption.txt
  python social/tools/caption_lint_es.py caption.txt --keywords "web,pymes"
  python social/tools/caption_lint_es.py caption.txt --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import textwrap

LIMIT = 2200
TRUNCATE = 125
HASHTAG_LIMIT = 5
CONFIRMED_EMAIL = "more58studio@gmail.com"

HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9_]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(
    r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app)/\S*", re.IGNORECASE
)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u2190-\u21FF\uFE0F]")
CONCRETE_RE = re.compile(
    r"(?:\$|€)\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b|\b[A-ZÁÉÍÓÚÑ]{2,12}\b|\+\d+[A-Za-zÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúüñ]+",
    re.MULTILINE,
)

ASKS = [
    (re.compile(r"(?i)\b(?:hablemos|escr[ií]benos|escr[ií]beme|escr[ií]be|cont[aá]ctanos|cont[aá]ctame|escribinos)\b"), "hablemos / escríbenos"),
    (re.compile(r"(?i)\b(?:comenta|comenten|cu[eé]ntame|d[eé]jame tu)\b"), "comenta"),
    (re.compile(r"(?i)\b(?:guarda (?:este|esta|esto|el video|la pieza)|gu[aá]rdate|gu[aá]rdalo)\b"), "guarda"),
    (re.compile(r"(?i)\b(?:comparte (?:este|esta|esto|el video|la pieza)|env[ií]aselo|env[ií]alo)\b"), "comparte"),
    (re.compile(r"(?i)\b(?:s[ií]gueme|s[ií]guenos|sigue la cuenta)\b"), "sígueme"),
    (re.compile(r"(?i)\b(?:enlace|link) en (?:la )?bio\b"), "enlace en bio"),
    (re.compile(r"(?i)\b(?:desliza|toca el enlace)\b"), "desliza o toca"),
]

FILLER_TAGS = {
    "#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage", "#trending",
    "#instagood", "#love", "#follow", "#like4like", "#reels", "#reelsinstagram",
    "#viralreels", "#instadaily", "#parati", "#fypシ",
}


def visible_window(text: str, cut: int) -> str:
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window: str, truncated: bool, out=sys.stdout, width: int = 52):
    print("\n  LO QUE MUESTRA EL FEED", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... más" if truncated else "(el caption completo cabe)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text: str, cut: int = TRUNCATE, keywords: list[str] | None = None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = stripped.split("\n")
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emails = EMAIL_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name: str, status: str, detail: str):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LONGITUD", "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} por encima" if chars > LIMIT else ""))

    if not first_line:
        add("PRIMERA LÍNEA", "FAIL", "el caption abre con una línea en blanco")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMERA LÍNEA", "FAIL", "abre con hashtag o mención; es la única posición que vale una frase")
    elif len(first_line) > cut:
        add("PRIMERA LÍNEA", "WARN", f"{len(first_line)} caracteres: se corta a los {cut} a mitad de idea")
    else:
        add("PRIMERA LÍNEA", "PASS", f"{len(first_line)} caracteres, entra completa")

    add("HOOK CONCRETO", "PASS" if CONCRETE_RE.search(window) else "WARN",
        f"{len(CONCRETE_RE.findall(window))} número(s) o nombre(s) en la ventana visible"
        + ("" if CONCRETE_RE.search(window) else " — nada comprobable antes del toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FAIL", f"{len(tags)} etiquetas; el máximo de Instagram es {HASHTAG_LIMIT}")
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "WARN", f"{len(tags)} etiquetas, en el tope, y {len(filler)} genéricas ({', '.join(filler[:3])})")
    elif filler:
        add("HASHTAGS", "WARN", f"{len(tags)} etiquetas, {len(filler)} genéricas ({', '.join(filler[:3])})")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} etiqueta(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("UBICACIÓN HASHTAGS", "PASS", "sin etiquetas que ubicar")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("UBICACIÓN HASHTAGS", "WARN", "hay un hashtag dentro de la ventana visible; gasta espacio del feed en una etiqueta")
    else:
        add("UBICACIÓN HASHTAGS", "PASS", "hashtags debajo del corte")

    other_emails = [e for e in emails if e.lower() != CONFIRMED_EMAIL]
    if CONFIRMED_EMAIL in stripped.lower() and not other_emails:
        add("CORREO CTA", "PASS", f"correo confirmado presente: {CONFIRMED_EMAIL}")
    elif other_emails:
        add("CORREO CTA", "FAIL", f"correo no confirmado en el caption: {', '.join(other_emails)}")
    else:
        add("CORREO CTA", "WARN", f"no aparece el correo confirmado {CONFIRMED_EMAIL}")
    # Un correo no es un enlace clicable; LINKS solo marca URLs reales.
    links = [l for l in links if "@" not in l]

    add("ENLACES", "WARN" if links else "PASS",
        f"{len(links)} enlace(s) en el caption; los captions no son clicables. Muévelo a la bio o al correo CTA"
        if links else "sin enlaces muertos en el cuerpo")

    if len(asks) == 1:
        add("UNA SOLA CTA", "PASS", f"una llamada a la acción: {asks[0]}")
    elif not asks:
        add("UNA SOLA CTA", "WARN", "no hay llamada a la acción; decide para qué sirve la pieza")
    else:
        add("UNA SOLA CTA", "WARN", f"{len(asks)} llamadas ({', '.join(asks)}); dos CTA equivalen a ninguna")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} por cada 100 caracteres" + (" — se lee como decoración" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add("TÉRMINOS DE BÚSQUEDA", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} en la ventana visible" if found else "")
            + (f". Faltan: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "CORREGIR" if fails else ("REVISAR" if warns else "LISTO")
    return {
        "characters": chars,
        "limit": LIMIT,
        "truncate_at": cut,
        "visible": window,
        "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags,
        "mentions": mentions,
        "links": links,
        "emails": emails,
        "emoji": len(emoji),
        "asks": asks,
        "checks": checks,
        "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = f"REVISIÓN DE CAPTION  ·  {a['characters']} / {a['limit']} car.  ·  {len(a['hashtags'])} hashtags  ·  {len(a['asks'])} CTA"
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<20} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VEREDICTO  {a['verdict']}\n", file=out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Revisa un caption de Instagram/TikTok en español.")
    ap.add_argument("input", nargs="?", default="-", help="archivo de caption, o - para stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE, help=f"caracteres visibles antes de «… más» (por defecto {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="términos separados por coma que quieres posicionar")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    return 0 if a["verdict"] == "LISTO" else 1


if __name__ == "__main__":
    raise SystemExit(main())
