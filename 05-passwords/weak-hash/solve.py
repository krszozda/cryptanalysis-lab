"""Cracks an unsalted SHA-256 with a dictionary + simple mutation rules."""
import hashlib
import itertools
from challenge import LEAKED_HASH

BASE_WORDS = ["password", "summer", "winter", "spring", "autumn",
              "letmein", "dragon", "monkey", "qwerty"]
YEARS = [str(y) for y in range(2020, 2027)]
SUFFIXES = ["", "!", "@", "123", "#"]


def candidates():
    for word in BASE_WORDS:
        for cased in {word, word.capitalize(), word.upper()}:
            for year in [""] + YEARS:
                for suf in SUFFIXES:
                    yield f"{cased}{year}{suf}"


def crack(target_hash: str):
    for cand in candidates():
        if hashlib.sha256(cand.encode()).hexdigest() == target_hash:
            return cand
    return None


if __name__ == "__main__":
    found = crack(LEAKED_HASH)
    print(f"[+] cracked password: {found}")
    assert found == "Summer2024!", "does not match"
    print("[+] OK — the fast unsalted hash fell in a fraction of a second")
