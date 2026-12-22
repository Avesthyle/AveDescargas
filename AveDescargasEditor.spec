# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files, collect_submodules
from pathlib import Path
import sysconfig

# Algunas distribuciones de Python incluyen una lista local de certificados rechazados.
ssl_policy = Path(sysconfig.get_path('stdlib')) / 'codex-rejected-cas.pem'
ssl_policy_data = [(str(ssl_policy), '.')] if ssl_policy.is_file() else []


a = Analysis(
    ['media_grabber_editor.py'],
    pathex=[],
    binaries=[],
    datas=[('assets/mediagrabber-icon.png', 'assets')] + collect_data_files('tkinterdnd2') + collect_data_files('yt_dlp_ejs') + collect_data_files('certifi') + collect_data_files('requests') + ssl_policy_data,
    hiddenimports=['tkinterdnd2', 'tkinterdnd2.TkinterDnD'] + collect_submodules('yt_dlp.extractor') + collect_submodules('yt_dlp_ejs'),
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='AveDescargasEditor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/mediagrabber.ico',
    version='windows_version.txt',
)
