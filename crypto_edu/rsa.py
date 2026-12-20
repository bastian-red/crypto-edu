"""Simplified ("textbook") RSA, implemented from scratch.

RSA is an asymmetric scheme: a public key encrypts and only the matching
private key decrypts. This module exposes key generation, raw integer
operations, and a short-string helper so the maths can be seen end to end.

SECURITY WARNING: this is textbook RSA. It has no OAEP padding, uses small
keys by default for speed, and encodes text in tiny blocks. Unpadded RSA is
deterministic and malleable, so it must never be used to protect real data.
It exists here only to make the algorithm understandable.
"""

from __future__ import annotations

from dataclasses import dataclass

from .numtheory import gcd, generate_prime, modinv

# Common public exponent. With e fixed we pick primes p, q such that e is
# coprime to (p-1)(q-1).
PUBLIC_EXPONENT = 65537


@dataclass(frozen=True)
class PublicKey:
    n: int  # modulus
    e: int  # public exponent


@dataclass(frozen=True)
class PrivateKey:
    n: int  # modulus
    d: int  # private exponent


def generate_keypair(
    bits: int = 512, e: int = PUBLIC_EXPONENT
) -> tuple[PublicKey, PrivateKey]:
    """Generate an RSA key pair with a ``bits``-bit modulus.

    Each prime gets roughly ``bits / 2`` bits. The product of a ``k``-bit and an
    ``m``-bit prime has either ``k + m`` or ``k + m - 1`` bits, so a pair whose
    modulus comes out one bit short is discarded and drawn again: the modulus
    always has exactly ``bits`` bits. The default of 512 bits is far
    below the 2048-bit minimum for real use; it is chosen so the demo runs
    quickly. Pass a larger ``bits`` to feel how key generation slows down.
    """
    if bits < 16:
        raise ValueError("bits must be at least 16 for a usable demo modulus")

    half = bits // 2
    while True:
        p = generate_prime(half)
        q = generate_prime(bits - half)
        if p == q:
            continue
        n = p * q
        if n.bit_length() != bits:
            continue
        phi = (p - 1) * (q - 1)
        if gcd(e, phi) == 1:
            break

    d = modinv(e, phi)
    return PublicKey(n=n, e=e), PrivateKey(n=n, d=d)


def encrypt_int(m: int, key: PublicKey) -> int:
    """Encrypt a single integer ``m`` (must satisfy ``0 <= m < n``)."""
    if not 0 <= m < key.n:
        raise ValueError("message integer out of range (need 0 <= m < n)")
    return pow(m, key.e, key.n)


def decrypt_int(c: int, key: PrivateKey) -> int:
    """Decrypt a single ciphertext integer."""
    if not 0 <= c < key.n:
        raise ValueError("ciphertext integer out of range (need 0 <= c < n)")
    return pow(c, key.d, key.n)


def encrypt(text: str, key: PublicKey) -> list[int]:
    """Encrypt a short string as a list of ciphertext integers.

    The text is encoded to UTF-8 bytes and split into blocks just small enough
    that each block, read as a big-endian integer, stays below ``n``. Each
    block is encrypted independently (textbook ECB-style behaviour, which is
    another reason this is not secure).
    """
    data = text.encode("utf-8")
    block_size = _max_block_bytes(key.n)
    blocks = [data[i : i + block_size] for i in range(0, len(data), block_size)]
    out: list[int] = []
    for block in blocks:
        # Prefix length byte so leading zero bytes survive the round trip.
        m = int.from_bytes(bytes([len(block)]) + block, "big")
        out.append(encrypt_int(m, key))
    return out


def decrypt(ciphertext: list[int], key: PrivateKey) -> str:
    """Reverse :func:`encrypt`, returning the original string."""
    chunks: list[bytes] = []
    for c in ciphertext:
        m = decrypt_int(c, key)
        raw = m.to_bytes((m.bit_length() + 7) // 8, "big")
        length = raw[0]
        chunks.append(raw[1 : 1 + length])
    return b"".join(chunks).decode("utf-8")


def _max_block_bytes(n: int) -> int:
    """Largest block size (in bytes) whose length-prefixed integer fits in n."""
    # Reserve one byte for the length prefix; subtract another to stay strictly
    # below n.
    usable = (n.bit_length() - 1) // 8
    return max(1, usable - 1)
