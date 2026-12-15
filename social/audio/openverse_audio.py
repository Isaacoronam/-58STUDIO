#!/usr/bin/env python3
"""Busca y descarga audio con licencia abierta desde Openverse.

Uso:
  python openverse_audio.py search "whoosh" --limit 10
  python openverse_audio.py download "whoosh" --pick 3 --out social/audio/library/whoosh
  python openverse_audio.py download "click" --pick 1 --out social/audio/library/ui --json

Licencias permitidas: cc0, pdm (dominio público) y by (CC BY).
Nunca descarga nc, nd o sa. La licencia se vuelve a comprobar antes de descargar.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.openverse.org/v1/audio/"
ALLOWED = {"cc0", "pdm", "by"}
UA = "58Studio-audio-research/1.0 (contact: more58studio@gmail.com)"


def api_get(params: dict) -> dict:
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


def normalize(license_code: str | None) -> str:
    return (license_code or "").strip().lower()


def search(query: str, limit: int, license_filter: str) -> list[dict]:
    params = {
        "q": query,
        "license": license_filter,
        "page_size": min(max(limit, 1), 50),
        "page": 1,
    }
    data = api_get(params)
    out = []
    for item in data.get("results", []):
        lic = normalize(item.get("license"))
        if lic not in ALLOWED:
            continue
        out.append(
            {
                "id": item.get("id"),
                "title": item.get("title") or "(sin título)",
                "creator": item.get("creator") or "(sin autor)",
                "license": lic,
                "license_version": item.get("license_version"),
                "license_url": item.get("license_url"),
                "source": item.get("source"),
                "provider": item.get("provider"),
                "foreign_landing_url": item.get("foreign_landing_url"),
                "url": item.get("url"),
                "duration_ms": item.get("duration"),
                "duration_seconds": round((item.get("duration") or 0) / 1000, 3) if item.get("duration") else None,
                "filesize": item.get("filesize"),
                "filetype": item.get("filetype"),
                "attribution": item.get("attribution"),
                "tags": [t.get("name") for t in (item.get("tags") or []) if t.get("name")],
            }
        )
    return out


def safe_name(text: str, fallback: str) -> str:
    text = re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip("-._")
    return (text or fallback)[:90]


def download(item: dict, out_dir: Path) -> Path:
    if normalize(item.get("license")) not in ALLOWED:
        raise SystemExit(f"Licencia no permitida: {item.get('license')}")
    src = item.get("url")
    if not src:
        raise SystemExit("El resultado no tiene URL de descarga.")
    ext = Path(urllib.parse.urlparse(src).path).suffix.lower()
    if ext not in {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac", ".opus"}:
        ext = ".mp3"
    out_dir.mkdir(parents=True, exist_ok=True)
    name = safe_name(item.get("title", ""), item.get("id", "audio"))
    path = out_dir / f"{name}{ext}"
    if path.exists():
        path = out_dir / f"{name}-{item.get('id', '')[:8]}{ext}"
    req = urllib.request.Request(src, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as resp, path.open("wb") as fh:
        fh.write(resp.read())
    item = dict(item)
    item["local_file"] = str(path)
    item["downloaded_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    manifest = out_dir / "manifest.json"
    rows = []
    if manifest.exists():
        try:
            rows = json.loads(manifest.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            rows = []
    rows = [r for r in rows if r.get("id") != item.get("id")] + [item]
    manifest.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def print_item(index: int, item: dict) -> None:
    duration = item.get("duration_seconds") or item.get("duration")
    if isinstance(duration, (int, float)) and "duration_seconds" not in item:
        duration = duration / 1000
    dur = f"{duration:.2f}s" if isinstance(duration, (int, float)) else "?s"
    print(f"[{index}] {item['title']} — {item['creator']} ({dur})")
    print(f"    licencia: {item['license']} {item.get('license_version') or ''}")
    print(f"    fuente: {item.get('foreign_landing_url') or item.get('source')}")
    print(f"    audio: {item.get('url')}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_search = sub.add_parser("search", help="Buscar sin descargar")
    p_search.add_argument("query")
    p_search.add_argument("--limit", type=int, default=10)
    p_search.add_argument("--license", default="cc0,pdm,by")
    p_dl = sub.add_parser("download", help="Descargar un resultado")
    p_dl.add_argument("query")
    p_dl.add_argument("--pick", type=int, default=1, help="Índice 1-based de la lista")
    p_dl.add_argument("--out", required=True, help="Carpeta de destino")
    p_dl.add_argument("--limit", type=int, default=10)
    p_dl.add_argument("--license", default="cc0,pdm,by")
    p_dl.add_argument("--json", action="store_true")
    args = parser.parse_args()

    items = search(args.query, args.limit, args.license)
    if not items:
        print("No se encontraron audios con licencia permitida.", file=sys.stderr)
        return 2
    if args.cmd == "search":
        for i, item in enumerate(items, 1):
            print_item(i, item)
        print(f"\n{len(items)} resultado(s) permitidos. No se descargó nada.")
        return 0
    if not (1 <= args.pick <= len(items)):
        print(f"--pick debe estar entre 1 y {len(items)}", file=sys.stderr)
        return 2
    chosen = items[args.pick - 1]
    path = download(chosen, Path(args.out))
    print(f"Descargado: {path}")
    print(f"Crédito: {chosen.get('attribution') or chosen['title'] + ' — ' + chosen['creator']}")
    if args.json:
        print(json.dumps(chosen, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
