from __future__ import annotations

import base64
import json
from typing import Any, Dict

def jwt_decode(token: str) -> Dict[str, Any]:
    """Decode JWT without verification (inspection only)."""
    parts = token.strip().split(".")
    if len(parts) != 3:
        return {"error": "Not a valid JWT (need 3 dot-separated parts)"}
    result: Dict[str, Any] = {}
    for label, part in [("header", parts[0]), ("payload", parts[1])]:
        try:
            padded = part + "=" * (-len(part) % 4)
            decoded = base64.urlsafe_b64decode(padded).decode("utf-8", errors="replace")
            result[label] = json.loads(decoded)
        except Exception as e:
            result[label] = f"[decode error: {e}]"
    result["signature_b64"] = parts[2]
    result["note"] = "Signature NOT verified — inspection only"
    return result


def jwt_build(header: Dict, payload: Dict) -> str:
    """Build a JWT token (unsigned HS256 structure for display)."""
    def _enc(d: Dict) -> str:
        return base64.urlsafe_b64encode(
            json.dumps(d, separators=(",", ":")).encode()
        ).rstrip(b"=").decode()
    h = _enc(header)
    p = _enc(payload)
    return f"{h}.{p}.<signature_here>"
