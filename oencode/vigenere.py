from __future__ import annotations

def vigenere_e(t: str, key: str) -> str:
    if not key:
        return "[X] Key required"
    key = key.lower()
    result = []
    ki = 0
    for c in t:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            shift = ord(key[ki % len(key)]) - 97
            result.append(chr((ord(c) - base + shift) % 26 + base))
            ki += 1
        else:
            result.append(c)
    return "".join(result)


def vigenere_d(t: str, key: str) -> str:
    if not key:
        return "[X] Key required"
    key = key.lower()
    result = []
    ki = 0
    for c in t:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            shift = ord(key[ki % len(key)]) - 97
            result.append(chr((ord(c) - base - shift) % 26 + base))
            ki += 1
        else:
            result.append(c)
    return "".join(result)
