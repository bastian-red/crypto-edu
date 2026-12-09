# Vigenere cipher

## What it is

The Vigenere cipher is a polyalphabetic substitution cipher described by
Giovan Battista Bellaso in 1553 and later misattributed to Blaise de Vigenere.
Instead of one fixed shift, it uses a keyword to apply a different Caesar shift
at each position. For centuries it was considered unbreakable and earned the
nickname "le chiffre indechiffrable".

## How it works

Repeat the keyword across the message and add the letters modulo 26:

```
E(x_i) = (x_i + k_(i mod m)) mod 26
D(x_i) = (x_i - k_(i mod m)) mod 26
```

where `m` is the key length. Example with key `LEMON`:

```
plaintext:  A T T A C K A T D A W N
key:        L E M O N L E M O N L E
ciphertext: L X F O P V E F R N H R
```

Non-letters are passed through unchanged and do not consume a key letter, so the
keyword stays aligned with the alphabetic characters.

Implementation: [`crypto_edu/vigenere.py`](../crypto_edu/vigenere.py).

## Why it is insecure

The cipher is periodic: the same key letter recurs every `m` positions. The
Kasiski examination and the index of coincidence reveal the key length, after
which each position behaves like a Caesar cipher and yields to frequency
analysis. A truly random key as long as the message (a one-time pad) would be
secure, but a short repeating key is not.

## Try it

```bash
crypto-edu vigenere encrypt "ATTACKATDAWN" --key LEMON   # LXFOPVEFRNHR
crypto-edu vigenere decrypt "LXFOPVEFRNHR" --key LEMON   # ATTACKATDAWN
```
