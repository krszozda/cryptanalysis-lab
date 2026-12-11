# Powtórzony nonce w trybie strumieniowym (CTR)

**Klasa:** katastrofalny błąd implementacji — najczęstszy realny atak na
poprawny szyfr blokowy.

## Dlaczego działa

Tryby strumieniowe (CTR, GCM, a także szyfry jak RC4/ChaCha) szyfrują tak:

```
ciphertext = plaintext XOR keystream(key, nonce)
```

Keystream zależy **tylko** od klucza i nonce. Jeśli ten sam `(key, nonce)`
użyjemy dwa razy, dostajemy ten sam keystream. Wtedy:

```
C1 XOR C2 = (P1 XOR KS) XOR (P2 XOR KS) = P1 XOR P2
```

Keystream znika. Zostaje XOR dwóch tekstów jawnych — a to łamie się
analizą (crib-dragging) lub, jeśli znamy jeden z tekstów, natychmiast:
`P2 = (C1 XOR C2) XOR P1`.

To nie jest słabość AES. To słabość użycia AES ze stałym nonce.

## Uruchomienie

```bash
pip install pycryptodome
python challenge.py   # dwa szyfrogramy z tym samym nonce
python solve.py       # odzyskuje drugi tekst znając fragment pierwszego
```
