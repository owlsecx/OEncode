from __future__ import annotations

import json
from typing import Dict

from .color_engine import C, clr
from .ui_primitives import SITE, TOOL, VERSION, now_str, ok, ts

def export(data: Dict, prefix: str = "oencode") -> None:
    print()
    print("  " + clr("[J]", C.CYAN)   + clr("  JSON", C.WHITE) +
          "   " + clr("[T]", C.YELLOW) + clr("  TXT", C.WHITE) +
          "   " + clr("[N]", C.DIM)    + clr("  Skip", C.WHITE))
    c = input(clr("\n  [»] Export? [J/T/N]: ", C.YELLOW)).strip().upper()
    stamp = ts()
    if c == "J":
        fn = f"{prefix}_{stamp}.json"
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        ok(f"Saved: {fn}")
    elif c == "T":
        fn = f"{prefix}_{stamp}.txt"
        with open(fn, "w", encoding="utf-8") as f:
            f.write(f"{TOOL} {VERSION}  —  {SITE}  |  {now_str()}\n")
            f.write("=" * 62 + "\n\n")
            for k, v in data.items():
                f.write(f"{k}: {v}\n")
        ok(f"Saved: {fn}")
