import pytest

from crypto_edu import rsa


@pytest.fixture(scope="module")
def keypair():
    # Small key for speed; module-scoped so keygen runs once.
    return rsa.generate_keypair(bits=256)


def test_keypair_shares_modulus(keypair):
    public, private = keypair
    assert public.n == private.n
    assert public.e == rsa.PUBLIC_EXPONENT
    assert public.n.bit_length() == 256


def test_int_round_trip(keypair):
    public, private = keypair
    for m in [0, 1, 42, public.n - 1]:
        assert rsa.decrypt_int(rsa.encrypt_int(m, public), private) == m


def test_int_out_of_range(keypair):
    public, _ = keypair
    with pytest.raises(ValueError):
        rsa.encrypt_int(public.n, public)
    with pytest.raises(ValueError):
        rsa.encrypt_int(-1, public)


def test_string_round_trip(keypair):
    public, private = keypair
    for message in ["", "hi", "RSA from scratch", "unicode: cafe é ✓"]:
        cipher = rsa.encrypt(message, public)
        assert rsa.decrypt(cipher, private) == message


def test_encryption_is_deterministic(keypair):
    # Textbook RSA has no randomized padding, so the same message encrypts to
    # the same ciphertext. This is a teaching point, not a feature.
    public, _ = keypair
    assert rsa.encrypt("repeat", public) == rsa.encrypt("repeat", public)


@pytest.mark.parametrize("bits", [16, 17, 32, 33, 64])
def test_modulus_always_has_exactly_the_requested_bits(bits):
    # Regression: two (bits/2)-bit primes can multiply to bits-1 bits, which made
    # test_keypair_shares_modulus fail intermittently in CI (255 instead of 256).
    for _ in range(200):
        public, private = rsa.generate_keypair(bits=bits)
        assert public.n.bit_length() == bits
        assert private.n == public.n
