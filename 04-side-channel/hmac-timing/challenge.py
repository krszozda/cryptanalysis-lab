"""A 'server' verifying a tag non-constant-time — a leak via timing."""
import hmac
import hashlib
import os
import time

SECRET_KEY = os.urandom(16)
MESSAGE = b"transfer:1000:to:attacker"

# the correct tag, which the attacker does NOT know
VALID_TAG = hmac.new(SECRET_KEY, MESSAGE, hashlib.sha256).hexdigest()
TAG_LEN = len(VALID_TAG)


def insecure_verify(candidate: str) -> bool:
    """Vulnerable: returns False at the first difference, with per-byte time."""
    if len(candidate) != TAG_LEN:
        return False
    for i in range(TAG_LEN):
        if candidate[i] != VALID_TAG[i]:
            return False
        time.sleep(0.0005)  # teaching amplification of the timing signal
    return True


if __name__ == "__main__":
    print(f"message: {MESSAGE}")
    print(f"tag length to guess: {TAG_LEN} hex chars")
    print("(the tag is secret; the attacker only has insecure_verify)")
