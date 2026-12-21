"""Check the Linux offscreen library fallback without loading a real GL stack."""

import ctypes
import os
import unittest
from unittest.mock import call, patch

from kinder_benchmark import _prepare_osmesa


@patch("sys.platform", "linux")
@patch("pathlib.Path.is_file", return_value=True)
@patch.dict(os.environ, {}, clear=True)
class HeadlessTests(unittest.TestCase):
    @patch("ctypes.CDLL")
    def test_system_library_takes_priority(self, load, exists):
        _prepare_osmesa()
        load.assert_called_once_with("libOSMesa.so.8")

    @patch("ctypes.CDLL", side_effect=[OSError("not installed"), object()])
    def test_virtualenv_fallback(self, load, exists):
        with patch("sys.prefix", "/example"), patch("os.uname") as uname:
            uname.return_value.machine = "x86_64"
            _prepare_osmesa()
        self.assertEqual(load.call_args_list, [
            call("libOSMesa.so.8"),
            call("/example/osmesa/usr/lib/x86_64-linux-gnu/libOSMesa.so.8",
                 mode=ctypes.RTLD_GLOBAL),
        ])

    @patch("ctypes.CDLL")
    def test_desktop_backend_is_untouched(self, load, exists):
        os.environ.update(DISPLAY=":0", MUJOCO_GL="egl")
        _prepare_osmesa()
        load.assert_not_called()
