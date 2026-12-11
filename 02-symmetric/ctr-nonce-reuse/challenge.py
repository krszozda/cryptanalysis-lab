"""Encrypts two messages with AES-CTR under the SAME nonce (the bug)."""
from Crypto.Cipher import AES
import os

KEY = os.urandom(16)
NONCE = os.urandom(8)  # fixed once and — wrongly — used twice

MSG1 = b"meet me at the old bridge at noon, bring the documents please"
MSG2 = b"the password for the vault is correcthorsebatterystaple okay?"


def encrypt(msg: bytes) -> bytes:
    # the same nonce for both calls == catastrophe
    cipher = AES.new(KEY, AES.MODE_CTR, nonce=NONCE)
    return cipher.encrypt(msg)


if __name__ == "__main__":
    c1, c2 = encrypt(MSG1), encrypt(MSG2)
    print("C1:", c1.hex())
    print("C2:", c2.hex())
