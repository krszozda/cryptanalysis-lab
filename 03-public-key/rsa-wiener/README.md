# RSA — Wiener's attack (private exponent d too small)

**Class:** mathematical attack on RSA with a poor parameter choice.

## Why it works

If the private exponent `d` is small (`d < N^0.25 / 3`), then the fraction
`e/N` is very close to `k/d` for some `k`. The **continued-fraction expansion**
of `e/N` contains `k/d` as one of its convergents. We test successive
convergents — for the right one we recover `d`.

People pick a small `d` to speed up decryption. That's a trap: a small `d`
means broken RSA regardless of how large `N` is.

## Running

```bash
python challenge.py   # publishes (N, e) with a small d
python solve.py       # recovers d from the continued fraction of e/N
```
