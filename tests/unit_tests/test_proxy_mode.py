import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import zoltraak.eval.eval as ev
import zoltraak.llms.litellm_api as api


class ProxyModeTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="z_proxy_ut_")
        self.proxy_dir = Path(self._tmp.name)
        self._prev = os.environ.get("ZOLTRAAK_PROXY_DIR")
        os.environ["ZOLTRAAK_PROXY_DIR"] = str(self.proxy_dir)

    def tearDown(self):
        if self._prev is None:
            os.environ.pop("ZOLTRAAK_PROXY_DIR", None)
        else:
            os.environ["ZOLTRAAK_PROXY_DIR"] = self._prev
        self._tmp.cleanup()

    def test_generate_response_pause_and_resume(self):
        with self.assertRaises(api.ProxyResponseRequired) as ctx:
            api.generate_response(model="proxy-test", prompt="hello world", max_tokens=200, temperature=0.0)
        exc = ctx.exception
        req = json.loads(Path(exc.request_path).read_text(encoding="utf-8"))
        self.assertEqual(req["prompt"], "hello world")

        res = subprocess.run(
            [sys.executable, "scripts/proxy_runner.py", "--proxy-dir", str(self.proxy_dir), "respond", "--text", "ok-reply"],
            check=True,
            text=True,
            capture_output=True,
        )
        self.assertIn("WROTE_RESPONSE", res.stdout)
        self.assertFalse((self.proxy_dir / "pending_request.json").exists())

        out = api.generate_response(model="proxy-test", prompt="hello world", max_tokens=200, temperature=0.0)
        self.assertEqual(out, "ok-reply")

    def test_generate_response_raw_pause_and_resume(self):
        with self.assertRaises(api.ProxyResponseRequired) as ctx:
            api.generate_response_raw(model="proxy-test", prompt="raw ping")
        Path(ctx.exception.response_path).write_text('{"statements": "pass"}', encoding="utf-8")
        self.assertEqual(api.generate_response_raw(model="proxy-test", prompt="raw ping"), '{"statements": "pass"}')

    def test_eval_resolve_gemini_api_key_none_safe(self):
        orig = ev.zoltraak.settings.gemini_api_keys
        orig_env = os.environ.pop("GEMINI_API_KEY", None)
        try:
            ev.zoltraak.settings.gemini_api_keys = None
            self.assertEqual(ev._resolve_gemini_api_key(), "")
            os.environ["GEMINI_API_KEY"] = "env-key-123"
            self.assertEqual(ev._resolve_gemini_api_key(), "env-key-123")
        finally:
            ev.zoltraak.settings.gemini_api_keys = orig
            if orig_env is not None:
                os.environ["GEMINI_API_KEY"] = orig_env

    def test_settings_model_defaults_wired_to_litellm_api(self):
        import zoltraak.settings as s
        self.assertEqual(api.LitellmApi.DEFAULT_MODEL_GEMINI, s.default_model_gemini)
        self.assertEqual(api.LitellmApi.DEFAULT_MODEL_ANTHROPIC, s.default_model_anthropic)
        self.assertEqual(api.LitellmApi.DEFAULT_MODEL_GROQ, s.default_model_groq)
        self.assertEqual(api.LitellmApi.DEFAULT_MODEL_MISTRAL, s.default_model_mistral)


if __name__ == "__main__":
    unittest.main()
