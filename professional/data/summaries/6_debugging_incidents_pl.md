## Moduł 6: Advanced Debugging & Incident Response — streszczenie z wyjaśnieniami

Cel modułu: ustalać przyczyny złożonych awarii systemów wieloagentowych i prowadzić reakcję na incydenty.

### 6.1 Triage alertów on-call i diagnoza (z Claude)

- **Claude jako asystent dyżurnego:** dostęp do odczytu tych samych sygnałów, których używa inżynier (logi, metryki, trace'y, ostatnie wdrożenia, runbooki) przez MCP, connectory lub CLI. Claude koreluje dane: kiedy zaczął się błąd, co zmieniło się tuż przed nim, który komponent, którzy klienci.
- **Domyślnie tylko odczyt:** diagnoza wymaga odczytu. Działania naprawcze (rollback, skalowanie, flagi) pozostają za zgodą człowieka albo jako wąskie, wcześniej zatwierdzone kroki runbooka.
- **Praca na hipotezach:** Claude podaje uszeregowane hipotezy z dowodami za i przeciw oraz zapytanie, które je rozstrzygnie. Musi cytować linie logów i metryki, a nie tylko stwierdzać.
- **Najpierw mitygacja, potem przyczyna:** przywrócenie usługi (rollback, model zapasowy, circuit breaker, wyłączenie funkcji) ma priorytet przed idealnym wyjaśnieniem.
- **Runbooki jako skille** dają spójny i audytowalny triage.

### 6.2 Automatyczny triage eskalacji — człowiek tylko dla P1

- **Cel:** mniej zmęczenia alertami. Claude klasyfikuje ważność zgłoszeń, łączy duplikaty i wzbogaca je o kontekst. Natychmiastowe powiadomienie człowieka tylko dla P1, reszta trafia do kolejki lub ticketu.
- **Projekt:**
  - spisana rubryka ważności (P1 = awaria widoczna dla klientów, utrata danych, incydent bezpieczeństwa…),
  - structured output (`severity`, `rationale`, `evidence`, `confidence`, `affected_service`),
  - o powiadomieniu decyduje deterministyczny kod na podstawie tego wyniku.
- **Asymetria kosztów:** przeoczone P1 jest dużo gorsze niż zbędny alarm. Przy niepewności eskaluj w górę. Pewne sygnały (słowa o bezpieczeństwie, naruszenie SLA) mogą wywoływać alarm regułą, niezależnie od modelu.
  *Pułapka:* optymalizacja samej precyzji kosztem recall P1.
- **Ewaluacja klasyfikatora:** historyczne alerty z etykietami. Kluczowy jest recall P1, a do tego precyzja i przegląd pomyłek.
- **Bezpieczeństwo:** treść alertów może być niezaufana. Agent triage nie może sam wyciszać alertów ani zamykać incydentów.

### 6.3 Szkic postmortemu

- **Wejścia:** kanał incydentu, oś czasu alertów i wdrożeń, logi, metryki, tickety, podjęte działania.
- **Struktura:**
  - streszczenie,
  - wpływ (kto, ilu, jak długo),
  - oś czasu (UTC),
  - wykrycie,
  - przyczyna źródłowa i czynniki współprzyczynowe,
  - co poszło dobrze i źle,
  - działania naprawcze z właścicielami i terminami.
- **Bez szukania winnych (blameless):** skupienie na systemach i procesach, decyzje oceniane w świetle wiedzy dostępnej w danym momencie.
- **Weryfikacja przez człowieka:** Claude pisze szkic, a właściciel incydentu sprawdza każdy fakt i znacznik czasu w źródłach (pomagają cytaty) i uzupełnia luki. Szkicu nie publikuje się bez przeglądu.
- **Działania naprawcze** mają być konkretne i sprawdzalne („dodać przypadek do ewaluacji i bramkę w CI”), a nie „być ostrożniejszym”.

### 6.4 Postmortem incydentu w obsłudze klienta

- **Perspektywa klienta:** ilu klientów i rozmów objął problem, co im powiedziano, naprawa (korekty, zwroty), oś komunikacji.
- **Znalezienie dotkniętych rozmów:** zapytanie po oknie czasowym i wzorcu błędu. Claude klasyfikuje rozmowy, a próbkę weryfikuje się ręcznie.
- **Zapobieganie:**
  - błąd staje się przypadkiem ewaluacyjnym,
  - reguły biznesowe idą do kodu narzędzi, nie do promptu,
  - monitoring sygnału, który wykryłby problem wcześniej.

### 6.5 Izolowanie awarii wieloagentowych

- **Odtworzenie i lokalizacja:** w trace'ach szukasz pierwszego kroku, w którym wynik odbiegł od oczekiwań: plan, brief delegacji, wywołanie narzędzia przez subagenta, wynik narzędzia, streszczenie subagenta, synteza.
- **Typowe przyczyny:**
  - niedookreślony brief,
  - brak narzędzia lub uprawnienia,
  - błąd narzędzia połknięty albo zwrócony jako sukces,
  - kompakcja gubiąca fakty,
  - streszczenie gubiące liczby,
  - konflikty równoległych edycji,
  - limity dające częściowe wyniki,
  - ucięcie `max_tokens`,
  - zmiana wersji modelu lub promptu,
  - prompt injection.
- **Techniki:**
  - replay z nagranymi wynikami narzędzi (oddziela model od środowiska),
  - bisekcja ostatnich zmian,
  - wymiana jednego komponentu naraz,
  - `stop_reason` i `usage` per krok,
  - porównanie trace'u udanego i nieudanego,
  - najpierw przypadek ewaluacyjny, potem poprawka.
- **Rozróżnij warstwy:** integracja (HTTP, timeouty, uwierzytelnianie), orkiestracja (routing, utrata kontekstu), narzędzie (złe dane, schemat), model (błąd rozumowania, odmowa). Poprawkę wprowadza się w warstwie, w której jest defekt.

### Najważniejsze do zapamiętania

1. Claude w triage: odczyt sygnałów, hipotezy z dowodami, mitygacja za zgodą człowieka.
2. Podczas incydentu najpierw przywróć usługę, przyczynę ustalisz potem.
3. Automatyczny triage: rubryka, structured output, deterministyczny kod powiadomień, w razie wątpliwości eskalacja. Kluczowy jest recall P1.
4. Postmortem: blameless, oś czasu, wpływ, przyczyna, konkretne działania. Szkic AI weryfikuje człowiek.
5. Incydent w obsłudze klienta: znajdź dotkniętych klientów, napraw, zamień błąd w ewaluację.
6. Awarie wieloagentowe: znajdź pierwszy błędny krok w trace'ach, replay, bisekcja, jedna zmiana naraz.
7. Poprawka trafia do właściwej warstwy: integracja, orkiestracja, narzędzie, model.
