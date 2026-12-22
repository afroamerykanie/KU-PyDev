"""Lab 12 – Zadanie 5 (☆, dodatkowe): Walidator numeru PESEL z hierarchią wyjątków.

PESEL: RRMMDDPPPPK
  - cyfra kontrolna K = (10 - (Σ cyfra_i · waga_i) mod 10) mod 10, wagi 1,3,7,9,1,3,7,9,1,3
  - miesiąc koduje stulecie: 1–12 -> 1900, 21–32 -> 2000, 41–52 -> 2100, 61–72 -> 2200, 81–92 -> 1800
  - 10. cyfra: parzysta -> kobieta ("K"), nieparzysta -> mężczyzna ("M")
"""
from datetime import date

WEIGHTS = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]


class PeselError(ValueError):
    """Bazowy wyjątek dla błędnego numeru PESEL."""


# TODO: zdefiniuj PeselLengthError, PeselDigitsError, PeselChecksumError dziedziczące po PeselError

class PeselError(ValueError):
    """Bazowy wyjątek dla błędnego numeru PESEL."""


class PeselLengthError(PeselError):
    """Zła długość numeru."""


class PeselDigitsError(PeselError):
    """Numer zawiera znaki inne niż cyfry."""


class PeselChecksumError(PeselError):
    """Zła cyfra kontrolna."""

def validate(pesel):
    """Zwraca True albo zgłasza odpowiedni wyjątek (długość, cyfry, suma kontrolna)."""
    if len(pesel) != 11:
        raise PeselLengthError("PESEL musi mieć 11 znaków")
    if not (pesel.isascii() and pesel.isdigit()):
        raise PeselDigitsError("PESEL może zawierać tylko cyfry")

    total = sum(int(digit) * weight for digit, weight in zip(pesel, WEIGHTS))
    control = (10 - total % 10) % 10
    if control != int(pesel[10]):
        raise PeselChecksumError("Błędna cyfra kontrolna")
    return True


def birth_date(pesel):
    """Data urodzenia zakodowana w numerze."""
    validate(pesel)
    year = int(pesel[0:2])
    month_code = int(pesel[2:4])
    day = int(pesel[4:6])

    centuries = [1900, 2000, 2100, 2200, 1800]
    century = centuries[month_code // 20]
    month = month_code % 20

    try:
        return date(century + year, month, day)
    except ValueError:
        raise PeselError("PESEL zawiera niepoprawną datę") from None


def sex(pesel):
    """ "K" albo "M"."""
    validate(pesel)
    return "K" if int(pesel[9]) % 2 == 0 else "M"
