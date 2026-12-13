# Crib-dragging a two-time pad (CTR, no known plaintext)

**Class:** the realistic form of nonce reuse — two messages under one
keystream, and you know **neither** plaintext.

This is the harder sibling of [`../ctr-nonce-reuse`](../ctr-nonce-reuse). There
we assumed we knew one full message. Here we know nothing but the two
ciphertexts.

## Why it works

Same keystream means:

```
C1 XOR C2 = (P1 XOR KS) XOR (P2 XOR KS) = P1 XOR P2
```

The keystream is gone; what's left is the XOR of two plaintexts. To pull them
apart we **crib-drag**: slide a probable word (a "crib") across every offset of
`x = C1 XOR C2`. At offset `p`:

```
x[p : p+len] XOR crib = (the other message's bytes at p)
```

If the crib really sits at `p` in one message, the result is readable text from
the *other* message. At a wrong offset it's garbage. A revealed fragment is
itself a new crib you can drag back — so the two messages unzip each other.

## The hard part: telling true hits from false ones

With only two messages this is **ambiguous**. Many wrong offsets still produce
printable bytes, and a naive "count common letters" score is fooled by
letter-rich nonsense like `etota`. This solver instead:

- scores candidates with English **bigram** frequencies (real letter pairs
  score high, salad scores low),
- **commits a placement only when it clearly beats the runner-up** (a margin) —
  the same judgement you'd make dragging by eye.

As a result it recovers the parts it's *sure* of and leaves the rest as `.`.
That honesty is the point: crib-dragging is interactive guided recovery, not a
one-click decrypt. More or longer cribs → more recovered.

## Defense

Never reuse a `(key, nonce)` pair. Use a random/counter nonce per message, or
an AEAD that fails on reuse by design (AES-GCM-SIV).

## Running

```bash
pip install pycryptodome   # or use ../../.venv
python challenge.py        # prints C1, C2 (same keystream)
python solve.py            # drags cribs, reconstructs what it can confirm
```
