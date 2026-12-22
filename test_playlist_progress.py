import unittest
from media_grabber import (
    expand_download_batches, estimated_batch_remaining, format_remaining,
    playlist_progress_text, youtube_cookie_file_options, is_cookie_access_error,
)


class PlaylistProgressTests(unittest.TestCase):
    def test_batch_expansion_preserves_options(self):
        targets = [{"url": "list", "allow_playlist": True, "section_start": 3},
                   {"url": "single", "allow_playlist": False}]
        result = expand_download_batches(targets, lambda _: [{"url": "a"}, {"url": "b"}])
        self.assertEqual([x["url"] for x in result], ["a", "b", "single"])
        self.assertFalse(result[0]["allow_playlist"])
        self.assertEqual(result[0]["section_start"], 3)

    def test_failed_enumeration_falls_back(self):
        def fail(_):
            raise RuntimeError("offline")
        targets = [{"url": "list", "allow_playlist": True}]
        self.assertEqual(expand_download_batches(targets, fail), targets)

    def test_estimate_and_format(self):
        self.assertEqual(estimated_batch_remaining(100, 13, 30, 0, now=160), 90)
        self.assertIsNone(estimated_batch_remaining(100, 1, 30, 0, now=101))
        self.assertEqual(format_remaining(3661), "01:01:01")
        self.assertEqual(format_remaining(float("nan")), "desconocido")
        self.assertIn("12/30", playlist_progress_text(12, 30, 90))

    def test_cookie_file_is_explicit(self):
        options = youtube_cookie_file_options({"cookiesfrombrowser": ("chrome",)}, "session.txt")
        self.assertNotIn("cookiesfrombrowser", options)
        self.assertEqual(options["cookiefile"], "session.txt")
        self.assertTrue(is_cookie_access_error("Could not copy Chrome cookie database"))
