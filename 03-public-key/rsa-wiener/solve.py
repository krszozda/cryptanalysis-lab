"""Atak Wienera: odzyskuje d z ułamka łańcuchowego e/N. Czysty Python."""
from challenge import get_challenge
import math


def continued_fraction(e, N):
    """Rozwiniecie e/N w ulamek lancuchowy."""
    cf = []
    while N:
        cf.append(e // N)
        e, N = N, e % N
    return cf


def convergents(cf):
    """Kolejne zbiezniki (licznik, mianownik)."""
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
        # phi = (e*d - 1) / k  musi byc liczba calkowita
        if (e * d - 1) % k != 0:
            continue
        phi = (e * d - 1) // k
        # sprawdz, czy p,q sa pierwiastkami x^2 - (N-phi+1)x + N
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
    print(f"[+] odzyskany d: {d}")
    assert d == c["_d"], "nie zgadza sie"
    print("[+] OK — maly d zlamany ulamkiem lancuchowym, bez faktoryzacji N")
