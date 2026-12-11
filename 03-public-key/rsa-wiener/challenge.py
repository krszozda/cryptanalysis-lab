"""Builds an RSA key with a deliberately small d (Wiener-vulnerable). Pure Python."""
import random


def is_prime(n, k=20):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits):
    while True:
        p = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p


def get_challenge():
    p, q = gen_prime(512), gen_prime(512)
    N = p * q
    phi = (p - 1) * (q - 1)
    # small (vulnerable) d: d < N^0.25 / 3
    while True:
        d = random.getrandbits(100) | 1
        if pow(d, -1, phi):
            e = pow(d, -1, phi)
            if e < phi:
                break
    return {"N": N, "e": e, "_d": d}


if __name__ == "__main__":
    c = get_challenge()
    print(f"N = {c['N']}")
    print(f"e = {c['e']}")
