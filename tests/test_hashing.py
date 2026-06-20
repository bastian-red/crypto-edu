import hashlib

import pytest

from crypto_edu import hashing


def test_known_digests():
    # Well-known empty-input digests.
    assert hashing.digest("", "sha256") == (
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    )
    assert hashing.digest("", "md5") == "d41d8cd98f00b204e9800998ecf8427e"
    assert hashing.digest("abc", "sha256") == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def test_bytes_and_str_equivalent():
    assert hashing.digest("abc") == hashing.digest(b"abc")


def test_unsupported_algorithm():
    with pytest.raises(ValueError):
        hashing.digest("x", "sha512")


def test_hash_file(tmp_path):
    p = tmp_path / "data.bin"
    content = b"hash me through chunks" * 10000
    p.write_bytes(content)
    assert hashing.hash_file(p, "sha256") == hashlib.sha256(content).hexdigest()


def test_hmac_known_vector():
    # RFC 4231 style check via the reference implementation.
    import hmac

    expected = hmac.new(b"key", b"message", hashlib.sha256).hexdigest()
    assert hashing.hmac_sha256("key", "message") == expected


def test_avalanche_effect():
    # A one-character change should flip close to half of SHA-256's 256 bits.
    distance = hashing.avalanche_distance("password", "passworD", "sha256")
    assert 80 < distance < 176
