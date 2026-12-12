from __future__ import annotations

import os
import re
import shutil
import sys
from typing import Any

def _supports_color() -> bool:
    if os.environ.get("NO_COLOR"):
        return False
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleMode(
                ctypes.windll.kernel32.GetStdHandle(-11), 7)
            return True
        except Exception:
            return False
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


_CE = _supports_color()


class C:
    RED     = "\033[91m"        if _CE else ""
    GREEN   = "\033[92m"        if _CE else ""
    YELLOW  = "\033[93m"        if _CE else ""
    CYAN    = "\033[96m"        if _CE else ""
    WHITE   = "\033[97m"        if _CE else ""
    BOLD    = "\033[1m"         if _CE else ""
    RESET   = "\033[0m"         if _CE else ""
    MAGENTA = "\033[95m"        if _CE else ""
    BLUE    = "\033[94m"        if _CE else ""
    DIM     = "\033[2m"         if _CE else ""
    ORANGE  = "\033[38;5;208m"  if _CE else ""
    ITALIC  = "\033[3m"         if _CE else ""
    UNDER   = "\033[4m"         if _CE else ""


def clr(text: Any, *codes: str) -> str:
    if not _CE:
        return str(text)
    return "".join(codes) + str(text) + C.RESET


def strip_ansi(s: str) -> str:
    return re.sub(r'\033\[[0-9;]*m', '', s)


def tw() -> int:
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return 80


def set_no_color(flag: bool = True) -> None:
    global _NO_COLOR
    _NO_COLOR = flag
