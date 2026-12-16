"""Lab 09 – Zadanie 3 (★): Prosty edytor tekstu."""
from pathlib import Path

def read_text(path):
    """Zwraca całą zawartość pliku albo "" gdy plik nie istnieje."""
    if not Path(path).exists():
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def append_line(path, line):
    """Dopisuje linię na końcu pliku (ze znakiem nowej linii "\\n")."""
    if not Path(path).exists():
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    else:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")


def line_count(path):
    """Liczba linii w pliku (0 dla nieistniejącego)."""
    if not Path(path).exists():
        return 0
    with open(path, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def replace_word(path, old, new):
    """Zamienia w pliku wszystkie wystąpienia tekstu old na new.

    Zapisuje plik z powrotem i zwraca liczbę dokonanych zamian.
    Wskazówka: text.count(old), text.replace(old, new)
    """
    if not Path(path).exists():
        return 0
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    count = text.count(old)
    text = text.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return count


def main():
    path = input("Plik: ")
    while True:
        command = input("[p]okaż, [d]opisz, [z]amień, [k]oniec: ").strip().lower()
        if command == "p":
            print(read_text(path))
        elif command == "d":
            append_line(path, input("Tekst: "))
        elif command == "z":
            count = replace_word(path, input("Co: "), input("Na co: "))
            print(f"Zamieniono: {count}")
        elif command == "k":
            break


if __name__ == "__main__":
    main()
