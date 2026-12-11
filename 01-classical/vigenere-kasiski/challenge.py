"""Generates a Vigenere ciphertext. Task: recover the key and plaintext."""

PLAINTEXT = (
    "the art of breaking a cipher is really the art of finding the mistake "
    "that the designer did not see and once you see the pattern you cannot "
    "unsee it so you keep staring at the ciphertext until the key falls out "
    "of the statistics all by itself like a stone out of a loose wall"
).replace(" ", "")

KEY = "shadow"


def vigenere_encrypt(text: str, key: str) -> str:
    out = []
    for i, ch in enumerate(text):
        shift = ord(key[i % len(key)]) - ord("a")
        out.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
    return "".join(out)


if __name__ == "__main__":
    ct = vigenere_encrypt(PLAINTEXT, KEY)
    print(ct)
