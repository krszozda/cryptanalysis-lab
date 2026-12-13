# cryptanalysis-lab

A set of self-contained **cryptanalysis** challenges for learning how — and
why — ciphers (and, more often, their implementations) get broken. Educational
/ CTF material.

Every challenge is independent and follows the same layout:

```
<category>/<name>/
  README.md     # what the attack is, why it works, how to run it
  challenge.py  # generates the vulnerable artifact (ciphertext / signature / key)
  solve.py      # the exploit — recovers the secret
```

Rule: `challenge.py` **generates everything itself** (keys, data) locally.
Nothing depends on external, third-party systems.

## Categories

| Cat | What | Examples |
|-----|------|----------|
| `01-classical`   | historical ciphers             | Vigenère (Kasiski, index of coincidence) |
| `02-symmetric`   | modern block ciphers & modes   | nonce reuse in CTR, crib-dragging a two-time pad, padding oracle (CBC) |
| `03-public-key`  | RSA / ECC                      | Wiener's attack (small `d`) |
| `04-side-channel`| leaks via time/memory          | timing attack on HMAC comparison |
| `05-passwords`   | password hashes                | cracking a weak, unsalted hash |
| `06-blockchain`  | the crypto behind chains       | ECDSA nonce reuse (secp256k1) |

## Running

```bash
cd 01-classical/vigenere-kasiski
python challenge.py   # produces the artifact
python solve.py       # breaks it
```

Dependencies: see `requirements.txt`. Some challenges are pure Python; the
heavier ones (ECDSA, RSA) use `pycryptodome` / `ecdsa`. A local virtualenv is
recommended:

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python 06-blockchain/ecdsa-nonce-reuse/solve.py
```

## Scope & ethics

This repo is for **learning**. All material is generated locally.

- ✅ breaking ciphers/keys you generated yourself,
- ✅ reproducing known classes of attacks (nonce reuse, Wiener, padding oracle),
- ✅ CTF, research, your own systems (or with explicit owner consent).
- ❌ attacking systems you don't own, scanning live wallets/keys, exploiting
  vulnerabilities without authorization.

### About "breaking" a blockchain — honestly

The cryptography of Bitcoin / Ethereum / Cardano **cannot be broken** with any
known method — it's the same well-studied ECDSA/EdDSA and Keccak used
everywhere. Funds are lost through **implementation and human errors**, not by
breaking the cipher. That's why `06-blockchain` reproduces real classes of
bugs (e.g. nonce reuse in a signature) on **your own, locally generated keys** —
you learn exactly the mechanism that drains wallets, without touching anyone
else's.

## License

MIT — see `LICENSE`.
