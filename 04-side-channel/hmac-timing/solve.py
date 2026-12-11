"""Odgaduje tag bajt po bajcie mierząc czas odpowiedzi 'serwera'."""
import time
from challenge import insecure_verify, VALID_TAG, TAG_LEN

HEX = "0123456789abcdef"
SAMPLES = 5  # usrednienie dla redukcji szumu


def time_guess(guess: str) -> float:
    best = float("inf")
    for _ in range(SAMPLES):
        t0 = time.perf_counter()
        insecure_verify(guess)
        best = min(best, time.perf_counter() - t0)  # min = najmniej zaszumiony
    return best


def crack_tag() -> str:
    known = ""
    for pos in range(TAG_LEN):
        timings = {}
        for ch in HEX:
            guess = (known + ch).ljust(TAG_LEN, "0")
            timings[ch] = time_guess(guess)
        # poprawny znak przechodzi dalej -> dluzszy czas
        best_char = max(timings, key=timings.get)
        known += best_char
    return known


if __name__ == "__main__":
    print("[*] lamie tag bajt po bajcie (to chwile trwa)...")
    recovered = crack_tag()
    print(f"[+] odzyskany tag: {recovered}")
    print(f"[+] prawdziwy tag: {VALID_TAG}")
    assert recovered == VALID_TAG, "nie zgadza sie (podnies SAMPLES)"
    print("[+] OK — MAC odgadniety bez klucza, samym pomiarem czasu")
