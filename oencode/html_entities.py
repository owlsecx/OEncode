from __future__ import annotations

import html
import re

def htmle_named(t: str) -> str:
    return html.escape(t, quote=True)


def htmld_full(t: str) -> str:
    t = re.sub(r"&#(\d+);",        lambda m: chr(int(m.group(1))),    t)
    t = re.sub(r"&#[xX]([0-9a-fA-F]+);", lambda m: chr(int(m.group(1), 16)), t)
    return html.unescape(t)


def htmle_dec(t: str) -> str:
    return "".join(f"&#{ord(c)};" for c in t)


def htmle_hex(t: str) -> str:
    return "".join(f"&#x{ord(c):X};" for c in t)


def htmle_all_dec(t: str) -> str:
    """Encode every character including ASCII."""
    return "".join(f"&#{ord(c)};" for c in t)
