# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej

pierwsza = set(input().split())
druga = set(input().split())

wspolni = sorted(pierwsza & druga)
wszyscy = sorted(pierwsza | druga)
tylko_pierwszej = sorted(pierwsza - druga)
tylko_jednej = sorted(pierwsza ^ druga)

print("Wspólni:", ", ".join(wspolni))
print("Wszyscy:", ", ".join(wszyscy))
print("Tylko pierwszej osoby:", ", ".join(tylko_pierwszej))
print("Tylko jednej z osób:", ", ".join(tylko_jednej))