"""Two unrelated messages encrypted under the SAME keystream (two-time pad).

Unlike ../ctr-nonce-reuse, here the attacker knows NEITHER plaintext. Only the
two ciphertexts are given. Recovery is by crib-dragging.
"""
from Crypto.Cipher import AES
import os

KEY = os.urandom(16)
NONCE = os.urandom(8)  # fixed once and — wrongly — reused for both messages

# two unrelated English sentences (the attacker does not know them)
MSG1 = b"we attack the eastern gate at dawn when the guards are changing shift"
MSG2 = b"please remember to buy milk eggs bread and coffee on your way home now"


def encrypt(msg: bytes) -> bytes:
    cipher = AES.new(KEY, AES.MODE_CTR, nonce=NONCE)
    return cipher.encrypt(msg)


def get_ciphertexts():
    return encrypt(MSG1), encrypt(MSG2)


if __name__ == "__main__":
    c1, c2 = get_ciphertexts()
    print("C1:", c1.hex())
    print("C2:", c2.hex())
    print("(same keystream -> C1 XOR C2 == MSG1 XOR MSG2)")
