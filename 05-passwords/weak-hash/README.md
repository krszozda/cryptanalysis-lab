# Cracking a weak password hash

**Class:** wrong password-hashing function + no salt.

## Why it works

Passwords are often hashed with a "fast" function (MD5, SHA-1, a single
SHA-256), sometimes without salt. That's a mistake: these functions are
designed to be **fast** — an attacker computes billions of hashes per second
and:

- **dictionary + rules** — tests common passwords and their mutations,
- **no salt** — the same hash for everyone = one attack breaks many accounts,
  and precomputed rainbow tables work too.

## Defense

**Slow, salted** functions: `bcrypt`, `scrypt`, `argon2id`. Designed so that a
single hash costs ~100 ms and a lot of RAM — brute force becomes impractical.

## Running

```bash
python challenge.py   # an unsalted sha256 of a dictionary password
python solve.py       # cracks it with a dictionary + simple rules
```
