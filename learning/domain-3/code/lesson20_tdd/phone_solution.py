"""Lesson 20: one correct version of normalise, for comparison after you've tried."""
import re


def normalise(raw: str | None) -> str | None:
    if not raw:                         # None or "" -> null; don't guess
        return None
    digits = re.sub(r"\D", "", raw)     # keep digits only
    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]             # drop the country code
    digits = digits.lstrip("0")         # drop a trunk zero
    if len(digits) != 10:
        return None
    return f"+91 {digits[:5]} {digits[5:]}"
