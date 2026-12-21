"""Buduje e-book CCDV-F (Foundations) z rozdziałów w rozdzialy/*.md.

Korzysta z kodu w professional/ebook/build_ebook.py, zmienia tylko tytuł i katalogi.
Wynik: CCDV-F_przygotowanie.epub, CCDV-F_przygotowanie.md, audio/*.txt

Uruchomienie:  python build_ebook.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "professional" / "ebook"))
import build_ebook as book  # noqa: E402

book.HERE = HERE
book.SRC = HERE / "rozdzialy"
book.AUDIO = HERE / "audio"
book.TITLE = "Claude Certified Developer – Foundations. Przygotowanie do egzaminu"
book.SHORT = "CCDV-F_przygotowanie"

if __name__ == "__main__":
    book.main()
