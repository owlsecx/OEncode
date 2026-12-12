from __future__ import annotations

import base64

def _pad_b64(s: str, alt: bool = False) -> str:
    pad = 4 - len(s) % 4
    return s + ("=" * pad if pad != 4 else "")


def b64e(t: str) -> str:
    return base64.b64encode(t.encode()).decode()


def b64d(t: str) -> str:
    try:
        return base64.b64decode(_pad_b64(t.strip())).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def b64ue(t: str) -> str:
    return base64.urlsafe_b64encode(t.encode()).decode()


def b64ud(t: str) -> str:
    try:
        return base64.urlsafe_b64decode(_pad_b64(t.strip())).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def b32e(t: str) -> str:
    return base64.b32encode(t.encode()).decode()


def b32d(t: str) -> str:
    try:
        s = t.strip().upper()
        pad = 8 - len(s) % 8
        return base64.b32decode(s + ("=" * pad if pad != 8 else "")).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def b32hexe(t: str) -> str:
    try:
        return base64.b32hexencode(t.encode()).decode()
    except Exception:
        alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUV"
        bits = "".join(f"{b:08b}" for b in t.encode())
        bits += "0" * (-len(bits) % 5)
        return "".join(alphabet[int(bits[i:i+5], 2)] for i in range(0, len(bits), 5))


def b85e(t: str) -> str:
    try:
        return base64.b85encode(t.encode()).decode()
    except Exception as e:
        return f"[X] {e}"


def b85d(t: str) -> str:
    try:
        return base64.b85decode(t.strip()).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def a85e(t: str) -> str:
    try:
        return base64.a85encode(t.encode()).decode()
    except Exception as e:
        return f"[X] {e}"


def a85d(t: str) -> str:
    try:
        return base64.a85decode(t.strip()).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def b16e(t: str) -> str:
    return base64.b16encode(t.encode()).decode()


def b16d(t: str) -> str:
    try:
        return base64.b16decode(t.strip().upper()).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"
