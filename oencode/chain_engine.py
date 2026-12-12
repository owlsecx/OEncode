from __future__ import annotations

from typing import Callable, Dict, Tuple

from .base_family import b32d, b32e, b64d, b64e, b64ud, b64ue
from .binary import bind, bine, octal_d, octal_e
from .hex_family import hex_escape, hexd, hexe
from .html_entities import htmld_full, htmle_dec, htmle_hex
from .rot_ciphers import atbash, rot13, rot47
from .unicode_codepoints import qpd, qpe, unicode_escape_d, unicode_escape_e
from .url_encoding import urld, urld_double, urle_double, urle_full
from .uuencode import uue

_CHAIN_ENC: Dict[str, Tuple[str, Callable]] = {
    "1":  ("Base64",       b64e),
    "2":  ("Base64-URL",   b64ue),
    "3":  ("Base32",       b32e),
    "4":  ("Hex",          hexe),
    "5":  ("Hex \\x",      hex_escape),
    "6":  ("URL-full",     urle_full),
    "7":  ("URL-double",   urle_double),
    "8":  ("HTML-dec",     htmle_dec),
    "9":  ("HTML-hex",     htmle_hex),
    "10": ("Binary",       bine),
    "11": ("Octal",        octal_e),
    "12": ("ROT13",        rot13),
    "13": ("ROT47",        rot47),
    "14": ("Atbash",       atbash),
    "15": ("Unicode esc",  unicode_escape_e),
    "16": ("QP",           qpe),
    "17": ("UUencode",     uue),
}


_CHAIN_DEC: Dict[str, Tuple[str, Callable]] = {
    "1":  ("Base64",       b64d),
    "2":  ("Base64-URL",   b64ud),
    "3":  ("Base32",       b32d),
    "4":  ("Hex",          hexd),
    "5":  ("URL",          urld),
    "6":  ("HTML",         htmld_full),
    "7":  ("Binary",       bind),
    "8":  ("Octal",        octal_d),
    "9":  ("ROT13",        rot13),
    "10": ("ROT47",        rot47),
    "11": ("Atbash",       atbash),
    "12": ("Unicode esc",  unicode_escape_d),
    "13": ("QP",           qpd),
    "14": ("URL (double)", urld_double),
}
