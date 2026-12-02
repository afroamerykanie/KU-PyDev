# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej

while True:
    polecenie = input().split()

    if not polecenie:
        continue

    if polecenie[0] == "koniec":
        break

    elif polecenie[0] == "dodaj":
        imie = polecenie[1]
        telefon = polecenie[2]
        contacts[imie] = telefon
        print(f"Zapisano {imie}")

    elif polecenie[0] == "szukaj":
        imie = polecenie[1]
        if imie in contacts:
            print(contacts[imie])
        else:
            print("Brak kontaktu")

    elif polecenie[0] == "usuń":
        imie = polecenie[1]
        if imie in contacts:
            del contacts[imie]
        else:
            print("Brak kontaktu")

    elif polecenie[0] == "lista":
        for imie, telefon in sorted(contacts.items()):
            print(f"{imie}: {telefon}")