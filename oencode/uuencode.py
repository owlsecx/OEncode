from __future__ import annotations

def uue(t: str) -> str:
    try:
        import uu, io
        in_buf  = io.BytesIO(t.encode())
        out_buf = io.BytesIO()
        uu.encode(in_buf, out_buf, name="data", mode=0o644)
        return out_buf.getvalue().decode("ascii", errors="replace")
    except Exception:
        # Manual UUencode
        data = t.encode()
        lines = ["begin 644 data"]
        for i in range(0, len(data), 45):
            chunk = data[i:i+45]
            line  = chr(len(chunk) + 32)
            for j in range(0, len(chunk), 3):
                tri = chunk[j:j+3]
                if len(tri) < 3:
                    tri = tri + b'\x00' * (3 - len(tri))
                b = [(tri[0] >> 2),
                     ((tri[0] & 3) << 4) | (tri[1] >> 4),
                     ((tri[1] & 0xf) << 2) | (tri[2] >> 6),
                     tri[2] & 0x3f]
                line += "".join(chr(x + 32) for x in b)
            lines.append(line)
        lines.append("`\nend")
        return "\n".join(lines)
