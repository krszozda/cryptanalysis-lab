"""'Serwer' AES-CBC, który zdradza poprawność paddingu PKCS#7 (wyrocznia)."""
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
    """Wyrocznia: True jesli padding po deszyfracji jest poprawny.

    To jest ten wyciek — prawdziwy serwer nie powinien tego ujawniac.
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
    print("szyfrogram (IV||C):", ct.hex())
    print("wyrocznia dziala:", padding_oracle(ct))
