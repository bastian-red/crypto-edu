# crypto-edu

[![CI](https://github.com/bastian-red/crypto-edu/actions/workflows/ci.yml/badge.svg)](https://github.com/bastian-red/crypto-edu/actions/workflows/ci.yml)

Educational implementations of classic and modern cryptographic algorithms.
Classical ciphers (Caesar, Vigenere) and textbook RSA are written from scratch to
show exactly how they work; AES uses the reviewed `cryptography` library and the
hashing utilities wrap the Python standard library. A unified CLI and per-
algorithm theory notes make it a self-contained way to learn the fundamentals.

## Scope and ethics

This project is for educational purposes only, covering both defensive and
offensive learning. The from-scratch ciphers (Caesar, Vigenere) and the textbook
RSA are deliberately insecure and exist to teach how the algorithms work and why
they break. **Do not use them to protect real data.** For real applications use a
vetted library and a high-level scheme. Experiment only with your own data on
your own machines.

## Features

- Caesar cipher from scratch: encrypt, decrypt, and brute-force crack
- Vigenere polyalphabetic cipher from scratch
- Textbook RSA from scratch: key generation, encryption, decryption, with the
  number-theory primitives (Miller-Rabin primality, extended Euclid, modular
  inverse, prime generation) implemented and tested separately
- AES-256-GCM via `cryptography`: password-derived key (PBKDF2), random salt and
  nonce, authenticated encryption that detects tampering
- Hashing utilities over `hashlib`/`hmac`: SHA-256, SHA3-256, MD5, SHA-1, file
  hashing, HMAC, and an avalanche-effect demonstration
- A unified `crypto-edu` command-line interface
- Per-algorithm theory notes in [`notes/`](notes/) plus an
  [algorithm comparison](notes/comparison.md)
- Full pytest suite, ruff + mypy clean, multi-version CI

## Requirements

- Python 3.11 or newer
- [`cryptography`](https://cryptography.io/) (the only runtime dependency, used
  for the AES part)
- `pytest` for the test suite (plus `ruff` and `mypy` via the `dev` extra)

## Installation

```bash
git clone <your-repo-url>
cd crypto-edu
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"   # installs the package, the `crypto-edu` command, and dev tools
```

Once installed you can run either `crypto-edu ...` or `python main.py ...`; they
are equivalent.

![crypto-edu brute-forcing a Caesar shift, running an RSA round trip and warning that MD5 is broken](assets/cli.svg)

## Usage

```bash
# Caesar
crypto-edu caesar encrypt "Hello, World!" --shift 3   # Khoor, Zruog!
crypto-edu caesar decrypt "Khoor, Zruog!" --shift 3   # Hello, World!
crypto-edu caesar crack   "Khoor, Zruog!"             # tries all 25 shifts

# Vigenere
crypto-edu vigenere encrypt "ATTACKATDAWN" --key LEMON   # LXFOPVEFRNHR
crypto-edu vigenere decrypt "LXFOPVEFRNHR" --key LEMON   # ATTACKATDAWN

# Textbook RSA (full keygen + round-trip demo)
crypto-edu rsa demo --bits 512 --message "RSA from scratch"

# AES-256-GCM
TOKEN=$(crypto-edu aes encrypt "secret message" --password hunter2)
crypto-edu aes decrypt "$TOKEN" --password hunter2   # secret message
crypto-edu aes decrypt "$TOKEN" --password wrong     # error: InvalidTag

# Hashing
crypto-edu hash sha256 "hello"
crypto-edu hash md5 "hello"     # prints digest plus an insecurity warning
```

The library can also be imported directly:

```python
from crypto_edu import caesar, rsa, aes, hashing

caesar.encrypt("hi", 3)                       # "kl"
pub, priv = rsa.generate_keypair(bits=512)
rsa.decrypt(rsa.encrypt("hi", pub), priv)     # "hi"
token = aes.encrypt("hi", "password")
aes.decrypt(token, "password")                # "hi"
hashing.digest("hi", "sha256")
```

## Architecture

```
crypto-edu/
├── crypto_edu/
│   ├── __init__.py     # package exports
│   ├── caesar.py       # Caesar cipher (from scratch)
│   ├── vigenere.py     # Vigenere cipher (from scratch)
│   ├── numtheory.py    # gcd, egcd, modinv, Miller-Rabin, prime generation
│   ├── rsa.py          # textbook RSA built on numtheory
│   ├── aes.py          # AES-256-GCM via the cryptography library
│   ├── hashing.py      # hashlib / hmac wrappers and demonstrations
│   └── cli.py          # argparse CLI, one subcommand per algorithm
├── tests/              # pytest suite, one file per module
├── evals/              # property evals (RSA modulus size)
├── notes/              # theory notes per algorithm + comparison.md
├── main.py             # thin wrapper around crypto_edu.cli
├── pyproject.toml      # packaging, console script, ruff/mypy config
├── requirements.txt
├── pytest.ini
└── README.md
```

The CLI parses arguments and dispatches to the matching module. Classical ciphers
and RSA are pure-Python from scratch; `rsa.py` builds on the shared primitives in
`numtheory.py`. `aes.py` delegates the cipher to `cryptography` and adds the
secure construction (PBKDF2 key derivation, random salt/nonce, GCM
authentication). `hashing.py` wraps the standard library.

## Running the tests

```bash
pytest
```

The suite covers known test vectors (e.g. `ATTACKATDAWN`/`LEMON` -> `LXFOPVEFRNHR`,
the empty-string SHA-256 digest), round-trips, error paths (wrong RSA range, AES
tampering and wrong passwords), and the CLI end to end.

An eval checks a property that single tests can miss: RSA key generation must
always produce a modulus of exactly the requested size (two `k`-bit primes can
multiply to `2k - 1` bits, so short pairs are redrawn). It samples 300 key pairs
per size and gates on 100 %:

```bash
python -m evals.rsa_modulus_size
```

## How it works

Each algorithm has a short, self-contained explanation with worked examples and
security caveats:

- [Caesar cipher](notes/caesar.md)
- [Vigenere cipher](notes/vigenere.md)
- [RSA (simplified)](notes/rsa.md)
- [AES (modern symmetric)](notes/aes.md)
- [Hashing and HMAC](notes/hashing.md)
- [Algorithm comparison](notes/comparison.md)

## License

MIT. See `pyproject.toml`.
