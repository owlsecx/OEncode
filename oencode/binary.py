from __future__ import annotations

import re

def bine(t: str) -> str:
    return " ".join(f"{b:08b}" for b in t.encode())


def bind(t: str) -> str:
    try:
        bits = t.replace(" ", "").replace("\n", "")
        if len(bits) % 8 != 0:
            return "[X] Length must be a multiple of 8 bits"
        return bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8)).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def octal_e(t: str) -> str:
    return " ".join(f"\\{b:03o}" for b in t.encode())


def octal_d(t: str) -> str:
    try:
        tokens = re.findall(r'\\?([0-7]{3})', t)
        return bytes(int(x, 8) for x in tokens).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"
