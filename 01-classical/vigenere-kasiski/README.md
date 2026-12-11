# Vigenère — Kasiski + indeks koincydencji

**Klasa:** kryptanaliza statystyczna szyfru polialfabetycznego.

## Dlaczego działa

Vigenère to szyfr Cezara z kluczem powtarzanym cyklicznie. Jeśli znamy
długość klucza `L`, to co `L`-ta litera jest szyfrowana tym samym
przesunięciem — czyli rozpada się na `L` niezależnych szyfrów Cezara, a każdy
łamiemy analizą częstości liter.

Długość klucza znajdujemy na dwa sposoby:
- **test Kasiskiego** — powtarzające się ciągi w szyfrogramie pojawiają się w
  odległościach będących wielokrotnością `L`; NWD tych odległości zdradza `L`,
- **indeks koincydencji (IC)** — dla prawidłowego `L` kolumny mają IC bliski
  wartości dla języka naturalnego (~0.065 dla angielskiego), a nie ~0.038
  (losowy).

## Uruchomienie

```bash
python challenge.py   # wypisuje szyfrogram
python solve.py       # odzyskuje klucz i tekst jawny
```
