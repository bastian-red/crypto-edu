from crypto_edu import caesar


def test_round_trip():
    text = "Hello, World!"
    assert caesar.decrypt(caesar.encrypt(text, 7), 7) == text


def test_known_shift():
    assert caesar.encrypt("abc", 3) == "def"
    assert caesar.encrypt("xyz", 3) == "abc"  # wraparound


def test_shift_26_is_identity():
    assert caesar.encrypt("Crypto", 26) == "Crypto"


def test_case_and_non_alpha_preserved():
    assert caesar.encrypt("AbZ 9!", 1) == "BcA 9!"


def test_negative_and_large_shift():
    assert caesar.encrypt("abc", -1) == "zab"
    assert caesar.encrypt("abc", 29) == caesar.encrypt("abc", 3)


def test_brute_force_recovers_plaintext():
    plaintext = "attack at dawn"
    ciphertext = caesar.encrypt(plaintext, 5)
    candidates = dict(caesar.brute_force(ciphertext))
    assert candidates[5] == plaintext
    assert len(candidates) == 25
