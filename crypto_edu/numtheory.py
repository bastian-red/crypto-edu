"""Number-theory helpers used by the educational RSA implementation.

Kept in a separate module so the primitives (modular inverse, primality,
prime generation) can be tested and reasoned about independently of RSA.
"""

from __future__ import annotations

import secrets
from typing import Tuple


def gcd(a: int, b: int) -> int:
    """Greatest common divisor via the Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return abs(a)


def egcd(a: int, b: int) -> Tuple[int, int, int]:
    """Extended Euclidean algorithm.

    Returns ``(g, x, y)`` such that ``a * x + b * y == g`` where
    ``g == gcd(a, b)``.
    """
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def modinv(a: int, m: int) -> int:
    """Modular multiplicative inverse of ``a`` modulo ``m``.

    Raises ``ValueError`` when no inverse exists (i.e. ``gcd(a, m) != 1``).
    """
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {m}")
    return x % m


# Small primes used to quickly reject obvious composites before the
# (more expensive) Miller-Rabin rounds.
_SMALL_PRIMES = (
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
)


def is_prime(n: int, rounds: int = 40) -> bool:
    """Probabilistic primality test (Miller-Rabin).

    The chance of a composite slipping through is at most ``4**-rounds``, which
    is negligible for the default of 40 rounds.
    """
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Write n - 1 as d * 2**r with d odd.
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2  # witness in [2, n - 2]
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits: int) -> int:
    """Generate a random prime with exactly ``bits`` bits.

    The top bit is forced so the prime has the requested size and the bottom
    bit is forced so the candidate is odd.
    """
    if bits < 2:
        raise ValueError("bits must be at least 2")
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(candidate):
            return candidate
