# RSA (simplified / textbook)

## What it is

RSA (Rivest-Shamir-Adleman, 1977) is an asymmetric cipher: it uses a public key
to encrypt and a separate private key to decrypt. Its security rests on the
difficulty of factoring the product of two large primes.

## How it works

Key generation:

1. Pick two distinct large primes `p` and `q`.
2. Compute the modulus `n = p * q` and the totient `phi = (p-1)(q-1)`.
3. Choose a public exponent `e` coprime to `phi` (this project uses `e = 65537`).
4. Compute the private exponent `d = e^-1 mod phi` (the modular inverse).

The public key is `(n, e)` and the private key is `(n, d)`.

Encryption and decryption are modular exponentiation:

```
c = m^e mod n        (encrypt with public key)
m = c^d mod n        (decrypt with private key)
```

It works because of Euler's theorem: `m^(e*d) = m^(1 + t*phi) = m (mod n)`.

The number-theory primitives (extended Euclid, modular inverse, Miller-Rabin
primality, prime generation) live in
[`crypto_edu/numtheory.py`](../crypto_edu/numtheory.py), and the cipher itself in
[`crypto_edu/rsa.py`](../crypto_edu/rsa.py).

## Worked example (tiny numbers)

- `p = 61`, `q = 53` -> `n = 3233`, `phi = 3120`
- `e = 17` -> `d = 2753` (since `17 * 2753 = 46801 = 1 + 15*3120`)
- Encrypt `m = 65`: `65^17 mod 3233 = 2790`
- Decrypt: `2790^2753 mod 3233 = 65`

## Why this implementation is NOT secure

This is **textbook RSA**, for learning only:

- The default key size (512 bits) is far below the 2048-bit minimum for real use
  and is factorable.
- There is no padding (real RSA uses OAEP). Unpadded RSA is deterministic, so
  identical messages produce identical ciphertexts, leaking information and
  enabling chosen-ciphertext attacks.
- Text is encrypted in independent small blocks, similar to ECB mode, which
  leaks structure.

For real applications use a vetted library and a high-level scheme (RSA-OAEP, or
better, modern hybrid/elliptic-curve constructions).

## Try it

```bash
crypto-edu rsa demo --bits 512 --message "RSA from scratch"
```
