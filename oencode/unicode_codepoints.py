from __future__ import annotations

import quopri
import re
import unicodedata

def unicode_e(t: str) -> str:
    return " ".join(f"U+{ord(c):04X}" for c in t)


def unicode_escape_e(t: str) -> str:
    return "".join(f"\\u{ord(c):04x}" for c in t)


def unicode_escape_d(t: str) -> str:
    try:
        return t.encode("utf-8").decode("unicode_escape")
    except Exception:
        try:
            return re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), t)
        except Exception as e:
            return f"[X] {e}"


def unicode_names(t: str) -> str:
    result = []
    for c in t:
        try:
            result.append(f"{c} → U+{ord(c):04X} ({unicodedata.name(c, 'UNKNOWN')})")
        except Exception:
            result.append(f"{c} → U+{ord(c):04X}")
    return "\n".join(result)


def fullwidth_e(t: str) -> str:
    return "".join(chr(ord(c) + 0xFEE0) if 0x21 <= ord(c) <= 0x7E else c for c in t)


def fullwidth_d(t: str) -> str:
    return "".join(chr(ord(c) - 0xFEE0) if 0xFF01 <= ord(c) <= 0xFF5E else c for c in t)


def qpe(t: str) -> str:
    try:
        return quopri.encodestring(t.encode()).decode()
    except Exception as e:
        return f"[X] {e}"


def qpd(t: str) -> str:
    try:
        return quopri.decodestring(t.encode()).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"
