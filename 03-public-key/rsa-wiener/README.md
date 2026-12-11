# RSA — atak Wienera (zbyt mały wykładnik prywatny d)

**Klasa:** matematyczny atak na RSA ze złym doborem parametrów.

## Dlaczego działa

Jeśli wykładnik prywatny `d` jest mały (`d < N^0.25 / 3`), to ułamek `e/N`
jest bardzo bliski `k/d` dla pewnego `k`. **Rozwinięcie w ułamek łańcuchowy**
`e/N` zawiera `k/d` jako jeden ze swoich zbieżników (convergents). Testujemy
kolejne zbieżniki — dla właściwego odzyskujemy `d`.

Ludzie wybierają małe `d`, żeby przyspieszyć deszyfrację. To pułapka:
mały `d` = złamane RSA niezależnie od wielkości `N`.

## Uruchomienie

```bash
python challenge.py   # publikuje (N, e) z malym d
python solve.py       # odzyskuje d z ulamka lancuchowego e/N
```
