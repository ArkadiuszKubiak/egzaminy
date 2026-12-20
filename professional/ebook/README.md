# E-book CCDV-P (PL) — wersja do czytania i do audiobooka

- `rozdzialy/*.md` — źródło: 10 rozdziałów (wstęp, 8 domen, zakończenie). Każdy rozdział domeny ma części: wykład, pułapki, scenariusze, powtórka.
- `CCDV-P_przygotowanie.epub` — e-book (czytniki, telefon; na Kindle przez „Send to Kindle”).
- `CCDV-P_przygotowanie.md` — cała książka w jednym pliku.
- `audio/*.txt` — czysty tekst per rozdział pod syntezę mowy: bez tabel, kodu, symboli i znaczników; nagłówki zakończone kropką (pauza lektora), akapity oddzielone pustą linią.

Po edycji rozdziałów przebuduj wszystko: `python build_ebook.py`.

## Zasady pisania (żeby audio brzmiało dobrze)

Pełne zdania, bez list, tabel, kodu i ukośników. Liczby w treści słownie, gdy mają znaczenie (np. „czterysta dwadzieścia dziewięć”). Angielski termin + polskie objaśnienie przy pierwszym użyciu.

## Jak zrobić audiobook

Każdy plik `audio/NN_*.txt` to jeden rozdział, czyli jedna ścieżka. Przykładowo:

- **edge-tts** (darmowe, głosy neuronowe Microsoft, w tym polskie):
  `pip install edge-tts` i potem dla każdego pliku:
  `edge-tts --voice pl-PL-MarekNeural --file audio/01_integracja_niezawodnosc.txt --write-media 01.mp3`
  (głos żeński: `pl-PL-ZofiaNeural`).
- **ElevenLabs / inne usługi TTS**: wklej lub wgraj pliki `.txt` rozdział po rozdziale.

Pamiętaj, że usługi TTS w chmurze wysyłają tekst do zewnętrznego dostawcy.
