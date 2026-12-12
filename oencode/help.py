from __future__ import annotations

from .color_engine import C, clr, strip_ansi, tw
from .ui_primitives import TOOL, VERSION

def show_help() -> None:
    w     = min(tw(), 72)
    inner = w - 2
    border = clr("║", C.CYAN)
    print()
    print(clr("╔" + "═" * inner + "╗", C.CYAN))

    def hdr(t: str) -> None:
        pad = inner - len(t)
        print(border + clr(t, C.BOLD + C.WHITE) + " " * max(pad, 0) + border)

    def item(t: str, indent: int = 2) -> None:
        raw = " " * indent + strip_ansi(t)
        pad = inner - len(raw)
        print(border + " " * indent + t + " " * max(pad, 0) + border)

    def sep() -> None:
        print(border + " " * inner + border)

    hdr(f"  {TOOL} {VERSION}  —  Help & Usage")
    print(clr("╠" + "═" * inner + "╣", C.CYAN))
    sep()
    item(clr("ENCODING MODULES", C.YELLOW + C.BOLD))
    item("[1]  Base64         Standard / URL-safe / Base32 / Base85 / Ascii85")
    item("[2]  Hex            Plain / 0x / \\x escape / spaced / C-array / xxd")
    item("[3]  URL            Standard / Full / Double / Plus-space")
    item("[4]  HTML           Named / Decimal / Hex / All-decimal entities")
    item("[5]  Binary/Octal   Text ↔ bits / octal")
    item("[6]  ROT            ROT5 / ROT13 / ROT18 / ROT47 / Custom / Brute")
    item("[7]  Morse          Text ↔ International Morse Code")
    item("[8]  Caesar         Encode / Decode / Brute force")
    item("[9]  Vigenère       Polyalphabetic key cipher")
    item("[10] XOR            Single-byte / string key / brute / hex output")
    item("[11] Unicode        Codepoints / \\u escape / fullwidth / names")
    item("[12] JWT            Decode & inspect / Build unsigned token")
    item("[13] Hash           MD5 / SHA1 / SHA256 / SHA512 / CRC32")
    item("[14] Misc           Atbash / Punycode / UUencode / QP")
    sep()
    item(clr("POWER TOOLS", C.YELLOW + C.BOLD))
    item("[A]  Auto Detect    Try all decoders with confidence scoring")
    item("[C]  Chain Engine   Stack encodings/decodings in sequence (CTF)")
    sep()
    item(clr("TIPS", C.YELLOW + C.BOLD))
    item("Use [A] Auto Detect for unknown or CTF-style encodings")
    item("Use [C] Chain for multi-layer encoded payloads")
    item("Export results as JSON or TXT for reporting")
    item("ROT brute force prints all 25 shifts for visual inspection")
    item("XOR brute shows only printable-ratio > 85% candidates")
    sep()
    print(clr("╚" + "═" * inner + "╝", C.CYAN))
    print()
