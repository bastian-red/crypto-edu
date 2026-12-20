"""Eval: RSA key generation always yields a modulus of exactly the requested size.

Deterministic in outcome (the property must hold for every draw), randomised in
input: it samples many key pairs per size and reports the exact-size rate.
Gate: 100 % at every size. Run with ``python -m evals.rsa_modulus_size``.
"""

from __future__ import annotations

import sys

from crypto_edu import rsa

SIZES = (16, 24, 32, 48, 64, 128, 256)
SAMPLES = 300


def main() -> int:
    ok = True
    print(f"{'bits':>5} {'samples':>8} {'exact':>6} {'rate':>7}")
    for bits in SIZES:
        moduli = (rsa.generate_keypair(bits=bits)[0].n for _ in range(SAMPLES))
        exact = sum(n.bit_length() == bits for n in moduli)
        rate = exact / SAMPLES
        ok &= exact == SAMPLES
        print(f"{bits:>5} {SAMPLES:>8} {exact:>6} {rate:>7.2%}")
    print("GATE:", "PASS" if ok else "FAIL (some moduli were not the requested size)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
