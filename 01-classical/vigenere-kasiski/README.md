# Vigenère — Kasiski + index of coincidence

**Class:** statistical cryptanalysis of a polyalphabetic cipher.

## Why it works

Vigenère is a Caesar cipher with a key repeated cyclically. If we know the key
length `L`, then every `L`-th letter is encrypted with the same shift — so it
decomposes into `L` independent Caesar ciphers, each broken by letter-frequency
analysis.

We find the key length two ways:
- **Kasiski examination** — repeated substrings in the ciphertext appear at
  distances that are multiples of `L`; the GCD of those distances reveals `L`,
- **index of coincidence (IC)** — for the correct `L` the columns have an IC
  close to that of natural language (~0.065 for English), not ~0.038 (random).

## Running

```bash
python challenge.py   # prints the ciphertext
python solve.py       # recovers the key and plaintext
```
