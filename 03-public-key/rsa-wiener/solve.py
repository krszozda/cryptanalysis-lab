"""Wiener's attack: recovers d from the continued fraction of e/N. Pure Python."""
from challenge import get_challenge
import math


def continued_fraction(e, N):
    """Continued-fraction expansion of e/N."""
    cf = []
    while N:
        cf.append(e // N)
        e, N = N, e % N
    return cf


def convergents(cf):
    """Successive convergents (numerator, denominator)."""
    num0, den0 = 1, 0
    num1, den1 = cf[0], 1
    yield num1, den1
    for a in cf[1:]:
        num2 = a * num1 + num0
        den2 = a * den1 + den0
        yield num2, den2
        num0, den0 = num1, den1
        num1, den1 = num2, den2


def wiener_attack(e, N):
    for k, d in convergents(continued_fraction(e, N)):
        if k == 0:
            continue
        # phi = (e*d - 1) / k  must be an integer
        if (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        # check whether p,q are roots of x^2 - (N-phi+1)x + N
        b = N - phi + 1
        disc = b * b - 4 * N
        if disc < 0:
            continue
        root = math.isqrt(disc)
        if root * root == disc and (b + root) % 2 == 0:
            return d
    return None


if __name__ == "__main__":
    c = get_challenge()
    d = wiener_attack(c["e"], c["N"])
    print(f"[+] recovered d: {d}")
    assert d == c["_d"], "does not match"
    print("[+] OK — small d broken via continued fraction, without factoring N")
