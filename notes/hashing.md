# Hashing and message authentication

## What it is

A cryptographic hash function maps an arbitrary-length input to a fixed-length
digest. Good hash functions have three properties:

- **Pre-image resistance:** given a digest, it is infeasible to find an input
  that produces it (one-way).
- **Second pre-image resistance:** given an input, it is infeasible to find a
  different input with the same digest.
- **Collision resistance:** it is infeasible to find any two inputs with the
  same digest.

Hashing is not encryption: there is no key and no way to recover the input. It
is used for integrity checks, password storage (with salting and a slow KDF),
deduplication, and digital signatures.

Implementation: [`crypto_edu/hashing.py`](../crypto_edu/hashing.py), wrapping
the standard library's `hashlib` and `hmac`.

## The avalanche effect

A strong hash spreads input changes across the whole output: flipping one input
bit flips roughly half of the output bits. `hashing.avalanche_distance` measures
this. For SHA-256 (256-bit output) the Hamming distance between the digests of
two nearly-identical inputs clusters around 128.

```bash
python -c "from crypto_edu import hashing; \
print(hashing.avalanche_distance('password', 'passworD'))"
```

## A note on algorithm choice

| Algorithm | Status | Use |
| --- | --- | --- |
| MD5 | Broken (collisions found 2004) | Legacy checksums only, never security |
| SHA-1 | Broken (SHAttered, 2017) | Deprecated, avoid |
| SHA-256 | Secure | General-purpose default |
| SHA3-256 | Secure | Different internal design (Keccak sponge) |

MD5 and SHA-1 are included here only so the weakness can be discussed; the CLI
prints a warning when they are used.

## HMAC: keyed authentication

A plain hash cannot authenticate a message, because anyone can recompute it.
HMAC combines a hash with a secret key so that only holders of the key can
produce or verify the tag, detecting tampering.

```bash
python -c "from crypto_edu import hashing; \
print(hashing.hmac_sha256('shared-key', 'transfer 100 USD'))"
```

## Try it

```bash
crypto-edu hash sha256 "hello"
crypto-edu hash md5 "hello"     # prints digest plus an insecurity warning
```
