"""Modern symmetric encryption: AES-256-GCM via the ``cryptography`` library.

Unlike the classical ciphers in this project, AES is not reimplemented from
scratch. Real block ciphers should always come from a reviewed library, so the
educational point here is the *construction* around AES: deriving a key from a
password with PBKDF2, using a fresh random nonce per message, and relying on
GCM's authentication tag to detect tampering.

The output layout is ``salt (16) || nonce (12) || ciphertext+tag`` and is
returned base64-encoded for easy transport.
"""

from __future__ import annotations

import base64
import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT_SIZE = 16
NONCE_SIZE = 12  # 96 bits, the recommended nonce size for GCM
KEY_SIZE = 32  # 256-bit AES key
PBKDF2_ITERATIONS = 200_000


def _derive_key(password: str, salt: bytes) -> bytes:
    """Stretch a password into a 256-bit key with PBKDF2-HMAC-SHA256."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=PBKDF2_ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt(plaintext: str, password: str) -> str:
    """Encrypt ``plaintext`` under ``password`` and return a base64 token.

    A fresh random salt and nonce are generated on every call, so encrypting
    the same message twice yields different ciphertexts.
    """
    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)
    key = _derive_key(password, salt)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext.encode("utf-8"), None)
    return base64.b64encode(salt + nonce + ciphertext).decode("ascii")


def decrypt(token: str, password: str) -> str:
    """Decrypt a base64 token produced by :func:`encrypt`.

    Raises ``cryptography.exceptions.InvalidTag`` if the password is wrong or
    the ciphertext has been altered, because GCM verifies the auth tag.
    """
    raw = base64.b64decode(token)
    salt = raw[:SALT_SIZE]
    nonce = raw[SALT_SIZE : SALT_SIZE + NONCE_SIZE]
    ciphertext = raw[SALT_SIZE + NONCE_SIZE :]
    if len(salt) != SALT_SIZE or len(nonce) != NONCE_SIZE:
        raise ValueError("malformed token: too short")
    key = _derive_key(password, salt)
    plaintext = AESGCM(key).decrypt(nonce, ciphertext, None)
    return plaintext.decode("utf-8")
