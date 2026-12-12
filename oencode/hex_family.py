from __future__ import annotations

def hexe(t: str) -> str:
    return t.encode().hex()


def hexd(t: str) -> str:
    try:
        c = t.replace(" ", "").replace("0x", "").replace("\\x", "").replace("\n", "")
        return bytes.fromhex(c).decode("utf-8", errors="replace")
    except Exception as e:
        return f"[X] {e}"


def hex_escape(t: str) -> str:
    return "".join(f"\\x{b:02x}" for b in t.encode())


def hex_0x(t: str) -> str:
    return "0x" + t.encode().hex()


def hex_spaced(t: str) -> str:
    return " ".join(f"{b:02x}" for b in t.encode())


def hex_c_array(t: str) -> str:
    b = t.encode()
    inner = ", ".join(f"0x{x:02x}" for x in b)
    return f"unsigned char data[] = {{ {inner} }}; // len={len(b)}"


def xxd_dump(t: str) -> str:
    d = t.encode()
    lines = []
    for i in range(0, len(d), 16):
        ch = d[i:i+16]
        hp = " ".join(f"{b:02x}" for b in ch)
        ap = "".join(chr(b) if 32 <= b < 127 else "." for b in ch)
        lines.append(f"{i:08x}  {hp:<48}  |{ap}|")
    return "\n".join(lines)
