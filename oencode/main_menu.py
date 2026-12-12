from __future__ import annotations

import sys

from .color_engine import C, clr, tw
from .help import show_help
from .interactive_modules import mod_auto, mod_b64, mod_bin, mod_caesar, mod_chain, mod_hash, mod_hex, mod_html, mod_jwt, mod_misc, mod_morse, mod_rot, mod_unicode, mod_url, mod_vigenere, mod_xor
from .ui_primitives import SITE, banner, clear, err, now_str, pause

_MENU = [
    ("1",  "Base64         ", "Standard/URL-safe/Base32/Base85/Ascii85",   C.GREEN),
    ("2",  "Hex            ", "Plain/0x/\\x escape/spaced/C-array/xxd",    C.GREEN),
    ("3",  "URL            ", "Standard/Full/Double/Plus",                  C.GREEN),
    ("4",  "HTML           ", "Named/Decimal/Hex entities",                 C.GREEN),
    ("5",  "Binary/Octal   ", "Text ↔ bits / octal",                       C.YELLOW),
    ("6",  "ROT            ", "ROT5/ROT13/ROT18/ROT47/Custom/Brute",       C.YELLOW),
    ("7",  "Morse          ", "Text ↔ International Morse Code",            C.CYAN),
    ("8",  "Caesar         ", "Encode/Decode/Brute force",                  C.CYAN),
    ("9",  "Vigenère       ", "Polyalphabetic key cipher",                  C.MAGENTA),
    ("10", "XOR            ", "Single-byte/string key/brute/hex",           C.MAGENTA),
    ("11", "Unicode        ", "Codepoints/escape/fullwidth/names",          C.BLUE),
    ("12", "JWT            ", "Decode & inspect / Build token",             C.ORANGE),
    ("13", "Hash           ", "MD5/SHA1/SHA256/SHA512/CRC32",               C.DIM + C.WHITE),
    ("14", "Misc           ", "Atbash/Punycode/UU/QP/Base58/Gzip+B64",     C.DIM + C.WHITE),
]


_DISPATCH = {
    "1":  mod_b64,
    "2":  mod_hex,
    "3":  mod_url,
    "4":  mod_html,
    "5":  mod_bin,
    "6":  mod_rot,
    "7":  mod_morse,
    "8":  mod_caesar,
    "9":  mod_vigenere,
    "10": mod_xor,
    "11": mod_unicode,
    "12": mod_jwt,
    "13": mod_hash,
    "14": mod_misc,
    "A":  mod_auto,
    "C":  mod_chain,
}


def main_menu() -> None:
    while True:
        clear()
        banner()
        print(clr(f"  {now_str()}", C.DIM))
        print()

        for num, name, desc, col in _MENU:
            num_s = f"[{num}]".ljust(5)
            print("  " + clr(num_s, col) + "  " +
                  clr(name, C.WHITE) + " " +
                  clr("─ " + desc, C.DIM))

        print()
        print(clr("  [A]  ", C.YELLOW) + clr("Auto Detect     ", C.WHITE) +
              clr("─ Try all decoders with confidence scoring", C.DIM))
        print(clr("  [C]  ", C.CYAN)   + clr("Chain Engine    ", C.WHITE) +
              clr("─ Stack multiple encodings (CTF power tool)", C.DIM))
        print()
        print(clr("  [H]  ", C.YELLOW) + clr("Help            ", C.WHITE) +
              clr("─ Full reference & tips", C.DIM))
        print(clr("  [0]  ", C.RED)    + clr("Exit", C.WHITE))
        print()
        print(clr("─" * min(tw(), 70), C.CYAN))

        choice = input(clr("\n  [»] Select option: ", C.YELLOW)).strip().upper()

        if choice == "0":
            print(clr(f"\n  [✔] Goodbye — {SITE}  🦉\n", C.GREEN))
            sys.exit(0)
        elif choice == "H":
            clear(); banner(); show_help(); pause()
        elif choice in _DISPATCH:
            _DISPATCH[choice]()
            pause()
        else:
            err("Invalid option."); pause()
