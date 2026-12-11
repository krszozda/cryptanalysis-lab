"""Odzyskuje MSG2 bez klucza, wykorzystując powtórzony nonce.

Scenariusz: znamy (lub zgadujemy crib-draggingiem) fragment MSG1.
Tu zakładamy, że znamy MSG1 w całości — klasyczny known-plaintext.
"""
from challenge import encrypt, MSG1, MSG2


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


if __name__ == "__main__":
    c1, c2 = encrypt(MSG1), encrypt(MSG2)

    # C1 XOR C2 == P1 XOR P2 (keystream się skraca)
    p1_xor_p2 = xor(c1, c2)

    # znając P1 odzyskujemy P2
    recovered = xor(p1_xor_p2, MSG1)

    print("[+] odzyskany MSG2:", recovered)
    assert recovered == MSG2[:len(recovered)], "nie zgadza sie"
    print("[+] OK — keystream znikl, bo nonce byl ten sam")
