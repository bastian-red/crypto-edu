import pytest

from crypto_edu import numtheory as nt


def test_gcd():
    assert nt.gcd(54, 24) == 6
    assert nt.gcd(17, 5) == 1
    assert nt.gcd(0, 9) == 9


def test_egcd_identity():
    for a, b in [(240, 46), (17, 31), (1234, 5678)]:
        g, x, y = nt.egcd(a, b)
        assert a * x + b * y == g
        assert g == nt.gcd(a, b)


def test_modinv():
    assert nt.modinv(3, 11) == 4  # 3 * 4 == 12 == 1 (mod 11)
    assert (nt.modinv(7, 26) * 7) % 26 == 1


def test_modinv_no_inverse():
    with pytest.raises(ValueError):
        nt.modinv(2, 4)  # gcd(2, 4) == 2 != 1


def test_is_prime_known_values():
    primes = [2, 3, 5, 13, 97, 7919, 104729]
    composites = [0, 1, 4, 9, 100, 7917, 104730]
    assert all(nt.is_prime(p) for p in primes)
    assert not any(nt.is_prime(c) for c in composites)


def test_generate_prime_size_and_primality():
    bits = 64
    p = nt.generate_prime(bits)
    assert nt.is_prime(p)
    assert p.bit_length() == bits
