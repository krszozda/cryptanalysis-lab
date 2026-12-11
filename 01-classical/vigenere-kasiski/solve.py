"""Breaks Vigenere with no key: IC for the length, chi^2 for the letters."""
from collections import Counter

# English letter frequencies (a..z), in percent
ENG = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4,
       6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074]


def index_of_coincidence(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    counts = Counter(s)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def guess_key_length(ct: str, max_len: int = 20, threshold: float = 0.06) -> int:
    """Shortest L whose mean column IC clearly exceeds the natural-language
    threshold (~0.065). Plain IC maximization would favor multiples of the
    true length, so we take the first L above the threshold."""
    scores = []
    for L in range(1, max_len + 1):
        cols = ["".join(ct[i::L]) for i in range(L)]
        avg_ic = sum(index_of_coincidence(c) for c in cols) / L
        scores.append((L, avg_ic))
        if avg_ic >= threshold:
            return L
    # fallback: highest IC if nothing crossed the threshold
    return max(scores, key=lambda t: t[1])[0]


def best_shift(column: str) -> int:
    """For a column, find the Caesar shift via chi^2 against English."""
    best_shift, best_chi = 0, float("inf")
    n = len(column)
    for shift in range(26):
        dec = [(ord(ch) - ord("a") - shift) % 26 for ch in column]
        counts = Counter(dec)
        chi = sum((counts.get(i, 0) - n * ENG[i] / 100) ** 2 / (n * ENG[i] / 100)
                  for i in range(26))
        if chi < best_chi:
            best_chi, best_shift = chi, shift
    return best_shift


def crack(ct: str):
    L = guess_key_length(ct)
    key = ""
    for i in range(L):
        col = ct[i::L]
        key += chr(best_shift(col) + ord("a"))
    # decryption
    pt = "".join(
        chr((ord(ch) - ord("a") - (ord(key[i % L]) - ord("a"))) % 26 + ord("a"))
        for i, ch in enumerate(ct)
    )
    return key, pt


if __name__ == "__main__":
    from challenge import vigenere_encrypt, PLAINTEXT, KEY
    ct = vigenere_encrypt(PLAINTEXT, KEY)
    key, pt = crack(ct)
    print(f"[+] recovered key: {key}")
    print(f"[+] plaintext:     {pt[:80]}...")
    assert key == KEY, "key does not match"
    print("[+] OK")
