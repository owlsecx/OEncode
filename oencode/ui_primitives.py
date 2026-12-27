from __future__ import annotations

import os
from datetime import datetime
from typing import Any, List

from .color_engine import C, clr, tw

VERSION   = "2.0.0"


TOOL      = "OEncode"


DEV       = "khaled.s.haddad"


SITE      = "owlsec.org"


_BANNER_ART = r"""
  ██████╗ ███████╗███╗   ██╗ ██████╗ ██████╗ ██████╗ ███████╗
 ██╔═══██╗██╔════╝████╗  ██║██╔════╝██╔═══██╗██╔══██╗██╔════╝
 ██║   ██║█████╗  ██╔██╗ ██║██║     ██║   ██║██║  ██║█████╗  
 ██║   ██║██╔══╝  ██║╚██╗██║██║     ██║   ██║██║  ██║██╔══╝  
 ╚██████╔╝███████╗██║ ╚████║╚██████╗╚██████╔╝██████╔╝███████╗
  ╚═════╝ ╚══════╝╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝
"""


def banner() -> None:
    w = min(tw(), 72)
    print(clr(_BANNER_ART, C.CYAN))
    print(clr(f"  CTF Encode / Decode Chain Engine  {VERSION}", C.MAGENTA + C.BOLD))
    print(clr("  Chain · Auto-detect · Unwrap · Base58 · Gzip+B64 · XOR/Caesar brute", C.WHITE))
    print()
    print(clr("  Developer : ", C.DIM + C.WHITE) + clr(DEV, C.CYAN) +
          clr("   |   Website : ", C.DIM + C.WHITE) + clr(SITE, C.CYAN))
    print(clr("─" * min(w, 70), C.CYAN))
    print()


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    input(clr("\n  [↩] Press Enter to continue...", C.YELLOW))


def ph(title: str) -> None:
    w = min(tw(), 70)
    print()
    print(clr("─" * w, C.CYAN))
    print(clr(f"  {title}", C.BOLD + C.CYAN))
    print(clr("─" * w, C.CYAN))


def sec(title: str) -> None:
    print()
    print(clr(f"  ┌─ {title}", C.YELLOW + C.BOLD))


def ok(msg: str) -> None:
    print("  " + clr("[✔]", C.GREEN) + "  " + clr(msg, C.WHITE))


def err(msg: str) -> None:
    print("  " + clr("[✘]", C.RED) + "  " + clr(msg, C.RED))


def warn(msg: str) -> None:
    print("  " + clr("[!]", C.ORANGE) + "  " + clr(msg, C.YELLOW))


def nfo(msg: str) -> None:
    print("  " + clr("[*]", C.CYAN) + "  " + clr(msg, C.DIM + C.WHITE))


def gi(prompt: str = "[»] Input: ") -> str:
    return input(clr(f"  {prompt}", C.CYAN)).strip()


def gib(prompt: str = "[»] Input: ") -> str:
    """Get multi-line input ending with '---'."""
    nfo("Paste / type input. End with a line containing only '---':")
    lines: List[str] = []
    while True:
        try:
            line = input(clr("  > ", C.DIM))
        except EOFError:
            break
        if line.strip() == "---":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def sr(label: str, val: Any, color_code: str = C.GREEN, truncate: int = 120) -> None:
    v = str(val)
    tail = clr("…", C.DIM) if len(v) > truncate else ""
    print()
    print(f"  {clr(label + ':', C.CYAN)}")
    print(f"  {clr('│', C.DIM)} {clr(v[:truncate], color_code)}{tail}")


def row(key: str, val: Any, w: int = 26, vc: str = C.WHITE) -> None:
    pad = w - len(str(key))
    print("  " + clr("│", C.YELLOW) + "  " +
          clr(str(key) + ":" + " " * max(pad, 1), C.CYAN) +
          clr(str(val), vc))


def ask_mode(label: str = "Mode") -> str:
    print()
    print("  " + clr("[E]", C.GREEN)  + clr("  Encode", C.WHITE))
    print("  " + clr("[D]", C.YELLOW) + clr("  Decode", C.WHITE))
    print("  " + clr("[B]", C.CYAN)   + clr("  Both",   C.WHITE))
    return input(clr(f"\n  [»] {label}: ", C.YELLOW)).strip().upper()


def ts() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
