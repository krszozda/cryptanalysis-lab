"""An AES-CBC 'server' that leaks PKCS#7 padding validity (the oracle)."""
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import os

KEY = os.urandom(16)
IV = os.urandom(16)
SECRET = b"the secret flag is: padding_oracles_are_dangerous!!"

BLOCK = 16


def encrypt() -> bytes:
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    return IV + cipher.encrypt(pad(SECRET, BLOCK))


def padding_oracle(ciphertext: bytes) -> bool:
    """Oracle: True if the padding after decryption is valid.

    This is the leak — a real server should never reveal this.
    """
    iv, ct = ciphertext[:BLOCK], ciphertext[BLOCK:]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    try:
        unpad(cipher.decrypt(ct), BLOCK)
        return True
    except (ValueError, KeyError):
        return False


if __name__ == "__main__":
    ct = encrypt()
    print("ciphertext (IV||C):", ct.hex())
    print("oracle works:", padding_oracle(ct))
