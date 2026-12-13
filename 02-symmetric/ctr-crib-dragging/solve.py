"""Crib-dragging on a two-time pad — no known plaintext.

Given x = C1 XOR C2 = P1 XOR P2, we drag a probable word (a "crib") across
every offset of x. At offset `p`, `x[p:p+len] XOR crib` equals whatever sits
at that position in the OTHER message. If the crib is really present in one
message at `p`, the result is readable English from the other message; at
wrong offsets it's almost always garbage.

The hard part is telling the true placement from the false ones. A single
common letter count is not enough ("etota" looks letter-rich but is nonsense).
We score with English **bigram** frequencies, which reward real letter pairs,
and we only commit a placement when its score clearly beats the runner-up
(a margin) — exactly the judgement a human makes dragging by eye.
"""
from challenge import get_ciphertexts
import math

# words we'd guess appear in *some* English message. Longer, rarer cribs give
# cleaner, less ambiguous hits.
CRIBS = [b"attack", b"please", b"remember", b"eastern", b"coffee", b"guards",
         b"bread", b" the ", b" and "]

# approximate English bigram frequencies (per-mille), top pairs. Everything
# not listed gets a small floor, so nonsense pairs are penalised.
_BIGRAMS = {
    "th": 27, "he": 23, "in": 20, "er": 20, "an": 16, "re": 14, "on": 13,
    "at": 12, "en": 11, "nd": 11, "ti": 11, "es": 11, "or": 10, "te": 10,
    "of": 10, "ed": 9, "is": 9, "it": 9, "al": 9, "ar": 9, "st": 9, "to": 9,
    "nt": 9, "ng": 9, "se": 8, "ha": 8, "as": 8, "ou": 8, "io": 7, "le": 7,
    "ve": 7, "co": 7, "me": 7, "de": 7, "hi": 7, "ri": 7, "ro": 7, "ic": 7,
    "ne": 6, "ea": 6, "ra": 6, "ce": 6, "li": 6, "ch": 6, "ll": 6, "be": 6,
    "ma": 6, "si": 5, "om": 5, "ur": 5, "ca": 5, "el": 5, "ta": 5, "la": 5,
    "ns": 5, "di": 5, "fo": 5, "ho": 5, "pe": 5, "ec": 5, "pr": 5, "no": 5,
    "ct": 5, "us": 5, "ac": 5, "ot": 5, "il": 5, "tr": 5, "ly": 4, "nc": 4,
    "et": 4, "ut": 4, "ss": 4, "so": 4, "rs": 4, "un": 4, "lo": 4, "wa": 4,
    "ge": 4, "ie": 4, "wh": 4, "ee": 4, "wi": 4, "em": 4, "ad": 4, "ol": 4,
    "rd": 3, "ai": 3, "da": 3, "gu": 2, "ff": 2,
}
_FLOOR = math.log(0.2 / 1000.0)


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def bigram_score(frag: bytes) -> float:
    """Mean log-frequency of letter bigrams. -inf if any byte is unprintable."""
    if any(b < 0x20 or b > 0x7e for b in frag):
        return -math.inf
    s = frag.decode().lower()
    total, pairs = 0.0, 0
    for i in range(len(s) - 1):
        a, b = s[i], s[i + 1]
        if a == " " or b == " ":
            total += math.log(20 / 1000.0)   # word boundaries are common
        elif a.isalpha() and b.isalpha():
            total += math.log(_BIGRAMS.get(a + b, 0.2) / 1000.0)
        else:
            total += _FLOOR
        pairs += 1
    return total / pairs if pairs else -math.inf


def drag(x: bytes, crib: bytes):
    """All placements as (offset, revealed_fragment, score)."""
    return [(p, xor(x[p:p + len(crib)], crib), bigram_score(xor(x[p:p + len(crib)], crib)))
            for p in range(len(x) - len(crib) + 1)]


def confident_hit(x: bytes, crib: bytes, margin: float = 0.6):
    """Best placement, but only if it clearly beats the runner-up."""
    ranked = sorted(drag(x, crib), key=lambda t: t[2], reverse=True)
    if len(ranked) < 2:
        return ranked[0] if ranked else None
    best, second = ranked[0], ranked[1]
    return best if best[2] - second[2] >= margin else None


def reconstruct(x: bytes):
    """Commit bytes from confident, non-conflicting crib hits.

    A crib at `p` is symmetric: it may sit in MSG1 (revealing MSG2) or vice
    versa. x is symmetric, so we fill both buffers and never overwrite a cell
    already committed by an earlier, equally-confident hit.
    """
    p1 = [None] * len(x)
    p2 = [None] * len(x)
    committed = []
    for crib in CRIBS:
        hit = confident_hit(x, crib)
        if not hit:
            continue
        p, revealed, score = hit
        committed.append((crib, p, revealed, score))
        for i, (cb, rb) in enumerate(zip(crib, revealed)):
            if p1[p + i] is None:
                p1[p + i], p2[p + i] = cb, rb

    def render(buf):
        return "".join(chr(b) if b else "." for b in buf)
    return render(p1), render(p2), committed


if __name__ == "__main__":
    c1, c2 = get_ciphertexts()
    x = xor(c1, c2)

    a, b, committed = reconstruct(x)
    print("[*] confident crib hits:\n")
    for crib, p, revealed, score in committed:
        print(f"  {crib!r:12} @ off {p:>2}  reveals {revealed!r}  (score {score:+.2f})")

    print("\n[+] reconstructed (one message per line; '.' = still unknown):")
    print("   ", a)
    print("   ", b)

    # self-check: every committed byte-PAIR must match the true plaintexts
    # (we don't know which message owns which crib, so we compare the pair)
    from challenge import MSG1, MSG2
    recovered = 0
    for i, (ca, cb) in enumerate(zip(a, b)):
        if ca != "." and cb != ".":
            got = tuple(sorted((ord(ca), ord(cb))))
            want = tuple(sorted((MSG1[i], MSG2[i])))
            assert got == want, f"mismatch at byte {i}: {got} != {want}"
            recovered += 1
    print(f"\n[+] OK — {recovered} byte-pairs recovered, all consistent with "
          f"the real plaintexts, with zero known plaintext")
