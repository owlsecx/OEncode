from __future__ import annotations

from typing import Dict

def xor_single(t: str, key: int) -> str:
    return "".join(chr(b ^ key) for b in t.encode())


def xor_key(t: str, key: str) -> str:
    kb = key.encode()
    return bytes(b ^ kb[i % len(kb)] for i, b in enumerate(t.encode())).decode("utf-8", errors="replace")


def xor_hex_out(t: str, key: int) -> str:
    return " ".join(f"{b ^ key:02x}" for b in t.encode())


def xor_brute(t: str) -> Dict[int, str]:
    results = {}
    for k in range(1, 256):
        try:
            dec = bytes(b ^ k for b in t.encode()).decode("utf-8", errors="replace")
            printable = sum(1 for c in dec if c.isprintable())
            if printable / max(len(dec), 1) > 0.85:
                results[k] = dec
        except Exception:
            pass
    return results
