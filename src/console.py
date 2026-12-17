"""Portable console output helpers for Korean status text."""
import sys


def ensure_console_encoding(stream=None):
    """Switch to UTF-8 only when the active stream cannot encode Korean."""
    stream = sys.stdout if stream is None else stream
    encoding = getattr(stream, "encoding", None)
    if not encoding:
        return
    try:
        "데이터".encode(encoding)
    except (LookupError, UnicodeEncodeError):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8")
