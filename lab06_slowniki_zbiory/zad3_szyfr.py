# Lab 06 – Zadanie 3 (★): Szyfr słownikowy (szyfr Cezara)
#
# Zbuduj SŁOWNIK, który każdej literze a–z przypisuje literę o 3 pozycje dalej:
#     {"a": "d", "b": "e", ..., "x": "a", "y": "b", "z": "c"}
# oraz słownik odwrotny do deszyfrowania.
#
# Program wczytuje tryb ("s" – szyfruj, "d" – deszyfruj) i tekst.
# Tekst zamień na małe litery; znaki spoza a–z (spacje, cyfry, ą, ę…) przepisz bez zmian.
#     s, "Ala ma kota"   ->  dod pd nrwd
#
# Wskazówki: alfabet masz w stałej ALPHABET; indeks (i + SHIFT) % 26 „zawija” alfabet.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
SHIFT = 3

# TODO: Twój kod poniżej

szyfr = {}
deszyfr = {}

for i, litera in enumerate(ALPHABET):
    szyfr[litera] = ALPHABET[(i + SHIFT) % len(ALPHABET)]
    deszyfr[litera] = ALPHABET[(i - SHIFT) % len(ALPHABET)]

tryb = input().strip().lower()
tekst = input().lower()

if tryb == "s":
    slownik = szyfr
elif tryb == "d":
    slownik = deszyfr
else:
    slownik = {}

wynik = ""

for znak in tekst:
    wynik += slownik.get(znak, znak)

print(wynik)