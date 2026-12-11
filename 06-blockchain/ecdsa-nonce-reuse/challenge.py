"""Generates YOUR OWN secp256k1 key and signs two messages with the same k.

This simulates a wallet with a broken RNG. The key is local and ephemeral.
"""
import hashlib
from ecdsa import SigningKey, SECP256k1
from ecdsa.util import sigencode_strings

n = SECP256k1.order

# YOUR OWN, locally generated private key (nobody else's)
sk = SigningKey.generate(curve=SECP256k1)
d_secret = sk.privkey.secret_multiplier  # only for verification in solve.py

MSG1 = b"send 1 coin to alice"
MSG2 = b"send 2 coin to bob"

# THE BUG: a fixed, reused nonce k
BAD_K = 0x1337deadbeefcafe1337deadbeefcafe1337deadbeefcafe1337deadbeefcafe


def z(msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(msg).digest(), "big") % n


def sign_with_fixed_k(msg: bytes):
    # sign manually, forcing the same k
    sig = sk.sign_digest(
        hashlib.sha256(msg).digest(), k=BAD_K, sigencode=sigencode_strings
    )
    r = int.from_bytes(sig[0], "big")
    s = int.from_bytes(sig[1], "big")
    return r, s


def get_challenge():
    r1, s1 = sign_with_fixed_k(MSG1)
    r2, s2 = sign_with_fixed_k(MSG2)
    return {
        "z1": z(MSG1), "r1": r1, "s1": s1,
        "z2": z(MSG2), "r2": r2, "s2": s2,
        "_d": d_secret,  # on purpose — so solve.py can verify the result
    }


if __name__ == "__main__":
    c = get_challenge()
    print(f"r1 == r2 ? {c['r1'] == c['r2']}  (the same nonce gives away r)")
    for k, v in c.items():
        if not k.startswith("_"):
            print(f"{k} = {hex(v)}")
