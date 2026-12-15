#!/usr/bin/env python3
"""hookscore_es.py — puntúa hooks en español con cinco heurísticas locales.

Adaptado a español y a +58Studio a partir de `hookscore.py` de
Jakeschincariol/instagram-agent-skill (MIT, https://github.com/Jakeschincariol/instagram-agent-skill).
Conserva la idea y la estructura de cinco comprobaciones (longitud, concreción,
tensión, carga frontal y dirección al espectador) con vocabulario y reglas en español.
Ver licencia y cambios en social/tools/THIRD-PARTY-NOTICES.md.

Qué es: filtro local para detectar hooks flojos (saludos, preámbulos, frases
largas, nada concreto). Qué NO es: un predictor de vistas. El estudio original
midió AUC 0.56 separando éxitos de fracasos de un mismo creador; sirve como
control de calidad, no como oráculo. La retención real manda.

Uso:
  python social/tools/hookscore_es.py hooks.txt
  python social/tools/hookscore_es.py --hook "Vendes por Instagram. Pero en Google no apareces."
  python social/tools/hookscore_es.py hooks.txt --json
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys

WORD_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9$%'’+-]+", re.UNICODE)
NUMBER_RE = re.compile(
    r"\$\s?\d[\d,]*(?:\.\d+)?"
    r"|\b\d[\d,]*(?:\.\d+)?\s?(?:%|k\b|x\b|min(?:utos?)?\b|horas?\b|d[ií]as?\b|semanas?\b|meses?\b|años?\b)?",
    re.IGNORECASE,
)
PROPER_RE = re.compile(r"(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúüñ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")

SPOKEN_NUMBERS = {
    "cero", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
    "diez", "once", "doce", "quince", "veinte", "treinta", "cuarenta", "cincuenta",
    "sesenta", "setenta", "ochenta", "noventa", "cien", "ciento", "mil", "millón",
    "millones", "docena", "mitad", "doble", "triple",
}
MONEY_WORDS = {
    "dólar", "dólares", "euro", "euros", "porcentaje", "precio", "precios",
    "cuesta", "cuestan", "costo", "costos", "gratis", "gratuito", "gratuita",
    "ingresos", "ganancias", "ventas", "presupuesto", "factura", "facturas",
}
STAKES = {
    "error", "errores", "equivocado", "equivocada", "mal", "peor", "pierdes",
    "perder", "pérdida", "pérdidas", "dejas", "dejando", "olvidas", "olvidar",
    "nunca", "nadie", "sin", "no", "pero", "mito", "mentira", "mentiras",
    "secreto", "verdad", "problema", "problemas", "riesgo", "peligro", "alerta",
    "cuidado", "pagas", "pagando", "cobras", "cobrando", "falla", "fallas",
    "roto", "rota", "lento", "lenta", "caro", "cara", "desorden", "desordenado",
    "desordenada", "caos", "improvisar", "improvisando", "pierde", "perdido",
    "perdida", "reemplaza", "reemplazado", "antes", "hasta", "solo", "únicamente",
    "realmente", "deberías", "debería", "aún", "todavía", "difícil", "complicado",
    "complicada", "bloqueado", "bloqueada", "trabado", "trabada", "estancado",
    "estancada", "adorno", "adornos", "ausente", "invisible", "vacío", "vacía",
}
WEAK_OPENERS = [
    "oye", "hola", "buenas", "buenos días", "buenas tardes", "buenas noches",
    "bienvenidos", "bienvenido", "bienvenida", "hoy", "bueno", "básicamente",
    "honestamente", "este", "empecemos", "vamos a", "vamos", "quería", "quiero",
    "uno de", "has", "te ha pasado", "te pasa", "en este", "en el video de hoy",
    "en este video", "en este reel", "la cosa", "hay", "hay muchos", "esto es",
    "es un", "es una", "como", "cuando", "si has", "sabes", "ya sabes", "ok",
    "okay", "listo", "entonces", "pues", "resulta que", "imagínate",
]
IMPERATIVES = {
    "mira", "revisa", "deja", "evita", "para", "empieza", "comienza", "prueba",
    "usa", "construye", "haz", "escribe", "envía", "guarda", "comparte", "aprende",
    "entiende", "cambia", "ordena", "olvida", "no", "nunca", "siempre", "toma",
    "pon", "corrige", "compara", "descarga", "pide", "cuenta", "dime", "escucha",
    "mide", "define", "elige", "elimina", "quita", "agrega", "añade", "conecta",
}
DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:no hagas scroll|detén el scroll|no deslizes|para de hacer scroll)"),
     "Abre pidiendo atención con 'no hagas scroll'. Pedirla demuestra que no se ha ganado."),
    (re.compile(r"(?i)\b(?:en este (?:video|reel)|en el (?:video|reel) de hoy|te voy a (?:mostrar|explicar|contar)|hoy (?:te )?(?:voy a )?(?:mostrar|explicar|contar))\b"),
     "Preámbulo de video. Elimínalo y abre directo con el valor."),
    (re.compile(r"(?i)^\s*(?:hola|holi|buenas|buenos días|buenas tardes|buenas noches|hey|qué tal)\b"),
     "Saludo al inicio. Nadie entra al feed a recibir un saludo."),
    (HASHTAG_RE, "Hashtag en el hook. Los hashtags van al final del caption, si acaso."),
    (EMOJI_RE, "Emoji en el hook. El titular grande necesita palabras, no decoración."),
]


def clamp(n: float) -> float:
    return max(0.0, min(100.0, n))


def words(text: str) -> list[str]:
    return WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", text))


def check_length(text: str):
    w = words(text)
    n = len(w)
    secs = n / 2.35  # velocidad aproximada del TTS local en español (palabras/s)
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 10)
    if chars > 64:
        score -= 12
    return clamp(score), f"{n} palabras, {chars} caracteres, ~{secs:.1f}s hablado (ideal 5–12 palabras)"


def check_specificity(text: str):
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [w.lower().strip("'’") for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, f"{hits} marca(s) concreta(s)" + (f": {found}" if found else " — sin número, nombre ni dato comprobable")


def check_stakes(text: str):
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"(?:\$|€)\s?\d", text):
        markers.append("un precio")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} marca(s) de tensión" + (f": {', '.join(markers[:4])}" if markers else " — no hay nada en juego en esta línea")
    return clamp(score), detail


def check_frontload(text: str):
    w = words(text)
    if not w:
        return 0.0, "vacío"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:3])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak) or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (
            token in STAKES
            or token in SPOKEN_NUMBERS
            or token in MONEY_WORDS
            or NUMBER_RE.match(w[i])
            or (i and PROPER_RE.match(w[i]))
        ):
            payload = i
            break
    if payload is None:
        base, where = 30.0, "ninguna palabra de carga en la línea"
    elif payload <= 3:
        base, where = 100.0, f"carga en la palabra {payload + 1}"
    elif payload <= 6:
        base, where = 70.0, f"carga en la palabra {payload + 1}, se puede adelantar"
    else:
        base, where = 40.0, f"carga en la palabra {payload + 1}, demasiado tarde"
    detail = where + (f"; apertura débil «{hit_opener}»" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text: str):
    low = text.lower()
    w = [x.lower().strip("'’") for x in words(text)]
    if re.search(r"\b(tú|tu|tus|ti|te|contigo|usted|ustedes|vos|vosotros)\b", low) or re.search(
        r"\b(?:vendes|tienes|puedes|quieres|sabes|haces|necesitas|buscas|pagas|pierdes|dejas|ves|das|estás|eres|vas|pones|crees|usas|abres|cierras|compras|atiendes|respondes|escribes|muestras|trabajas|vives|emprendes|manejas|decides|ordenas|conectas|hablas|llamas|envías|recibes|esperas|empiezas|sigues|publicas|inviertes|contratas)\b",
        low,
    ):
        return 100.0, "le habla al espectador"
    if w and w[0] in IMPERATIVES:
        return 90.0, f"imperativo al inicio («{w[0]}»)"
    if re.search(r"\b(yo|mi|mis|me|nosotros|nuestra|nuestro|nuestras|nuestros)\b", low):
        return 70.0, "primera persona, sin nombrar al espectador"
    return 35.0, "tercera persona, nadie en la escena"


CHECKS = ["LONGITUD", "CONCRECIÓN", "TENSIÓN", "CARGA FRONTAL", "DIRECCIÓN"]


def run(text: str):
    results = {
        "LONGITUD": check_length(text),
        "CONCRECIÓN": check_specificity(text),
        "TENSIÓN": check_stakes(text),
        "CARGA FRONTAL": check_frontload(text),
        "DIRECCIÓN": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FUERTE" if overall >= 70 and min(scores) >= 55 and not flags else ("OK" if overall >= 50 else "DÉBIL")
    return results, overall, verdict, flags


def bar(score: float, width: int = 24) -> str:
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nPUNTUACIÓN DE HOOK", file=out)
    print("=" * 66, file=out)
    print(f'  "{text.strip()}"\n', file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<15} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<15} {detail}", file=out)
    print("-" * 66, file=out)
    print(f"  {'TOTAL':<15} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  ALERTA  {f}", file=out)
    if verdict != "FUERTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Propiedad más débil: {weakest}. Corrige esa y vuelve a medir.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nRANKING DE HOOKS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        print(f"        más débil: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        alerta: {f}", file=out)
    print("\nPrueba el primero. Si el mejor queda bajo 50, ninguno de estos es el hook.\n", file=out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Puntúa hooks en español con cinco heurísticas locales.")
    ap.add_argument("input", nargs="?", default="-", help="archivo con un hook por línea, o -")
    ap.add_argument("--hook", help="puntúa un solo hook pasado por argumento")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if not lines:
        print("nada que puntuar", file=sys.stderr)
        return 2

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append(
            {
                "hook": line,
                "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
                "weakest": min(CHECKS, key=lambda c: results[c][0]),
                "flags": flags,
                "score": round(overall, 1),
                "verdict": verdict,
            }
        )

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return 0 if max(p["score"] for p in payload) >= 50 else 1

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))
    return 0 if max(p["score"] for p in payload) >= 70 else 1


if __name__ == "__main__":
    raise SystemExit(main())
