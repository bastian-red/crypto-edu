import hashlib

import pytest

from crypto_edu import cli


def test_caesar_round_trip(capsys):
    assert cli.main(["caesar", "encrypt", "hello", "--shift", "3"]) == 0
    encrypted = capsys.readouterr().out.strip()
    assert encrypted == "khoor"
    assert cli.main(["caesar", "decrypt", encrypted, "--shift", "3"]) == 0
    assert capsys.readouterr().out.strip() == "hello"


def test_caesar_crack(capsys):
    assert cli.main(["caesar", "crack", "khoor"]) == 0
    out = capsys.readouterr().out
    assert "hello" in out


def test_vigenere(capsys):
    assert cli.main(["vigenere", "encrypt", "ATTACKATDAWN", "-k", "LEMON"]) == 0
    assert capsys.readouterr().out.strip() == "LXFOPVEFRNHR"


def test_vigenere_bad_key(capsys):
    assert cli.main(["vigenere", "encrypt", "text", "-k", "k3y"]) == 1
    assert "error" in capsys.readouterr().err


def test_rsa_demo(capsys):
    assert cli.main(["rsa", "demo", "--bits", "256", "-m", "hi"]) == 0
    out = capsys.readouterr().out
    assert "public key" in out
    assert "decrypted:   'hi'" in out


def test_aes_round_trip(capsys):
    assert cli.main(["aes", "encrypt", "secret", "-p", "pw"]) == 0
    token = capsys.readouterr().out.strip()
    assert cli.main(["aes", "decrypt", token, "-p", "pw"]) == 0
    assert capsys.readouterr().out.strip() == "secret"


def test_aes_wrong_password(capsys):
    assert cli.main(["aes", "encrypt", "secret", "-p", "right"]) == 0
    token = capsys.readouterr().out.strip()
    assert cli.main(["aes", "decrypt", token, "-p", "wrong"]) == 1
    assert "error" in capsys.readouterr().err


def test_hash(capsys):
    assert cli.main(["hash", "sha256", "abc"]) == 0
    assert capsys.readouterr().out.strip() == hashlib.sha256(b"abc").hexdigest()


def test_hash_insecure_warns(capsys):
    assert cli.main(["hash", "md5", "abc"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == hashlib.md5(b"abc").hexdigest()
    assert "broken" in captured.err


def test_missing_subcommand():
    with pytest.raises(SystemExit):
        cli.main([])
