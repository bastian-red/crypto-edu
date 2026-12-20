"""Hashing and message authentication helpers built on the standard library.

Hash functions are one-way: easy to compute, infeasible to invert, and
collision resistant for the strong ones. This module wraps :mod:`hashlib` and
:mod:`hmac` and adds a small demonstration of the avalanche effect.

Note on the algorithms: MD5 and SHA-1 are included for teaching only. Both are
broken for collision resistance and must not be used for security; SHA-256 and
SHA3-256 are the safe choices.
"""

from __future__ import annotations

import hashlib
import hmac
from pathlib import Path
from typing import Union

# Algorithms exposed by :func:`digest`. The booleans flag whether each is still
# considered secure, which the CLI and docs surface to the learner.
ALGORITHMS = {
    "md5": False,
    "sha1": False,
    "sha256": True,
    "sha3_256": True,
}

_CHUNK_SIZE = 65536  # 64 KiB, a reasonable streaming read size


def digest(data: Union[str, bytes], algorithm: str = "sha256") -> str:
    """Return the hex digest of ``data`` using ``algorithm``."""
    if algorithm not in ALGORITHMS:
        raise ValueError(f"unsupported algorithm: {algorithm}")
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.new(algorithm, data).hexdigest()


def hash_file(path: Union[str, Path], algorithm: str = "sha256") -> str:
    """Hash a file's contents, reading it in chunks to bound memory use."""
    if algorithm not in ALGORITHMS:
        raise ValueError(f"unsupported algorithm: {algorithm}")
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(_CHUNK_SIZE), b""):
            h.update(chunk)
    return h.hexdigest()


def hmac_sha256(key: Union[str, bytes], message: Union[str, bytes]) -> str:
    """Compute an HMAC-SHA256 authentication tag.

    An HMAC binds a message to a secret key, so a recipient who shares the key
    can detect tampering. Plain hashing cannot do this on its own.
    """
    if isinstance(key, str):
        key = key.encode("utf-8")
    if isinstance(message, str):
        message = message.encode("utf-8")
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def avalanche_distance(a: str, b: str, algorithm: str = "sha256") -> int:
    """Count how many output bits differ between the hashes of ``a`` and ``b``.

    A strong hash shows the avalanche effect: a tiny input change flips about
    half of the output bits. For SHA-256 (256 bits) the result clusters
    near 128.
    """
    da = bytes.fromhex(digest(a, algorithm))
    db = bytes.fromhex(digest(b, algorithm))
    return sum(bin(x ^ y).count("1") for x, y in zip(da, db, strict=True))
