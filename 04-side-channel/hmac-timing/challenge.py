"""'Serwer' weryfikujący tag niestałoczasowo — wyciek przez timing."""
import hmac
import hashlib
import os
import time

SECRET_KEY = os.urandom(16)
MESSAGE = b"transfer:1000:to:attacker"

# poprawny tag, którego atakujący NIE zna
VALID_TAG = hmac.new(SECRET_KEY, MESSAGE, hashlib.sha256).hexdigest()
TAG_LEN = len(VALID_TAG)


def insecure_verify(candidate: str) -> bool:
    """Podatne: zwraca False na pierwszej roznicy, z czasem per bajt."""
    if len(candidate) != TAG_LEN:
        return False
    for i in range(TAG_LEN):
        if candidate[i] != VALID_TAG[i]:
            return False
        time.sleep(0.0005)  # dydaktyczne wzmocnienie sygnalu timingowego
    return True


if __name__ == "__main__":
    print(f"wiadomosc: {MESSAGE}")
    print(f"dlugosc taga do odgadniecia: {TAG_LEN} znakow hex")
    print("(tag jest tajny; atakujacy ma tylko insecure_verify)")
