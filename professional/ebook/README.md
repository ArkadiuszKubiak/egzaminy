# E-book CCDV-P (PL) — wersja do czytania i do audiobooka

- `rozdzialy/*.md` — źródło: 10 rozdziałów (wstęp, 8 domen, zakończenie). Rozdział domeny prowadzi przez kolejne tematy. Przypadki z banku pytań stoją zaraz po temacie, którego dotyczą, a rozdział zamyka krótkie „Na koniec rozdziału”.
- `CCDV-P_przygotowanie.epub` — e-book (czytniki, telefon; na Kindle przez „Send to Kindle”).
- `CCDV-P_przygotowanie.md` — cała książka w jednym pliku.
- `audio/*.txt` — czysty tekst per rozdział pod syntezę mowy: bez tabel, kodu, symboli i znaczników; nagłówki zakończone kropką (pauza lektora), akapity oddzielone pustą linią.

Po edycji rozdziałów przebuduj wszystko: `python build_ebook.py`.

## Zasady pisania (żeby audio brzmiało dobrze)

- Pełne zdania z orzeczeniem, najwyżej około 25 słów. Bez list, tabel, kodu, nawiasów, ukośników i myślników.
- Liczby słownie (np. „czterysta dwadzieścia dziewięć”).
- Każdy temat ma jeden rozdział, w którym jest wytłumaczony. Inne rozdziały najwyżej do niego odsyłają, nie tłumaczą go drugi raz.
- Pojęcie jest wyjaśnione przy pierwszym użyciu. Angielska nazwa pada raz („po angielsku rate limit”), dalej używamy polskiej.
- Błędne odpowiedzi z egzaminu opisujemy przy temacie i mówimy wprost, że są błędne. Sama nazwa błędu, przeczytana na głos, brzmi jak rada.
- Każda część (`##`) zaczyna się od zdania, które łączy ją z poprzednią. Słuchacz nie widzi nagłówków ani odstępów, więc nowy temat trzeba zapowiedzieć słowami.
- Przy wyliczaniu powtarzaj rzeczownik („Druga rzecz to narzędzia”, nie „Druga to narzędzia”).
- Przypadek (`### Przypadek. …`) kończy się pytaniem, a odpowiedź stoi pod nagłówkiem `### Rozwiązanie`. Po rozwiązaniu nie wraca się do wykładu bez nowego nagłówka `##`.
- Nowy angielski termin w tekście odsłuchaj w wykonaniu lektora. Jeśli czyta go źle, dodaj wpis do słownika wymowy `LEXICON_PL` w `make_audiobook.py`.

## Gotowy audiobook (skrypt)

Długość ciszy ustalają `PAUSE` i `PAUSE_BEFORE` w `make_audiobook.py`. Przed nagłówkiem cisza jest dłuższa niż po nim.

`python make_audiobook.py --engine edge --voice pl-PL-MarekNeural --name CCDV-P_audiobook_Marek`
tworzy `audiobook/<nazwa>/`: MP3 per rozdział (tagi, okładka, -18 LUFS) i jeden plik `.m4b` z rozdziałami.
Wymowę angielskich terminów poprawia słownik `LEXICON_PL` w skrypcie. Korzysta z niego także książka Foundations. Po jego zmianie przeliczają się tylko zmienione fragmenty, reszta jest brana z `audiobook/_cache`.
Lokalnie na GPU (XTTS-v2): `.venv_tts/Scripts/python make_audiobook.py --engine xtts --speaker "Damien Black"`.

## Jak zrobić audiobook ręcznie

Każdy plik `audio/NN_*.txt` to jeden rozdział, czyli jedna ścieżka. Przykładowo:

- **edge-tts** (darmowe, głosy neuronowe Microsoft, w tym polskie):
  `pip install edge-tts` i potem dla każdego pliku:
  `edge-tts --voice pl-PL-MarekNeural --file audio/01_integracja_niezawodnosc.txt --write-media 01.mp3`
  (głos żeński: `pl-PL-ZofiaNeural`).
- **ElevenLabs / inne usługi TTS**: wklej lub wgraj pliki `.txt` rozdział po rozdziale.

Pamiętaj, że usługi TTS w chmurze wysyłają tekst do zewnętrznego dostawcy.
