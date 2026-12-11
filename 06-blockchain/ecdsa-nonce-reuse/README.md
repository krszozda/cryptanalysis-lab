# ECDSA — odzyskanie klucza prywatnego z powtórzonego nonce (secp256k1)

**Klasa:** realny błąd, który opróżniał portfele Bitcoin/Ethereum oraz złamał
podpis firmware'u PlayStation 3.

> ⚠️ To **nie** jest złamanie kryptografii Bitcoina. ECDSA na secp256k1 jest
> bezpieczny. Tu łamiemy **błędną implementację**: podpisanie dwóch różnych
> wiadomości tym samym losowym `k`. Challenge działa na **własnym, lokalnie
> wygenerowanym** kluczu. Nie dotykaj cudzych portfeli — to kradzież, nie nauka.

## Dlaczego działa

Podpis ECDSA wiadomości o haszu `z`:

```
r = (k · G).x   mod n
s = k⁻¹ · (z + r · d)   mod n
```

gdzie `d` to klucz prywatny, `k` to jednorazowy losowy nonce, `n` to rząd
krzywej. Bezpieczeństwo **całkowicie** zależy od tego, że `k` jest losowy i
nieznany. Jeśli podpiszemy dwie różne wiadomości `z1 ≠ z2` tym samym `k`:

```
r jest identyczne w obu podpisach  (bo r zależy tylko od k)
s1 = k⁻¹(z1 + r·d)
s2 = k⁻¹(z2 + r·d)
```

Odejmujemy i wyliczamy `k`, a potem `d`:

```
k = (z1 − z2) · (s1 − s2)⁻¹        mod n
d = (s1·k − z1) · r⁻¹              mod n
```

Dwa podpisy z tym samym `r` = koniec. Klucz prywatny wypada z algebry.

To dokładnie ten błąd pozwolił wyciągnąć klucz podpisujący PS3 (Sony używało
stałego `k`) i opróżnił portfele Bitcoin, gdzie słaby RNG powtarzał `k`.

## Uruchomienie

```bash
pip install ecdsa
python challenge.py   # generuje klucz, podpisuje 2 wiadomości tym samym k
python solve.py       # odzyskuje klucz prywatny z 2 podpisów
```

## Obrona

Używaj **deterministycznego nonce** wg RFC 6979 (`k = HMAC(d, z)`), który
nigdy się nie powtarza dla różnych wiadomości i nie zależy od RNG. Robi tak
każda poważna biblioteka (libsecp256k1 w Bitcoin Core).
