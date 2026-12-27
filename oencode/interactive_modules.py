from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List

from .auto_detect_engine import auto_detect
from .base_family import a85d, a85e, b16d, b16e, b32d, b32e, b64d, b64e, b64ud, b64ue, b85d, b85e
from .binary import bind, bine, octal_d, octal_e
from .chain_engine import _CHAIN_DEC, _CHAIN_ENC
from .color_engine import C, clr, tw
from .export import export
from .hex_family import hex_0x, hex_c_array, hex_escape, hex_spaced, hexd, hexe, xxd_dump
from .html_entities import htmld_full, htmle_all_dec, htmle_dec, htmle_hex, htmle_named
from .jwt import jwt_build, jwt_decode
from .morse_code import MORSE, morsed, morsee
from .auto_detect_engine import b58d, b58e, gzip_b64d, gzip_b64e, hash_all, punycode_d, punycode_e, recursive_unwrap
from .rot_ciphers import atbash, caesar_d, caesar_e, rot13, rot18, rot47, rot5, rotn
from .ui_primitives import ask_mode, err, gi, nfo, ph, row, sec, sr, warn
from .unicode_codepoints import fullwidth_d, fullwidth_e, qpd, qpe, unicode_e, unicode_escape_d, unicode_escape_e, unicode_names
from .url_encoding import urld, urld_double, urld_plus, urle, urle_double, urle_full, urle_plus
from .uuencode import uue
from .vigenere import vigenere_d, vigenere_e
from .xor import xor_brute, xor_hex_out, xor_key, xor_single

def mod_b64() -> None:
    ph("Base64 — Standard / URL-safe / Base32 / Base85 / Ascii85 / Base16")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        sec("Encoded")
        d = {
            "base64":     b64e(text),
            "base64_url": b64ue(text),
            "base32":     b32e(text),
            "base85":     b85e(text),
            "ascii85":    a85e(text),
            "base16":     b16e(text),
        }
        for k, v in d.items():
            print(f"  {clr(k+':', C.CYAN):<28} {clr(v, C.GREEN)}")
        res.update(d)

    if mode in ("D", "B"):
        sec("Decoded")
        d = {
            "base64":     b64d(text),
            "base64_url": b64ud(text),
            "base32":     b32d(text),
            "base85":     b85d(text),
            "ascii85":    a85d(text),
            "base16":     b16d(text),
        }
        for k, v in d.items():
            vc = C.RED if "[X]" in str(v) else C.YELLOW
            print(f"  {clr(k+':', C.CYAN):<28} {clr(str(v), vc)}")
        res.update({k+"_dec": v for k, v in d.items()})

    export(res, "oencode_b64")


def mod_hex() -> None:
    ph("Hex — Plain / 0x / \\x Escape / Spaced / C-Array / xxd")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        sec("Encoded")
        d = {
            "plain":     hexe(text),
            "0x_prefix": hex_0x(text),
            "\\x_escape":hex_escape(text),
            "spaced":    hex_spaced(text),
            "c_array":   hex_c_array(text),
        }
        for k, v in d.items():
            print(f"  {clr(k+':', C.CYAN):<22} {clr(v, C.GREEN)}")
        sec("xxd dump")
        print(clr(xxd_dump(text), C.DIM))
        res.update(d)

    if mode in ("D", "B"):
        sec("Decoded")
        dec = hexd(text)
        vc  = C.RED if "[X]" in dec else C.YELLOW
        print(f"  {clr('decoded:', C.CYAN):<22} {clr(dec, vc)}")
        res["decoded"] = dec

    export(res, "oencode_hex")


def mod_url() -> None:
    ph("URL Encoding — Standard / Full / Double / Plus")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        sec("Encoded")
        d = {
            "standard": urle(text),
            "full":     urle_full(text),
            "double":   urle_double(text),
            "plus":     urle_plus(text),
        }
        for k, v in d.items():
            print(f"  {clr(k+':', C.CYAN):<16} {clr(v, C.GREEN)}")
        res.update(d)

    if mode in ("D", "B"):
        sec("Decoded")
        d = {
            "single": urld(text),
            "double": urld_double(text),
            "plus":   urld_plus(text),
        }
        for k, v in d.items():
            vc = C.RED if "[X]" in str(v) else C.YELLOW
            print(f"  {clr(k+':', C.CYAN):<16} {clr(str(v), vc)}")
        res.update({k+"_dec": v for k, v in d.items()})

    export(res, "oencode_url")


def mod_html() -> None:
    ph("HTML Entities — Named / Decimal / Hex / Full ASCII")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        sec("Encoded")
        d = {
            "named":    htmle_named(text),
            "decimal":  htmle_dec(text),
            "hex":      htmle_hex(text),
            "all_dec":  htmle_all_dec(text),
        }
        for k, v in d.items():
            print(f"  {clr(k+':', C.CYAN):<16} {clr(v, C.GREEN)}")
        res.update(d)

    if mode in ("D", "B"):
        sec("Decoded")
        dec = htmld_full(text)
        print(f"  {clr('decoded:', C.CYAN):<16} {clr(dec, C.YELLOW)}")
        res["decoded"] = dec

    export(res, "oencode_html")


def mod_bin() -> None:
    ph("Binary & Octal — Text ↔ Bits / Octal")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        enc_bin = bine(text)
        enc_oct = octal_e(text)
        sr("Binary", enc_bin);   res["binary"] = enc_bin
        sr("Octal",  enc_oct, C.CYAN); res["octal"]  = enc_oct

    if mode in ("D", "B"):
        dec_bin = bind(text)
        dec_oct = octal_d(text)
        vc_b = C.RED if "[X]" in dec_bin else C.YELLOW
        vc_o = C.RED if "[X]" in dec_oct else C.YELLOW
        sr("Binary decoded", dec_bin, vc_b); res["bin_decoded"] = dec_bin
        sr("Octal decoded",  dec_oct, vc_o); res["oct_decoded"] = dec_oct

    export(res, "oencode_bin")


def mod_rot() -> None:
    ph("ROT Cipher — ROT5 / ROT13 / ROT18 / ROT47 / Custom / Brute")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    print()
    opts = [("1","ROT13"),("2","ROT47"),("3","ROT5 (digits)"),
            ("4","ROT18 (alpha+digits)"),("5","ROT-N custom"),("6","Brute all")]
    for k, n in opts:
        print(f"  {clr(f'[{k}]', C.GREEN)} {clr(n, C.WHITE)}")
    c = input(clr("\n  [»] Select: ", C.YELLOW)).strip()

    if c == "1":
        r = rot13(text); sr("ROT13", r); res["rot13"] = r
    elif c == "2":
        r = rot47(text); sr("ROT47", r); res["rot47"] = r
    elif c == "3":
        r = rot5(text); sr("ROT5", r); res["rot5"] = r
    elif c == "4":
        r = rot18(text); sr("ROT18", r); res["rot18"] = r
    elif c == "5":
        try:
            n = int(input(clr("  [»] Shift: ", C.CYAN)).strip())
            enc = rotn(text, n)
            dec = rotn(text, -n)
            sr(f"ROT{n} (encode)", enc)
            sr(f"ROT{n} (decode)", dec, C.YELLOW)
            res[f"rot{n}_enc"] = enc
            res[f"rot{n}_dec"] = dec
        except ValueError:
            err("Invalid shift value")
    elif c == "6":
        sec("Brute ROT 1-25")
        brute = {}
        for s in range(1, 26):
            r = rotn(text, -s)
            print(f"  {clr(f'ROT{s:02d}:', C.CYAN):<14} {clr(r, C.WHITE)}")
            brute[f"rot{s}"] = r
        res["brute"] = brute

    export(res, "oencode_rot")


def mod_morse() -> None:
    ph("Morse Code — Text ↔ Morse")
    text = gi("[»] Input (use space between letters, / between words): ")
    res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        enc = morsee(text)
        sr("Morse encoded", enc)
        res["morse"] = enc

    if mode in ("D", "B"):
        dec = morsed(text)
        sr("Morse decoded", dec, C.YELLOW)
        res["decoded"] = dec

    if input(clr("\n  [?] Show reference table? [Y/N]: ", C.YELLOW)).strip().upper() == "Y":
        sec("Morse Reference Table")
        lets = [(k, v) for k, v in MORSE.items() if k.isalpha()]
        for i in range(0, len(lets), 4):
            print("  " + "".join(
                f"{clr(k, C.CYAN)}: {clr(v, C.WHITE):<12} "
                for k, v in lets[i:i+4]
            ))

    export(res, "oencode_morse")


def mod_caesar() -> None:
    ph("Caesar Cipher — Encode / Decode / Brute")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    print()
    for x, c, n in [("[E]", C.GREEN, "Encode"), ("[D]", C.YELLOW, "Decode"), ("[B]", C.CYAN, "Brute all")]:
        print(f"  {clr(x, c)} {clr(n, C.WHITE)}")
    mode = input(clr("\n  [»] Mode: ", C.YELLOW)).strip().upper()

    if mode in ("E", "D"):
        try:
            s = int(input(clr("  [»] Shift (1-25): ", C.CYAN)).strip())
            if mode == "E":
                r = caesar_e(text, s)
                sr(f"Caesar encode (shift {s})", r)
            else:
                r = caesar_d(text, s)
                sr(f"Caesar decode (shift {s})", r, C.YELLOW)
            res["result"] = r
        except ValueError:
            err("Invalid shift value")
    elif mode == "B":
        sec("Brute force (shift 1-25)")
        brute = {}
        for s in range(1, 26):
            r = caesar_d(text, s)
            print(f"  {clr(f'Shift {s:02d}:', C.CYAN):<16} {clr(r, C.WHITE)}")
            brute[f"s{s}"] = r
        res["brute"] = brute

    export(res, "oencode_caesar")


def mod_atbash() -> None:
    ph("Atbash Cipher — Symmetric reverse-alphabet substitution")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    r = atbash(text)
    sr("Atbash (encode = decode)", r)
    res["result"] = r
    export(res, "oencode_atbash")


def mod_vigenere() -> None:
    ph("Vigenère Cipher — Polyalphabetic substitution")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    key = gi("[»] Key (alphabetic): ")
    if not key:
        err("Key required"); return

    mode = ask_mode()
    if mode in ("E", "B"):
        enc = vigenere_e(text, key)
        sr("Encoded", enc)
        res["encoded"] = enc
    if mode in ("D", "B"):
        dec = vigenere_d(text, key)
        sr("Decoded", dec, C.YELLOW)
        res["decoded"] = dec

    res["key"] = key
    export(res, "oencode_vigenere")


def mod_xor() -> None:
    ph("XOR — Single byte / Key string / Brute")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    print()
    for k, n in [("1","XOR single byte (key 0-255)"),("2","XOR string key"),("3","Brute force (1-255)"),("4","Hex output")]:
        print(f"  {clr(f'[{k}]', C.GREEN)} {clr(n, C.WHITE)}")
    c = input(clr("\n  [»] Select: ", C.YELLOW)).strip()

    if c == "1":
        try:
            k = int(input(clr("  [»] Key (0-255): ", C.CYAN)).strip())
            r = xor_single(text, k & 0xFF)
            sr(f"XOR 0x{k:02X}", r)
            res["xor_result"] = r
            res["xor_key"]    = k
        except ValueError:
            err("Invalid key")
    elif c == "2":
        k = gi("[»] Key string: ")
        if k:
            r = xor_key(text, k)
            sr(f"XOR key '{k}'", r)
            res["xor_result"] = r
            res["xor_key"]    = k
    elif c == "3":
        sec("Brute XOR (printable results only)")
        hits = xor_brute(text)
        if hits:
            for k, r in list(hits.items())[:20]:
                print(f"  {clr(f'Key 0x{k:02X}({k}):',C.CYAN):<22} {clr(r[:60], C.GREEN)}")
            res["brute"] = {f"key_{k}": v for k, v in hits.items()}
        else:
            warn("No printable results found")
    elif c == "4":
        try:
            k = int(input(clr("  [»] Key (0-255): ", C.CYAN)).strip())
            r = xor_hex_out(text, k & 0xFF)
            sr(f"XOR 0x{k:02X} hex output", r)
            res["xor_hex"] = r
        except ValueError:
            err("Invalid key")

    export(res, "oencode_xor")


def mod_unicode() -> None:
    ph("Unicode — Codepoints / Escape / Fullwidth / Names")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()

    if mode in ("E", "B"):
        sec("Unicode representations")
        d = {
            "codepoints":    unicode_e(text),
            "\\u escape":    unicode_escape_e(text),
            "fullwidth":     fullwidth_e(text),
        }
        for k, v in d.items():
            print(f"  {clr(k+':', C.CYAN):<20} {clr(v, C.GREEN)}")
        res.update(d)
        sec("Character names")
        print(clr(unicode_names(text), C.DIM))

    if mode in ("D", "B"):
        sec("Decoded")
        d = {
            "\\u escape": unicode_escape_d(text),
            "fullwidth":  fullwidth_d(text),
        }
        for k, v in d.items():
            vc = C.RED if "[X]" in str(v) else C.YELLOW
            print(f"  {clr(k+':', C.CYAN):<20} {clr(str(v), vc)}")
        res.update({k+"_dec": v for k, v in d.items()})

    export(res, "oencode_unicode")


def mod_qp() -> None:
    ph("Quoted-Printable — Email-safe encoding")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    mode = ask_mode()
    if mode in ("E", "B"):
        enc = qpe(text)
        sr("QP encoded", enc)
        res["encoded"] = enc
    if mode in ("D", "B"):
        dec = qpd(text)
        vc  = C.RED if "[X]" in dec else C.YELLOW
        sr("QP decoded", dec, vc)
        res["decoded"] = dec
    export(res, "oencode_qp")


def mod_jwt() -> None:
    ph("JWT — Decode / Inspect (no verification)")
    print()
    print(f"  {clr('[1]', C.GREEN)} {clr('Decode / Inspect a JWT token', C.WHITE)}")
    print(f"  {clr('[2]', C.CYAN)}  {clr('Build a JWT structure (unsigned)', C.WHITE)}")
    c = input(clr("\n  [»] Select: ", C.YELLOW)).strip()

    if c == "1":
        token = gi("[»] JWT token: ")
        if not token:
            return
        result = jwt_decode(token)
        sec("JWT Header")
        h = result.get("header", {})
        if isinstance(h, dict):
            for k, v in h.items():
                row(k, v)
        sec("JWT Payload")
        p = result.get("payload", {})
        if isinstance(p, dict):
            for k, v in p.items():
                if k in ("iat", "exp", "nbf"):
                    try:
                        from datetime import timezone
                        dt = datetime.fromtimestamp(int(v), tz=timezone.utc)
                        row(k, f"{v}  ({dt.strftime('%Y-%m-%d %H:%M:%S UTC')})", vc=C.CYAN)
                    except Exception:
                        row(k, v)
                else:
                    row(k, str(v)[:80])
        sec("Signature")
        nfo(f"Base64: {result.get('signature_b64', '—')[:60]}")
        warn(result.get("note", ""))
        export(result, "oencode_jwt")

    elif c == "2":
        nfo("Building unsigned JWT skeleton")
        alg = gi("[»] Algorithm [HS256]: ") or "HS256"
        sub = gi("[»] sub (subject): ")
        iss = gi("[»] iss (issuer): ")
        header  = {"alg": alg, "typ": "JWT"}
        payload = {
            "sub": sub,
            "iss": iss,
            "iat": int(datetime.now().timestamp()),
        }
        token = jwt_build(header, payload)
        sr("JWT structure", token)
        export({"header": header, "payload": payload, "token": token}, "oencode_jwt_build")


def mod_hash() -> None:
    ph("Hash Fingerprints — MD5 / SHA1 / SHA256 / SHA512 / CRC32")
    text = gi(); res: Dict[str, Any] = {"input": text}
    if not text:
        return
    hashes = hash_all(text)
    sec("Hash Fingerprints")
    for algo, digest in hashes.items():
        row(algo, digest, vc=C.DIM)
    res.update(hashes)
    export(res, "oencode_hash")


def mod_misc() -> None:
    ph("Miscellaneous — Atbash / Punycode / UUencode / QP / Base58 / Gzip+B64")
    print()
    opts = [
        ("1", "Atbash"),
        ("2", "Punycode"),
        ("3", "UUencode"),
        ("4", "Quoted-Printable"),
        ("5", "Unicode"),
        ("6", "Base58 (Bitcoin alphabet)"),
        ("7", "Gzip + Base64 (compound)"),
    ]
    for k, n in opts:
        print(f"  {clr(f'[{k}]', C.GREEN)} {clr(n, C.WHITE)}")
    c = input(clr("\n  [»] Select: ", C.YELLOW)).strip()
    if   c == "1": mod_atbash()
    elif c == "2":
        ph("Punycode — IDN domain encoding")
        text = gi(); res: Dict[str, Any] = {"input": text}
        if text:
            mode = ask_mode()
            if mode in ("E","B"): sr("Punycode enc", punycode_e(text)); res["encoded"] = punycode_e(text)
            if mode in ("D","B"): sr("Punycode dec", punycode_d(text), C.YELLOW); res["decoded"] = punycode_d(text)
            export(res, "oencode_punycode")
    elif c == "3":
        ph("UUencode")
        text = gi()
        if text:
            enc = uue(text)
            sr("UUencoded", enc)
            export({"input": text, "encoded": enc}, "oencode_uu")
    elif c == "4": mod_qp()
    elif c == "5": mod_unicode()
    elif c == "6":
        ph("Base58 — Bitcoin alphabet")
        text = gi(); res: Dict[str, Any] = {"input": text}
        if text:
            mode = ask_mode()
            if mode in ("E","B"):
                enc = b58e(text); sr("Base58 enc", enc); res["encoded"] = enc
            if mode in ("D","B"):
                dec = b58d(text); sr("Base58 dec", dec, C.YELLOW); res["decoded"] = dec
            export(res, "oencode_b58")
    elif c == "7":
        ph("Gzip + Base64 compound")
        text = gi(); res: Dict[str, Any] = {"input": text}
        if text:
            mode = ask_mode()
            if mode in ("E","B"):
                enc = gzip_b64e(text); sr("Gzip+B64 enc", enc); res["encoded"] = enc
            if mode in ("D","B"):
                dec = gzip_b64d(text); sr("Gzip+B64 dec", dec, C.YELLOW); res["decoded"] = dec
            export(res, "oencode_gzipb64")


def mod_auto() -> None:
    ph("Auto Detect — Try All Known Decodings")
    text = gi("[»] Encoded / unknown input: ")
    if not text:
        return
    res: Dict[str, Any] = {"input": text}

    nfo("Trying all decoders…")
    hits = auto_detect(text)

    if not hits:
        warn("No successful decodings found."); return

    print()
    print(clr("─" * min(tw(), 70), C.CYAN))
    print(f"  {clr('DECODER', C.DIM):<22} {clr('CONF', C.DIM):<8} {clr('RESULT', C.DIM)}")
    print(clr("─" * min(tw(), 70), C.DIM))

    for h in hits:
        conf = h["confidence"]
        cc   = C.GREEN if conf > 0.4 else C.DIM
        mark = clr(" ← likely!", C.GREEN + C.BOLD) if conf > 0.4 else ""
        r_preview = h["result"][:55]
        print(f"  {clr(h['decoder'], C.CYAN):<22} {clr(f'{conf:.3f}', cc):<14} {clr(r_preview, cc)}{mark}")
        res[h["decoder"]] = h["result"]

    print(clr("─" * min(tw(), 70), C.CYAN))

    # NEW v1.1 — recursive multi-layer unwrap
    if hits and hits[0]["confidence"] >= 0.25:
        nfo("Recursive unwrap (best-path layers)…")
        layers = recursive_unwrap(text)
        if layers:
            print()
            print(clr("  RECURSIVE UNWRAP PATH", C.YELLOW + C.BOLD))
            for L in layers:
                depth_s = "L" + str(L["depth"])
                print("  " + clr(depth_s, C.CYAN) + " "
                      + clr(L["decoder"], C.WHITE) + " "
                      + ("(%.3f) → " % L["confidence"])
                      + clr(str(L["result"])[:50], C.GREEN))
            res["unwrap_layers"] = layers
            res["unwrap_final"] = layers[-1]["result"]
            sr("Final plaintext", layers[-1]["result"], C.GREEN)

    export(res, "oencode_auto")


def mod_chain() -> None:
    ph("Chain Engine — Stack Multiple Encodings / Decodings")
    text = gi(); res: Dict[str, Any] = {}
    if not text:
        return

    print()
    print(f"  {clr('[E]', C.GREEN)} {clr('Encode chain', C.WHITE)}   "
          f"{clr('[D]', C.YELLOW)} {clr('Decode chain', C.WHITE)}")
    direction = input(clr("\n  [»] Direction [E/D]: ", C.YELLOW)).strip().upper()

    pool = _CHAIN_DEC if direction == "D" else _CHAIN_ENC

    print()
    for k, (n, _) in sorted(pool.items(), key=lambda x: int(x[0])):
        print(f"  {clr(f'[{k}]', C.GREEN)} {clr(n, C.WHITE)}")

    chain_str = input(clr("\n  [»] Chain order (e.g. 1,3,6): ", C.YELLOW)).strip()
    steps = [(pool[x.strip()]) for x in chain_str.split(",")
             if x.strip() in pool]

    if not steps:
        err("No valid steps selected."); return

    print()
    print(clr("─" * min(tw(), 70), C.CYAN))

    cur  = text
    log: List[Dict] = [{"step": 0, "op": "Input", "result": text}]
    print(f"  {clr('Input:', C.DIM):<26} {clr(str(cur)[:60], C.WHITE)}")

    for i, (name, fn) in enumerate(steps, 1):
        try:
            cur = fn(cur)
            log.append({"step": i, "op": name, "result": str(cur)})
            print(f"  {clr(f'Step {i} ({name}):', C.CYAN):<32} {clr(str(cur)[:55], C.GREEN)}")
        except Exception as e:
            err(f"Step {i} ({name}) failed: {e}")
            break

    print(clr("─" * min(tw(), 70), C.CYAN))
    print()
    print(f"  {clr('Final Output:', C.YELLOW + C.BOLD)}")
    print(f"  {clr(str(cur), C.GREEN + C.BOLD)}")

    res = {"input": text, "direction": direction, "chain": chain_str,
           "steps": log, "output": str(cur)}
    export(res, "oencode_chain")
