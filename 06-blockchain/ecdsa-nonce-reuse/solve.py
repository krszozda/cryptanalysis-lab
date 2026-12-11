"""Odzyskuje klucz prywatny z dwóch podpisów o tym samym r (powtórzony k)."""
from ecdsa import SECP256k1
from challenge import get_challenge

n = SECP256k1.order


def inv(x: int) -> int:
    return pow(x, -1, n)


def recover_private_key(z1, s1, z2, s2, r):
    # k = (z1 - z2) / (s1 - s2)   mod n
    k = ((z1 - z2) * inv((s1 - s2) % n)) % n
    # d = (s1 * k - z1) / r       mod n
    d = ((s1 * k - z1) * inv(r)) % n
    return k, d


if __name__ == "__main__":
    c = get_challenge()
    assert c["r1"] == c["r2"], "r musi byc takie samo"
    r = c["r1"]

    k, d = recover_private_key(c["z1"], c["s1"], c["z2"], c["s2"], r)

    print(f"[+] odzyskany nonce k:        {hex(k)}")
    print(f"[+] odzyskany klucz prywatny: {hex(d)}")
    assert d == c["_d"], "klucz sie nie zgadza!"
    print("[+] OK — klucz prywatny wyliczony z 2 podpisow, bez bruteforce")
