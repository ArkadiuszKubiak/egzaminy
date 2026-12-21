# E-book CCDV-F (PL) — Foundations, do czytania i do audiobooka

- `rozdzialy/*.md` — źródło: 12 plików (wstęp, 10 rozdziałów, zakończenie). Każdy rozdział ma części: wykład, pułapki, scenariusze, powtórka.
- `CCDV-F_przygotowanie.epub` — e-book (czytniki, telefon; na Kindle przez „Send to Kindle”).
- `CCDV-F_przygotowanie.md` — cała książka w jednym pliku.
- `audio/*.txt` — czysty tekst per rozdział pod syntezę mowy.
- `audiobook/CCDV-F_audiobook_Marek/` — gotowe MP3 i `.m4b` (poza gitem).

Rozdziały a moduły w aplikacji: 1–2 → moduł 1, 3–4 → moduł 2, 5–6 → moduł 3, 7–8 → moduł 4, 9 → moduł 5. Rozdział 10 (podstawy inżynierii oprogramowania) uzupełnia temat słabo pokryty w modułach.

## Przebudowa

```bash
python build_ebook.py
python make_audiobook.py --engine edge --voice pl-PL-MarekNeural --name CCDV-F_audiobook_Marek
```

Oba skrypty korzystają z kodu w `professional/ebook/` i przyjmują te same opcje. Wymowę terminów, których nie ma w książce Professional, poprawia słownik `LEXICON` w `make_audiobook.py`. Po zmianie tekstu lub słownika syntezowane są tylko zmienione fragmenty.

Zasady pisania rozdziałów i wymagania (edge-tts, mutagen, pillow, ffmpeg): `professional/ebook/README.md`. Uwaga: edge-tts wysyła tekst do usługi Microsoft.
