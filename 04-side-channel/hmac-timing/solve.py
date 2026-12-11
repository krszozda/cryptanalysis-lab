"""Guesses the tag byte by byte by timing the 'server' response."""
import time
from challenge import insecure_verify, VALID_TAG, TAG_LEN

HEX = "0123456789abcdef"
SAMPLES = 5  # averaging to reduce noise


def time_guess(guess: str) -> float:
    best = float("inf")
    for _ in range(SAMPLES):
        t0 = time.perf_counter()
        insecure_verify(guess)
        best = min(best, time.perf_counter() - t0)  # min = least noisy
    return best


def crack_tag() -> str:
    known = ""
    for pos in range(TAG_LEN):
        timings = {}
        for ch in HEX:
            guess = (known + ch).ljust(TAG_LEN, "0")
            timings[ch] = time_guess(guess)
        # the correct char goes one byte deeper -> longer time
        best_char = max(timings, key=timings.get)
        known += best_char
    return known


if __name__ == "__main__":
    print("[*] cracking the tag byte by byte (takes a moment)...")
    recovered = crack_tag()
    print(f"[+] recovered tag: {recovered}")
    print(f"[+] real tag:      {VALID_TAG}")
    assert recovered == VALID_TAG, "does not match (raise SAMPLES)"
    print("[+] OK — MAC guessed without the key, by timing alone")
