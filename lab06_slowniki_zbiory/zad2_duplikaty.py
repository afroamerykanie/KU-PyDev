# Lab 06 – Zadanie 2 (★): Usuwanie duplikatów
#
# Program wczytuje słowa oddzielone spacjami i wypisuje DOKŁADNIE
# (dla danych  a b a c b a):
#     Bez duplikatów: a b c                   <- kolejność pierwszych wystąpień
#     Usunięto: 3                             <- ile słów odrzucono
#     Unikalne (alfabetycznie): a b c         <- zbiór (set) posortowany
#
# Wskazówka: do pilnowania „czy już widziałem to słowo” użyj zbioru seen = set().
# Sprawdzanie  x in seen  w zbiorze jest dużo szybsze niż w liście.

# TODO: Twój kod poniżej

slowa = input().split()

seen = set()
bez_duplikatow = []

for slowo in slowa:
    if slowo not in seen:
        seen.add(slowo)
        bez_duplikatow.append(slowo)

usunieto = len(slowa) - len(bez_duplikatow)

print("Bez duplikatów:", " ".join(bez_duplikatow))
print("Usunięto:", usunieto)
print("Unikalne (alfabetycznie):", " ".join(sorted(seen)))