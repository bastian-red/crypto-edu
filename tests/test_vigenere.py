import pytest

from crypto_edu import vigenere


def test_known_vector():
    # Classic textbook example: ATTACKATDAWN + LEMON -> LXFOPVEFRNHR
    assert vigenere.encrypt("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR"
    assert vigenere.decrypt("LXFOPVEFRNHR", "LEMON") == "ATTACKATDAWN"


def test_round_trip_mixed_case():
    text = "The quick brown Fox"
    assert vigenere.decrypt(vigenere.encrypt(text, "Secret"), "Secret") == text


def test_non_letters_pass_through_and_keep_alignment():
    # Spaces/punctuation should not consume key letters.
    cipher = vigenere.encrypt("ab cd", "ba")
    # shifts repeat over letters only: a(+1) b(+0) [space kept] c(+1) d(+0).
    assert cipher == "bb dd"


def test_invalid_key_rejected():
    with pytest.raises(ValueError):
        vigenere.encrypt("text", "k3y")
    with pytest.raises(ValueError):
        vigenere.encrypt("text", "")
