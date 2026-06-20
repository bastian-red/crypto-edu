import base64

import pytest
from cryptography.exceptions import InvalidTag

from crypto_edu import aes


def test_round_trip():
    token = aes.encrypt("secret message", "correct horse")
    assert aes.decrypt(token, "correct horse") == "secret message"


def test_unicode_round_trip():
    text = "café é ✓ こんにちは"
    assert aes.decrypt(aes.encrypt(text, "pw"), "pw") == text


def test_wrong_password_fails():
    token = aes.encrypt("secret", "right")
    with pytest.raises(InvalidTag):
        aes.decrypt(token, "wrong")


def test_tampered_ciphertext_fails():
    token = aes.encrypt("secret", "pw")
    raw = bytearray(base64.b64decode(token))
    raw[-1] ^= 0x01  # flip a bit in the auth tag
    tampered = base64.b64encode(bytes(raw)).decode("ascii")
    with pytest.raises(InvalidTag):
        aes.decrypt(tampered, "pw")


def test_ciphertext_is_randomized():
    # Fresh salt and nonce per call means identical inputs differ each time.
    assert aes.encrypt("same", "pw") != aes.encrypt("same", "pw")


def test_malformed_token():
    short = base64.b64encode(b"tooshort").decode("ascii")
    with pytest.raises(ValueError):
        aes.decrypt(short, "pw")
