# Padding oracle (CBC)

**Class:** leak via an error signal — decrypting the entire plaintext **without
the key**, given only a "padding valid / invalid" response.

## Why it works

In CBC mode, decryption is:

```
P[i] = D(C[i]) XOR C[i-1]
```

If, after decryption, the server checks the padding (PKCS#7) and **reacts
differently** to bad padding (an exception, a different error code, a different
response time), we get an "oracle". The attacker manipulates the bytes of the
previous block `C[i-1]` and observes when the padding becomes valid. That
reveals `D(C[i])` byte by byte, and from there
`P[i] = D(C[i]) XOR (real C[i-1])`.

We never need the key. It's enough that the server reveals padding validity.
The classic Vaudenay attack (2002); in the wild: POODLE, Lucky13, many APIs.

## Defense

Encrypt-then-MAC and verify the MAC **before** decryption; uniform errors;
AEAD (AES-GCM). Never reveal whether the problem was in the padding.

## Running

```bash
pip install pycryptodome   # or use ../../.venv
python solve.py            # recovers the plaintext via the oracle
```
