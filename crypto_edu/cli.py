"""Command-line interface for the crypto_edu package.

Exposes one subcommand per algorithm:

    crypto-edu caesar encrypt --shift 3 "hello"
    crypto-edu vigenere decrypt --key lemon "..."
    crypto-edu rsa demo
    crypto-edu aes encrypt --password secret "hello"
    crypto-edu hash sha256 "hello"

``main`` returns a process exit code so it can be used both as the console
script entry point and from ``main.py``.
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional, Sequence

from . import aes, caesar, hashing, rsa, vigenere


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="crypto-edu",
        description="Educational classic and modern cryptography toolkit.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # Caesar
    caesar_p = sub.add_parser("caesar", help="Caesar shift cipher")
    caesar_p.add_argument("action", choices=["encrypt", "decrypt", "crack"])
    caesar_p.add_argument("text")
    caesar_p.add_argument(
        "-s", "--shift", type=int, default=3, help="shift amount (default: 3)"
    )

    # Vigenere
    vig_p = sub.add_parser("vigenere", help="Vigenere polyalphabetic cipher")
    vig_p.add_argument("action", choices=["encrypt", "decrypt"])
    vig_p.add_argument("text")
    vig_p.add_argument("-k", "--key", required=True, help="alphabetic keyword")

    # RSA
    rsa_p = sub.add_parser("rsa", help="textbook RSA demonstration")
    rsa_p.add_argument(
        "action", choices=["demo"], help="run a full keygen/encrypt/decrypt demo"
    )
    rsa_p.add_argument("-b", "--bits", type=int, default=512, help="modulus bits")
    rsa_p.add_argument(
        "-m", "--message", default="RSA from scratch", help="message to round-trip"
    )

    # AES
    aes_p = sub.add_parser("aes", help="AES-256-GCM via the cryptography library")
    aes_p.add_argument("action", choices=["encrypt", "decrypt"])
    aes_p.add_argument("text", help="plaintext to encrypt or base64 token to decrypt")
    aes_p.add_argument("-p", "--password", required=True)

    # Hashing
    hash_p = sub.add_parser("hash", help="hash a string")
    hash_p.add_argument("algorithm", choices=sorted(hashing.ALGORITHMS))
    hash_p.add_argument("text")

    return parser


def _run_caesar(args: argparse.Namespace) -> int:
    if args.action == "encrypt":
        print(caesar.encrypt(args.text, args.shift))
    elif args.action == "decrypt":
        print(caesar.decrypt(args.text, args.shift))
    else:  # crack
        for shift, candidate in caesar.brute_force(args.text):
            print(f"{shift:2d}: {candidate}")
    return 0


def _run_vigenere(args: argparse.Namespace) -> int:
    fn = vigenere.encrypt if args.action == "encrypt" else vigenere.decrypt
    print(fn(args.text, args.key))
    return 0


def _run_rsa(args: argparse.Namespace) -> int:
    public, private = rsa.generate_keypair(bits=args.bits)
    print(f"public key:  n={public.n}\n             e={public.e}")
    print(f"private key: d={private.d}")
    ciphertext = rsa.encrypt(args.message, public)
    recovered = rsa.decrypt(ciphertext, private)
    print(f"message:     {args.message!r}")
    print(f"ciphertext:  {ciphertext}")
    print(f"decrypted:   {recovered!r}")
    return 0


def _run_aes(args: argparse.Namespace) -> int:
    if args.action == "encrypt":
        print(aes.encrypt(args.text, args.password))
    else:
        print(aes.decrypt(args.text, args.password))
    return 0


def _run_hash(args: argparse.Namespace) -> int:
    secure = hashing.ALGORITHMS[args.algorithm]
    print(hashing.digest(args.text, args.algorithm))
    if not secure:
        print(
            f"warning: {args.algorithm} is broken for security; use sha256 or "
            "sha3_256 instead",
            file=sys.stderr,
        )
    return 0


_DISPATCH = {
    "caesar": _run_caesar,
    "vigenere": _run_vigenere,
    "rsa": _run_rsa,
    "aes": _run_aes,
    "hash": _run_hash,
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        return _DISPATCH[args.command](args)
    except (ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # surface library errors (e.g. InvalidTag) cleanly
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
