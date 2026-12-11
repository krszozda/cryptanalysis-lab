# Timing attack on MAC comparison

**Class:** side channel — a key/token leaks via execution **time**, not via the
data.

## Why it works

A naive byte-by-byte comparison (like `==` on strings in most languages)
**stops at the first difference**. So the time depends on how many leading
bytes match. The attacker, guessing the tag byte by byte and measuring the
server's response time, recovers the correct MAC/token without knowing the
key — the byte that takes slightly longer is the correct one.

This is a real attack (e.g. Keyczar 2009, many APIs doing `hmac == user_input`).

## Defense

**Constant-time** comparison: `hmac.compare_digest()` in Python,
`crypto/subtle.ConstantTimeCompare` in Go. Always scan all bytes.

## Running

```bash
python challenge.py   # a "server" with a vulnerable, slow comparison
python solve.py       # recovers the tag byte by byte by measuring time
```

Note: timing on an ordinary PC is noisy — the challenge artificially amplifies
the difference (`sleep` per byte) so the attack is reproducible for teaching.
