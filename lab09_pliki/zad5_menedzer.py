"""Lab 09 – Zadanie 5 (☆, dodatkowe): Menedżer plików (pathlib)."""
from pathlib import Path


def find_by_extension(folder, extension):
    """Posortowana lista NAZW plików z danym rozszerzeniem (bez względu na wielkość liter).

    Wskazówki: Path(folder).iterdir(), p.is_file(), p.suffix.lower(), p.name
    """
    ext = extension.lower()
    if not ext.startswith("."):
        ext = "." + ext
    return sorted(
        p.name
        for p in Path(folder).iterdir()
        if p.is_file() and p.suffix.lower() == ext
    )


def organize(folder):
    """Przenosi pliki do podfolderów nazwanych od rozszerzenia (małymi literami, bez kropki).

    Pliki bez rozszerzenia trafiają do folderu "inne".
    Zwraca słownik: nazwa_podfolderu -> liczba przeniesionych plików.
    Wskazówki: (folder / "txt").mkdir(exist_ok=True), p.rename(nowa_ścieżka)
    """
    folder = Path(folder)
    counts = {}
    for p in list(folder.iterdir()):          # list(), bo w trakcie tworzymy podfoldery
        if not p.is_file():
            continue
        name = p.suffix.lower().lstrip(".") or "inne"
        target = folder / name
        target.mkdir(exist_ok=True)
        p.rename(target / p.name)
        counts[name] = counts.get(name, 0) + 1
    return counts
