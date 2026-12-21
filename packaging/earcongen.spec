# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for the earcongen GUI binary.

Build with:
    pyinstaller packaging/earcongen.spec --noconfirm

Only the GUI is frozen; earcongen.py and earconcheck.py ship as source.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(SPECPATH)))
from build_common import ROOT, analysis_kwargs  # noqa: E402

APP_NAME = "EarconGen"
ICON = ROOT / "packaging" / "icons" / "earcongen.ico"

a = Analysis(**analysis_kwargs("earcongui.py"))
pyz = PYZ(a.pure)

# Optional; see packaging/icons/README.md.
icon = None
if sys.platform == "win32" and ICON.is_file():
    icon = str(ICON)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,          # UPX corrupts signed Qt libraries on Windows
    runtime_tmpdir=None,
    console=False,      # GUI application: no console window
    disable_windowed_traceback=False,
    target_arch=None,
    icon=icon,
)

