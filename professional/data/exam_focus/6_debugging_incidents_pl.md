## 🎯 Moduł 6 — najważniejsze tematy na egzamin

**Domena egzaminu:** Advanced Debugging and Incident Response. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Izolowanie przyczyny w systemie wieloagentowym.** W trace'ach znajdź pierwszy krok, który odbiegł od oczekiwań. Replay z nagranymi wynikami narzędzi, bisekcja zmian, jedna zmiana naraz. Typowe przyczyny: brief, połknięty błąd narzędzia, kompakcja, ucięcie, zmiana wersji.
2. **Automatyczny triage z alarmem tylko dla P1.** Rubryka ważności, structured output, deterministyczna decyzja o powiadomieniu w kodzie, w razie wątpliwości eskalacja. Najważniejszą metryką jest recall P1. Pewne sygnały wywołują alarm regułą.
3. **Mitygacja przed przyczyną.** Podczas incydentu najpierw rollback, fallback albo flaga, a analiza potem.
4. **Claude w diagnozie:** dostęp tylko do odczytu, hipotezy z dowodami (cytaty z logów i metryk), działania naprawcze za zgodą człowieka lub jako wąskie kroki runbooka.

### Wysokie prawdopodobieństwo

5. **Postmortem:** blameless, oś czasu w UTC, wpływ, przyczyna i czynniki, konkretne działania z właścicielami. Szkic AI weryfikuje człowiek.
6. **Incydent w obsłudze klienta:** znalezienie dotkniętych rozmów, naprawa wobec klientów, błąd zamieniony w przypadek ewaluacyjny, reguły w kodzie narzędzi.
7. **Rozróżnianie warstw:** integracja, orkiestracja, narzędzie, model. Poprawka trafia tam, gdzie jest defekt.

### Typowe pułapki

- „Zmieńmy model na mocniejszy”, zanim wiadomo, w której warstwie leży błąd.
- Kilka zmian naraz podczas debugowania.
- Agent triage, który sam zamyka incydenty albo wycisza alerty.
- Optymalizacja klasyfikatora P1 pod precyzję kosztem recall.
- Publikacja postmortemu napisanego przez AI bez weryfikacji faktów.
- Działanie naprawcze „zachować większą ostrożność”.
