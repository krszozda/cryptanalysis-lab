# ECDSA — recovering the private key from a reused nonce (secp256k1)

**Class:** a real bug that has drained Bitcoin/Ethereum wallets and broke the
PlayStation 3 firmware signature.

> ⚠️ This is **not** breaking Bitcoin's cryptography. ECDSA on secp256k1 is
> secure. Here we break a **faulty implementation**: signing two different
> messages with the same random `k`. The challenge runs on a **locally
> generated** key of your own. Don't touch anyone else's wallet — that's
> theft, not learning.

## Why it works

An ECDSA signature of a message with hash `z`:

```
r = (k · G).x   mod n
s = k⁻¹ · (z + r · d)   mod n
```

where `d` is the private key, `k` is a one-time random nonce, and `n` is the
curve order. Security depends **entirely** on `k` being random and unknown. If
we sign two different messages `z1 ≠ z2` with the same `k`:

```
r is identical in both signatures  (because r depends only on k)
s1 = k⁻¹(z1 + r·d)
s2 = k⁻¹(z2 + r·d)
```

Subtract and solve for `k`, then `d`:

```
k = (z1 − z2) · (s1 − s2)⁻¹        mod n
d = (s1·k − z1) · r⁻¹              mod n
```

Two signatures with the same `r` = game over. The private key falls out of the
algebra.

This is exactly the bug that extracted the PS3 signing key (Sony used a fixed
`k`) and drained Bitcoin wallets where a weak RNG repeated `k`.

## Defense

Use a **deterministic nonce** per RFC 6979 (`k = HMAC(d, z)`), which never
repeats for different messages and doesn't depend on the RNG. Every serious
library does this (libsecp256k1 in Bitcoin Core).

## Running

```bash
pip install ecdsa
python challenge.py   # generates a key, signs 2 messages with the same k
python solve.py       # recovers the private key from the 2 signatures
```
