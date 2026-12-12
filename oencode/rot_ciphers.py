from __future__ import annotations

def _rot_alpha(t: str, n: int) -> str:
    result = []
    for c in t:
        if "a" <= c <= "z":
            result.append(chr((ord(c) - 97 + n) % 26 + 97))
        elif "A" <= c <= "Z":
            result.append(chr((ord(c) - 65 + n) % 26 + 65))
        else:
            result.append(c)
    return "".join(result)


def rot13(t: str) -> str:
    return _rot_alpha(t, 13)


def rot5(t: str) -> str:
    """ROT5 for digits."""
    return "".join(chr((ord(c) - 48 + 5) % 10 + 48) if c.isdigit() else c for c in t)


def rot18(t: str) -> str:
    """ROT13 + ROT5."""
    return rot5(rot13(t))


def rot47(t: str) -> str:
    return "".join(
        chr((ord(c) - 33 + 47) % 94 + 33) if 33 <= ord(c) <= 126 else c
        for c in t
    )


def rotn(t: str, n: int) -> str:
    return _rot_alpha(t, n)


def caesar_e(t: str, shift: int) -> str:
    return _rot_alpha(t, shift)


def caesar_d(t: str, shift: int) -> str:
    return _rot_alpha(t, -shift)


def atbash(t: str) -> str:
    result = []
    for c in t:
        if "a" <= c <= "z":
            result.append(chr(122 - (ord(c) - 97)))
        elif "A" <= c <= "Z":
            result.append(chr(90 - (ord(c) - 65)))
        else:
            result.append(c)
    return "".join(result)
