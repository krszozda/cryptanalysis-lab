# Padding oracle (CBC)

**Klasa:** wyciek przez komunikat błędu — odszyfrowanie całego tekstu **bez
klucza**, mając tylko odpowiedź „padding poprawny / niepoprawny".

## Dlaczego działa

W trybie CBC deszyfracja to:

```
P[i] = D(C[i]) XOR C[i-1]
```

Jeśli serwer po deszyfracji sprawdza padding (PKCS#7) i **różnie reaguje** na
zły padding (wyjątek, inny kod błędu, inny czas), dostajemy „wyrocznię".
Atakujący manipuluje bajtami poprzedniego bloku `C[i-1]` i obserwuje, kiedy
padding staje się poprawny. To zdradza `D(C[i])` bajt po bajcie, a stąd
`P[i] = D(C[i]) XOR (prawdziwy C[i-1])`.

Ani razu nie potrzebujemy klucza. Wystarczy, że serwer zdradza poprawność
paddingu. Klasyczny atak Vaudenaya (2002), realnie: POODLE, Lucky13, wiele API.

## Obrona

Encrypt-then-MAC i weryfikacja MAC **przed** deszyfracją; jednolite błędy;
AEAD (AES-GCM). Nigdy nie zdradzaj, czy problem był w paddingu.

## Uruchomienie

```bash
pip install pycryptodome   # albo uzyj ../../.venv
python solve.py            # odzyskuje tekst jawny przez wyrocznie
```
