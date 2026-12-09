"""crypto_edu: educational implementations of classic and modern cryptography.

Classical ciphers (Caesar, Vigenere) and textbook RSA are implemented from
scratch to show how they work. AES uses the reviewed ``cryptography`` library,
and hashing wraps the standard library. None of the from-scratch code is meant
to protect real data; see each module's docstring and the notes/ folder.
"""

from __future__ import annotations

from . import aes, caesar, hashing, numtheory, rsa, vigenere

__version__ = "0.1.0"

__all__ = [
    "aes",
    "caesar",
    "hashing",
    "numtheory",
    "rsa",
    "vigenere",
    "__version__",
]
