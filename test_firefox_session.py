import unittest
from unittest.mock import patch
import media_grabber as app


class FirefoxSessionTests(unittest.TestCase):
    def test_portable_firefox_is_preferred(self):
        with patch.object(app.os.path, "isfile", side_effect=lambda p: p.endswith("firefox.exe")):
            path = app.find_firefox_executable()
        self.assertIn("firefox", path.lower())

    def test_existing_session_failure_prompts_once_then_retries(self):
        calls = []

        class FakeYDL:
            def __init__(self, options):
                self.options = options
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def extract_info(self, *args, **kwargs):
                calls.append(self.options)
                if len(calls) < 3:
                    raise RuntimeError("Sign in to confirm you're not a bot")
                return {"id": "test"}

        with patch.object(app, "get_ffmpeg_path", return_value="ffmpeg"), \
             patch.object(app, "has_firefox_session", return_value=True), \
             patch.object(app, "request_youtube_login", return_value=True) as prompt, \
             patch.object(app.yt_dlp, "YoutubeDL", FakeYDL):
            app.run_downloads_thread([{"url": "https://youtu.be/example"}], ".", "mp3", "1080p (Full HD)")
        self.assertEqual(len(calls), 3)
        self.assertEqual(calls[1]["cookiesfrombrowser"][0], "firefox")
        self.assertEqual(calls[2]["cookiesfrombrowser"][0], "firefox")
        prompt.assert_called_once()

    def test_cancelled_login_does_not_retry(self):
        class FakeYDL:
            def __init__(self, options): pass
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def extract_info(self, *args, **kwargs):
                raise RuntimeError("Sign in to confirm you're not a bot")
        with patch.object(app, "get_ffmpeg_path", return_value="ffmpeg"), \
             patch.object(app, "has_firefox_session", return_value=False), \
             patch.object(app, "request_youtube_login", return_value=False) as prompt, \
             patch.object(app.yt_dlp, "YoutubeDL", FakeYDL):
            app.run_downloads_thread([{"url": "https://youtu.be/example"}], ".", "mp3", "1080p (Full HD)")
        prompt.assert_called_once()

    def test_profile_is_used_without_external_cookie_file(self):
        opts = app.firefox_session_options({"cookiefile": "old.txt", "format": "bestaudio"}, "profile")
        self.assertEqual(opts["cookiesfrombrowser"], ("firefox", "profile"))
        self.assertNotIn("cookiefile", opts)
        self.assertEqual(opts["format"], "bestaudio")

    def test_dedicated_browser_uses_separate_profile(self):
        with patch.object(app, "find_firefox_executable", return_value="firefox.exe"), \
             patch.object(app.os, "makedirs"), patch.object(app.subprocess, "Popen") as start:
            app.open_dedicated_firefox("https://www.youtube.com/", "profile")
        start.assert_called_once_with(["firefox.exe", "-no-remote", "-profile", "profile",
                                       "https://www.youtube.com/"])
