import os
import tempfile
import unittest
from unittest.mock import patch
import media_grabber as app


class SessionCleanupTests(unittest.TestCase):
    def test_only_application_profile_and_setting_are_removed(self):
        with tempfile.TemporaryDirectory() as root:
            profile = os.path.join(root, "ChromeProfile")
            os.makedirs(profile)
            cookie_file = os.path.join(root, "user-cookies.txt")
            with open(cookie_file, "w") as handle:
                handle.write("private")
            settings_path = os.path.join(root, "settings.json")
            with patch.object(app, "YOUTUBE_CHROME_PROFILE", profile):
                result = app.clear_youtube_session(
                    {"youtube_cookie_file": cookie_file, "download_folder": root},
                    settings_path, profile)
            self.assertFalse(os.path.exists(profile))
            self.assertTrue(os.path.isfile(cookie_file))
            self.assertNotIn("youtube_cookie_file", result)
            self.assertEqual(app.load_settings(settings_path), result)

    def test_refuses_unrelated_directory(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                app.clear_youtube_session({}, os.path.join(root, "settings.json"), root)
            self.assertTrue(os.path.isdir(root))
