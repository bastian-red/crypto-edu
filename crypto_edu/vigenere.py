"""Vigenere cipher: a polyalphabetic substitution that uses a repeating keyword
to choose a different Caesar shift for each position.

It resisted casual cryptanalysis for centuries ("le chiffre indechiffrable")
but falls to the Kasiski examination and frequency analysis once the key length
is found. Educational only; not secure.
"""

from __future__ import annotations

ALPHABET_SIZE = 26


def _key_shifts(key: str) -> list[int]:
    """Convert an alphabetic key into a list of per-letter shift amounts."""
    if not key or not key.isalpha():
        raise ValueError("key must be a non-empty string of letters only")
    return [ord(c.lower()) - ord("a") for c in key]


def _transform(text: str, key: str, sign: int) -> str:
    shifts = _key_shifts(key)
    out: list[str] = []
    key_pos = 0
    for char in text:
        if "a" <= char <= "z":
            base = ord("a")
        elif "A" <= char <= "Z":
            base = ord("A")
        else:
            # Non-letters pass through and do not advance the key position,
            # so the keyword stays aligned with the letters of the message.
            out.append(char)
            continue
        shift = sign * shifts[key_pos % len(shifts)]
        out.append(chr((ord(char) - base + shift) % ALPHABET_SIZE + base))
        key_pos += 1
    return "".join(out)


def encrypt(text: str, key: str) -> str:
    """Encrypt ``text`` with the repeating keyword ``key``.

    Case is preserved and non-letters are passed through unchanged without
    consuming a key character.
    """
    return _transform(text, key, sign=1)


def decrypt(text: str, key: str) -> str:
    """Decrypt text encrypted with the same ``key``."""
    return _transform(text, key, sign=-1)
