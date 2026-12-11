"""Recovers MSG2 without the key, exploiting the reused nonce.

Scenario: we know (or guess via crib-dragging) part of MSG1. Here we assume we
know MSG1 in full — the classic known-plaintext case.
"""
from challenge import encrypt, MSG1, MSG2


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


if __name__ == "__main__":
    c1, c2 = encrypt(MSG1), encrypt(MSG2)

    # C1 XOR C2 == P1 XOR P2 (the keystream cancels out)
    p1_xor_p2 = xor(c1, c2)

    # knowing P1, recover P2
    recovered = xor(p1_xor_p2, MSG1)

    print("[+] recovered MSG2:", recovered)
    assert recovered == MSG2[:len(recovered)], "does not match"
    print("[+] OK — the keystream vanished because the nonce was the same")
