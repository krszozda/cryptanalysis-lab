# Timing attack na porównanie MAC

**Klasa:** side-channel — klucz/token wycieka przez **czas** wykonania, nie
przez dane.

## Dlaczego działa

Naiwne porównanie bajt po bajcie (jak `==` na stringach w większości języków)
**kończy się na pierwszej różnicy**. Czas zależy więc od tego, ile
początkowych bajtów się zgadza. Atakujący, zgadując tag bajt po bajcie i
mierząc czas odpowiedzi serwera, odgaduje poprawny MAC/token bez znajomości
klucza — bajt, który trwa odrobinę dłużej, jest poprawny.

To realny atak (np. Keyczar 2009, wiele API z `hmac == user_input`).

## Obrona

Porównanie **stałoczasowe**: `hmac.compare_digest()` w Pythonie,
`crypto/subtle.ConstantTimeCompare` w Go. Zawsze przejrzyj wszystkie bajty.

## Uruchomienie

```bash
python challenge.py   # "serwer" z podatnym, wolnym porownaniem
python solve.py       # odgaduje tag bajt po bajcie mierzac czas
```

Uwaga: timing na zwykłym PC jest zaszumiony — challenge sztucznie wzmacnia
różnicę (`sleep` per bajt), żeby atak był powtarzalny dydaktycznie.
