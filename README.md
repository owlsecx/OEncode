<h1 align="center">🦉 OEncode</h1>

<p align="center"><b>CTF Encode / Decode Chain Engine</b><br/>
Base64 · Base32 · Base58 · hex · URL · HTML · ROT · gzip · auto-detect and recursive unwrap</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OCipher-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OCipher"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/Deps-stdlib%20only-0a0a0a?style=flat-square&labelColor=b30000" alt="Deps stdlib only"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 2.0.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OEncode/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use OEncode only on data you own or are authorised to handle. Unauthorised use is illegal.

---

## 📌 Overview

> 🔓 **OEncode is fully open source.** The complete source code is published in this
> repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OEncode is a command-line encode/decode **chain engine** for CTFs and forensics.
Feed it a blob and it will try to work out what it is, peel it layer by layer, and
hand you back the plaintext — or go the other way and build a multi-layer payload
from a stack of codecs. It covers the usual CTF zoo: Base58/64/32/85, hex, URL,
HTML entities, ROT family, Morse, Vigenère, Atbash, JWT, quoted-printable,
Punycode, and gzip+Base64, plus XOR and Caesar brute-forcing.

It is **standard-library only** — no `pip install` — and is deliberately a CLI
engine, distinct from the OConvertX GUI conversion suite.

---

## 💭 Why I built this

During CTFs I was forever pasting blobs into a dozen different web tools — one for
Base64, another for ROT, a third for Punycode — and then doing it all again on the
output because the thing was wrapped three layers deep. I wanted one command that
would just guess and keep peeling: `--auto` is exactly that, and the recursive
unwrap is the part I use most. I made it CLI-first and stdlib-only on purpose, so it
drops onto a jump box or a CTF VM with nothing to install and plugs straight into a
pipeline with `--json`. It's intentionally separate from OConvertX, my GUI
conversion suite — OEncode is the thing I reach for when my hands are already on the
keyboard and I just need the answer.

---

## ✨ Features

- **Auto-detect** — ranks likely encodings by printable ratio, entropy, and
  alphabet hints, returning scored candidates.
- **Recursive unwrap** — repeatedly applies the best-guess decode until the output
  stops looking encoded (depth-limited).
- **Wide codec library** — Base64 / Base64-URL / Base32 / Base58 / Base85 / Ascii85,
  hex, URL (single/double/plus), HTML entities, binary, octal, ROT13 / ROT47 / ROT18,
  Atbash, Morse, Vigenère, Quoted-Printable, Unicode escape, fullwidth, Punycode,
  JWT, uuencode, and gzip+Base64.
- **Brute force** — XOR and Caesar brute modes for quick key recovery.
- **Scriptable** — one-shot `--encode` / `--decode` / `--auto` with `--json` output
- **Batch auto-decode** — `--batch FILE` detects and decodes every line of a file into
  one table (decoder, confidence and result per line; `--json` for machine output)
  and `--file` input for pipelines.
- **Interactive TUI** — a menu-driven mode when run with no arguments.

---

## ⚙️ Requirements

- **Linux**
- Prebuilt binary: no Python needed
- From source: Python 3.8+ (standard library only)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OEncode` from the
[v2.0.0 release](https://github.com/owlsecx/OEncode/releases/tag/v2.0.0):

```bash
chmod +x OEncode
./OEncode --help
```

**From source:**

```bash
git clone https://github.com/owlsecx/OEncode.git
cd OEncode
python3 -m oencode --help        # run in place
pip install .                  # or install the `OEncode` command
```

---

## 🚀 Usage

```bash
OEncode                              # interactive menu

# Encode / decode a single value
OEncode --encode base64 -t 'hello'
OEncode --decode hex -t '6869'

# Auto-detect and recursively unwrap
OEncode --auto -t 'SGVsbG8='

# Read input from a file, emit JSON for scripting
OEncode --file payload.txt --auto --json
OEncode --version            # print version and exit
```

`--help` lists every option.

---

## 🗂️ Project layout

A Python package (`oencode/`):

```
LICENSE
README.md
pyproject.toml
.gitignore
OEncode.desktop
oencode/
oencode/__init__.py
oencode/__main__.py
oencode/auto_detect_engine.py
oencode/base_family.py
oencode/binary.py
oencode/chain_engine.py
oencode/color_engine.py
oencode/entry_point.py
oencode/export.py
oencode/help.py
oencode/hex_family.py
oencode/html_entities.py
oencode/interactive_modules.py
oencode/jwt.py
oencode/main_menu.py
oencode/morse_code.py
oencode/rot_ciphers.py
oencode/ui_primitives.py
oencode/unicode_codepoints.py
oencode/url_encoding.py
oencode/uuencode.py
oencode/vigenere.py
oencode/xor.py
```

---

## 🔍 Transparency

OEncode is fully open source: the complete code is in this repository, so you can read
exactly what it does. **No telemetry, no analytics, no licence check-in.** It uses only the Python standard library.
Verify it yourself — read the source.

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OEncode/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
