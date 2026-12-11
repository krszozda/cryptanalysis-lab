# Łamanie słabego hasha hasła

**Klasa:** zła funkcja do haseł + brak soli.

## Dlaczego działa

Hasła często są hashowane „szybką" funkcją (MD5, SHA-1, pojedynczy SHA-256),
czasem bez soli. To błąd: te funkcje są projektowane, żeby były **szybkie** —
atakujący liczy miliardy hashy na sekundę i:

- **słownik + reguły** — testuje popularne hasła i ich mutacje,
- **brak soli** — ten sam hash dla wszystkich = jeden atak łamie wiele kont,
  działają też gotowe tęczowe tablice.

## Obrona

Funkcje **wolne i solone**: `bcrypt`, `scrypt`, `argon2id`. Projektowane, żeby
jeden hash kosztował ~100 ms i dużo RAM — bruteforce staje się nieopłacalny.

## Uruchomienie

```bash
python challenge.py   # niesolony sha256 hasla ze slownika
python solve.py       # lamie slownikiem + prostymi regulami
```
