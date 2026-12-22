# -*- coding: utf-8 -*-
"""Entrada independiente de AveDescargas con el editor visual sencillo."""

import ctypes
import os
import sys
import traceback
import tkinter as tk

import media_grabber
from simple_editor_panel import SimpleEditorPanel


media_grabber.EditorPanel = SimpleEditorPanel


def run_network_selftest():
    import ssl
    import urllib.request
    import requests
    destination = os.path.join(os.path.dirname(sys.executable), "AveDescargas-prueba-red.txt")
    with open(destination, "w", encoding="utf-8") as log:
        for label, check in (
            ("SSL", lambda: ssl.create_default_context().cert_store_stats()),
            ("urllib", lambda: urllib.request.urlopen("https://www.youtube.com/", timeout=15).status),
            ("requests", lambda: requests.get("https://www.youtube.com/", timeout=15).status_code),
        ):
            try:
                print(label, repr(check()), file=log, flush=True)
            except Exception:
                print(label, traceback.format_exc(), file=log, flush=True)


if __name__ == "__main__":
    if "--prueba-red" in sys.argv:
        run_network_selftest()
        sys.exit(0)
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass
    try:
        from tkinterdnd2 import TkinterDnD
        root = TkinterDnD.Tk()
    except Exception:
        root = tk.Tk()
    media_grabber.MediaGrabberApp(root)
    root.mainloop()

