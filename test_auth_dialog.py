import unittest
from unittest.mock import Mock, patch
import media_grabber as app


class AuthDialogTests(unittest.TestCase):
    def test_decline_does_not_clear_or_open(self):
        dummy = Mock()
        with patch.object(app.messagebox, "askyesno", return_value=False), \
             patch.object(app, "clear_youtube_session") as clear:
            app.MediaGrabberApp.handle_youtube_auth_error(dummy, "https://youtu.be/example")
        clear.assert_not_called()
        dummy.open_youtube_browser.assert_not_called()

    def test_clear_then_open_only_with_consent(self):
        dummy = Mock()
        dummy.settings = {}
        with patch.object(app.messagebox, "askyesno", side_effect=[True, True]), \
             patch.object(app, "clear_youtube_session", return_value={"clean": True}) as clear:
            app.MediaGrabberApp.handle_youtube_auth_error(dummy, "https://youtu.be/example")
        clear.assert_called_once_with({})
        self.assertEqual(dummy.settings, {"clean": True})
        dummy.open_youtube_browser.assert_called_once_with("https://youtu.be/example")

    def test_failed_cleanup_does_not_open(self):
        dummy = Mock()
        with patch.object(app.messagebox, "askyesno", return_value=True), \
             patch.object(app.messagebox, "showerror"), \
             patch.object(app, "clear_youtube_session", side_effect=OSError("locked")):
            app.MediaGrabberApp.handle_youtube_auth_error(dummy, "https://youtu.be/example")
        dummy.open_youtube_browser.assert_not_called()
