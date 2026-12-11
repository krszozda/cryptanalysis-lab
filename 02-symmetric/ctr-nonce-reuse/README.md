# Nonce reuse in a stream mode (CTR)

**Class:** catastrophic implementation error — the most common real-world
attack on a correct block cipher.

## Why it works

Stream modes (CTR, GCM, and stream ciphers like RC4/ChaCha) encrypt like this:

```
ciphertext = plaintext XOR keystream(key, nonce)
```

The keystream depends **only** on the key and nonce. If the same `(key, nonce)`
is used twice, we get the same keystream. Then:

```
C1 XOR C2 = (P1 XOR KS) XOR (P2 XOR KS) = P1 XOR P2
```

The keystream cancels out. What remains is the XOR of two plaintexts — which is
broken by analysis (crib-dragging) or, if we know one of the plaintexts,
immediately: `P2 = (C1 XOR C2) XOR P1`.

This is not a weakness of AES. It's a weakness of using AES with a fixed nonce.

## Running

```bash
pip install pycryptodome
python challenge.py   # two ciphertexts under the same nonce
python solve.py       # recovers the second plaintext given part of the first
```
