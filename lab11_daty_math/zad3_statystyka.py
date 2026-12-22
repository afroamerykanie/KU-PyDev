"""Lab 11 – Zadanie 3 (★): Statystyka opisowa z modułem math.

Napisz funkcje SAMODZIELNIE (bez modułu statistics) – testy porównają je ze statistics.
"""
import math


def mean(values):
    """Średnia arytmetyczna."""
    return sum(values) / len(values)


def median(values):
    """Mediana: środkowy element posortowanych danych, a dla parzystej liczby – średnia dwóch środkowych.

    NIE zmieniaj listy wejściowej (użyj sorted, nie sort).
    """
    sorted_values = sorted(values)
    n = len(sorted_values)
    if n == 0:
        raise ValueError("Lista wartości jest pusta")
    if n % 2 == 1:
        return sorted_values[n // 2]
    else:
        mid1 = sorted_values[n // 2 - 1]
        mid2 = sorted_values[n // 2]
        return (mid1 + mid2) / 2


def std_dev(values):
    """Odchylenie standardowe z PRÓBY:  sqrt( Σ(x - średnia)² / (n - 1) ).  Użyj math.sqrt."""
    if len(values) < 2:
        raise ValueError("Potrzebne co najmniej dwie wartości")
    m = mean(values)
    squared_diffs = [(x - m) ** 2 for x in values]
    return math.sqrt(sum(squared_diffs) / (len(values) - 1))
