# E-book CCDV-F (PL) — Foundations, do czytania i do audiobooka

- `rozdzialy/*.md` — źródło: 12 plików (wstęp, 10 rozdziałów, zakończenie). Rozdział prowadzi przez kolejne tematy. Przypadki, w większości z banku pytań, stoją zaraz po temacie, którego dotyczą, a rozdział zamyka krótkie „Na koniec rozdziału”.
- `CCDV-F_przygotowanie.epub` — e-book (czytniki, telefon; na Kindle przez „Send to Kindle”).
- `CCDV-F_przygotowanie.md` — cała książka w jednym pliku.
- `audio/*.txt` — czysty tekst per rozdział pod syntezę mowy.
- `audiobook/CCDV-F_audiobook_Marek/` — MP3 i `.m4b`, które tworzy `make_audiobook.py` (poza gitem).

Rozdziały a moduły w aplikacji: 1–2 → moduł 1, 3–4 → moduł 2, 5–6 → moduł 3, 7–8 → moduł 4, 9 → moduł 5. Rozdział 10 (podstawy inżynierii oprogramowania) uzupełnia temat słabo pokryty w modułach.

## Przebudowa

```bash
python build_ebook.py
python make_audiobook.py --engine edge --voice pl-PL-MarekNeural --name CCDV-F_audiobook_Marek
```

Oba skrypty korzystają z kodu w `professional/ebook/` i przyjmują te same opcje. Wymowę poprawia wspólny słownik `LEXICON_PL` z książki Professional, a terminy, których w nim nie ma, dopisuje `LEXICON` w tutejszym `make_audiobook.py`. Nowy angielski termin odsłuchaj i dodaj wpis w jednym z nich tylko wtedy, gdy lektor czyta go źle. Lista sprawdzonych słów: `wymowa_angielskich_slow.md`. Po zmianie tekstu lub słownika syntezowane są tylko zmienione fragmenty.

Zasady pisania rozdziałów i wymagania (edge-tts, mutagen, pillow, ffmpeg) są te same co w książce Professional: `professional/ebook/README.md`. Uwaga: edge-tts wysyła tekst do usługi Microsoft.
