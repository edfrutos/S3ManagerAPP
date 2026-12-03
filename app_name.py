"""Nombre visible de la app según la variante que se esté ejecutando.

La descarga directa (Developer ID) se llama «S3 Manager»; la variante de la
Mac App Store se publica como «BucketTool» (build_mas.py cambia
CFBundleDisplayName en su Info.plist). La app lee ese valor del bundle para
que el nombre de la ventana, la barra de menús y los diálogos coincida con
el de la tienda. Desde el código fuente se usa el nombre por defecto.
"""

from __future__ import annotations

import plistlib
import sys
from pathlib import Path

DEFAULT_NAME = "S3 Manager"


def _name_from_bundle() -> str | None:
    """CFBundleDisplayName del .app empaquetado, o None fuera de un bundle."""
    if not getattr(sys, "frozen", False):
        return None
    try:
        # PyInstaller (onedir): <App>.app/Contents/MacOS/<ejecutable>
        info_plist = Path(sys.executable).resolve().parents[1] / "Info.plist"
        with open(info_plist, "rb") as f:
            name = plistlib.load(f).get("CFBundleDisplayName")
        return name.strip() if isinstance(name, str) and name.strip() else None
    except (OSError, IndexError, plistlib.InvalidFileException):
        return None


APP_NAME = _name_from_bundle() or DEFAULT_NAME
