from __future__ import annotations

import urllib.parse

def urle(t: str) -> str:
    return urllib.parse.quote(t)


def urld(t: str) -> str:
    try:
        return urllib.parse.unquote(t)
    except Exception as e:
        return f"[X] {e}"


def urle_full(t: str) -> str:
    return urllib.parse.quote(t, safe="")


def urle_double(t: str) -> str:
    return urllib.parse.quote(urllib.parse.quote(t, safe=""), safe="")


def urld_double(t: str) -> str:
    try:
        return urllib.parse.unquote(urllib.parse.unquote(t))
    except Exception as e:
        return f"[X] {e}"


def urle_plus(t: str) -> str:
    return urllib.parse.quote_plus(t)


def urld_plus(t: str) -> str:
    try:
        return urllib.parse.unquote_plus(t)
    except Exception as e:
        return f"[X] {e}"
