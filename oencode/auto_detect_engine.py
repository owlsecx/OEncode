from __future__ import annotations

import base64
import gzip
import hashlib
import math
import re
import zlib
from typing import Any, Callable, Dict, List, Tuple

from .base_family import _pad_b64, a85d, b16d, b32d, b64d, b64ud, b85d
from .binary import bind, octal_d
from .hex_family import hexd
from .html_entities import htmld_full
from .morse_code import morsed
from .rot_ciphers import atbash, rot13, rot18, rot47
from .unicode_codepoints import fullwidth_d, qpd, unicode_escape_d
from .url_encoding import urld, urld_double, urld_plus

def _format_hint_boost(name: str, text: str) -> float:
    """Boost confidence when input alphabet matches the decoder."""
    t = text.strip()
    if not t:
        return 0.0
    boost = 0.0
    if name.startswith("Base64") and re.fullmatch(r"[A-Za-z0-9+/]+=*", t):
        boost += 0.35
    if name == "Base64-URL" and re.fullmatch(r"[A-Za-z0-9_\-]+=*", t):
        boost += 0.35
    if name == "Base32" and re.fullmatch(r"[A-Z2-7]+=*", t.upper()):
        boost += 0.3
    if name == "Base58" and re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]+", t):
        boost += 0.25
    if name in ("Base16 / Hex", "Hex (plain)") and re.fullmatch(r"[0-9A-Fa-f]+", t) and len(t) % 2 == 0:
        boost += 0.35
    if name.startswith("URL") and "%" in t:
        boost += 0.3
    if name.startswith("HTML") and ("&" in t and ";" in t):
        boost += 0.3
    if name == "Binary" and re.fullmatch(r"[01\s]+", t) and len(t.replace(" ", "")) >= 8:
        boost += 0.3
    if name == "Morse" and re.fullmatch(r"[.\-/\s]+", t):
        boost += 0.4
    elif name == "Morse":
        boost -= 0.5  # input is not Morse alphabet
    if name == "Gzip+Base64" and re.fullmatch(r"[A-Za-z0-9+/]+=*", t):
        boost += 0.15
    if name in ("ROT13", "ROT47", "ROT18", "Atbash"):
        # Prefer classical ciphers on natural language, not on Base64-looking blobs
        if re.fullmatch(r"[A-Za-z0-9+/]+=*", t) and t.endswith("="):
            boost -= 0.4
        elif re.fullmatch(r"[A-Za-z ]{4,}", t):
            boost += 0.15
    return boost


def auto_detect(text: str) -> List[Dict[str, Any]]:
    hits: List[Dict[str, Any]] = []
    for name, fn in _AUTO_DECODERS:
        try:
            result = fn(text)
            if (result and "[X]" not in str(result) and "[?" not in str(result) and
                    str(result) != text and len(str(result)) > 0):
                s = str(result)
                # Skip near-identity transforms (e.g. ROT on non-alpha)
                if s.strip() == text.strip():
                    continue
                # Reject replacement / control-heavy garbage
                if "\ufffd" in s or s.count("\x00") > 0:
                    continue
                if any(ord(c) < 9 for c in s):
                    continue
                pct = sum(1 for c in s if (c.isprintable() or c in "\t\n\r")) / max(len(s), 1)
                if pct < 0.85:
                    continue
                ent = _entropy(s)
                # Prefer lower-entropy readable plaintext over high-entropy noise
                readability = min(1.0, (s.count(" ") + sum(c.isalpha() for c in s)) / max(len(s), 1) * 2.0)
                base = pct * (0.55 + 0.45 * readability)
                conf = round(min(0.99, base + _format_hint_boost(name, text)), 4)
                # Mild entropy penalty for still-looking-encoded output
                if ent > 5.5 and " " not in s:
                    conf = round(conf * 0.7, 4)
                hits.append({
                    "decoder":    name,
                    "result":     s,
                    "printable":  round(pct, 4),
                    "entropy":    round(ent, 4),
                    "confidence": conf,
                })
        except Exception:
            pass
    hits.sort(key=lambda x: -x["confidence"])
    return hits


def punycode_e(t: str) -> str:
    try:
        return t.encode("punycode").decode("ascii")
    except Exception as e:
        return f"[X] {e}"


def punycode_d(t: str) -> str:
    try:
        return t.encode("ascii").decode("punycode")
    except Exception as e:
        return f"[X] {e}"


_B58_ALPH = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


_B58_IDX  = {c: i for i, c in enumerate(_B58_ALPH)}


def b58e(t: str) -> str:
    raw = t.encode("utf-8")
    n = int.from_bytes(raw, "big") if raw else 0
    out = []
    while n > 0:
        n, r = divmod(n, 58)
        out.append(_B58_ALPH[r])
    pad = 0
    for b in raw:
        if b == 0:
            pad += 1
        else:
            break
    return ("1" * pad) + ("".join(reversed(out)) if out else "")


def b58d(t: str) -> str:
    try:
        s = t.strip()
        n = 0
        for c in s:
            if c not in _B58_IDX:
                return f"[X] invalid Base58 char: {c!r}"
            n = n * 58 + _B58_IDX[c]
        pad = 0
        for c in s:
            if c == "1":
                pad += 1
            else:
                break
        raw = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big") if n else b""
        raw = (b"\x00" * pad) + raw
        return raw.decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def gzip_b64e(t: str) -> str:
    try:
        return base64.b64encode(gzip.compress(t.encode("utf-8"))).decode("ascii")
    except Exception as e:
        return f"[X] {e}"


def gzip_b64d(t: str) -> str:
    try:
        return gzip.decompress(base64.b64decode(_pad_b64(t.strip()))).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def recursive_unwrap(text: str, max_depth: int = 8) -> List[Dict[str, Any]]:
    """Keep applying the best auto-detect hit until confidence drops or depth max."""
    layers: List[Dict[str, Any]] = []
    cur = text
    for depth in range(1, max_depth + 1):
        hits = auto_detect(cur)
        if not hits:
            break
        best = hits[0]
        if best["confidence"] < 0.25:
            break
        if best["result"] == cur:
            break
        layers.append({
            "depth": depth,
            "decoder": best["decoder"],
            "confidence": best["confidence"],
            "result": best["result"],
        })
        cur = best["result"]
        # Stop when result looks like plain text / short word
        printable = sum(1 for c in cur if c.isprintable()) / max(len(cur), 1)
        alpha = sum(1 for c in cur if c.isalpha() or c.isspace()) / max(len(cur), 1)
        ent = _entropy(cur)
        looks_plain = (
            printable > 0.95
            and ent < 4.5
            and (
                " " in cur
                or (alpha > 0.85 and len(cur) <= 64 and not cur.rstrip().endswith("="))
            )
        )
        # Also stop if next would need binary-looking codecs on short plaintext
        if looks_plain:
            break
    return layers


def hash_all(t: str) -> Dict[str, str]:
    raw = t.encode("utf-8")
    return {
        "md5":      hashlib.md5(raw).hexdigest(),
        "sha1":     hashlib.sha1(raw).hexdigest(),
        "sha256":   hashlib.sha256(raw).hexdigest(),
        "sha512":   hashlib.sha512(raw).hexdigest(),
        "sha3_256": hashlib.sha3_256(raw).hexdigest(),
        "crc32":    format(zlib.crc32(raw) & 0xFFFFFFFF, "08x"),
    }


def _entropy(t: str) -> float:
    if not t:
        return 0.0
    from collections import Counter
    f = Counter(t)
    n = len(t)
    return -sum((c/n) * math.log2(c/n) for c in f.values())


_AUTO_DECODERS: List[Tuple[str, Callable[[str], str]]] = [
    ("Base64",         b64d),
    ("Base64-URL",     b64ud),
    ("Base32",         b32d),
    ("Base58",         b58d),
    ("Base85",         b85d),
    ("Ascii85",        a85d),
    ("Base16 / Hex",   b16d),
    ("Hex (plain)",    hexd),
    ("URL",            urld),
    ("URL (double)",   urld_double),
    ("URL (+space)",   urld_plus),
    ("HTML entities",  htmld_full),
    ("Binary",         bind),
    ("Octal",          octal_d),
    ("ROT13",          rot13),
    ("ROT47",          rot47),
    ("ROT18",          rot18),
    ("Atbash",         atbash),
    ("Morse",          morsed),
    ("QP",             qpd),
    ("Unicode escape", unicode_escape_d),
    ("Fullwidth",      fullwidth_d),
    ("Punycode",       punycode_d),
    ("Gzip+Base64",    gzip_b64d),
]
