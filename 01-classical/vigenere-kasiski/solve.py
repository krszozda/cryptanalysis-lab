"""Łamie Vigenère bez znajomości klucza: IC do długości, chi^2 do liter."""
from collections import Counter

# częstości liter angielskich (a..z), w procentach
ENG = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4,
       6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074]


def index_of_coincidence(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    counts = Counter(s)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def guess_key_length(ct: str, max_len: int = 20, threshold: float = 0.06) -> int:
    """Najkrótsze L, dla którego średni IC kolumn wyraźnie przekracza próg
    języka naturalnego (~0.065). Czysta maksymalizacja IC faworyzowałaby
    wielokrotności prawdziwej długości, więc bierzemy pierwsze L nad progiem."""
    scores = []
    for L in range(1, max_len + 1):
        cols = ["".join(ct[i::L]) for i in range(L)]
        avg_ic = sum(index_of_coincidence(c) for c in cols) / L
        scores.append((L, avg_ic))
        if avg_ic >= threshold:
            return L
    # fallback: najwyższy IC, gdyby nic nie przekroczyło progu
    return max(scores, key=lambda t: t[1])[0]


def best_shift(column: str) -> int:
    """Dla kolumny znajdź przesunięcie Cezara metodą chi^2 wzgl. angielskiego."""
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
    # deszyfracja
    pt = "".join(
        chr((ord(ch) - ord("a") - (ord(key[i % L]) - ord("a"))) % 26 + ord("a"))
        for i, ch in enumerate(ct)
    )
    return key, pt


if __name__ == "__main__":
    from challenge import vigenere_encrypt, PLAINTEXT, KEY
    ct = vigenere_encrypt(PLAINTEXT, KEY)
    key, pt = crack(ct)
    print(f"[+] odzyskany klucz: {key}")
    print(f"[+] tekst jawny:     {pt[:80]}...")
    assert key == KEY, "klucz się nie zgadza"
    print("[+] OK")
