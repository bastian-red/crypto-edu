# Caesar cipher

## What it is

The Caesar cipher is a monoalphabetic substitution cipher named after Julius
Caesar, who reportedly used it with a shift of 3 for military messages. Every
letter of the plaintext is replaced by the letter a fixed number of positions
down the alphabet.

## How it works

Map each letter to a number (`a = 0, ..., z = 25`) and add the key modulo 26:

```
E(x) = (x + k) mod 26
D(x) = (x - k) mod 26
```

For `k = 3`:

```
plaintext:  a b c ... x y z
ciphertext: d e f ... a b c
```

So `HELLO` becomes `KHOOR`.

## Worked example

- Plaintext: `attack`
- Key: `k = 5`
- `a(0)+5=5 -> f`, `t(19)+5=24 -> y`, ... -> `fyyfhp`

Implementation: [`crypto_edu/caesar.py`](../crypto_edu/caesar.py).

## Why it is insecure

The key space has only 25 useful values, so an attacker can try every key by
hand. This brute-force attack is implemented as `caesar.brute_force` and exposed
as `crypto-edu caesar crack <text>`. Even without brute force, the cipher
preserves letter-frequency patterns, so frequency analysis breaks it instantly.

## Try it

```bash
crypto-edu caesar encrypt "Hello, World!" --shift 3   # Khoor, Zruog!
crypto-edu caesar crack "Khoor, Zruog!"               # lists all 25 shifts
```
