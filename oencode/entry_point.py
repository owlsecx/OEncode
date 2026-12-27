from __future__ import annotations

import argparse
import json
import signal
import sys
from pathlib import Path
from typing import Any, Dict

from .auto_detect_engine import auto_detect
from .base_family import b32d, b32e, b64d, b64e, b64ud, b64ue
from .binary import bind, bine
from .color_engine import C, clr
from .hex_family import hexd, hexe
from .html_entities import htmld_full, htmle_dec
from .main_menu import main_menu
from .auto_detect_engine import b58d, b58e, gzip_b64d, gzip_b64e, punycode_d, punycode_e, recursive_unwrap
from .rot_ciphers import atbash, rot13, rot47
from .ui_primitives import SITE, TOOL, VERSION
from .unicode_codepoints import qpd, qpe
from .url_encoding import urld, urle_full

def _setup_signal() -> None:
    def _handler(sig, frame):
        print(clr(f"\n\n  [!] Interrupted — {SITE}  🦉\n", C.YELLOW))
        sys.exit(0)
    signal.signal(signal.SIGINT, _handler)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, _handler)


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="OEncode",
        description="OEncode — CTF Encode/Decode Chain Engine (owlsec.org). "
                    "Distinct from OConvertX GUI conversion suite.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  OEncode                              # interactive TUI
  OEncode --encode base64 -t 'hello'   # encode text
  OEncode --decode hex -t '6869'       # decode text
  OEncode --auto -t 'SGVsbG8='         # auto-detect + unwrap
  OEncode --file payload.txt --auto    # file input
        """,
    )
    p.add_argument("--version", action="version", version=f"OEncode {VERSION}")
    p.add_argument("-t", "--text", metavar="STR", help="Input text")
    p.add_argument("-f", "--file", metavar="PATH", help="Read input from file")
    p.add_argument("--encode", metavar="CODEC",
                   help="Encode with codec: base64,b64url,base32,base58,hex,url,html,"
                        "binary,rot13,rot47,atbash,gzipb64,qp,punycode")
    p.add_argument("--decode", metavar="CODEC",
                   help="Decode with codec (same names as --encode)")
    p.add_argument("--auto", action="store_true",
                   help="Auto-detect encoding and recursively unwrap")
    p.add_argument("--batch", metavar="PATH",
                   help="Auto-detect & decode every line of a file into a table")
    p.add_argument("--json", action="store_true", help="JSON output for scripting")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors")
    return p


_CLI_ENC = {
    "base64": b64e, "b64": b64e, "b64url": b64ue, "base32": b32e,
    "base58": b58e, "b58": b58e, "hex": hexe, "url": urle_full,
    "html": htmle_dec, "binary": bine, "rot13": rot13, "rot47": rot47,
    "atbash": atbash, "gzipb64": gzip_b64e, "qp": qpe, "punycode": punycode_e,
}


_CLI_DEC = {
    "base64": b64d, "b64": b64d, "b64url": b64ud, "base32": b32d,
    "base58": b58d, "b58": b58d, "hex": hexd, "url": urld,
    "html": htmld_full, "binary": bind, "rot13": rot13, "rot47": rot47,
    "atbash": atbash, "gzipb64": gzip_b64d, "qp": qpd, "punycode": punycode_d,
}


def _cli_batch(path: str, as_json: bool) -> int:
    try:
        lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception as exc:
        print(clr(f"[\u2718] Cannot read file: {exc}", C.RED), file=sys.stderr)
        return 2
    rows = []
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        hits = auto_detect(s)
        if hits:
            h = hits[0]
            rows.append((s, h["decoder"], h["confidence"], h["result"]))
        else:
            rows.append((s, "-", 0.0, ""))
    if as_json:
        print(json.dumps({"tool": TOOL, "version": VERSION, "file": path,
                          "results": [{"input": a, "decoder": b, "confidence": c, "result": d}
                                      for a, b, c, d in rows]}, ensure_ascii=False, indent=2))
        return 0
    print(clr(f"  OEncode {VERSION} — batch auto-decode: {path}  ({len(rows)} lines)", C.CYAN + C.BOLD))
    print(f"  {'INPUT':<24} {'DECODER':<12} {'CONF':>5}  RESULT")
    for a, b, c, d in rows:
        ina = a if len(a) <= 24 else a[:23] + "\u2026"
        res = d if len(d) <= 40 else d[:39] + "\u2026"
        print(f"  {ina:<24} {b:<12} {c:>5.2f}  {res}")
    return 0


def main() -> None:
    _setup_signal()
    parser = build_arg_parser()
    args = parser.parse_args()

    if args.no_color:
        for attr in ("RED","GREEN","YELLOW","CYAN","WHITE","BOLD","RESET",
                     "MAGENTA","BLUE","DIM","ORANGE","ITALIC"):
            setattr(C, attr, "")

    if args.batch:
        sys.exit(_cli_batch(args.batch, args.json))

    text = args.text or ""
    if args.file:
        try:
            text = Path(args.file).read_text(encoding="utf-8", errors="replace").rstrip("\n")
        except Exception as exc:
            print(clr(f"[✘] Cannot read file: {exc}", C.RED), file=sys.stderr)
            sys.exit(2)

    if args.encode or args.decode or args.auto:
        if not text:
            print(clr("[✘] Provide -t/--text or --file", C.RED), file=sys.stderr)
            sys.exit(2)
        out: Dict[str, Any] = {"input": text, "tool": TOOL, "version": VERSION}
        if args.encode:
            fn = _CLI_ENC.get(args.encode.lower())
            if not fn:
                print(clr(f"[✘] Unknown codec: {args.encode}", C.RED), file=sys.stderr)
                sys.exit(2)
            result = fn(text)
            out["mode"] = "encode"; out["codec"] = args.encode; out["result"] = result
        elif args.decode:
            fn = _CLI_DEC.get(args.decode.lower())
            if not fn:
                print(clr(f"[✘] Unknown codec: {args.decode}", C.RED), file=sys.stderr)
                sys.exit(2)
            result = fn(text)
            out["mode"] = "decode"; out["codec"] = args.decode; out["result"] = result
        else:
            hits = auto_detect(text)
            layers = recursive_unwrap(text)
            out["mode"] = "auto"
            out["hits"] = hits[:10]
            out["unwrap"] = layers
            out["result"] = layers[-1]["result"] if layers else (hits[0]["result"] if hits else "")
            result = out["result"]
        if args.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
        else:
            print(result)
        return

    try:
        main_menu()
    except KeyboardInterrupt:
        print(clr(f"\n\n  [✔] Terminated — {SITE}  🦉\n", C.YELLOW))
    except SystemExit:
        pass
    except EOFError:
        print(clr(f"\n\n  [✔] Goodbye! — {SITE}\n", C.GREEN))
    except Exception as exc:
        print(clr(f"\n  [✘] Fatal error: {exc}", C.RED))
        raise
