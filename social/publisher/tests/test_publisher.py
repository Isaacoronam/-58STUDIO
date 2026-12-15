#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas locales sin red del publicador oficial de +58Studio."""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PUB_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PUB_DIR))
import publisher as pub  # noqa: E402


class StoreTests(unittest.TestCase):
    def test_dpapi_roundtrip_and_not_plaintext(self):
        with tempfile.TemporaryDirectory() as td:
            store = pub.SecretStore(Path(td))
            store.set_secret("tiktok_client_secret", "s3cr3t-demo-123")
            raw = store.path.read_bytes()
            self.assertNotIn(b"s3cr3t-demo-123", raw)
            self.assertEqual(store.get_secret("tiktok_client_secret"), "s3cr3t-demo-123")
            data = store.load()
            data.setdefault("tokens", {})["tiktok"] = {"access_token": "tok", "refresh_token": "ref"}
            store.save(data)
            self.assertEqual(store.load()["tokens"]["tiktok"]["refresh_token"], "ref")

    def test_deep_merge_keeps_defaults(self):
        merged = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "abc"}})
        self.assertEqual(merged["tiktok"]["client_key"], "abc")
        self.assertIn("video.publish", merged["tiktok"]["scopes"])
        self.assertEqual(merged["instagram"]["api_version"], "v27.0")


class UrlAndPayloadTests(unittest.TestCase):
    def test_tiktok_auth_url(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "ck123"}})
        url = pub.tiktok_auth_url(cfg, "state-xyz")
        self.assertTrue(url.startswith("https://www.tiktok.com/v2/auth/authorize/?"))
        self.assertIn("client_key=ck123", url)
        self.assertIn("response_type=code", url)
        self.assertIn("state=state-xyz", url)
        self.assertIn("video.publish", url)
        with self.assertRaises(pub.PublishError):
            pub.tiktok_auth_url(pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": ""}}), "s")

    def test_instagram_auth_url(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"app_id": "999"}})
        url = pub.instagram_auth_url(cfg, "st")
        self.assertTrue(url.startswith("https://www.instagram.com/oauth/authorize?"))
        self.assertIn("client_id=999", url)
        self.assertIn("instagram_business_content_publish", url)
        self.assertIn("state=st", url)

    def test_tiktok_init_payload_small_and_large(self):
        tcfg = pub.DEFAULT_CONFIG["tiktok"]
        small = pub.build_tiktok_init_payload(5_000_000, "hola", "SELF_ONLY", tcfg)
        self.assertEqual(small["source_info"]["source"], "FILE_UPLOAD")
        self.assertEqual(small["source_info"]["chunk_size"], 5_000_000)
        self.assertEqual(small["source_info"]["total_chunk_count"], 1)
        self.assertEqual(small["post_info"]["privacy_level"], "SELF_ONLY")
        self.assertTrue(small["post_info"]["brand_organic_toggle"])
        large = pub.build_tiktok_init_payload(100_000_000, "hola", "SELF_ONLY", tcfg)
        self.assertEqual(large["source_info"]["chunk_size"], 10 * 1024 * 1024)
        self.assertEqual(large["source_info"]["total_chunk_count"], 10)

    def test_instagram_container_modes(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"upload_mode": "resumable"}})
        p = pub.build_instagram_container_payload(cfg, "caption", "slug", Path("video.mp4"))
        self.assertEqual(p["media_type"], "REELS")
        self.assertEqual(p["upload_type"], "resumable")
        self.assertNotIn("video_url", p)
        cfg2 = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"upload_mode": "public_url", "media_url_template": "https://cdn.example.com/{slug}.mp4"}})
        p2 = pub.build_instagram_container_payload(cfg2, "caption", "slug", Path("video.mp4"))
        self.assertEqual(p2["video_url"], "https://cdn.example.com/slug.mp4")
        cfg3 = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"upload_mode": "public_url", "media_url_template": ""}})
        with self.assertRaises(pub.PublishError):
            pub.build_instagram_container_payload(cfg3, "caption", "slug", Path("video.mp4"))
        with self.assertRaises(pub.PublishError):
            pub.build_instagram_container_payload(cfg, "x" * 2201, "slug", Path("video.mp4"))


class OAuthTests(unittest.TestCase):
    def test_tiktok_exchange_and_refresh_rotation(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "ck"}})
        calls = []

        def fake(method, url, **kw):
            calls.append((method, url, kw))
            if kw["form_body"].get("grant_type") == "authorization_code":
                return {"access_token": "a1", "refresh_token": "r1", "open_id": "o1", "expires_in": 7200, "refresh_expires_in": 1000, "scope": "video.publish"}
            return {"access_token": "a2", "refresh_token": "r2", "open_id": "o1", "expires_in": 7200, "refresh_expires_in": 1000, "scope": "video.publish"}

        with mock.patch.object(pub, "http_json", side_effect=fake):
            first = pub.tiktok_exchange_code(cfg, "sec", "code1")
            self.assertEqual(first["access_token"], "a1")
            self.assertEqual(first["refresh_token"], "r1")
            self.assertGreater(first["expires_at"], first["obtained_at"])
            second = pub.tiktok_refresh(cfg, "sec", "r1")
            self.assertEqual(second["refresh_token"], "r2")
            self.assertEqual(second["access_token"], "a2")
        self.assertEqual(calls[0][1], pub.TIKTOK_TOKEN)
        self.assertEqual(calls[0][2]["form_body"]["grant_type"], "authorization_code")
        self.assertEqual(calls[1][2]["form_body"]["grant_type"], "refresh_token")

    def test_tiktok_token_refreshes_when_expiring(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "ck"}})
        secrets = {"app_secrets": {"tiktok_client_secret": "sec"}, "tokens": {"tiktok": {"access_token": "old", "refresh_token": "r1", "expires_at": 1}}}
        with mock.patch.object(pub, "tiktok_refresh", return_value={"access_token": "new", "refresh_token": "r2", "expires_at": 9999999999}) as m:
            tok, tk = pub.effective_tiktok_token(cfg, secrets)
            self.assertEqual(tok, "new")
            self.assertEqual(secrets["tokens"]["tiktok"]["refresh_token"], "r2")
            m.assert_called_once()

    def test_instagram_exchange_short_and_long(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"app_id": "app1"}})
        calls = []

        def fake(method, url, **kw):
            calls.append((method, url, kw))
            if "api.instagram.com" in url:
                return {"access_token": "short", "user_id": "1789", "expires_in": 3600}
            return {"access_token": "long", "expires_in": 5184000}

        with mock.patch.object(pub, "http_json", side_effect=fake):
            tok = pub.instagram_exchange_code(cfg, "sec", "code")
        self.assertEqual(tok["access_token"], "long")
        self.assertEqual(tok["user_id"], "1789")
        self.assertEqual(tok["expires_in"] if "expires_in" in tok else tok["expires_at"] > tok["obtained_at"], True)


class PublishFlowTests(unittest.TestCase):
    def test_tiktok_publish_flow(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"privacy_level": "SELF_ONLY"}})
        secrets = {"tokens": {"tiktok": {"access_token": "tok"}}}
        with tempfile.TemporaryDirectory() as td:
            video = Path(td) / "v.mp4"
            video.write_bytes(b"\x00" * 2048)
            with mock.patch.object(pub, "effective_tiktok_token", return_value=("tok", {})), \
                 mock.patch.object(pub, "tiktok_creator_info", return_value={"privacy_level_options": ["SELF_ONLY", "PUBLIC_TO_EVERYONE"], "max_video_post_duration_sec": 300}), \
                 mock.patch.object(pub, "tiktok_init_video", return_value={"publish_id": "p1", "upload_url": "https://upload.example/x", "chunk_size": 2048}), \
                 mock.patch.object(pub, "tiktok_upload_file") as up, \
                 mock.patch.object(pub, "tiktok_wait_published", return_value={"status": "PUBLISH_COMPLETE"}):
                res = pub.publish_tiktok(cfg, secrets, video, "caption de prueba", dry_run=False)
        self.assertEqual(res["publish_id"], "p1")
        self.assertEqual(res["status"], "PUBLISH_COMPLETE")
        up.assert_called_once()

    def test_tiktok_publish_rejects_privacy_not_offered(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"privacy_level": "PUBLIC_TO_EVERYONE"}})
        with tempfile.TemporaryDirectory() as td:
            video = Path(td) / "v.mp4"
            video.write_bytes(b"abc")
            with mock.patch.object(pub, "effective_tiktok_token", return_value=("tok", {})), \
                 mock.patch.object(pub, "tiktok_creator_info", return_value={"privacy_level_options": ["SELF_ONLY"]}):
                with self.assertRaises(pub.PublishError):
                    pub.publish_tiktok(cfg, {"tokens": {"tiktok": {"access_token": "tok"}}}, video, "cap", dry_run=False)

    def test_instagram_publish_flow_resumable(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"instagram": {"upload_mode": "resumable", "api_version": "v27.0"}})
        secrets = {"tokens": {"instagram": {"access_token": "tok", "user_id": "1789"}}}
        with tempfile.TemporaryDirectory() as td:
            video = Path(td) / "v.mp4"
            video.write_bytes(b"abc")
            with mock.patch.object(pub, "effective_instagram_token", return_value=("tok", "1789")), \
                 mock.patch.object(pub, "instagram_create_container", return_value="cont1") as cc, \
                 mock.patch.object(pub, "instagram_upload_resumable") as up, \
                 mock.patch.object(pub, "instagram_wait_ready", return_value="FINISHED") as wr, \
                 mock.patch.object(pub, "instagram_publish_container", return_value="media1") as mp:
                res = pub.publish_instagram(cfg, secrets, "slug-x", video, "caption", dry_run=False)
        self.assertEqual(res["media_id"], "media1")
        self.assertEqual(res["container_id"], "cont1")
        cc.assert_called_once()
        up.assert_called_once()
        wr.assert_called_once()
        mp.assert_called_once()

    def test_dry_run_does_not_call_network(self):
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "ck"}, "instagram": {"app_id": "a", "upload_mode": "resumable"}})
        with tempfile.TemporaryDirectory() as td:
            video = Path(td) / "v.mp4"
            video.write_bytes(b"abc")
            out = pub.publish_tiktok(cfg, {}, video, "cap", dry_run=True)
            self.assertTrue(out["dry_run"])
            out2 = pub.publish_instagram(cfg, {}, "slug", video, "cap", dry_run=True)
            self.assertTrue(out2["dry_run"])
            self.assertIn("note", out2)
            self.assertIn("Facebook Login for Business", out2["note"])


class PreflightAndScheduleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "social" / "exports" / "videos").mkdir(parents=True)
        (self.root / "social" / "exports" / "videos" / "v.mp4").write_bytes(b"video-bytes")
        (self.root / "social" / "publisher").mkdir(parents=True)
        self.approvals = self.root / "social" / "publisher" / "approvals.json"
        self.approvals.write_text(json.dumps({"pieces": {}}), encoding="utf-8")
        self.patches = [
            mock.patch.object(pub, "ROOT", self.root),
            mock.patch.object(pub, "APPROVALS_FILE", self.approvals),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.tmp.cleanup()

    def piece(self):
        return {
            "slug": "2026-12-16-demo", "date": "2026-12-16",
            "publish_at": "2026-12-16T19:00:00-04:00", "timezone": "America/Caracas",
            "video": "social/exports/videos/v.mp4",
            "captions": {"instagram": "Hablemos: more58studio@gmail.com", "tiktok": "Hablemos: more58studio@gmail.com"},
        }

    def test_preflight_reports_missing_approval_and_credentials(self):
        cfg = pub.DEFAULT_CONFIG
        blockers = pub.preflight(self.piece(), "tiktok", cfg, {})
        text = " | ".join(blockers)
        self.assertIn("aprobación", text)
        self.assertIn("client_key", text)
        self.assertIn("tiktok_client_secret", text)
        self.assertIn("OAuth", text)
        blockers_ig = pub.preflight(self.piece(), "instagram", cfg, {})
        self.assertIn("instagram.app_id", " | ".join(blockers_ig))

    def test_preflight_approved_with_credentials(self):
        self.approvals.write_text(json.dumps({"pieces": {"2026-12-16-demo": True}}), encoding="utf-8")
        cfg = pub.deep_merge(pub.DEFAULT_CONFIG, {"tiktok": {"client_key": "ck"}})
        secrets = {"app_secrets": {"tiktok_client_secret": "sec"}, "tokens": {"tiktok": {"access_token": "tok"}}}
        self.assertEqual(pub.preflight(self.piece(), "tiktok", cfg, secrets), [])

    def test_select_due_uses_caracas_offset(self):
        queue = {"pieces": [self.piece()]}
        # 19:00 -04:00 = 23:00 UTC
        before = dt.datetime(2026, 12, 16, 22, 59, tzinfo=dt.timezone.utc)
        after = dt.datetime(2026, 12, 16, 23, 0, tzinfo=dt.timezone.utc)
        state = {"published": {}}
        piece, notes, pending = pub.select_due(queue, state, before, ["tiktok", "instagram"])
        self.assertIsNone(piece)
        piece, notes, pending = pub.select_due(queue, state, after, ["tiktok", "instagram"])
        self.assertEqual(piece["slug"], "2026-12-16-demo")
        self.assertEqual(pending, ["tiktok", "instagram"])

    def test_select_due_at_most_one_and_skips_published(self):
        p1 = self.piece()
        p2 = dict(self.piece(), slug="2026-12-17-demo", publish_at="2026-12-17T19:00:00-04:00")
        queue = {"pieces": [p1, p2]}
        state = {"published": {"2026-12-16-demo": {"tiktok": {"status": "published"}, "instagram": {"status": "published"}}}}
        now = dt.datetime(2026, 12, 18, 12, 0, tzinfo=dt.timezone.utc)
        piece, notes, pending = pub.select_due(queue, state, now, ["tiktok", "instagram"])
        self.assertEqual(piece["slug"], "2026-12-17-demo")
        self.assertEqual(pending, ["tiktok", "instagram"])
        state2 = {"published": {"2026-12-16-demo": {"tiktok": {"status": "published"}}}}
        piece, notes, pending = pub.select_due(queue, {"published": state2["published"]}, dt.datetime(2026, 12, 16, 23, 30, tzinfo=dt.timezone.utc), ["tiktok", "instagram"])
        self.assertEqual(pending, ["instagram"])

    def test_approval_cli_marks_and_revokes(self):
        q = self.root / "social" / "publisher" / "queue.json"
        q.write_text(json.dumps({"pieces": [self.piece()]}), encoding="utf-8")
        with mock.patch.object(pub, "QUEUE_FILE", q):
            args = argparse.Namespace(slug="2026-12-16-demo", by="usuario", revoke=False)
            with contextlib.redirect_stdout(io.StringIO()):
                pub.cmd_approve(args)
            self.assertTrue(json.loads(self.approvals.read_text(encoding="utf-8"))["pieces"]["2026-12-16-demo"])
            args.revoke = True
            with contextlib.redirect_stdout(io.StringIO()):
                pub.cmd_approve(args)
            self.assertFalse(json.loads(self.approvals.read_text(encoding="utf-8"))["pieces"]["2026-12-16-demo"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
