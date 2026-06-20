"""Caesar cipher: a monoalphabetic substitution that shifts each letter by a
fixed amount.

This is one of the oldest known ciphers. It is trivially breakable (only 25
non-trivial keys) and is implemented here purely to illustrate substitution.
Do not use it to protect real data.
"""

from __future__ import annotations

from typing import Iterator, Tuple

ALPHABET_SIZE = 26


def _shift_char(char: str, shift: int) -> str:
    """Shift a single character, preserving case and passing through anything
    that is not an ASCII letter."""
    if "a" <= char <= "z":
        base = ord("a")
    elif "A" <= char <= "Z":
        base = ord("A")
    else:
        return char
    return chr((ord(char) - base + shift) % ALPHABET_SIZE + base)


def encrypt(text: str, shift: int) -> str:
    """Encrypt ``text`` by shifting every letter forward by ``shift`` positions.

    Non-alphabetic characters (spaces, digits, punctuation) are left untouched.
    The shift is taken modulo 26, so any integer is accepted.
    """
    shift %= ALPHABET_SIZE
    return "".join(_shift_char(c, shift) for c in text)


def decrypt(text: str, shift: int) -> str:
    """Decrypt text that was encrypted with the same ``shift``."""
    return encrypt(text, -shift)


def brute_force(text: str) -> Iterator[Tuple[int, str]]:
    """Yield ``(shift, candidate)`` for all 25 non-trivial shifts.

    Because the key space is tiny, an attacker can simply try every key and
    read off the plaintext. This generator demonstrates that weakness.
    """
    for shift in range(1, ALPHABET_SIZE):
        yield shift, decrypt(text, shift)
