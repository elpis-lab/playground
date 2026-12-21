"""Configure headless rendering before KinDER binds OpenGL symbols."""

import ctypes
import os
from pathlib import Path
import sys
import warnings


def _prepare_osmesa():
    """Support a local Debian/Ubuntu libosmesa6 unpacked in the virtualenv."""
    if sys.platform != "linux":
        return
    # KinDER 0.2.5 selects OSMesa without DISPLAY. Leave desktop OpenGL
    # alone unless the user has explicitly selected OSMesa.
    if os.environ.get("DISPLAY") and os.environ.get("MUJOCO_GL") != "osmesa":
        return
    lib = Path(sys.prefix) / "osmesa/usr/lib" / f"{os.uname().machine}-linux-gnu/libOSMesa.so.8"
    if not lib.is_file():
        return
    try:
        ctypes.CDLL(lib.name)
    except OSError:
        # Changing LD_LIBRARY_PATH inside Python is too late for dlopen.
        try:
            ctypes.CDLL(str(lib), mode=ctypes.RTLD_GLOBAL)
        except OSError as exc:
            warnings.warn(f"Could not load {lib}. Check libosmesa6 dependencies. {exc}")


_prepare_osmesa()
