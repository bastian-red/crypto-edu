# Algorithm comparison

A side-by-side view of the algorithms implemented in this project. The goal is to
show where each one sits and why the classical ciphers are obsolete while the
modern primitives are not.

## Overview table

| Algorithm | Category | Keys | Key handling | Security today | Implemented |
| --- | --- | --- | --- | --- | --- |
| Caesar | Classical substitution | 1 shift (0-25) | Shared secret | Broken (25 keys) | From scratch |
| Vigenere | Classical polyalphabetic | Keyword | Shared secret | Broken (Kasiski) | From scratch |
| RSA (textbook) | Asymmetric (public-key) | Public + private | Public encrypts, private decrypts | Concept secure; this build is not | From scratch |
| AES-256-GCM | Symmetric block (AEAD) | Single key | Shared secret / derived from password | Secure | Library (`cryptography`) |
| SHA-256 / SHA3-256 | Hash (one-way) | None | n/a | Secure | Library (`hashlib`) |
| HMAC-SHA256 | Keyed MAC | Single key | Shared secret | Secure | Library (`hmac`) |

## Symmetric vs asymmetric

- **Symmetric** (Caesar, Vigenere, AES): the same secret encrypts and decrypts.
  Fast, but both parties must already share the key.
- **Asymmetric** (RSA): a public key encrypts and a private key decrypts, so a
  sender needs no prior shared secret. Much slower, so in practice it is used to
  exchange a symmetric key rather than to encrypt bulk data.
- **Hashing** (SHA family): no key at all; one-way. Used for integrity, not
  confidentiality. HMAC adds a key to turn a hash into an authentication tag.

## Why the classical ciphers fail

Caesar and Vigenere are substitution ciphers that preserve statistical structure
of the plaintext. Letter-frequency and period analysis recover the key with
pencil and paper or a few lines of code. They are valuable for understanding the
*idea* of substitution and key reuse, not for protection.

## Why the modern primitives hold up

AES-GCM provides confidentiality and integrity together (AEAD) with no known
practical attack on the cipher itself; its security depends on correct usage
(unique nonces, strong keys). SHA-256/SHA3-256 are collision resistant. The
weaknesses that exist in modern systems are almost always in construction and key
management, which is exactly why AES here is paired with PBKDF2, a random salt,
a fresh nonce, and an authentication tag.

## From scratch vs library: a deliberate split

Classical ciphers and the RSA maths are implemented by hand because they are
simple enough to fully understand and reason about. AES and the hash functions
use vetted libraries because reimplementing real primitives is error-prone and
offers no learning benefit proportional to the risk. Knowing *which* code to
write yourself and which to delegate to reviewed libraries is itself a core
security lesson.
