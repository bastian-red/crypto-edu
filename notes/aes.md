# AES (modern symmetric encryption)

## What it is

AES (the Advanced Encryption Standard, standardized by NIST in 2001 from the
Rijndael cipher) is the workhorse symmetric block cipher of modern computing. It
encrypts 128-bit blocks under a 128-, 192-, or 256-bit key.

Unlike the classical ciphers in this project, AES is **not** reimplemented from
scratch. Block ciphers are easy to get subtly wrong, so production code should
always use a reviewed library. This project uses
[pyca/cryptography](https://cryptography.io/). The educational focus is the
secure *construction* around AES, not the S-boxes and round functions.

## How this implementation works

See [`crypto_edu/aes.py`](../crypto_edu/aes.py). The scheme is AES-256-GCM with a
password-derived key:

1. **Key derivation.** A password is stretched into a 256-bit key with
   PBKDF2-HMAC-SHA256 using a random 16-byte salt and 200,000 iterations. This
   makes brute-forcing weak passwords expensive.
2. **Nonce.** A fresh random 12-byte nonce is generated per message. GCM
   requires that a (key, nonce) pair is never reused.
3. **Authenticated encryption.** AES-GCM produces ciphertext plus a 16-byte
   authentication tag. On decryption the tag is verified, so any tampering (or a
   wrong password) raises `InvalidTag` instead of returning garbage.

The output token is `base64(salt || nonce || ciphertext+tag)`.

## Why authentication matters

Encryption alone hides content but does not prove integrity. Without a tag, an
attacker can flip ciphertext bits and the recipient cannot tell. GCM is an AEAD
mode (Authenticated Encryption with Associated Data) that provides both
confidentiality and integrity in one step. This is why the round trip in
`crypto-edu aes decrypt` fails loudly on a tampered or wrongly-keyed token.

## Try it

```bash
TOKEN=$(crypto-edu aes encrypt "secret message" --password hunter2)
crypto-edu aes decrypt "$TOKEN" --password hunter2   # secret message
crypto-edu aes decrypt "$TOKEN" --password wrong     # error: InvalidTag
```
