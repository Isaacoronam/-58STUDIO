#!/usr/bin/env python3
"""Publicador local de +58Studio para Instagram y TikTok (APIs oficiales).

Estado actual: código preparado y probado en seco; NO hay apps, tokens ni
cuentas conectadas todavía. El usuario debe crear las apps gratuitas, completar
OAuth en su navegador y aprobar cada pieza antes de publicar.

Seguridad:
- Configuración local y secretos viven FUERA del repositorio, en
  %LOCALAPPDATA%\\58StudioPublisher (o STUDIO_PUBLISHER_HOME).
- Secretos y tokens se cifran con DPAPI de Windows (ámbito del usuario).
- Nunca se imprimen tokens ni secretos por pantalla.
- Sin aprobación explícita en social/publisher/approvals.json no se publica.
- Interpreta la zona horaria America/Caracas (UTC-4) de cada pieza.
- No automatiza DMs, comentarios, seguidores ni interacciones.

Uso:
  python social/publisher/publisher.py init
  python social/publisher/publisher.py set-secret tiktok_client_secret
  python social/publisher/publisher.py status
  python social/publisher/publisher.py auth-url tiktok
  python social/publisher/publisher.py auth-exchange tiktok --redirect-url "https://...?code=...&state=..."
  python social/publisher/publisher.py publish --due --dry-run
  python social/publisher/publisher.py publish --slug 2026-12-16-vendes-por-instagram
"""
from __future__ import annotations

import argparse
import base64
import ctypes
import datetime as dt
import getpass
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from ctypes import wintypes
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
QUEUE_FILE = ROOT / "social" / "publisher" / "queue.json"
APPROVALS_FILE = ROOT / "social" / "publisher" / "approvals.json"
DEFAULT_TIMEZONE = "America/Caracas"
TIKTOK_API = "https://open.tiktokapis.com/v2"
TIKTOK_AUTH = "https://www.tiktok.com/v2/auth/authorize/"
TIKTOK_TOKEN = "https://open.tiktokapis.com/v2/oauth/token/"
IG_GRAPH = "https://graph.instagram.com"
IG_AUTH = "https://www.instagram.com/oauth/authorize"
IG_TOKEN = "https://api.instagram.com/oauth/access_token"
IG_RUPLOAD = "https://rupload.facebook.com/ig-api-upload"
USER_AGENT = "58StudioPublisher/1.0 (+58Studio; contacto: more58studio@gmail.com)"


class PublishError(RuntimeError):
    """Error controlado de configuración, preflight o API."""


# --------------------------------------------------------------------------
# Almacén local cifrado con DPAPI de Windows
# --------------------------------------------------------------------------
class DATA_BLOB(ctypes.Structure):
    _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_byte))]


def _blob_from_bytes(data: bytes):
    buf = ctypes.create_string_buffer(data, len(data))
    blob = DATA_BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_byte)))
    return blob, buf


def _dpapi(protect: bool, data: bytes) -> bytes:
    if os.name != "nt":
        raise PublishError("DPAPI solo está disponible en Windows; este publicador está pensado para la PC local Windows.")
    crypt32 = ctypes.windll.crypt32
    kernel32 = ctypes.windll.kernel32
    blob_in, _buf = _blob_from_bytes(data)
    blob_out = DATA_BLOB()
    if protect:
        fn = crypt32.CryptProtectData
        fn.argtypes = [
            ctypes.POINTER(DATA_BLOB), wintypes.LPCWSTR, ctypes.c_void_p,
            ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DATA_BLOB),
        ]
        fn.restype = wintypes.BOOL
        ok = fn(ctypes.byref(blob_in), "58StudioPublisher", None, None, None, 0, ctypes.byref(blob_out))
    else:
        fn = crypt32.CryptUnprotectData
        fn.argtypes = [
            ctypes.POINTER(DATA_BLOB), ctypes.c_void_p, ctypes.c_void_p,
            ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DATA_BLOB),
        ]
        fn.restype = wintypes.BOOL
        ok = fn(ctypes.byref(blob_in), None, None, None, None, 0, ctypes.byref(blob_out))
    if not ok:
        raise PublishError("DPAPI falló al " + ("cifrar" if protect else "descifrar") + " el almacén local.")
    try:
        return ctypes.string_at(blob_out.pbData, blob_out.cbData)
    finally:
        kernel32.LocalFree(ctypes.cast(blob_out.pbData, ctypes.c_void_p))


def app_home() -> Path:
    env = os.environ.get("STUDIO_PUBLISHER_HOME")
    if env:
        return Path(env).expanduser().resolve()
    if os.name == "nt":
        return Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "58StudioPublisher"
    return Path.home() / ".local" / "share" / "58studio-publisher"


class SecretStore:
    """Almacén JSON cifrado con DPAPI (secretos de app y tokens OAuth)."""

    def __init__(self, home: Path | None = None):
        self.home = Path(home) if home else app_home()
        self.home.mkdir(parents=True, exist_ok=True)
        self.path = self.home / "secrets.dpapi"

    def load(self) -> dict:
        if not self.path.exists():
            return {}
        raw = self.path.read_bytes()
        try:
            data = json.loads(_dpapi(False, raw).decode("utf-8"))
        except Exception as exc:
            raise PublishError(f"No se pudo leer el almacén cifrado {self.path}: {exc}") from exc
        return data if isinstance(data, dict) else {}

    def save(self, data: dict) -> None:
        raw = _dpapi(True, json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
        tmp = self.path.with_suffix(".tmp")
        tmp.write_bytes(raw)
        os.replace(tmp, self.path)
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass

    def get_secret(self, key: str) -> str:
        return str(self.load().get("app_secrets", {}).get(key, ""))

    def set_secret(self, key: str, value: str) -> None:
        data = self.load()
        data.setdefault("app_secrets", {})[key] = value
        self.save(data)


DEFAULT_CONFIG: dict[str, Any] = {
    "timezone": DEFAULT_TIMEZONE,
    "tiktok": {
        "client_key": "",
        "redirect_uri": "https://localhost:8443/callback",
        "scopes": ["user.info.basic", "video.publish"],
        "privacy_level": "SELF_ONLY",
        "comment_disabled": False,
        "duet_disabled": True,
        "stitch_disabled": True,
    },
    "instagram": {
        "app_id": "",
        "redirect_uri": "https://localhost:8443/callback",
        "scopes": ["instagram_business_basic", "instagram_business_content_publish"],
        "api_version": "v27.0",
        "upload_mode": "resumable",
        "media_url_template": "",
        "ig_user_id": "",
    },
}


def deep_merge(base: dict, override: dict) -> dict:
    out = json.loads(json.dumps(base))
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def config_path() -> Path:
    return app_home() / "config.json"


def load_config() -> dict:
    path = config_path()
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return deep_merge(DEFAULT_CONFIG, data)


def save_config(cfg: dict) -> None:
    home = app_home()
    home.mkdir(parents=True, exist_ok=True)
    path = config_path()
    path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


def state_path() -> Path:
    return app_home() / "state.json"


def load_state() -> dict:
    p = state_path()
    if not p.exists():
        return {"published": {}, "oauth_states": {}, "logs": []}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        data = {}
    data.setdefault("published", {})
    data.setdefault("oauth_states", {})
    data.setdefault("logs", [])
    return data


def save_state(data: dict) -> None:
    p = state_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# HTTP mínimo (inyectable en pruebas)
# --------------------------------------------------------------------------
def http_json(
    method: str,
    url: str,
    *,
    headers: dict | None = None,
    json_body: dict | None = None,
    form_body: dict | None = None,
    timeout: int = 45,
) -> dict:
    hdrs = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    hdrs.update(headers or {})
    data = None
    if json_body is not None:
        data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        hdrs["Content-Type"] = "application/json; charset=UTF-8"
    elif form_body is not None:
        data = urllib.parse.urlencode(form_body).encode("utf-8")
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method.upper())
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        try:
            payload = json.loads(body)
        except Exception:
            payload = {"raw": body[:1000]}
        raise PublishError(f"HTTP {exc.code} en {url.split('?')[0]}: {json.dumps(payload, ensure_ascii=False)[:1200]}") from exc
    except urllib.error.URLError as exc:
        raise PublishError(f"Error de red en {url.split('?')[0]}: {exc.reason}") from exc


def http_raw(
    method: str,
    url: str,
    *,
    headers: dict | None = None,
    body: bytes | None = None,
    timeout: int = 120,
) -> tuple[int, str]:
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method.upper())
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as exc:
        raise PublishError(f"Error de red en {url.split('?')[0]}: {exc.reason}") from exc


# --------------------------------------------------------------------------
# Cola, aprobaciones y estado
# --------------------------------------------------------------------------
def load_queue() -> dict:
    if not QUEUE_FILE.exists():
        raise PublishError(f"Falta la cola {QUEUE_FILE}. Ejecuta node social/tools/build_drafts.js")
    return json.loads(QUEUE_FILE.read_text(encoding="utf-8"))


def load_approvals() -> dict:
    if not APPROVALS_FILE.exists():
        return {"pieces": {}}
    data = json.loads(APPROVALS_FILE.read_text(encoding="utf-8"))
    data.setdefault("pieces", {})
    return data


def save_approvals(data: dict) -> None:
    APPROVALS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_dt(value: str) -> dt.datetime:
    parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise PublishError(f"Fecha sin zona horaria: {value}")
    return parsed.astimezone(dt.timezone.utc)


def piece_by_slug(queue: dict, slug: str) -> dict:
    for p in queue.get("pieces", []):
        if p.get("slug") == slug:
            return p
    raise PublishError(f"Slug no encontrado en la cola: {slug}")


def is_published(state: dict, slug: str, platform: str) -> bool:
    return state.get("published", {}).get(slug, {}).get(platform, {}).get("status") == "published"


def mark_published(state: dict, slug: str, platform: str, remote_id: str, extra: dict | None = None) -> None:
    entry = {"status": "published", "id": remote_id, "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    if extra:
        entry.update(extra)
    state.setdefault("published", {}).setdefault(slug, {})[platform] = entry


def mark_failed(state: dict, slug: str, platform: str, error: str) -> None:
    state.setdefault("published", {}).setdefault(slug, {})[platform] = {
        "status": "failed",
        "error": error[:800],
        "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    }


# --------------------------------------------------------------------------
# TikTok Content Posting API (oficial, gratuita)
# --------------------------------------------------------------------------
def tiktok_auth_url(cfg: dict, state_value: str) -> str:
    t = cfg["tiktok"]
    if not t.get("client_key"):
        raise PublishError("Falta tiktok.client_key en la configuración local.")
    params = {
        "client_key": t["client_key"],
        "scope": ",".join(t.get("scopes") or ["user.info.basic", "video.publish"]),
        "response_type": "code",
        "redirect_uri": t["redirect_uri"],
        "state": state_value,
    }
    return TIKTOK_AUTH + "?" + urllib.parse.urlencode(params)


def tiktok_exchange_code(cfg: dict, client_secret: str, code: str) -> dict:
    t = cfg["tiktok"]
    payload = http_json(
        "POST",
        TIKTOK_TOKEN,
        form_body={
            "client_key": t["client_key"],
            "client_secret": client_secret,
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": t["redirect_uri"],
        },
    )
    if "access_token" not in payload:
        raise PublishError("TikTok no devolvió access_token: " + json.dumps(payload, ensure_ascii=False)[:600])
    return normalize_tiktok_tokens(payload)


def normalize_tiktok_tokens(payload: dict) -> dict:
    now = int(time.time())
    expires_in = int(payload.get("expires_in") or 0)
    refresh_in = int(payload.get("refresh_expires_in") or 0)
    return {
        "access_token": payload.get("access_token", ""),
        "refresh_token": payload.get("refresh_token", ""),
        "open_id": payload.get("open_id", ""),
        "scope": payload.get("scope", ""),
        "token_type": payload.get("token_type", "Bearer"),
        "obtained_at": now,
        "expires_at": now + expires_in if expires_in else 0,
        "refresh_expires_at": now + refresh_in if refresh_in else 0,
    }


def tiktok_refresh(cfg: dict, client_secret: str, refresh_token: str) -> dict:
    t = cfg["tiktok"]
    payload = http_json(
        "POST",
        TIKTOK_TOKEN,
        form_body={
            "client_key": t["client_key"],
            "client_secret": client_secret,
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        },
    )
    if "access_token" not in payload:
        raise PublishError("TikTok no devolvió access_token al refrescar: " + json.dumps(payload, ensure_ascii=False)[:600])
    return normalize_tiktok_tokens(payload)


def effective_tiktok_token(cfg: dict, secrets: dict) -> tuple[str, dict]:
    tk = (secrets.get("tokens") or {}).get("tiktok") or {}
    if not tk.get("access_token"):
        raise PublishError("TikTok no está autorizado. Ejecuta auth-url/auth-exchange.")
    now = int(time.time())
    if tk.get("expires_at") and int(tk["expires_at"]) - now < 300:
        client_secret = (secrets.get("app_secrets") or {}).get("tiktok_client_secret", "")
        if not client_secret or not tk.get("refresh_token"):
            raise PublishError("Token de TikTok vencido y sin refresh_token/client_secret para renovarlo.")
        refreshed = tiktok_refresh(cfg, client_secret, tk["refresh_token"])
        tokens = secrets.setdefault("tokens", {})
        tokens["tiktok"] = refreshed
        return refreshed["access_token"], refreshed
    return tk["access_token"], tk


def tiktok_creator_info(access_token: str) -> dict:
    payload = http_json("POST", f"{TIKTOK_API}/post/publish/creator_info/query/", headers={"Authorization": f"Bearer {access_token}"}, json_body={})
    err = payload.get("error") or {}
    if err.get("code") not in (None, "", "ok"):
        raise PublishError(f"TikTok creator_info error: {err.get('code')} {err.get('message')}")
    return payload.get("data") or {}


def build_tiktok_init_payload(video_size: int, caption: str, privacy_level: str, tcfg: dict, cover_ms: int = 2400) -> dict:
    chunk_size = video_size if video_size <= 64 * 1024 * 1024 else 10 * 1024 * 1024
    total = max(1, (video_size + chunk_size - 1) // chunk_size)
    return {
        "post_info": {
            "title": caption[:2200],
            "privacy_level": privacy_level,
            "disable_duet": bool(tcfg.get("duet_disabled", True)),
            "disable_comment": bool(tcfg.get("comment_disabled", False)),
            "disable_stitch": bool(tcfg.get("stitch_disabled", True)),
            "video_cover_timestamp_ms": int(cover_ms),
            "brand_content_toggle": False,
            "brand_organic_toggle": True,
        },
        "source_info": {
            "source": "FILE_UPLOAD",
            "video_size": video_size,
            "chunk_size": chunk_size,
            "total_chunk_count": total,
        },
    }


def tiktok_init_video(access_token: str, video_path: Path, caption: str, privacy_level: str, tcfg: dict, cover_ms: int = 2400) -> dict:
    size = video_path.stat().st_size
    payload = build_tiktok_init_payload(size, caption, privacy_level, tcfg, cover_ms)
    resp = http_json(
        "POST",
        f"{TIKTOK_API}/post/publish/video/init/",
        headers={"Authorization": f"Bearer {access_token}"},
        json_body=payload,
    )
    err = resp.get("error") or {}
    if err.get("code") not in (None, "", "ok"):
        raise PublishError(f"TikTok init error: {err.get('code')} {err.get('message')}")
    data = resp.get("data") or {}
    if not data.get("publish_id") or not data.get("upload_url"):
        raise PublishError("TikTok init no devolvió publish_id/upload_url.")
    return {"publish_id": data["publish_id"], "upload_url": data["upload_url"], "size": size, "chunk_size": payload["source_info"]["chunk_size"]}


def tiktok_upload_file(upload_url: str, video_path: Path, chunk_size: int | None = None) -> None:
    data = video_path.read_bytes()
    size = len(data)
    chunk = chunk_size or (size if size <= 64 * 1024 * 1024 else 10 * 1024 * 1024)
    start = 0
    while start < size:
        end = min(size, start + chunk)
        part = data[start:end]
        status, text = http_raw(
            "PUT",
            upload_url,
            headers={
                "Content-Type": "video/mp4",
                "Content-Length": str(len(part)),
                "Content-Range": f"bytes {start}-{end - 1}/{size}",
            },
            body=part,
        )
        if status not in (200, 201, 204, 206):
            raise PublishError(f"TikTok upload falló ({status}): {text[:600]}")
        start = end


def tiktok_status(access_token: str, publish_id: str) -> dict:
    resp = http_json(
        "POST",
        f"{TIKTOK_API}/post/publish/status/fetch/",
        headers={"Authorization": f"Bearer {access_token}"},
        json_body={"publish_id": publish_id},
    )
    err = resp.get("error") or {}
    if err.get("code") not in (None, "", "ok"):
        raise PublishError(f"TikTok status error: {err.get('code')} {err.get('message')}")
    return resp.get("data") or {}


def tiktok_wait_published(access_token: str, publish_id: str, attempts: int = 8, delay: float = 3.0, status_fn: Callable = tiktok_status, sleep_fn: Callable = time.sleep) -> dict:
    last = {}
    for i in range(attempts):
        last = status_fn(access_token, publish_id)
        status = str(last.get("status") or "")
        if status == "PUBLISH_COMPLETE":
            return last
        if status in ("FAILED", "PUBLISH_FAILED"):
            raise PublishError(f"TikTok rechazó la publicación: {last.get('fail_reason') or status}")
        if i < attempts - 1:
            sleep_fn(delay)
    # TikTok puede seguir procesando; no se marca publicado hasta confirmar.
    raise PublishError(f"TikTok aún no confirma PUBLISH_COMPLETE (último estado: {last.get('status')}). Revisa en la app; publish_id={publish_id}")


def publish_tiktok(cfg: dict, secrets: dict, video_path: Path, caption: str, dry_run: bool = False) -> dict:
    tcfg = cfg["tiktok"]
    if len(caption) > 2200:
        raise PublishError(f"Caption TikTok supera 2200 caracteres ({len(caption)}).")
    if not video_path.exists():
        raise PublishError(f"No existe el video: {video_path}")
    if dry_run:
        return {
            "platform": "tiktok",
            "dry_run": True,
            "video": str(video_path),
            "size": video_path.stat().st_size,
            "privacy_level": tcfg.get("privacy_level"),
            "init_endpoint": f"{TIKTOK_API}/post/publish/video/init/",
            "upload_method": "FILE_UPLOAD (local)",
        }
    token, _tk = effective_tiktok_token(cfg, secrets)
    info = tiktok_creator_info(token)
    options = info.get("privacy_level_options") or []
    wanted = tcfg.get("privacy_level") or "SELF_ONLY"
    if options and wanted not in options:
        raise PublishError(f"privacy_level '{wanted}' no está entre las opciones de la cuenta: {options}")
    max_dur = info.get("max_video_post_duration_sec")
    init = tiktok_init_video(token, video_path, caption, wanted, tcfg)
    tiktok_upload_file(init["upload_url"], video_path, init["chunk_size"])
    status = tiktok_wait_published(token, init["publish_id"])
    return {"platform": "tiktok", "publish_id": init["publish_id"], "status": status.get("status"), "privacy_level": wanted, "max_duration": max_dur}


# --------------------------------------------------------------------------
# Instagram Content Publishing API con Instagram Login
# --------------------------------------------------------------------------
def instagram_auth_url(cfg: dict, state_value: str) -> str:
    ig = cfg["instagram"]
    if not ig.get("app_id"):
        raise PublishError("Falta instagram.app_id en la configuración local.")
    params = {
        "client_id": ig["app_id"],
        "redirect_uri": ig["redirect_uri"],
        "response_type": "code",
        "scope": ",".join(ig.get("scopes") or ["instagram_business_basic", "instagram_business_content_publish"]),
        "state": state_value,
    }
    return IG_AUTH + "?" + urllib.parse.urlencode(params)


def instagram_exchange_code(cfg: dict, app_secret: str, code: str) -> dict:
    ig = cfg["instagram"]
    short = http_json(
        "POST",
        IG_TOKEN,
        form_body={
            "client_id": ig["app_id"],
            "client_secret": app_secret,
            "grant_type": "authorization_code",
            "redirect_uri": ig["redirect_uri"],
            "code": code,
        },
    )
    short_token = short.get("access_token")
    if not short_token:
        raise PublishError("Instagram no devolvió access_token: " + json.dumps(short, ensure_ascii=False)[:500])
    q = urllib.parse.urlencode({"grant_type": "ig_exchange_token", "client_secret": app_secret, "access_token": short_token})
    long = http_json("GET", f"{IG_GRAPH}/access_token?{q}")
    token = long.get("access_token") or short_token
    now = int(time.time())
    expires_in = int(long.get("expires_in") or short.get("expires_in") or 0)
    return {
        "access_token": token,
        "user_id": str(short.get("user_id") or ""),
        "obtained_at": now,
        "expires_at": now + expires_in if expires_in else 0,
        "scope": ",".join(ig.get("scopes") or []),
    }


def instagram_refresh(cfg: dict, access_token: str) -> dict:
    q = urllib.parse.urlencode({"grant_type": "ig_refresh_token", "access_token": access_token})
    payload = http_json("GET", f"{IG_GRAPH}/refresh_access_token?{q}")
    token = payload.get("access_token")
    if not token:
        raise PublishError("Instagram no devolvió access_token al refrescar: " + json.dumps(payload, ensure_ascii=False)[:500])
    now = int(time.time())
    return {"access_token": token, "obtained_at": now, "expires_at": now + int(payload.get("expires_in") or 0)}


def effective_instagram_token(cfg: dict, secrets: dict) -> tuple[str, str]:
    igsec = (secrets.get("tokens") or {}).get("instagram") or {}
    token = igsec.get("access_token")
    if not token:
        raise PublishError("Instagram no está autorizado. Ejecuta auth-url/auth-exchange.")
    now = int(time.time())
    if igsec.get("expires_at") and int(igsec["expires_at"]) - now < 86400:
        refreshed = instagram_refresh(cfg, token)
        igsec.update(refreshed)
        secrets.setdefault("tokens", {})["instagram"] = igsec
        token = refreshed["access_token"]
    user_id = str(igsec.get("user_id") or cfg["instagram"].get("ig_user_id") or "")
    if not user_id:
        raise PublishError("Falta el ID de la cuenta profesional de Instagram (ig_user_id).")
    return token, user_id


def instagram_media_url(cfg: dict, slug: str, video_path: Path) -> str:
    template = (cfg["instagram"].get("media_url_template") or "").strip()
    if not template:
        raise PublishError("upload_mode=public_url requiere instagram.media_url_template con un HTTPS público.")
    url = template.format(slug=slug, filename=video_path.name, name=video_path.stem)
    if not url.startswith("https://"):
        raise PublishError("instagram.media_url_template debe producir una URL https:// pública.")
    return url


def build_instagram_container_payload(cfg: dict, caption: str, slug: str, video_path: Path) -> dict:
    ig = cfg["instagram"]
    mode = ig.get("upload_mode", "resumable")
    if len(caption) > 2200:
        raise PublishError(f"Caption de Instagram supera 2200 caracteres ({len(caption)}).")
    if mode == "public_url":
        return {"media_type": "REELS", "video_url": instagram_media_url(cfg, slug, video_path), "caption": caption}
    if mode == "resumable":
        return {"media_type": "REELS", "upload_type": "resumable", "caption": caption}
    raise PublishError(f"instagram.upload_mode no soportado: {mode}")


def instagram_create_container(cfg: dict, token: str, ig_user_id: str, payload: dict) -> str:
    version = cfg["instagram"].get("api_version", "v27.0")
    resp = http_json(
        "POST",
        f"{IG_GRAPH}/{version}/{ig_user_id}/media",
        headers={"Authorization": f"Bearer {token}"},
        form_body=payload,
    )
    cid = resp.get("id")
    if not cid:
        raise PublishError("Instagram no devolvió container id: " + json.dumps(resp, ensure_ascii=False)[:500])
    return str(cid)


def instagram_upload_resumable(cfg: dict, token: str, container_id: str, video_path: Path) -> None:
    version = cfg["instagram"].get("api_version", "v27.0")
    data = video_path.read_bytes()
    url = f"{IG_RUPLOAD}/{version}/{container_id}"
    status, text = http_raw(
        "POST",
        url,
        headers={
            "Authorization": f"OAuth {token}",
            "offset": "0",
            "file_size": str(len(data)),
            "Content-Type": "video/mp4",
        },
        body=data,
        timeout=300,
    )
    if status not in (200, 201):
        raise PublishError(f"Instagram upload resumible falló ({status}): {text[:600]}")


def instagram_container_status(cfg: dict, token: str, container_id: str) -> str:
    version = cfg["instagram"].get("api_version", "v27.0")
    q = urllib.parse.urlencode({"fields": "status_code", "access_token": token})
    resp = http_json("GET", f"{IG_GRAPH}/{version}/{container_id}?{q}")
    return str(resp.get("status_code") or "")


def instagram_wait_ready(cfg: dict, token: str, container_id: str, attempts: int = 12, delay: float = 5.0, status_fn: Callable = instagram_container_status, sleep_fn: Callable = time.sleep) -> str:
    last = ""
    for i in range(attempts):
        last = status_fn(cfg, token, container_id)
        if last == "FINISHED":
            return last
        if last in ("ERROR", "EXPIRED"):
            raise PublishError(f"Contenedor de Instagram en estado {last}.")
        if i < attempts - 1:
            sleep_fn(delay)
    raise PublishError(f"Contenedor de Instagram aún no está FINISHED (último estado: {last or 'desconocido'}).")


def instagram_publish_container(cfg: dict, token: str, ig_user_id: str, container_id: str) -> str:
    version = cfg["instagram"].get("api_version", "v27.0")
    resp = http_json(
        "POST",
        f"{IG_GRAPH}/{version}/{ig_user_id}/media_publish",
        headers={"Authorization": f"Bearer {token}"},
        form_body={"creation_id": container_id},
    )
    media_id = resp.get("id")
    if not media_id:
        raise PublishError("Instagram no devolvió media id: " + json.dumps(resp, ensure_ascii=False)[:500])
    return str(media_id)


def publish_instagram(cfg: dict, secrets: dict, slug: str, video_path: Path, caption: str, dry_run: bool = False) -> dict:
    ig = cfg["instagram"]
    payload = build_instagram_container_payload(cfg, caption, slug, video_path)
    if not video_path.exists():
        raise PublishError(f"No existe el video: {video_path}")
    if dry_run:
        return {
            "platform": "instagram",
            "dry_run": True,
            "upload_mode": ig.get("upload_mode"),
            "container_payload": {k: ("<caption>" if k == "caption" else v) for k, v in payload.items()},
            "api_version": ig.get("api_version"),
            "note": (
                "Resumible requiere una app con Facebook Login for Business según la documentación de Meta; "
                "confirmar el tipo de app y probar con una pieza antes de confiar en este modo."
                if ig.get("upload_mode") == "resumable"
                else ""
            ),
        }
    token, user_id = effective_instagram_token(cfg, secrets)
    container_id = instagram_create_container(cfg, token, user_id, payload)
    if ig.get("upload_mode") == "resumable":
        instagram_upload_resumable(cfg, token, container_id, video_path)
    instagram_wait_ready(cfg, token, container_id)
    media_id = instagram_publish_container(cfg, token, user_id, container_id)
    return {"platform": "instagram", "container_id": container_id, "media_id": media_id, "upload_mode": ig.get("upload_mode")}


# --------------------------------------------------------------------------
# Preflight y publicación
# --------------------------------------------------------------------------
def platform_caption(piece: dict, platform: str) -> str:
    caps = piece.get("captions") or {}
    caption = caps.get(platform)
    if not caption:
        raise PublishError(f"La pieza {piece.get('slug')} no tiene caption para {platform}.")
    return str(caption)


def preflight(piece: dict, platform: str, cfg: dict, secrets: dict, skip_approval_check: bool = False) -> list[str]:
    blockers: list[str] = []
    slug = piece.get("slug", "?")
    if not skip_approval_check and not (load_approvals().get("pieces") or {}).get(slug):
        blockers.append("sin aprobación humana (social/publisher/approvals.json)")
    video_rel = piece.get("video")
    video = ROOT / video_rel if video_rel else None
    if not video or not video.exists():
        blockers.append(f"video no encontrado: {video_rel}")
    else:
        size = video.stat().st_size
        if size <= 0 or size > 4 * 1024 * 1024 * 1024:
            blockers.append(f"tamaño de video inválido: {size} bytes")
    caption = platform_caption(piece, platform)
    if len(caption) > 2200:
        blockers.append(f"caption {platform} supera 2200 caracteres ({len(caption)})")
    if platform == "tiktok":
        if not cfg["tiktok"].get("client_key"):
            blockers.append("falta tiktok.client_key")
        if not (secrets.get("app_secrets") or {}).get("tiktok_client_secret"):
            blockers.append("falta secreto tiktok_client_secret en el almacén cifrado")
        if not ((secrets.get("tokens") or {}).get("tiktok") or {}).get("access_token"):
            blockers.append("TikTok sin autorización OAuth (tokens ausentes)")
    elif platform == "instagram":
        ig = cfg["instagram"]
        if not ig.get("app_id"):
            blockers.append("falta instagram.app_id")
        if not (secrets.get("app_secrets") or {}).get("meta_app_secret"):
            blockers.append("falta secreto meta_app_secret en el almacén cifrado")
        if not ((secrets.get("tokens") or {}).get("instagram") or {}).get("access_token"):
            blockers.append("Instagram sin autorización OAuth (tokens ausentes)")
        if ig.get("upload_mode") == "public_url":
            try:
                instagram_media_url(cfg, slug, video) if video else None
            except PublishError as exc:
                blockers.append(str(exc))
        elif ig.get("upload_mode") == "resumable":
            pass  # se intenta; la advertencia de Meta se muestra en status/dry-run
        else:
            blockers.append(f"instagram.upload_mode inválido: {ig.get('upload_mode')}")
    return blockers


def select_due(queue: dict, state: dict, now_utc: dt.datetime, platforms: list[str]) -> tuple[dict | None, list[str], list[dict]]:
    due = []
    notes = []
    for piece in sorted(queue.get("pieces", []), key=lambda p: p.get("publish_at", "")):
        if parse_dt(piece["publish_at"]) > now_utc:
            continue
        pending = [pl for pl in platforms if not is_published(state, piece["slug"], pl)]
        if pending:
            due.append((piece, pending))
    if not due:
        return None, notes, []
    if len(due) > 1:
        notes.append(f"Hay {len(due)} piezas vencidas con plataformas pendientes; se procesa solo la más antigua: {due[0][0]['slug']}.")
    piece, pending = due[0]
    return piece, notes, pending


def run_publish(args: argparse.Namespace, cfg: dict | None = None, secrets: dict | None = None, now: dt.datetime | None = None) -> int:
    cfg = cfg or load_config()
    store = SecretStore()
    secrets = secrets if secrets is not None else store.load()
    queue = load_queue()
    state = load_state()
    now_utc = now or (parse_dt(args.as_of) if args.as_of else dt.datetime.now(dt.timezone.utc))
    platforms = ["instagram", "tiktok"] if args.platform == "all" else [args.platform]
    notes: list[str] = []

    if args.due:
        piece, notes, pending_platforms = select_due(queue, state, now_utc, platforms)
        if not piece:
            print("No hay piezas vencidas pendientes.")
            return 0
        platforms = pending_platforms
    else:
        if not args.slug:
            raise PublishError("Indica --slug o usa --due.")
        piece = piece_by_slug(queue, args.slug)
        if parse_dt(piece["publish_at"]) > now_utc and not args.dry_run and not args.ignore_schedule:
            raise PublishError(f"La pieza {piece['slug']} está programada para {piece['publish_at']} y aún no es la hora.")
        platforms = [pl for pl in platforms if not is_published(state, piece["slug"], pl)]
        if not platforms:
            print(f"{piece['slug']} ya está publicada en las plataformas solicitadas.")
            return 0

    approved = bool((load_approvals().get("pieces") or {}).get(piece["slug"]))
    print(f"Pieza: {piece['slug']} | programada: {piece['publish_at']} | aprobada: {'sí' if approved else 'NO'}")
    for n in notes:
        print("Aviso:", n)

    if args.dry_run:
        print("MODO SECO: no se harán llamadas de publicación ni se modificarán tokens.")
        for pl in platforms:
            blockers = preflight(piece, pl, cfg, secrets, skip_approval_check=False)
            video_path = ROOT / piece["video"]
            try:
                if pl == "tiktok":
                    plan = publish_tiktok(cfg, secrets, video_path, platform_caption(piece, pl), dry_run=True)
                else:
                    plan = publish_instagram(cfg, secrets, piece["slug"], video_path, platform_caption(piece, pl), dry_run=True)
                print(f"  [{pl}] plan: {json.dumps(plan, ensure_ascii=False)}")
            except PublishError as exc:
                blockers.append(str(exc))
            if blockers:
                print(f"  [{pl}] bloqueos: " + "; ".join(blockers))
            else:
                print(f"  [{pl}] listo para publicar (sin bloqueos).")
        return 0

    if not approved:
        print("Pendiente de aprobación humana; no se publica. Edita social/publisher/approvals.json o usa approve.")
        return 0 if args.due else 1

    exit_code = 0
    for pl in platforms:
        blockers = preflight(piece, pl, cfg, secrets, skip_approval_check=False)
        if blockers:
            print(f"[{pl}] omitido por bloqueos: " + "; ".join(blockers))
            exit_code = 1
            continue
        video_path = ROOT / piece["video"]
        try:
            caption = platform_caption(piece, pl)
            if pl == "tiktok":
                result = publish_tiktok(cfg, secrets, video_path, caption, dry_run=False)
                mark_published(state, piece["slug"], "tiktok", result["publish_id"], {"privacy_level": result.get("privacy_level")})
            else:
                result = publish_instagram(cfg, secrets, piece["slug"], video_path, caption, dry_run=False)
                mark_published(state, piece["slug"], "instagram", result["media_id"], {"container_id": result.get("container_id")})
            save_state(state)
            print(f"[{pl}] publicado: {json.dumps(result, ensure_ascii=False)}")
        except PublishError as exc:
            mark_failed(state, piece["slug"], pl, str(exc))
            save_state(state)
            print(f"[{pl}] ERROR: {exc}")
            exit_code = 1
    store.save(secrets)  # persiste tokens renovados; nunca se imprimen
    return exit_code


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def cmd_init(_args) -> int:
    home = app_home()
    home.mkdir(parents=True, exist_ok=True)
    if not config_path().exists():
        save_config(DEFAULT_CONFIG)
    SecretStore(home).save(SecretStore(home).load())
    print(f"Directorio local: {home}")
    print(f"Configuración: {config_path()}")
    print("Edita la configuración con los IDs públicos de tus apps y guarda los secretos con set-secret.")
    print("No escribas secretos en Git ni en el chat.")
    return 0


def cmd_set_secret(args) -> int:
    store = SecretStore()
    if args.value_stdin:
        value = sys.stdin.readline().strip()
    else:
        value = getpass.getpass(f"Valor para {args.key} (no se mostrará): ").strip()
    if not value:
        print("Valor vacío; no se guardó nada.", file=sys.stderr)
        return 2
    store.set_secret(args.key, value)
    print(f"Secreto '{args.key}' guardado cifrado (DPAPI) en {store.path}")
    return 0


def cmd_status(_args) -> int:
    cfg = load_config()
    store = SecretStore()
    secrets = store.load()
    print(f"Directorio local: {app_home()}")
    print(f"Config: {config_path()} ({'existe' if config_path().exists() else 'no existe'})")
    print(f"Almacén cifrado: {store.path} ({'existe' if store.path.exists() else 'no existe'})")
    tk = cfg["tiktok"]
    ig = cfg["instagram"]
    print("TikTok: client_key=" + ("configurado" if tk.get("client_key") else "pendiente")
          + " | secreto=" + ("guardado" if (secrets.get("app_secrets") or {}).get("tiktok_client_secret") else "pendiente")
          + " | token=" + ("guardado" if ((secrets.get("tokens") or {}).get("tiktok") or {}).get("access_token") else "pendiente")
          + f" | privacy_level={tk.get('privacy_level')}")
    print("Instagram: app_id=" + ("configurado" if ig.get("app_id") else "pendiente")
          + " | secreto=" + ("guardado" if (secrets.get("app_secrets") or {}).get("meta_app_secret") else "pendiente")
          + " | token=" + ("guardado" if ((secrets.get("tokens") or {}).get("instagram") or {}).get("access_token") else "pendiente")
          + f" | upload_mode={ig.get('upload_mode')}")
    try:
        queue = load_queue()
        appr = load_approvals().get("pieces", {})
        print(f"Cola: {len(queue.get('pieces', []))} piezas | aprobadas: {sum(1 for v in appr.values() if v)}")
    except PublishError as exc:
        print("Cola:", exc)
    return 0


def _new_state_value() -> str:
    return base64.urlsafe_b64encode(os.urandom(24)).decode("ascii").rstrip("=")


def cmd_auth_url(args) -> int:
    cfg = load_config()
    state = _new_state_value()
    st = load_state()
    st["oauth_states"][args.provider] = state
    save_state(st)
    url = tiktok_auth_url(cfg, state) if args.provider == "tiktok" else instagram_auth_url(cfg, state)
    print("Abre esta URL en tu navegador e inicia sesión tú mismo:")
    print(url)
    print("\nTras autorizar, copia la URL completa de redirección (aunque la página no cargue) y ejecuta:")
    print(f'  python social/publisher/publisher.py auth-exchange {args.provider} --redirect-url "<URL_COPIADA>"')
    return 0


def cmd_auth_exchange(args) -> int:
    cfg = load_config()
    store = SecretStore()
    secrets = store.load()
    st = load_state()
    expected = st.get("oauth_states", {}).get(args.provider)
    parsed = urllib.parse.urlparse(args.redirect_url)
    q = urllib.parse.parse_qs(parsed.query)
    if q.get("error"):
        raise PublishError(f"La autorización fue rechazada: {q.get('error')[0]} {q.get('error_description', [''])[0]}")
    returned_state = (q.get("state") or [""])[0]
    if not expected or returned_state != expected:
        raise PublishError("State OAuth inválido o vencido. Genera una URL nueva con auth-url.")
    code = (q.get("code") or [""])[0]
    if not code:
        raise PublishError("La URL de redirección no contiene ?code=...")
    if args.provider == "tiktok":
        secret = (secrets.get("app_secrets") or {}).get("tiktok_client_secret", "")
        if not secret:
            raise PublishError("Guarda antes tiktok_client_secret con set-secret.")
        tokens = tiktok_exchange_code(cfg, secret, code)
        secrets.setdefault("tokens", {})["tiktok"] = tokens
        print(f"TikTok autorizado. open_id={tokens.get('open_id')} scope={tokens.get('scope')} (tokens guardados cifrados).")
    else:
        secret = (secrets.get("app_secrets") or {}).get("meta_app_secret", "")
        if not secret:
            raise PublishError("Guarda antes meta_app_secret con set-secret.")
        tokens = instagram_exchange_code(cfg, secret, code)
        secrets.setdefault("tokens", {})["instagram"] = tokens
        print(f"Instagram autorizado. user_id={tokens.get('user_id')} (tokens guardados cifrados).")
    store.save(secrets)
    st["oauth_states"].pop(args.provider, None)
    save_state(st)
    return 0


def cmd_refresh(args) -> int:
    cfg = load_config()
    store = SecretStore()
    secrets = store.load()
    if args.provider == "tiktok":
        secret = (secrets.get("app_secrets") or {}).get("tiktok_client_secret", "")
        tk = (secrets.get("tokens") or {}).get("tiktok") or {}
        if not secret or not tk.get("refresh_token"):
            raise PublishError("Faltan client secret o refresh_token de TikTok.")
        secrets.setdefault("tokens", {})["tiktok"] = tiktok_refresh(cfg, secret, tk["refresh_token"])
        print("Token de TikTok renovado y guardado cifrado.")
    else:
        ig = (secrets.get("tokens") or {}).get("instagram") or {}
        if not ig.get("access_token"):
            raise PublishError("Falta access_token de Instagram.")
        ig.update(instagram_refresh(cfg, ig["access_token"]))
        secrets.setdefault("tokens", {})["instagram"] = ig
        print("Token de Instagram renovado y guardado cifrado.")
    store.save(secrets)
    return 0


def cmd_approve(args) -> int:
    queue = load_queue()
    piece = piece_by_slug(queue, args.slug)
    data = load_approvals()
    data["pieces"][args.slug] = not args.revoke
    data["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    if args.by:
        data.setdefault("actors", {})[args.slug] = args.by
    save_approvals(data)
    print(f"{args.slug}: {'APROBADA' if not args.revoke else 'APROBACIÓN RETIRADA'} ({piece.get('date')})")
    return 0


def cmd_publish(args) -> int:
    return run_publish(args)


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Publicador local oficial de +58Studio.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="Crea la configuración local fuera del repo").set_defaults(func=cmd_init)
    p = sub.add_parser("set-secret", help="Guarda un secreto cifrado con DPAPI")
    p.add_argument("key", choices=["tiktok_client_secret", "meta_app_secret"])
    p.add_argument("--value-stdin", action="store_true", help="Lee el valor de stdin en lugar de pedirlo oculto")
    p.set_defaults(func=cmd_set_secret)
    sub.add_parser("status", help="Muestra estado sin imprimir secretos").set_defaults(func=cmd_status)
    p = sub.add_parser("auth-url", help="Genera la URL OAuth oficial")
    p.add_argument("provider", choices=["tiktok", "instagram"])
    p.set_defaults(func=cmd_auth_url)
    p = sub.add_parser("auth-exchange", help="Canjea el código OAuth de la URL de redirección")
    p.add_argument("provider", choices=["tiktok", "instagram"])
    p.add_argument("--redirect-url", required=True)
    p.set_defaults(func=cmd_auth_exchange)
    p = sub.add_parser("refresh", help="Renueva el token OAuth")
    p.add_argument("provider", choices=["tiktok", "instagram"])
    p.set_defaults(func=cmd_refresh)
    p = sub.add_parser("approve", help="Registra aprobación humana de una pieza")
    p.add_argument("slug")
    p.add_argument("--by", default="")
    p.add_argument("--revoke", action="store_true")
    p.set_defaults(func=cmd_approve)
    p = sub.add_parser("publish", help="Publica piezas aprobadas (o simula con --dry-run)")
    p.add_argument("--slug")
    p.add_argument("--platform", choices=["all", "instagram", "tiktok"], default="all")
    p.add_argument("--due", action="store_true", help="Elige la pieza vencida más antigua")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--as-of", help="Fecha/hora ISO para evaluar vencimientos (pruebas)")
    p.add_argument("--ignore-schedule", action="store_true", help="No recomendado; solo pruebas manuales")
    p.set_defaults(func=cmd_publish)
    return ap


def main() -> int:
    args = build_parser().parse_args()
    try:
        return int(args.func(args) or 0)
    except PublishError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
