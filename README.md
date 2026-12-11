# cryptanalysis-lab

Zestaw samodzielnych challenge'y do nauki **kryptanalizy** — jak i dlaczego
łamie się szyfry oraz, częściej, ich implementacje. Materiał edukacyjny /
CTF-owy.

Każdy challenge jest niezależny i ma ten sam układ:

```
<kategoria>/<nazwa>/
  README.md     # na czym polega atak, dlaczego działa, jak go uruchomić
  challenge.py  # generuje podatny artefakt (szyfrogram / podpis / klucz)
  solve.py      # exploit — odzyskuje sekret
```

Zasada: `challenge.py` **sam generuje** wszystkie materiały (klucze, dane).
Nic nie zależy od zewnętrznych, cudzych systemów.

## Kategorie

| Kat | Co | Przykłady |
|-----|----|-----------|
| `01-classical`   | szyfry historyczne                 | Vigenère (Kasiski, indeks koincydencji) |
| `02-symmetric`   | nowoczesne blokowe i tryby pracy   | powtórzony nonce w CTR, padding oracle (CBC) |
| `03-public-key`  | RSA / ECC                          | atak Wienera (małe `d`) |
| `04-side-channel`| wyciek przez czas/pamięć           | timing attack na porównanie HMAC |
| `05-passwords`   | hashe haseł                        | łamanie słabego, niesolonego hasha |
| `06-blockchain`  | kryptografia łańcuchów             | powtórzony nonce w ECDSA (secp256k1) |

## Uruchomienie

```bash
cd 01-classical/vigenere-kasiski
python challenge.py   # tworzy artefakt
python solve.py       # łamie go
```

Zależności: patrz `requirements.txt`. Część challenge'y używa czystego
Pythona; cięższe (ECDSA, RSA) korzystają z `pycryptodome` / `ecdsa`.

## Zakres i etyka

To repo służy **nauce**. Wszystkie materiały są generowane lokalnie.

- ✅ łamanie szyfrów/kluczy, które sam wygenerowałeś,
- ✅ reprodukcja znanych klas ataków (nonce reuse, Wiener, padding oracle),
- ✅ CTF, badania, własne systemy (lub z wyraźną zgodą właściciela).
- ❌ atakowanie cudzych systemów, skanowanie żywych portfeli/kluczy,
  wykorzystywanie podatności poza zgodą.

### O „łamaniu" blockchaina — uczciwie

Kryptografii Bitcoina / Ethereuma / Cardano **nie da się złamać** dostępnymi
metodami — to ten sam, dobrze przebadany ECDSA/EdDSA i Keccak co wszędzie.
Środki giną przez **błędy implementacji i człowieka**, nie przez złamanie
szyfru. Dlatego `06-blockchain` reprodukuje realne klasy błędów (np. powtórzony
nonce w podpisie) na **własnych, wygenerowanych kluczach** — uczysz się
dokładnie mechanizmu, który opróżnia portfele, nie dotykając cudzych.

## Licencja

MIT — patrz `LICENSE`.
